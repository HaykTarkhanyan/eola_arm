"""Render the scenes of video 15 with the patched ManimGL and pack the clips into one tar. Runs on the cloud machine, in /content.

python3 -u run_2021.py <low|full> [--fps N] [--workers N] [--english] [Scene ...]
    low   854x480        full   1920x1080
    --fps       frames per second. Without it "fps" of chapter.json, the rate of Grant's video (60). For a quick draft: low --fps 15
    --workers   scenes at a time, 1 or 2 (default 2)
    --english   Grant's untouched file, after patch_2021.py en
    no names: the scenes numbered in chapter.json

Needs next to it: chapter.json, eola.py (from the skill's scripts) and quick_eigen_hy.py (or quick_eigen_original.py).
The 21 scenes are about 5 min of film, 18,000 frames at 60 per second. With a graphics card maybe 15 to 40 min: a guess, not measured yet.
Output: out/<Scene>.mp4, out/logs/<Scene>.log, out/summary.json, out/manifest.json (for finish_clips.py), everything in out.tar.
Exit code 1 when a scene failed. The library exits with an error when a scene crashes, but a clip only counts when its size, frame rate
and number of frames are right too.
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
ROOT = HERE / "m21"
OUT = HERE / "out"
SIZES = {"low": (854, 480), "full": (1920, 1080)}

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
fps = args.fps or config["fps"]
width, height = SIZES[args.quality]
scenes = args.scenes or [s["scene"] for s in eola.numbered(config)]
if args.english and not args.scenes:   # scenes that were rebuilt from the picture are only in the Armenian file
    scenes = [s for s in scenes if s in eola.classes(source)]
unknown = [s for s in scenes if s not in eola.classes(source)]
if unknown or not scenes:
    raise SystemExit(f"not in {file.name}: {unknown}" if unknown else "no scenes")

(OUT / "logs").mkdir(parents=True, exist_ok=True)
for name in (file, HERE / "chapter.json"):   # what these clips are made from
    shutil.copy(name, OUT / name.name)
folders, results, manifest, lock, begin = queue.Queue(), [], {}, threading.Lock(), time.time()
env = {**os.environ, "PYTHONUTF8": "1", "PYTHONPATH": f"{ROOT}/manim:{ROOT}/videos", "FONTCONFIG_PATH": "/etc/fonts"}
if Path("/usr/lib64-nvidia").exists():
    env["LD_LIBRARY_PATH"] = "/usr/lib64-nvidia:" + env.get("LD_LIBRARY_PATH", "")

for number in range(args.workers):
    # The library reads custom_config.yml from the folder it is started in. Each worker has its own, so two scenes never write the same formula
    folder = ROOT / f"worker_{number}"
    (folder / "cache").mkdir(parents=True, exist_ok=True)
    (folder / "custom_config.yml").write_text(f"""directories:
  mirror_module_path: False
  output: "{folder}/out"
  raster_images: "{ROOT}/images/raster"
  vector_images: "{ROOT}/images/vector"
  pi_creature_images: "{ROOT}/images/pi"
  sounds: ""
  data: ""
  temporary_storage: "{folder}/cache"
universal_import_line: "from manim_imports_ext import *"
style:
  font: "CMU Serif"
  background_color: "#000000"
""", encoding="utf-8")
    folders.put(folder)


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


def render(scene):
    start, folder = time.time(), folders.get()
    movie, log = folder / "out" / "videos" / f"{scene}.mp4", OUT / "logs" / f"{scene}.log"
    movie.unlink(missing_ok=True)
    try:
        with log.open("w", encoding="utf-8") as stream:
            code = subprocess.run([str(ROOT / "venv" / "bin" / "python"), "-u", "-c", "from manimlib.__main__ import main; main()", str(file), scene,
                                   "-w", "--resolution", f"{width}x{height}", "--frame_rate", str(fps)],
                                  cwd=folder, env=env, stdin=subprocess.DEVNULL, stdout=stream, stderr=subprocess.STDOUT).returncode
    finally:
        folders.put(folder)
    # A progress bar rewrites its line thousands of times: keep what was last written on each line
    text = "\n".join(line.rstrip("\r").rsplit("\r", 1)[-1].rstrip() for line in log.read_text(encoding="utf-8", errors="replace").split("\n"))
    log.write_text(re.sub(r"\n{2,}", "\n", text), encoding="utf-8")
    found = probe(movie) if movie.exists() else None
    ok = code == 0 and found is not None and found[:2] == (width, height) and abs(found[2] - fps) < 0.01 and found[3] > 0
    error = "" if ok else (re.findall(r"^(?:\w+\.)*\w*(?:Error|Exception)\b.*$", text, re.M) or [f"exit code {code}, film {found}: {text.strip()[-300:]}"])[-1]
    seconds = round(time.time() - start, 1)
    with lock:   # first the entry, then the clip: whatever is fetched early, every clip has its entry
        results.append({"scene": scene, "ok": ok, "seconds": seconds, "frames": found[3] if ok else 0, "error": error, "latex": []})
        (OUT / "summary.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
        if ok:
            manifest[scene] = {"code": eola.fingerprint(source, scene, config.get("spacing", {})), "frames": found[3]}
            (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
            shutil.move(str(movie), OUT / movie.name)
        elapsed = time.time() - begin
        left = elapsed / len(results) * (len(scenes) - len(results))
        print(f"{'ok    ' if ok else 'FAILED'} {seconds:6.1f} s  {scene}  {error or str(found[3]) + ' frames'}   "
              f"[{len(results)}/{len(scenes)}, {elapsed / 60:.1f} min, about {left / 60:.0f} min left]", flush=True)


print(f"{file.name}: {len(scenes)} scenes, {width}x{height}, {fps} frames per second, {args.workers} at a time", flush=True)
with ThreadPoolExecutor(args.workers) as pool:
    list(pool.map(render, scenes))
with tarfile.open(HERE / "out.tar", "w") as tar:
    tar.add(OUT, ".")
good = sum(r["ok"] for r in results)
print(f"{'JOB DONE' if good == len(results) else 'JOB FAILED'}: {good} of {len(results)} clips in {HERE / 'out.tar'}, "
      f"{(HERE / 'out.tar').stat().st_size / 1e6:.0f} MB, {(time.time() - begin) / 60:.1f} min", flush=True)
raise SystemExit(good != len(results))
