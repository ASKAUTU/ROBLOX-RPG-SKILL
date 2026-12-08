"""Capture one visible Roblox Studio window with FFmpeg gdigrab on Windows."""
import ctypes
from ctypes import wintypes
import subprocess


def windows():
    user = ctypes.WinDLL("user32", use_last_error=True)
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
    kernel.OpenProcess.restype = wintypes.HANDLE
    kernel.QueryFullProcessImageNameW.argtypes = (
        wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD),
    )
    kernel.CloseHandle.argtypes = (wintypes.HANDLE,)
    user.GetClientRect.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.RECT))
    user.GetWindowTextW.argtypes = (wintypes.HWND, wintypes.LPWSTR, ctypes.c_int)
    user.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.DWORD))
    user.IsWindowVisible.argtypes = (wintypes.HWND,)
    user.IsIconic.argtypes = (wintypes.HWND,)
    user.GetForegroundWindow.restype = wintypes.HWND
    callback = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
    user.EnumWindows.argtypes = (callback, wintypes.LPARAM)
    foreground = user.GetForegroundWindow()
    entries = []

    @callback
    def collect(handle, unused):
        if not user.IsWindowVisible(handle) or user.IsIconic(handle):
            return True
        title = ctypes.create_unicode_buffer(1024)
        user.GetWindowTextW(handle, title, len(title))
        if "roblox studio" not in title.value.lower():
            return True
        pid = wintypes.DWORD()
        user.GetWindowThreadProcessId(handle, ctypes.byref(pid))
        process = kernel.OpenProcess(0x1000, False, pid.value)
        if not process:
            return True
        image = ctypes.create_unicode_buffer(32768)
        length = wintypes.DWORD(len(image))
        try:
            valid = kernel.QueryFullProcessImageNameW(process, 0, image, ctypes.byref(length))
        finally:
            kernel.CloseHandle(process)
        if not valid or image.value.rsplit("\\", 1)[-1].lower() != "robloxstudiobeta.exe":
            return True
        size = wintypes.RECT()
        if user.GetClientRect(handle, ctypes.byref(size)):
            entries.append(dict(id=handle, owner="RobloxStudio", name=title.value, layer=0,
                                bounds=dict(X=0, Y=0, Width=size.right, Height=size.bottom),
                                onscreen=True, z=0 if handle == foreground else 1, pid=pid.value))
        return True

    if not user.EnumWindows(collect, 0):
        raise ctypes.WinError(ctypes.get_last_error())
    return dict(windows=entries, scale=1, screen=[0, 0])


def capture(window, output, *, region=None, seconds=None):
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-n",
               "-f", "gdigrab", "-draw_mouse", "0", "-framerate", "30"]
    if region is not None:
        x, y, width, height = region
        command += ["-offset_x", str(x), "-offset_y", str(y), "-video_size", f"{width}x{height}"]
    command += ["-i", f"hwnd={window['id']}"]
    if seconds is None:
        command += ["-frames:v", "1", "-update", "1"]
    else:
        command += ["-an", "-t", str(seconds), "-c:v", "libx264", "-preset", "ultrafast",
                    "-crf", "17", "-pix_fmt", "yuv420p"]
    command.append(str(output))
    return subprocess.run(command, capture_output=True, text=True, timeout=(seconds or 1) + 30)
