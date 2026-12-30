"""Contact sheets of a render folder: one row per scene, 4 moments each, 8 scenes per picture. ~1 s per scene.

python -I -X utf8 contact_sheet.py <renders/hy_low> [--english <renders/en_low>]      with --english: English row above each Armenian row
"""
import argparse
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MOMENTS = (0.3, 0.5, 0.72, 0.97)


def strip(movie, target, label):
    tag = f"drawtext=fontfile='C\\:/Windows/Fonts/arial.ttf':text='{label}':x=6:y=h-22:fontsize=16:fontcolor=white:box=1:boxcolor=gray"
    if movie.exists():
        seconds = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(movie)],
                                       capture_output=True, text=True, check=True).stdout)
        inputs = [x for m in MOMENTS for x in ("-ss", f"{max(0, min(seconds * m, seconds - 0.2)):.2f}", "-i", str(movie))]
        chain = "".join(f"[{i}:v]scale=480:270,setsar=1[v{i}];" for i in range(4)) + "[v0][v1][v2][v3]hstack=4," + tag
        command = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", chain, "-frames:v", "1", str(target)]
    else:
        command = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x202020:s=1920x270", "-vf", tag, "-frames:v", "1", str(target)]
    subprocess.run(command, check=True)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--english", type=Path)
    args = parser.parse_args()
    movies = sorted(args.folder.glob("*.mp4"))
    if not movies:
        raise SystemExit(f"no mp4 files in {args.folder}")
    out = args.folder / "sheets"
    out.mkdir(exist_ok=True)
    jobs = []
    for movie in movies:
        if args.english:
            jobs.append((args.english / movie.name, out / f"row_{movie.stem}_en.png", f"{movie.stem} EN"))
        jobs.append((movie, out / f"row_{movie.stem}.png", movie.stem))
    with ThreadPoolExecutor(3) as pool:   # not more than three at once, this runs on the laptop
        rows = list(pool.map(lambda job: strip(*job), jobs))
    for old in out.glob("sheet_*.png"):
        old.unlink()
    for start in range(0, len(rows), 8):
        part = rows[start:start + 8]
        chain = "null" if len(part) == 1 else f"vstack={len(part)}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", *[x for r in part for x in ("-i", str(r))], "-filter_complex", chain, "-frames:v", "1",
                        str(out / f"sheet_{start // 8 + 1}.png")], check=True)
    for row in rows:
        row.unlink()
    print("\n".join(str(p) for p in sorted(out.glob("sheet_*.png"))))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
