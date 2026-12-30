"""Three checks for an edit made by hand. They read the lists VOICE, P and F of the chapter's edit.py, nothing is rendered.

python -X utf8 editing/checks.py takes <recording> <from> <to> [...]     where a take really begins and ends: quiet before the first word, the last sound gone
python -X utf8 editing/checks.py sound <chapter folder> <video>          level of every sentence, noise in the pauses, clicks at the joints. ~15 s
python -X utf8 editing/checks.py speed <chapter folder>                  slow or fast stretches where the picture moves (thin lines look double). ~1 min per long video

First used for chapter 3 on 30 December 2026. Numbers in dB; the room noise of both recordings of chapter 3 is about -66.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT, SR = Path(__file__).resolve().parent.parent, 48000
CLEAN = "highpass=f=75:p=2,highpass=f=75:p=2"
db = lambda v: 20*np.log10(np.sqrt((v**2).mean())+1e-7)


def samples(path, *where, chain=None):
    out = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", *where, "-i", str(path), "-vn", *(["-af", chain] if chain else []), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, np.int16).astype(np.float32)/32768


def edit(chapter):
    """Everything edit.py defines before it prints or renders."""
    path = ROOT/chapter/"edit.py"
    code = path.read_text(encoding="utf-8").split('if sys.argv[2] == "plan":')[0]
    sys.argv = ["edit.py", str(ROOT), "plan"]; g = {"__file__": str(path), "__name__": "edit"}
    exec(compile(code, str(path), "exec"), g)
    return g


def takes(recording, *times):
    """At most 0.18 s back from the first word, at most 0.35 s on from the last one."""
    for a, b in zip(map(float, times[::2]), map(float, times[1::2])):
        z = max(0, a-1); x = samples(recording, "-ss", str(z), "-t", str(b-z+1.5), chain=CLEAN); H = SR//100
        e = 20*np.log10(np.sqrt((x[:len(x)//H*H].reshape(-1, H)**2).mean(1))+1e-7)
        i, m = int((a-z)*100), int((b-z)*100); k, last = i-2, m+35
        while k > max(3, i-18) and e[k-3:k].mean() > -50: k -= 1
        while m < last and e[m:m+4].mean() > -53: m += 1
        print(f"{a:.2f}-{b:.2f}  ->  {z+k/100-.03:.2f}, {z+m/100+.03:.2f}   before {e[max(0, k-9):k-3].mean():.0f} dB, after {e[m+3:m+9].mean():.0f} dB")


def sound(chapter, video):
    T = edit(chapter)["T"]; x = samples(video); names = list(T)
    print(f"peak {np.abs(x).max():.2f}, {(np.abs(x) > .99).sum()} samples at the ceiling")
    print("level of each sentence:", " ".join(f"{n}:{db(x[int(a*SR):int(b*SR)]):.1f}" for n, (a, b) in T.items()))
    print("noise in the pauses:   ", " ".join(f"{n}:{db(x[int((T[n][1]+.08)*SR):int((T[m][0]-.08)*SR)]):.0f}" for n, m in zip(names, names[1:]) if T[m][0]-T[n][1] >= .3))
    for n, (a, b) in T.items():       # a click is a jump far larger than its surroundings
        for s in a, b:
            k = int(s*SR); jump = np.abs(np.diff(x[k-1920:k+1920])).max()
            if jump > .05 and jump > 3*np.percentile(np.abs(np.diff(x[k-12000:k+12000])), 99.5): print(f"possible click at {int(s//60)}:{s%60:05.2f}, sentence {n}")


def speed(chapter):
    g = edit(chapter); cache = {}
    def motion(path):
        if path not in cache:
            raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-skip_loop_filter", "all", "-i", str(path), "-vf", "fps=10,scale=160:90:flags=fast_bilinear,format=gray", "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
            f = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(np.int16); cache[path] = np.r_[0, (np.abs(np.diff(f, axis=0)) > 24).sum((1, 2))]
        return cache[path]
    for start, name, points, options in g["P"]:
        if not g["F"][name].exists(): print(f"{name}: file not there, not checked"); continue
        m = motion(g["F"][name])
        for (t, s), (t2, s2) in zip(points, points[1:]):
            if t2-t < .3: continue
            part = m[int(s*10)+1:max(int(s*10)+2, int(s2*10)+1)]; busy = (part > 12).mean() if len(part) else 0; v = (s2-s)/(t2-t)
            if busy > .25 and not .5 <= v <= 1.6: print(f"{v:.2f}x while {busy:.0%} of the time something moves: {int(t//60)}:{t%60:04.1f} for {t2-t:.1f} s, {name} {s:.1f}-{s2:.1f} [{options['note']}]")
    print(f"checked {len(cache)} sources")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("takes", "sound", "speed"): raise SystemExit(__doc__)
    {"takes": takes, "sound": sound, "speed": speed}[sys.argv[1]](*sys.argv[2:])
