"""Render scenes of a chapter on a free Colab machine and bring the clips back. Runs in WSL, where the `colab` CLI lives.

python3 render_on_colab.py <chapter folder> <hy|en> <low|full> [Scene ... | all]
    hy  the Armenian file scenes/<source>_hy.py        en  Grant's untouched file, to see whether a crash comes from the old code
    no names: the scenes numbered in chapter.json      all: every scene that has code
python3 render_on_colab.py <chapter folder> <hy|en> <low|full> --from <out.tar>
    take in clips that were fetched by hand after a failed download or an interrupted run, without starting a machine

About 5 min of setup, then 3 min (low) or 6 min (full) for 18 scenes. Output: <chapter>/renders/<hy|en>_<low|full>/*.mp4 with
summary.json, manifest.json and logs/. Exit code 1 when a scene failed, is missing or has LaTeX errors, or when the machine could not
be stopped.

Every call to the machine is short on purpose: one long `colab exec` went quiet on 2026-12-29, the machine expired and finished clips
were lost. The CLI also drops a session 60 minutes after it starts, so after 50 minutes this script takes whatever is finished.
"""
import json
import signal
import subprocess
import sys
import tarfile
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import eola  # noqa: E402

IMAGES = HERE.parent.parent / "assets" / "images"
LIMIT = 50 * 60
POLL = 25
FRAME_GB = 1920 * 1080 * 3 / 1e9   # a scene keeps all its frames in RAM until it ends
RAM_GB = 10.5                      # of Colab's 13


