"""Overview of the original video with timestamps, to fill in chapter.json. ~20 s for a whole video.

python -I -X utf8 original_sheet.py <chapter folder> [start end step]        seconds; default: whole video, one frame every 4 s
"""
import json
import math
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
chapter = Path(sys.argv[1])
video = chapter / json.loads((chapter / "chapter.json").read_text(encoding="utf-8"))["original"]
length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout)
start, end, step = [float(x) for x in sys.argv[2:5]] if len(sys.argv) >= 5 else (0, length, 4)
rows = min(7, math.ceil((min(end, length) - start) / step / 5))
out = chapter / "renders" / "original"
out.mkdir(parents=True, exist_ok=True)
name = f"from_{start:g}_to_{end:g}_step_{step:g}"
clock = f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='%{{pts\\:hms\\:{start}}}':x=6:y=h-26:fontsize=20:fontcolor=yellow:box=1:boxcolor=black"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-to", str(min(end, length)), "-i", str(video), "-vf",
                f"scale=400:-1,{clock},fps=1/{step},tile=5x{rows}", str(out / f"{name}_%d.png")], check=True)
print("\n".join(str(p) for p in sorted(out.glob(f"{name}_*.png"))))
