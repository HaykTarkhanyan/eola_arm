"""Render the scenes of video 12 with the patched library of March 2019 and pack the clips into one tar. Runs on the cloud machine, in /content.

python3 -u run_2019.py <low|full> [--fps N] [--workers N] [--english] [Scene ...]
    low   854x480        full   1920x1080
    --fps       frames per second. Without it 15 for low (the library's own draft setting) and "fps" of chapter.json for full: 60, as in his video
    --workers   scenes at a time, 1 or 2 (default 2)
    --english   Grant's untouched file, after patch_2019.py en. TransformingAreasYCoord and ...XCoord crash there, see the end of make_hy.py
    no names: the scenes numbered in chapter.json

Needs next to it: chapter.json, eola.py (from the skill's scripts) and cramer_hy.py (or cramer_original.py).
The 18 scenes are 5.3 min of film, 19,000 frames at 60 per second. At a guess 20 to 45 min in full and 5 min in low: not measured yet.
Output: out/<Scene>.mp4, out/logs/<Scene>.log, out/summary.json, out/manifest.json (for finish_clips.py), everything in out.tar.
Exit code 1 when a scene failed. A clip only counts when its size, frame rate and number of frames are right, no pose of a Pi creature
was missing, and LaTeX had every letter.
"""
import argparse
import json
import os
import queue
import re
import shutil
import subprocess
import tarfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import eola

HERE = Path(__file__).resolve().parent
ROOT = HERE / "m19"
MANIM, MEDIA, PYTHON = ROOT / "manim", ROOT / "media", ROOT / "python" / "bin" / "python"
OUT = HERE / "out"
SIZES = {"low": (854, 480), "full": (1920, 1080)}
# Grant forgot a comma between two poses ("happy" "pondering"). The library takes the plain pose instead, in his video too
KNOWN_MISSING_POSE = "happypondering"

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("quality", choices=SIZES)
parser.add_argument("scenes", nargs="*")
parser.add_argument("--fps", type=int)
parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
parser.add_argument("--english", action="store_true")
args = parser.parse_intermixed_args()

config = json.loads((HERE / "chapter.json").read_text(encoding="utf-8"))
file = HERE / f"{config['source']}_{'original' if args.english else 'hy'}.py"
source = file.read_text(encoding="utf-8")
fps = args.fps or (15 if args.quality == "low" else config["fps"])
width, height = SIZES[args.quality]
scenes = args.scenes or [s["scene"] for s in eola.numbered(config)]
unknown = [s for s in scenes if s not in eola.classes(source)]
if unknown or not scenes:
    raise SystemExit(f"not in {file.name}: {unknown}" if unknown else "no scenes")
if "EOLA_TEX" not in (MANIM / "manimlib" / "constants.py").read_text(encoding="utf-8"):
    raise SystemExit("the library is not patched: run patch_2019.py first")

(OUT / "logs").mkdir(parents=True, exist_ok=True)
for name in (file, HERE / "chapter.json"):   # what these clips are made from
    shutil.copy(name, OUT / name.name)
shutil.copy(file, MANIM / file.name)   # the library takes a file in the folder it is started in
folders, results, manifest, lock, begin = queue.Queue(), [], {}, threading.Lock(), time.time()
base = {**os.environ, "PYTHONUTF8": "1", "MEDIA_DIR": str(MEDIA), "EOLA_FPS": str(fps)}


def probe(movie):
    """(width, height, frames per second, number of frames) of a film, or None"""
    run = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames",
                          "-of", "json", str(movie)], capture_output=True, text=True)
    streams = json.loads(run.stdout or "{}").get("streams")
    if not streams:
        return None
    stream = streams[0]
    top, bottom = map(int, stream["r_frame_rate"].split("/"))
    return stream["width"], stream["height"], top / bottom, int(stream.get("nb_frames", 0))


def missing_letters(folder, since):
    """LaTeX stops the scene at real errors. A letter that a font does not have is only a line in its log."""
    found = set()
    for log in folder.glob("*.log"):
        if log.stat().st_mtime >= since:
            found.update(f"{line[:90]} ({log.stem}.tex)" for line in log.read_text(encoding="utf-8", errors="replace").splitlines()
                         if line.startswith("Missing character"))
    return sorted(found)


