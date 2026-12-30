"""Room noise of a recording as one seamless bed, made only from its own clean pauses.

Usage: room_tone.py <recording> <out.wav> [seconds=40]     (~15 s)
"""
import subprocess, sys, wave
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
src, dest, want = sys.argv[1], Path(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 40
SR = 48000; H = SR//50
CLEAN = "highpass=f=75:p=2,highpass=f=75:p=2"
def read(*flt):
    cmd = ["ffmpeg","-nostdin","-v","error","-i",src,"-vn",*flt,"-ac","1","-ar",str(SR),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True,check=True).stdout, np.float32)
# The rumble below the voice goes out of the whole voice track (CLEAN), so the bed is cut from the same filtered sound
x = hp = read("-af", CLEAN)
n = min(len(x), len(hp))//H
fr = hp[:n*H].reshape(n, H); e = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-7)
alive = e > -90                                   # leaves out stretches of digital silence
quiet = alive & (e < np.percentile(e[alive], 90)-28)
runs, s = [], None
for i, q in enumerate(np.append(quiet, False)):
    if q and s is None: s = i
    if not q and s is not None:
        if i-s >= 25: runs.append((s+6, i-6))      # 0.12 s off both ends: tails of words, breaths
        s = None
room = np.median(np.concatenate([e[a:b] for a, b in runs]))
def spec(a, b):
    f = np.abs(np.fft.rfft(x[a*H:b*H][:(b-a)*H//4096*4096].reshape(-1, 4096)*np.hanning(4096), axis=1))**2
    return 10*np.log10(np.array([m.mean() for m in np.array_split(f.mean(0)[4:1400], 24)])+1e-14)
S = np.array([spec(a, b) for a, b in runs]); mid = np.median(S, 0)
good = []
for (a, b), sp in zip(runs, S):
    lv = e[a:b]
    if abs(np.median(lv)-room) < 2.5 and lv.max()-np.median(lv) < 7 and np.abs(sp-mid)[2:].mean() < 2.5: good.append((a, b))
total = sum(b-a for a, b in good)/50
print(f"pauses {len(runs)}, clean ones {len(good)} with {total:.1f} s; room noise {room:.1f} dB")
if total < 3: sys.exit("not enough clean room noise")
rng = np.random.default_rng(509); X = int(0.06*SR); out = np.zeros(0, np.float32); last = -1
t = np.linspace(0, np.pi/2, X, dtype=np.float32)
while len(out) < want*SR:
    for k in rng.permutation(len(good)):
        if k == last and len(good) > 1: continue
        last = k; a, b = good[k]; p = x[a*H:b*H].copy()
        p *= 10**((room-np.median(e[a:b]))/20)
        if len(p) < 3*X: continue
        if len(out): out[-X:] = out[-X:]*np.cos(t)+p[:X]*np.sin(t); p = p[X:]
        out = np.concatenate([out, p])
        if len(out) >= want*SR: break
out = out[:int(want*SR)]
lv = 20*np.log10(np.sqrt((out[:len(out)//H*H].reshape(-1, H)**2).mean(1))+1e-9)
print(f"bed {len(out)/SR:.0f} s, level {np.median(lv):.1f} dB, spread {np.percentile(lv,5):.1f} to {np.percentile(lv,95):.1f}, loudest {lv.max():.1f}")
with wave.open(str(dest), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-1,1)*32767).astype(np.int16).tobytes())
