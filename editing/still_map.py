"""Where does the picture stand still? Stretches there are invisible. Usage: still_map.py <video> <out.json>  (~40 s)"""
import json, subprocess, sys
import numpy as np
W, H = 480, 270
fps = eval(subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=r_frame_rate","-of","csv=p=0",sys.argv[1]],capture_output=True,text=True,check=True).stdout.strip().strip(","))
p = subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","3","-i",sys.argv[1],"-an","-vf",f"scale={W}:{H}:flags=area,format=gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
prev, big, ink = None, [], []
while True:
    b = p.stdout.read(W*H)
    if len(b) < W*H: break
    f = np.frombuffer(b, np.uint8).astype(np.int16)
    d = np.abs(f-prev) if prev is not None else np.zeros_like(f)
    big.append(int((d > 10).sum())); ink.append(float(f.mean())); prev = f
if p.wait(): sys.exit("ffmpeg failed")
big = np.array(big); still = big <= 2; runs, s = [], None
for i, q in enumerate(np.append(still, False)):
    if q and s is None: s = i
    if not q and s is not None:
        if (i-s)/fps >= 0.4: runs.append([round(s/fps, 2), round(i/fps, 2)])
        s = None
json.dump({"fps": fps, "frames": len(big), "still": runs, "changed_pixels": big.tolist()}, open(sys.argv[2], "w"))
print(f"{len(big)} frames, {len(big)/fps:.1f} s, {fps:.3f} fps; still for {sum(b-a for a,b in runs):.0f} s in {len(runs)} places of 0.4 s or more")
print(" ".join(f"{a:.1f}-{b:.1f}" for a, b in runs))
