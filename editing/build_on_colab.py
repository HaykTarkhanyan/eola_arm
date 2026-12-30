"""Builds the video of a chapter from its edit.py on a free Colab machine. Runs in WSL, ~6 min in low quality:

    python3 -u build_on_colab.py <project folder> <chapter folder name> <low|full>
"""
import subprocess, sys, tarfile, tempfile, time
from pathlib import Path
if sys.platform == "win32": raise SystemExit("run this in WSL, the colab tool does not work on Windows: wsl -d Ubuntu -e bash -lc 'python3 -u /mnt/c/...'")
root, chapter, quality = Path(sys.argv[1]).resolve(), sys.argv[2], sys.argv[3]
sys.path.insert(0, str(root/"skills/3b1b-armenian/scripts/cloud"))
from render_on_colab import colab, remote, say, start, stop

files = subprocess.run([sys.executable, str(root/chapter/"edit.py"), str(root), "files", quality], capture_output=True, text=True, check=True).stdout.splitlines()
files += [f"{chapter}/edit.py", "editing/assemble.py"]; missing = [f for f in files if not (root/f).exists()]
if missing: raise SystemExit("missing: " + ", ".join(missing))
out = root/chapter/f"rough_{quality}.mp4" if quality == "low" else root/chapter/"video_1080p.mp4"
session = f"edit_{time.strftime('%H%M%S')}"; done = False
with tempfile.TemporaryDirectory() as t:
    tmp = Path(t); bundle = tmp/"bundle.tar"
    with tarfile.open(bundle, "w") as tar:
        for f in dict.fromkeys(files): tar.add(root/f, f)
    say(f"{len(files)} files, {bundle.stat().st_size/1e6:.0f} MB"); start(session); say(f"machine {session}")
    try:
        for _ in range(3):
            ok, text = colab("upload", "-s", session, bundle, "/content/bundle.tar", timeout=420)
            if ok: break
        else: raise SystemExit(f"upload failed: {text[-300:]}")
        say("uploaded")
        ok, text = remote(session, "import subprocess\nsubprocess.run('mkdir -p /content/p && tar -xf /content/bundle.tar -C /content/p', shell=True, check=True)\n"
                          f"subprocess.Popen('cd /content/p && nohup python3 -u {chapter}/edit.py . /content/out.mp4 {quality} > /content/job.log 2>&1; echo JOB $? >> /content/job.log', shell=True)\nprint('started')", tmp, timeout=60)
        say(text); last = ""; began = time.time()
        while time.time()-began < 48*60:
            time.sleep(15); ok, text = remote(session, "print(open('/content/job.log').read()[-1500:])", tmp)
            if not ok or not text: continue
            if text.splitlines()[-1] != last: last = text.splitlines()[-1]; say(last)
            if last.startswith("JOB"): break
        if last != "JOB 0": print(text)
        else:
            ok, size = remote(session, "import os; print('SIZE', os.path.getsize('/content/out.mp4'))", tmp); size = int(size.split("SIZE")[1])
            for _ in range(3):
                colab("download", "-s", session, "/content/out.mp4", tmp/"out.mp4", timeout=420)
                if (tmp/"out.mp4").exists() and (tmp/"out.mp4").stat().st_size == size: out.write_bytes((tmp/"out.mp4").read_bytes()); done = True; break
            say(f"{out} {size/1e6:.0f} MB" if done else "DOWNLOAD FAILED")
    finally: stop(session)
sys.exit(not done)