def render(scene):
    start, tex = time.time(), folders.get()
    movie = MEDIA / "videos" / "eola2" / "cramer" / f"{height}p{fps}" / f"{scene}.mp4"   # OUTPUT_DIRECTORY in Grant's file
    log = OUT / "logs" / f"{scene}.log"
    movie.unlink(missing_ok=True)
    env = {**base, "EOLA_TEX": tex}
    if scene in config.get("spacing", {}):
        env["EOLA_SPACING"] = str(config["spacing"][scene])
    try:
        with log.open("w", encoding="utf-8") as stream:
            code = subprocess.run([str(PYTHON), "-u", "manim.py", file.name, scene, "-w", "--resolution", f"{height},{width}"],
                                  cwd=MANIM, env=env, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT).returncode
        latex = missing_letters(MANIM / "manimlib" / "files" / tex, start - 1)
    finally:
        folders.put(tex)
    # A progress bar rewrites its line thousands of times: keep what was last written on each line
    text = "\n".join(line.rstrip("\r").rsplit("\r", 1)[-1].rstrip() for line in log.read_text(encoding="utf-8", errors="replace").split("\n"))
    log.write_text(re.sub(r"\n{2,}", "\n", text), encoding="utf-8")
    poses = set(re.findall(r"No \w+ design with mode (\w+)", text)) - {KNOWN_MISSING_POSE}
    found = probe(movie) if movie.exists() else None
    ok = code == 0 and not poses and found is not None and found[:2] == (width, height) and abs(found[2] - fps) < 0.01 and found[3] > 0
    error = ""
    if poses:
        error = f"missing poses: {', '.join(sorted(poses))}"
    elif not ok:
        error = (re.findall(r"^(?:\w+\.)*\w*(?:Error|Exception)\b.*$", text, re.M) or [f"exit code {code}, film {found}: {text.strip()[-300:]}"])[-1]
    seconds = round(time.time() - start, 1)
    with lock:   # first the entry, then the clip: whatever is fetched early, every clip has its entry
        results.append({"scene": scene, "ok": ok, "seconds": seconds, "frames": found[3] if ok else 0, "error": error, "latex": latex})
        (OUT / "summary.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
        if ok:
            manifest[scene] = {"code": eola.fingerprint(source, scene, config.get("spacing", {})), "frames": found[3]}
            (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
            shutil.move(str(movie), str(OUT / movie.name))
        elapsed = time.time() - begin
        left = elapsed / len(results) * (len(scenes) - len(results))
        print(f"{'ok    ' if ok else 'FAILED'} {seconds:6.1f} s  {scene}  {error or str(found[3]) + ' frames'}"
              f"{'  LETTERS MISSING: ' + '; '.join(latex) if latex else ''}   "
              f"[{len(results)}/{len(scenes)}, {elapsed / 60:.1f} min, about {left / 60:.0f} min left]", flush=True)


for number in range(args.workers):
    # Each worker has its own LaTeX folder. The library makes its folders when it is loaded; two workers doing that at once crash one of them
    folders.put(f"Tex_{number}")
    subprocess.run([str(PYTHON), "-c", "import manimlib.constants"], cwd=MANIM, env={**base, "EOLA_TEX": f"Tex_{number}"}, check=True)
print(f"{file.name}: {len(scenes)} scenes, {width}x{height}, {fps} frames per second, {args.workers} at a time", flush=True)
with ThreadPoolExecutor(args.workers) as pool:
    list(pool.map(render, scenes))
with tarfile.open(HERE / "out.tar", "w") as tar:
    tar.add(OUT, ".")
good = sum(r["ok"] and not r["latex"] for r in results)
print(f"{'JOB DONE' if good == len(results) else 'JOB FAILED'}: {good} of {len(results)} clips in {HERE / 'out.tar'}, "
      f"{(HERE / 'out.tar').stat().st_size / 1e6:.0f} MB, {(time.time() - begin) / 60:.1f} min", flush=True)
raise SystemExit(good != len(results))
