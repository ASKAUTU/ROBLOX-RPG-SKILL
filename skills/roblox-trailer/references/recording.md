# Studio viewport recording

Use Python and FFmpeg with ffprobe available on PATH. Windows uses FFmpeg gdigrab with a visible Roblox Studio window handle. On macOS, the recorder uses the operating system capture tool. Keep the selected Studio window in the foreground during the take. If Windows GDI returns black frames, use the connected Studio MCP's supported Client capture tool, or save gameplay frames and use stitch.

Agree on the place and capture area before enabling capture. The calibration still is temporary. Retain the source clips and use a fresh shot ID for a new take.

```powershell
python scripts/record.py windows
python scripts/record.py calibrate --out trailer --window "My Place" --confirm-capture
python scripts/record.py shot take_01 --out trailer --window "My Place" --dur 5 --confirm-capture
python scripts/record.py stitch take_02 --out trailer --frames trailer/frames --fps 24
```

For a timed shot, pass the driver's startsAtMs value as --start-ms and leave time for preroll. Calibrate while the driver shows its solid cyan marker. Frame files for a stitched take should have sortable numbered names, one file extension and equal dimensions.
