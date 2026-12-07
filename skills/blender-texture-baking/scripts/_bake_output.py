"""Resolve a generated asset filename as one portable leaf inside the output directory."""
import os
from pathlib import Path, PureWindowsPath


def asset_path(directory, filename):
    root = Path(directory).resolve()
    if (not filename or filename in {".", ".."} or filename.endswith((" ", "."))
            or any(ord(c) < 32 or c in '<>:"/\\\\|?*' for c in filename)
            or PureWindowsPath(filename).is_reserved()):
        raise ValueError(f"Invalid asset filename: {filename!r}")
    target = root / filename
    if target.resolve() != target or (target.exists() and
            (not target.is_file() or target.stat().st_nlink > 1)):
        raise ValueError(f"Expected an ordinary output file inside {root}: {filename!r}")
    return os.fspath(target)
