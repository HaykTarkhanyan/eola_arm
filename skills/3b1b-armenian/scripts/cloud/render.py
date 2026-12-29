"""Render the named scenes of one eola file with the Python 2 manim. Runs on the cloud machine.

python3 render.py <module> <low|full> <workers> <Scene> [Scene ...]

extract_scene.py prints an exception and still exits with 0, so a scene only counts when a new, readable mp4 exists and the log has no
traceback. LaTeX errors don't stop the old manim either (a letter is just missing), so they are collected per scene and reported.
"""
import json
import os
import queue
import re
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

MANIM = Path("/content/manim")
OUT = Path("/content/out")
module, quality, workers, scenes = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]
if not scenes:
    raise SystemExit("no scenes given")
spacing = json.loads(Path("/content/chapter.json").read_text(encoding="utf-8")).get("spacing", {})
(OUT / "logs").mkdir(parents=True, exist_ok=True)
folders, results, lock = queue.Queue(), [], threading.Lock()
for number in range(workers):
    folders.put(f"Tex_{number}")


def latex_errors(folder, since):
    found = []
    for log in folder.glob("*.log"):
        if log.stat().st_mtime < since:
            continue
        for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
            # Grant's multi-line texts start with a line break, LaTeX complains and ignores it
            if line.startswith("Missing character") or (line.startswith("!") and "There's no line here to end" not in line):
                found.append(f"{line[:90]} ({log.with_suffix('.tex').name})")
    return sorted(set(found))


def render(scene):
    start, tex = time.time(), folders.get()
    movie = MANIM / "files" / "movies" / "eola" / module / f"{scene}.mp4"
    movie.parent.mkdir(parents=True, exist_ok=True)
    movie.unlink(missing_ok=True)
    env = {**os.environ, "EOLA_TEX": tex}
    if scene in spacing:
        env["EOLA_SPACING"] = str(spacing[scene])
    try:
        run = subprocess.run(["py2", "extract_scene.py", *(["-l"] if quality == "low" else []), "-w", f"eola/{module}.py", scene],
                             cwd=MANIM, capture_output=True, text=True, errors="replace", env=env)
        latex = latex_errors(MANIM / "files" / tex, start - 1)
    finally:
        folders.put(tex)
    log = run.stdout + run.stderr
    (OUT / "logs" / f"{scene}.log").write_text(log, encoding="utf-8")
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", str(movie)],
                           capture_output=True, text=True).stdout.strip() if movie.exists() else ""
    frames = int(probe) if probe.isdigit() else 0
    ok = run.returncode == 0 and frames > 0 and "Traceback" not in log
    error = "" if ok else (re.findall(r"^\w*(?:Error|Exception).*$", log, re.M) or [log.strip()[-300:] or "no output"])[-1]
    seconds = round(time.time() - start, 1)
    print(f"{'ok    ' if ok else 'FAILED'} {seconds:6.1f} s  {scene}  {error}{' LaTeX: ' + str(len(latex)) + ' errors' if latex else ''}", flush=True)
    with lock:   # first the entry, then the clip: whatever is fetched early, every clip has its entry
        results.append({"scene": scene, "ok": ok, "seconds": seconds, "frames": frames, "error": error, "latex": latex})
        (OUT / "summary.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
        if ok:
            movie.replace(OUT / movie.name)


# constants.py creates the output folders on import; two workers doing that at the same moment crash one of them
for number in range(workers):
    subprocess.run(["py2", "-c", "import constants"], cwd=MANIM, check=True, env={**os.environ, "EOLA_TEX": f"Tex_{number}"})
begin = time.time()
print(f"{module}, {quality}: {len(scenes)} scenes, {workers} workers", flush=True)
with ThreadPoolExecutor(workers) as pool:
    list(pool.map(render, scenes))
print(f"RENDERED {sum(r['ok'] for r in results)} of {len(results)} scenes in {time.time() - begin:.0f} s", flush=True)
