"""Time of every caption word in a voice recording, on a free Colab machine (~4 min). Runs in WSL:

    python3 -u align_on_colab.py <voice_for_youtube folder> <drive_2 folder> 1 2 3      (numbers from manifest.csv)

Writes words_<number>.json next to the captions: [caption number, word, start, end, score]; a score near 0 is a sure match.
"""
import csv, json, re, sys, tarfile, tempfile, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/"skills/3b1b-armenian/scripts/cloud"))
from render_on_colab import colab, remote, say, stop

LATIN = dict(zip("աբգդեզէըթժիլխծկհձղճմյնշոչպջռսվտրցւփքօֆև", "a b g d e z e e t zh i l kh ts k h dz gh ch m y n sh o ch p j r s v t r ts w p k o f ev".split()))
# As spoken, where the captions show digits or Latin letters. (recording, caption text) -> words
SPOKEN = {"1": [("3 * 3", "երեք անգամ երեք"), ("3 անգամ 3", "երեք անգամ երեք"), ("2-3 չափի", "երկու երեք անգամ երեք չափի"), ("90°-ով", "իննսուն աստիճանով"), ("x-երի", "իքսերի"),
                ("yների", "իգրեկների"), ("y առանցքի", "իգրեկ առանցքի"), ("zերի", "զեթերի"), ("zթերի", "զեթերի"), ("x, y, z", "իքս իգրեկ զեթ"), ("վրայի 001", "վրայի զրո զրո մինուս մեկ"),
                ("վրայի 0 -1", "վրայի զրո զրո մինուս մեկ"), ("տեղում 010", "տեղում զրո մեկ զրո"), ("վրա 1 կոորդինատ", "վրա մեկ զրո զրո կոորդինատ"), ("1ո25-ի", "մեկ քսանհինգի"),
                ("վեկտորը e ", "վեկտորը ի "), ("տանում է e", "տանում է ի"), ("վեկտորը g ", "վեկտորը ժի "), ("վեկտորին: g ", "վեկտորին: ժի "), ("Իսկ a ", "Իսկ կա ")]}


def latin(word):
    w = re.sub("[՛՞՜]", "", word.lower()).replace("ու", "ՈՒ")
    return "".join("u" if c == "Ո" else "" if c == "Ւ" else LATIN.get(c, "") for c in w)


def main():
    voice, drive, numbers = Path(sys.argv[1]), Path(sys.argv[2]), [a for a in sys.argv[3:] if a.isdigit()]
    given = next((a[6:] for a in sys.argv if a.startswith("--use=")), None)
    caps = json.loads((voice/"captions.json").read_text(encoding="utf-8")); jobs, audio = {}, {}
    for n in numbers:
        cues = []
        for *_, text in caps[n]["cues"]:
            text = text.replace("<un>", " ").replace("<un", " ")+" "
            for a, b in SPOKEN.get(n, []): text = text.replace(a, b)
            cues.append([[w, latin(w)] for w in text.split() if re.search(r"\w", w)])
        src = drive/caps[n]["file"]; audio[n] = src; jobs[n] = {"audio": f"{n}{src.suffix}", "cues": cues}
        odd = [w for c in cues for w, l in c if not l]
        print(n, src.name, sum(map(len, cues)), "words; without Armenian letters:", odd)
    missing = 0; session = f"align_{time.strftime('%H%M%S')}"
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t); (tmp/"cues.json").write_text(json.dumps(jobs, ensure_ascii=False), encoding="utf-8"); bundle = tmp/"bundle.tgz"
        with tarfile.open(bundle, "w:gz") as tar:
            tar.add(tmp/"cues.json", "cues.json"); tar.add(HERE/"align_remote.py", "align_remote.py")
            for n, src in audio.items(): tar.add(src, jobs[n]["audio"])
        if given: session, ok, text = given, True, ""
        else: ok, text = colab("new", "-s", session, "--gpu", "T4", timeout=400)     # a T4 can take minutes to start
        if "TooManyAssignments" in text: raise SystemExit("another Colab machine is running, wait for it")
        if not ok:
            raise SystemExit(f"no T4 machine: {text[-300:]}\nIf `colab sessions` shows a new T4 with [?], the tool only stopped waiting: run reattach.py NAME (colab-gpu skill), then this with --use=NAME")
        say(f"machine {session} with a T4")
        try:
            for _ in range(3):
                ok, text = colab("upload", "-s", session, bundle, "/content/bundle.tgz", timeout=120)
                if ok: break
            else: raise SystemExit(f"upload failed: {text}")
            ok, text = remote(session, "import subprocess\nsubprocess.run('cd /content && tar -xzf bundle.tgz', shell=True, check=True)\n"
                              "subprocess.Popen('cd /content && nohup python3 -u align_remote.py > job.log 2>&1; echo JOB ENDED >> job.log', shell=True)\nprint('started')", tmp)
            say(text); last = ""; began = time.time()
            while time.time()-began < 40*60:
                time.sleep(15); ok, text = remote(session, "print(open('/content/job.log').read()[-1200:])", tmp)
                if not ok or not text: continue
                if text.splitlines()[-1] != last: last = text.splitlines()[-1]; say(last)
                if last.startswith("JOB"): break
            if "JOB DONE" not in text: print(text)
            for n in numbers:
                ok, answer = colab("download", "-s", session, f"/content/out/words_{n}.json", voice/f"words_{n}.json", timeout=90)
                got = ok and (voice/f"words_{n}.json").exists(); missing += not got; say(f"words_{n}.json {'saved' if got else 'MISSING: '+answer[-200:]}")
        finally:
            stop(session)
    sys.exit(missing)


if __name__ == "__main__":
    main()
