---
name: roblox-trailer
description: Plan and edit original Roblox gameplay trailers. Capture a selected Studio viewport on Windows or macOS, or use local footage. Edit and check landscape and vertical cuts using FFmpeg and Pillow.
---

# Roblox trailer

`SK=<path to this skill folder>`. The brief this skill was built for: *"record it, make it look like I'm playing it, and edit it too."*
Everything per game lives in `<game>/trailer/`: `shots.json`, `clips/`, `out/`. The scripts are generic, and every
game-specific name (tags, remotes, prompt text, item ids) lives in shots.json.

## Capture scope

Confirm the place, Studio window and recording interval with the user before a still or video capture. Keep Studio in the foreground. Work with the user's own place and use normal playtest controls. Review output locally before any approved publication.

## Workflow

### 1. Plan
Read `references/shot-list-template.md`. From the game's GAME.md, FINISHED.md and source, write the shot table
(hook in the first 2-3 s, core loop, rare moment, social, base/progression, an extra system, title card, a CTA for
social only) and show it to the user before recording. Then write `<game>/trailer/shots.json` (schema in
`references/luau-api.md`; start from `assets/shots.template.json`,).
`python3 $SK/scripts/build_kit.py list --shots <shots.json>` sums the raw footage.

### 2. Gameplay and cinematic shots

Use the connected Studio MCP and identify the target playtest. Record normal gameplay controls or stage camera motion in a disposable local playtest using the included camera rig. Review the shot plan before filming.

### 3. Record
`references/recording.md`. In short: `record.py calibrate` once (the driver paints the viewport cyan and the script
finds it), then for each shot `record.py shot ID --start-ms <startsAtMs> --dur <dur>`. It waits for the driver's
scheduled start, records preroll + shot + tail of just the viewport, and stores the exact trim offset. If screen
recording is unavailable, `record.py stitch` turns saved capture_screenshot frames into a clip.

### 4. Edit
`references/editing.md`. `edit.py build --cut roblox --format landscape` makes the Roblox upload (30 s max, 1080p60
H.264, no CTA). `--cut social --format both` makes 16:9 plus 9:16. Text is drawn with Pillow because Homebrew's ffmpeg
may have no drawtext. If Fredoka One isn't installed, ask before downloading it into `assets/fonts/`; it falls back to
Arial Rounded Bold.

### 5. QA
`qa.py clips --shots ...` after recording; `qa.py final <mp4> --roblox` after editing. It checks for dropped frames,
black and frozen frames, Studio-UI bands at the edges, the cursor flag and the Roblox limits, and writes a contact sheet.
**Open the sheet with Read and look at it**: a stray Studio panel, a cursor or the wrong HUD state show up there.
Then show the user the cut (path plus sheet) and take notes for a recut. Recuts only need `edit.py`.

### 6. Finish

Stop the playtest you started and retain the source footage and project files.

## Reference map
| File | When to read it |
|---|---|
| `references/shot-list-template.md` | planning; turning GAME.md into shots |
| `references/luau-api.md` | writing shots.json; driver and rig API; targets, actions, triggers, presets |
| `references/recording.md` | before the first take; calibration, sync, fallbacks, 2-player shots |
| `references/editing.md` | edit block, transitions, cards, fonts and emoji, audio, vertical |
| `references/roblox-video-specs.md` | Roblox upload limits and content rules, with sources |

## Scripts
| Script | Purpose |
|---|---|
| `scripts/TrailerDriver.luau`, `scripts/CameraRig.luau` | runtime (client) |
| `scripts/build_kit.py` | rbxmx kit, eval snippets, inline payload fallback, shot list |
| `scripts/record.py` (`record.sh` wrapper) | windows, calibrate, shot and stitch |
| `scripts/edit.py` | build the cuts, preview cards, list fonts |
| `scripts/qa.py` | clip and final checks, contact sheets |
| `scripts/check_luau.sh` | luau-analyze with a Roblox-globals prelude (works without Roblox type definitions installed) |

Validate after changing scripts: `python3 -m py_compile $SK/scripts/*.py` and `$SK/scripts/check_luau.sh $SK/scripts/*.luau`.