def colab(*args, timeout=60):
    """One short CLI call. Returns (worked, output without the CLI's own notices)."""
    try:
        run = subprocess.run(["colab", *map(str, args)], stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return False, f"no answer in {timeout} s"
    lines = [line for line in (run.stdout + run.stderr).splitlines()
             if line.strip() and not any(x in line for x in ("[colab] To silence", "Colab CLI is available", "colab update"))]
    return run.returncode == 0, "\n".join(lines)


def remote(session, code, folder, timeout=40):
    script = folder / "call.py"
    script.write_text(code, encoding="utf-8")
    return colab("exec", "-s", session, "--timeout", timeout, "-f", script, timeout=timeout + 15)


def say(text):
    print(f"[{time.strftime('%H:%M:%S')}] {text}", flush=True)


def stop(session):
    """Stop the machine and check on the server that it is gone."""
    text = ""
    for attempt in range(3):
        colab("stop", "-s", session)
        ok, text = colab("sessions")
        if ok and session not in text and "[?]" not in text:
            say(f"no machine {session} on the server any more")
            return True
        time.sleep(5)
    say(f"COULD NOT CONFIRM that machine {session} is stopped. Look at `colab sessions`; reattach.py in the colab-gpu skill helps:\n{text}")
    return False


def start(session):
    ok, text = colab("new", "-s", session, timeout=120)
    if "TooManyAssignments" in text:
        raise SystemExit("free Colab gives one machine at a time and one is running already: wait for it, or look at `colab sessions` "
                         "(it may belong to another Claude session)")
    if not ok:   # it may have been created all the same
        stop(session)
        raise SystemExit(f"could not start a Colab machine: {text[-600:]}")


def choose(config, source, language, names):
    if names == ["all"]:
        names = [s["scene"] for s in config["scenes"] if s["code"]]
    elif not names:
        names = [s["scene"] for s in eola.numbered(config)]
        if not names:
            raise SystemExit('no scene is numbered in chapter.json yet: fill in "n", name scenes, or pass `all`')
    absent = [n for n in names if n not in eola.classes(source)]
    if absent and language == "hy":
        raise SystemExit(f"not in the Armenian file: {', '.join(absent)}")
    if absent:
        print("not in Grant's file, so not rendered in English:", ", ".join(absent))
    names = [n for n in names if n not in absent]
    if not names:
        raise SystemExit("nothing to render")
    return names


def workers_for(chapter, quality, scenes):
    """Two scenes at once if the two longest fit in the RAM together. Lengths come from earlier renders."""
    if quality == "low":
        return 2
    frames = {}
    for manifest in (chapter / "renders").glob("*/manifest.json"):
        frames.update({scene: entry["frames"] for scene, entry in json.loads(manifest.read_text(encoding="utf-8")).items()})
    if not all(frames.get(s) for s in scenes):
        print("length unknown for some scenes (no low-quality render yet): rendering one at a time to be safe with the RAM")
        return 1
    longest = sorted((frames[s] * FRAME_GB for s in scenes), reverse=True)
    if longest[0] > RAM_GB:
        print(f"WARNING: the longest scene needs about {longest[0]:.0f} GB of RAM and may crash. If it does, split it in the scene file.")
    return 2 if sum(longest[:2]) <= RAM_GB else 1


def unpack(archive, out):
    """Unpack and check every file. Raises when anything is incomplete."""
    (out / "summary.json").unlink(missing_ok=True)   # of an earlier run
    with tarfile.open(archive) as tar:
        members = [m for m in tar.getmembers() if m.isfile()]
        tar.extractall(out, filter="data")
    for member in members:
        if (out / member.name).stat().st_size != member.size:
            raise OSError(f"{member.name} is incomplete")
    return {Path(m.name).stem for m in members if m.name.endswith(".mp4")}


def run_job(session, command, bundle, archive, out, tmp):
    """Upload, run, download, unpack. Returns (names of the delivered clips, True if the machine can go)."""
    for attempt in range(3):
        ok, text = colab("upload", "-s", session, bundle, "/content/bundle.tgz", timeout=90)
        if ok:
            break
    else:
        print(f"UPLOAD FAILED: {text}")
        return set(), True
    began = time.time()
    ok, text = remote(session, "import subprocess\n"
                      "subprocess.run('cd /content && tar -xzf bundle.tgz', shell=True, check=True)\n"
                      f"subprocess.Popen('nohup {command} > /content/job.log 2>&1 &', shell=True)\nprint('job started')", tmp)
    if "job started" not in text:
        print(f"THE JOB DID NOT START: {text}")
        return set(), True
    say("job started")

    last, text, silent = "", "", 0
    while time.time() - began < LIMIT:
        time.sleep(POLL)
        ok, answer = remote(session, "print(open('/content/job.log').read()[-1500:])", tmp)
        if not ok or not answer:
            silent += 1
            say(f"no answer from the machine ({silent})")
            if silent == 5:
                say("giving up on the job, trying to fetch what is finished")
                break
            continue
        silent, text = 0, answer
        if text.splitlines()[-1] != last:
            last = text.splitlines()[-1]
            say(last)
        if last.startswith("JOB"):
            break
    else:
        say("50 minutes are over: taking what is finished")
    if last.startswith("JOB FAILED"):
        print(text)

    ok, text = remote(session, "import subprocess, os\n"
                      "subprocess.run('mkdir -p /content/out && cp /content/job.log /content/out/ && tar -cf /content/out.tar -C /content/out .', shell=True, check=True)\n"
                      "print('SIZE', os.path.getsize('/content/out.tar'))", tmp, timeout=60)
    size = int(text.split("SIZE")[1].split()[0]) if "SIZE" in text else 0
    for attempt in range(3):
        colab("download", "-s", session, "/content/out.tar", archive, timeout=180)
        if size and archive.exists() and archive.stat().st_size == size:
            break
    else:
        print(f"DOWNLOAD FAILED: {text}")
        return set(), False
    try:
        delivered = unpack(archive, out)
    except (OSError, tarfile.TarError) as error:
        print(f"UNPACKING FAILED: {error}. The downloaded archive is {archive}")
        return set(), False
    archive.unlink()
    return delivered, True


def main():
    if len(sys.argv) < 4 or sys.argv[2] not in ("hy", "en") or sys.argv[3] not in ("low", "full"):
        raise SystemExit(__doc__)
    chapter, language, quality = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]
    config = eola.load(chapter)
    module = f"{config['source']}_{'hy' if language == 'hy' else 'original'}"
    file = chapter / "scenes" / f"{module}.py"
    if not file.exists():
        raise SystemExit(f"missing: {file}" + (" (run scenes/make_hy.py)" if language == "hy" else ""))
    source = file.read_text(encoding="utf-8")
    names, rescue = sys.argv[4:], None
    if "--from" in names:
        rescue = Path(names[names.index("--from") + 1])
        names = ["all"]
    scenes = choose(config, source, language, names)
    out = chapter / "renders" / f"{language}_{quality}"
    out.mkdir(parents=True, exist_ok=True)
    if rescue:
        delivered = unpack(rescue, out)   # judged by the code that came with the clips, not by today's
        finish(json.loads((out / "chapter.json").read_text(encoding="utf-8")), (out / file.name).read_text(encoding="utf-8"), language, sorted(delivered), delivered, out, time.time(), True)
    workers = workers_for(chapter, quality, scenes)
    (out / "summary.json").unlink(missing_ok=True)   # of an earlier run
    session = "eola_" + time.strftime("%H%M%S")
    archive = chapter / "renders" / f"{session}.tar"
    began = time.time()

    with tempfile.TemporaryDirectory() as name:
        bundle = Path(name) / "bundle.tgz"
        with tarfile.open(bundle, "w:gz") as tar:
            for script in ("setup.sh", "install_armtex.sh", "patch_manim.py", "render.py", "job.sh"):
                tar.add(HERE / script, script)
            tar.add(file, file.name)
            tar.add(chapter / "chapter.json", "chapter.json")
            tar.add(IMAGES, "images")
        say(f"starting machine {session} for {len(scenes)} scenes, {workers} at a time")
        for name_of in ("SIGTERM", "SIGHUP"):   # killed from outside: still say below that the machine is on
            signal.signal(getattr(signal, name_of), lambda *_: sys.exit("interrupted"))
        delivered, done, running = set(), False, None
        try:
            start(session)
            running = True
            command = " ".join(["bash /content/job.sh", config["commit"], module, language, quality, str(workers), *scenes])
            delivered, done = run_job(session, command, bundle, archive, out, Path(name))
        except SystemExit:
            if running is None:   # start() refused and has cleaned up, or it was interrupted while starting
                say(f"no job was started. If this was an interruption, check `colab sessions` for {session}")
            raise
        finally:
            stopped = stop(session) if done else False
            if running and not done:
                say(f"""machine {session} is LEFT RUNNING, its clips are not safe on this PC. In WSL, within 60 minutes of its start:
  colab exec -s {session} --timeout 60 -f <(echo "import subprocess; subprocess.run('tar -cf /content/out.tar -C /content/out .', shell=True)")
  colab download -s {session} /content/out.tar {archive} && colab stop -s {session}
  python3 {Path(__file__).resolve()} {chapter} {language} {quality} --from {archive}
If the CLI has lost the session: reattach.py in the colab-gpu skill.""")
    finish(config, source, language, scenes, delivered, out, began, stopped)


