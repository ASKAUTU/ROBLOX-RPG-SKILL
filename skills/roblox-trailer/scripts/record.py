"""Calibrate and record an approved Studio viewport, or stitch local frames."""
import argparse
import json
import math
from windows_capture import capture, windows
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

JXA_WINDOWS = r'''
ObjC.import("CoreGraphics"); ObjC.import("AppKit");
var all = ObjC.deepUnwrap(ObjC.castRefToObject($.CGWindowListCopyWindowInfo(0, 0)));
var on = ObjC.deepUnwrap(ObjC.castRefToObject($.CGWindowListCopyWindowInfo(
  $.kCGWindowListOptionOnScreenOnly | $.kCGWindowListExcludeDesktopElements, 0)));
var onIds = {}; on.forEach(function (w, i) { onIds[w.kCGWindowNumber] = i; });
var scr = $.NSScreen.mainScreen;
JSON.stringify({
  screen: [scr.frame.size.width, scr.frame.size.height], scale: scr.backingScaleFactor,
  windows: all.map(function (w) { return {
    id: w.kCGWindowNumber, owner: w.kCGWindowOwnerName || "", name: w.kCGWindowName || "",
    layer: w.kCGWindowLayer, bounds: w.kCGWindowBounds, onscreen: (w.kCGWindowNumber in onIds),
    z: (w.kCGWindowNumber in onIds) ? onIds[w.kCGWindowNumber] : -1 }; })
});
'''


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def window_info():
    if sys.platform == "win32":
        return windows()
    if sys.platform != "darwin":
        sys.exit("Window recording requires Windows or macOS. Frame stitching works with FFmpeg.")
    r = run(["osascript", "-l", "JavaScript", "-e", JXA_WINDOWS])
    if r.returncode != 0:
        sys.exit(f"window lookup failed: {r.stderr.strip()}")
    return json.loads(r.stdout)


def studio_windows(info, title=None):
    out = []
    for w in info["windows"]:
        if w["owner"] not in ("Roblox Studio", "RobloxStudio") or w["layer"] != 0:
            continue
        b = w["bounds"]
        if b["Width"] < 300 or b["Height"] < 200:
            continue
        if title and title.lower() not in (w["name"] or "").lower():
            continue
        out.append(w)
    return out


def pick_studio(info, title=None):
    ws = [w for w in studio_windows(info, title) if w["onscreen"]]
    if not ws:
        hidden = studio_windows(info, title)
        msg = "Roblox Studio has no visible window"
        if hidden:
            msg += " (it is minimised, hidden or on another Space)"
        sys.exit(msg + ". Ask the user to bring Studio to the front on this display, then retry.")
    # frontmost first; the main window (titled "... - Roblox Studio") beats nameless panels/popups
    ws.sort(key=lambda w: (0 if "roblox studio" in (w["name"] or "").lower() or title else 1, w["z"]))
    return ws[0]


def rect(b):
    return (b["X"], b["Y"], b["Width"], b["Height"])


def overlap(a, b):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    return not (ax + aw <= bx or bx + bw <= ax or ay + ah <= by or by + bh <= ay)


def covering_windows(info, region, studio_id):
    """Normal app windows stacked ABOVE Studio that overlap the region (they would end up in the video)."""
    studio_z = next((w["z"] for w in info["windows"] if w["id"] == studio_id), 10 ** 6)
    bad = []
    for w in info["windows"]:
        if not w["onscreen"] or w["z"] < 0 or w["z"] >= studio_z or w["id"] == studio_id:
            continue
        if w["layer"] != 0 or w["owner"] in ("Window Server", "Dock"):
            continue
        if overlap(rect(w["bounds"]), region):
            bad.append(f'{w["owner"]} "{w["name"]}"')
    return bad


def ffprobe_duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)])
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


# ---------------------------------------------------------------- windows

def cmd_windows(a):
    info = window_info()
    if sys.platform != "win32":
        print(f"main screen {info['screen'][0]}x{info['screen'][1]} pt, scale {info['scale']}")
    ws = studio_windows(info)
    if not ws:
        print("no Roblox Studio windows found")
    for w in ws:
        b = w["bounds"]
        print(f"[{'front' if w['z'] == 0 else ('visible' if w['onscreen'] else 'hidden')}] "
              f"{w['name']!r} x={b['X']} y={b['Y']} w={b['Width']} h={b['Height']} (z={w['z']})")


# ---------------------------------------------------------------- calibrate

