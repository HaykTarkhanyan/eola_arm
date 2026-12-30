"""Render a chapter that brings its own cloud setup (12 and 15, made with newer versions of manim) on a free Colab machine. Runs in WSL.

python3 render_newer_on_colab.py <chapter folder> <low|full> [--gpu] [--fps N] [Scene ...]
    no names: the scenes numbered in chapter.json        --fps 15: a quick draft        --gpu: a T4, for the OpenGL version (chapter 15)

The chapter's folder cloud/ holds setup_<year>.sh, patch_<year>.py and run_<year>.py. "extra_images" in chapter.json names pictures of
our own that go into the machine's image folder. Output like render_on_colab.py: <chapter>/renders/hy_<low|full>/. Setup takes about 6 min.
A long chapter goes in several runs with some scene names each: after 50 minutes a run only brings what is finished.
"""
import json
import sys
import tarfile
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from render_on_colab import IMAGES, colab, eola, run_job, say, stop  # noqa: E402

args = sys.argv[1:]
gpu = "--gpu" in args
args = [a for a in args if a != "--gpu"]
fps = []
if "--fps" in args:
    i = args.index("--fps")
    fps, args = args[i:i + 2], args[:i] + args[i + 2:]
if len(args) < 2 or args[1] not in ("low", "full"):
    raise SystemExit(__doc__)
chapter, quality, scenes = Path(args[0]).resolve(), args[1], args[2:]
config = eola.load(chapter)
setups = list((chapter / "cloud").glob("setup_*.sh"))
if len(setups) != 1:
    raise SystemExit(f"expected one cloud/setup_<year>.sh in {chapter}, found {len(setups)}")
year = setups[0].stem.split("_")[1]
wanted = scenes or [s["scene"] for s in eola.numbered(config)]
out = chapter / "renders" / f"hy_{quality}"
out.mkdir(parents=True, exist_ok=True)
(out / "summary.json").unlink(missing_ok=True)
manifest_file = out / "manifest.json"
earlier = json.loads(manifest_file.read_text(encoding="utf-8")) if manifest_file.exists() else {}   # clips of other runs of this chapter
session = "newer_" + time.strftime("%H%M%S")
archive = chapter / "renders" / f"{session}.tar"
began, delivered, done, running = time.time(), set(), False, False

with tempfile.TemporaryDirectory() as name:
    tmp = Path(name)
    job = tmp / "newer.sh"
    job.write_text(f"cd /content\nif bash setup_{year}.sh && python3 patch_{year}.py hy && python3 -u run_{year}.py {' '.join([quality, *fps, *scenes])}\n"
                   "then echo; echo JOB DONE; else echo; echo JOB FAILED; fi\n", encoding="utf-8", newline="\n")
    bundle = tmp / "bundle.tgz"
    with tarfile.open(bundle, "w:gz") as tar:
        for file in [job, *sorted((chapter / "cloud").iterdir()), chapter / "chapter.json", *sorted((chapter / "scenes").glob(f"{config['source']}_*.py")), HERE.parent / "eola.py", HERE / "install_armtex.sh"]:
            if file.is_file():
                tar.add(file, file.name)
        tar.add(IMAGES, "images")
        for target, source in config.get("extra_images", {}).items():
            tar.add(chapter.parent / source, f"images/{target}")
    say(f"starting machine {session}{' with a T4' if gpu else ''} for {len(wanted)} scenes")
    try:
        ok, text = colab("new", "-s", session, *(["--gpu", "T4"] if gpu else []), timeout=240)
        if not ok:
            stop(session)
            raise SystemExit(f"could not start a Colab machine: {text[-600:]}")
        running = True
        delivered, done = run_job(session, "bash /content/newer.sh", bundle, archive, out, tmp)
    finally:
        if done or not running:
            done = stop(session) and done
        else:
            say(f"machine {session} is LEFT RUNNING, its clips are not safe on this PC: fetch /content/out.tar with `colab download`, then `colab stop -s {session}`")

if delivered:
    manifest_file.write_text(json.dumps({**earlier, **json.loads(manifest_file.read_text(encoding="utf-8"))}, indent=1), encoding="utf-8")
missing = [s for s in wanted if s not in delivered]
for s in missing:
    print(f"  MISSING {s}, see {out / 'logs' / (s + '.log')}")
say(f"{len(delivered)} of {len(wanted)} clips in {out}, {(time.time() - began) / 60:.0f} min")
sys.exit(bool(missing or not done))