def finish(config, source, language, scenes, delivered, out, began, stopped):
    """Note for every delivered clip which code it was made from, and report what is missing."""
    summary = out / "summary.json"
    results = {r["scene"]: r for r in json.loads(summary.read_text(encoding="utf-8"))} if summary.exists() else {}
    manifest_file = out / "manifest.json"
    manifest = json.loads(manifest_file.read_text(encoding="utf-8")) if manifest_file.exists() else {}
    problems = 0
    for scene in scenes:
        if scene in delivered:
            manifest[scene] = {"code": eola.fingerprint(source, scene, config.get("spacing", {})), "frames": results.get(scene, {}).get("frames", 0)}
        elif scene not in results:
            problems += 1
            print(f"  NOT REACHED {scene}")
        else:   # its older clip would look like the new one
            problems += 1
            manifest.pop(scene, None)
            old = out / f"{scene}.mp4"
            print(f"  FAILED {scene}: {results[scene]['error']}" + (" (older clip moved to old/)" if old.exists() else ""))
            if old.exists():
                (out / "old").mkdir(exist_ok=True)
                old.replace(out / "old" / old.name)
        latex = results.get(scene, {}).get("latex", [])
        problems += bool(latex) and language == "hy"
        for error in latex:
            print(f"  LATEX ERROR in {scene}: {error}")
    manifest_file.write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    say(f"{len(delivered)} of {len(scenes)} clips in {out}, {(time.time() - began) / 60:.0f} min")
    sys.exit(bool(problems or not stopped))


if __name__ == "__main__":
    main()