def find_colour_box(png, rgb, tol=40):
    """Bounding box (pixels) of the calibration colour, by scanning a raw RGB dump from ffmpeg."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(png)], capture_output=True, text=True)
    W, H = [int(x) for x in r.stdout.strip().split(",")[:2]]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(png), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    tr, tg, tb = rgb
    step = 2
    minx, miny, maxx, maxy, hits = W, H, -1, -1, 0
    for y in range(0, H, step):
        row = raw[y * W * 3:(y + 1) * W * 3]
        for x in range(0, W, step):
            i = x * 3
            if abs(row[i] - tr) < tol and abs(row[i + 1] - tg) < tol and abs(row[i + 2] - tb) < tol:
                hits += 1
                if x < minx: minx = x
                if x > maxx: maxx = x
                if y < miny: miny = y
                if y > maxy: maxy = y
    if hits < 500:
        return None, (W, H)
    return (minx, miny, maxx + step, maxy + step), (W, H)


def cmd_calibrate(a):
    if not a.confirm_capture:
        sys.exit("Calibration takes one still. Pass --confirm-capture after approval.")
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    info = window_info()
    w = pick_studio(info, a.window)
    scale = info["scale"]
    x, y, ww, hh = rect(w["bounds"])
    with tempfile.TemporaryDirectory(dir=out, prefix="calibration-") as temporary:
        png = Path(temporary) / "viewport.png"
        if sys.platform == "win32":
            if w["z"] != 0:
                sys.exit("Bring the selected Studio window to the foreground before calibration.")
            r = capture(w, png)
        else:
            r = run(["screencapture", "-x", "-R", f"{x},{y},{ww},{hh}", str(png)])
        if r.returncode != 0 or not png.is_file():
            sys.exit("Calibration capture failed: " + r.stderr.strip())
        rgb = tuple(int(v) for v in a.rgb.split(","))
        box, (W, H) = find_colour_box(png, rgb)
    if not box:
        sys.exit(f"calibration colour {rgb} not found in {png}. Run TrailerDriver.calibrate(10) in the client "
                 "first (build_kit.py call --calibrate 10), keep the playtest viewport visible, then retry.")
    px = W / ww  # pixels per point in this still (2 on Retina)
    x0, y0, x1, y1 = box
    # inset 1 pt so no anti-aliased Studio border survives, and keep even pixel sizes for H.264
    region = [x + x0 / px + 1, y + y0 / px + 1, (x1 - x0) / px - 2, (y1 - y0) / px - 2]
    region = [round(v) for v in region]
    region[2] -= region[2] % 2
    region[3] -= region[3] % 2
    meta = {"region": region, "scale": scale, "window": w["name"], "window_bounds": [x, y, ww, hh],
            "platform": sys.platform, "window_id": w["id"], "pid": w.get("pid"),
            "calibrated_at": time.strftime("%Y-%m-%d %H:%M:%S")}
    (out / "region.json").write_text(json.dumps(meta, indent=2))
    print(json.dumps(meta))
    if region[2] / max(region[3], 1) < 1.70 or region[2] / max(region[3], 1) > 1.85:
        print(f"note: viewport aspect {region[2] / region[3]:.3f} is not 16:9; edit.py will crop to 16:9. "
              "Resize the Studio window/panels for a closer fit.")


# ---------------------------------------------------------------- shot

def load_region(out, arg, studio):
    if arg:
        region = [int(v) for v in arg.split(",")]
    else:
        metadata = json.loads((out / "region.json").read_text(encoding="utf-8"))
        if (metadata.get("platform") != sys.platform or metadata.get("window_id") != studio["id"]
                or metadata.get("pid") != studio.get("pid")
                or metadata["window_bounds"] != list(rect(studio["bounds"]))):
            sys.exit("The selected window changed. Calibrate the viewport again.")
        region = metadata["region"]
    x, y, w, h = region
    sx, sy, sw, sh = rect(studio["bounds"])
    if w <= 0 or h <= 0 or w % 2 or h % 2 or x < sx or y < sy or x + w > sx + sw or y + h > sy + sh:
        sys.exit("The viewport must fit inside the Studio window and have positive even dimensions.")
    return region


def cmd_shot(a):
    if not re.fullmatch(r"[A-Za-z0-9_\-]+", a.id):
        sys.exit("shot id must be [A-Za-z0-9_-]")
    out = Path(a.out)
    clips = out / "clips"
    clips.mkdir(parents=True, exist_ok=True)
    if not a.confirm_capture:
        sys.exit("Capture requires approval. Pass --confirm-capture after agreeing on the target.")
    info = window_info()
    studio = pick_studio(info, a.window)
    region = load_region(out, a.region, studio)
    secs = a.preroll + a.dur + a.tail
    if not all(math.isfinite(v) and v >= 0 for v in (a.preroll, a.dur, a.tail)) or not 0 < secs <= 120:
        sys.exit("Use finite nonnegative timings and a capture length between 0 and 120 seconds.")
    target = a.start_ms / 1000.0 - a.preroll if a.start_ms else time.time()
    wait = target - time.time()
    if wait < -0.25 and a.start_ms:
        sys.exit(f"too late by {-wait:.2f}s: the shot already started. Re-run TrailerDriver with a bigger delay.")
    if wait > 120:
        sys.exit("start time is more than 2 minutes away; check --start-ms")
    if wait > 0:
        time.sleep(wait)
    current = window_info()
    selected = pick_studio(current, a.window)
    if selected["id"] != studio["id"] or selected.get("pid") != studio.get("pid") or selected["bounds"] != studio["bounds"]:
        sys.exit("Studio changed during the countdown. Calibrate again.")
    if sys.platform == "win32" and selected["z"] != 0:
        sys.exit("Bring the selected Studio window to the foreground.")
    if sys.platform == "darwin" and covering_windows(current, region, studio["id"]):
        sys.exit("Move the windows covering the selected Studio viewport.")
    mov = clips / f"{a.id}.mov"
    sidecar = clips / f"{a.id}.json"
    if mov.exists() or mov.is_symlink() or sidecar.exists() or sidecar.is_symlink():
        sys.exit("That take already exists. Choose a new shot ID.")
    t_launch = time.time()
    with tempfile.TemporaryDirectory(dir=clips, prefix="capture-") as directory:
        pending = Path(directory) / "shot.mov"
        if sys.platform == "win32":
            r = capture(selected, pending, region=region, seconds=secs)
        else:
            r = run(["screencapture", "-v", "-x", "-V", str(secs), "-R",
                     ",".join(map(str, region)), str(pending)], timeout=secs + 30)
        t_end = time.time()
        if r.returncode != 0 or not pending.is_file():
            sys.exit("Studio capture failed: " + r.stderr.strip())
        with mov.open("xb") as output, pending.open("rb") as captured:
            shutil.copyfileobj(captured, output)
    dur = ffprobe_duration(mov) or secs
    # screencapture spends a moment starting up; the file ends when the process exits, so the true
    # first frame is (end - file duration). That's what makes trimming land on the shot's t=0.
    video_start = t_end - dur
    shot_in = (a.start_ms / 1000.0 - video_start) if a.start_ms else a.preroll
    meta = {
        "id": a.id, "file": mov.name, "region_pt": region, "cursor": False, "audio": False,
        "requested_secs": secs, "file_secs": round(dur, 3), "launch_ms": int(t_launch * 1000),
        "video_start_ms": int(video_start * 1000), "shot_start_ms": a.start_ms, "shot_dur": a.dur,
        "shot_in": round(max(0.0, shot_in), 3), "startup_lag": round(video_start - t_launch, 3),
    }
    with (clips / f"{a.id}.json").open("x", encoding="utf-8") as output:
        json.dump(meta, output, indent=2)
    print(json.dumps(meta))
    if shot_in < 0:
        print("warning: recording started after the shot began; raise --preroll or the driver delay")


# ---------------------------------------------------------------- stitch fallback

def cmd_stitch(a):
    if not re.fullmatch(r"[A-Za-z0-9_-]+", a.id):
        sys.exit("Use an alphanumeric shot ID.")
    if not math.isfinite(a.fps) or not 0 < a.fps <= 120:
        sys.exit("Frame rate must be greater than zero and at most 120.")
    frames = sorted(p for p in Path(a.frames).iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    if len({p.suffix.lower() for p in frames}) > 1:
        sys.exit("Use the same image extension for all frames.")
    if len(frames) < 2:
        sys.exit("need at least 2 frames")
    clips = Path(a.out) / "clips"; clips.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="stitch_"))
    try:
        for i, f in enumerate(frames):
            shutil.copyfile(f, tmp / f"f{i:05d}{f.suffix.lower()}")
        ext = frames[0].suffix.lower()
        vf = "scale=trunc(iw/2)*2:trunc(ih/2)*2"
        vf += ",minterpolate=fps=60:mi_mode=mci" if a.interp else ",fps=60"
        mov = clips / f"{a.id}.mov"
        r = run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-framerate", str(a.fps), "-i", str(tmp / f"f%05d{ext}"),
                 "-vf", vf, "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(mov)])
        if r.returncode != 0:
            sys.exit(r.stderr)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    meta = {"id": a.id, "file": mov.name, "stitched": True, "frames": len(frames), "src_fps": a.fps,
            "shot_in": 0.0, "shot_dur": len(frames) / a.fps, "cursor": False, "audio": False}
    with (clips / f"{a.id}.json").open("x", encoding="utf-8") as output:
        json.dump(meta, output, indent=2)
    print(json.dumps(meta))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("windows")
    c = sub.add_parser("calibrate"); c.add_argument("--out", required=True); c.add_argument("--window")
    c.add_argument("--confirm-capture", action="store_true")
    c.add_argument("--rgb", default="0,255,255")
    s = sub.add_parser("shot"); s.add_argument("id"); s.add_argument("--out", required=True)
    s.add_argument("--start-ms", type=int, help="startsAtMs from TrailerDriver.run (unix ms)")
    s.add_argument("--dur", type=float, required=True); s.add_argument("--preroll", type=float, default=1.0)
    s.add_argument("--tail", type=float, default=0.6); s.add_argument("--region")
    s.add_argument("--window")
    s.add_argument("--confirm-capture", action="store_true")
    st = sub.add_parser("stitch"); st.add_argument("id"); st.add_argument("--out", required=True)
    st.add_argument("--frames", required=True); st.add_argument("--fps", type=float, default=10)
    st.add_argument("--interp", action="store_true", help="motion-interpolate to 60 fps (smoother, slower)")
    a = p.parse_args()
    {"windows": cmd_windows, "calibrate": cmd_calibrate, "shot": cmd_shot, "stitch": cmd_stitch}[a.cmd](a)


if __name__ == "__main__":
    main()
