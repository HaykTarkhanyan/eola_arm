"""Runs on the Colab machine: finds the time of every caption word in the recording. Started by align_on_colab.py.

Own small Viterbi search over a wav2vec2 CTC model, because torchaudio removed its forced alignment in 2.9.
"""
import json, subprocess, sys, time
from pathlib import Path
import numpy as np
import torch
from transformers import Wav2Vec2ForCTC

MODEL, SR, HOP = "MahmoudAshraf/mms-300m-1130-forced-aligner", 16000, 320
OTHER = -2.0      # cost a frame of speech that is not in the captions: worse than a match, better than a forced one
device = "cuda" if torch.cuda.is_available() else "cpu"
model = Wav2Vec2ForCTC.from_pretrained(MODEL).to(device).eval()
vocab = {c: i for i, c in enumerate("_ # $ ? a i e n o u t s r m k l d g h y b p w c v j z f ' q x".split())}


def emissions(path):
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = torch.from_numpy(np.frombuffer(raw, np.float32).copy()); x = (x-x.mean())/(x.std()+1e-7)
    step, side, out = 30*SR, 2*SR, []
    for s in range(0, len(x), step):
        a, b = max(0, s-side), min(len(x), s+step+side)
        piece = x[a:b]
        if len(piece) < SR: piece = torch.nn.functional.pad(piece, (0, SR-len(piece)))
        with torch.inference_mode(): lp = torch.log_softmax(model(piece[None].to(device)).logits[0].float(), -1).cpu().numpy()
        skip = (s-a)//HOP; want = min(step, len(x)-s)//HOP
        lp = lp[skip:skip+want]
        out.append(np.pad(lp, ((0, want-len(lp)), (0, 0)), mode="edge") if len(lp) < want else lp)
    return np.concatenate(out)


def align(lp, cues):
    """cues: list of lists of [shown word, Latin letters or ""]. Returns [cue, word, start, end, score]."""
    lab, own, free = [0], [-1], [True]                 # label of a state, its word, may it be skipped
    words = []
    for ci, cue in enumerate(cues):
        lab += [-1, 0]; own += [-1, -1]; free += [True, True]            # speech that is not in the captions
        for shown, latin in cue:
            words.append((ci, shown))
            for ch in latin or "*":
                lab += [-1 if ch == "*" else vocab[ch], 0]; own += [len(words)-1, -1]; free += [False, True]
    lab += [-1, 0]; own += [-1, -1]; free += [True, True]
    lab, own, free = np.array(lab), np.array(own), np.array(free); S, T = len(lab), len(lp)
    lp = np.concatenate([lp, np.full((T, 1), OTHER, lp.dtype)], 1)       # label -1
    jump = np.zeros(S, bool); jump[2:] = free[1:-1] & (lab[2:] != lab[:-2]) | (free[1:-1] & (lab[1:-1] == -1))
    score = np.full(S, -np.inf, np.float32); score[:3] = lp[0, lab[:3]]; back = np.zeros((T, S), np.uint8)
    for t in range(1, T):
        one = np.r_[-np.inf, score[:-1]]; two = np.where(jump, np.r_[-np.inf, -np.inf, score[:-2]], -np.inf)
        best = np.maximum(np.maximum(score, one), two)
        back[t] = np.where(best == score, 0, np.where(best == one, 1, 2)); score = (best+lp[t, lab]).astype(np.float32)
    j = S-1-int(np.argmax(score[-4:][::-1])); path = np.zeros(T, np.int64)
    for t in range(T-1, -1, -1): path[t] = j; j -= int(back[t, j])
    w = own[path]; pts = lp[np.arange(T), lab[path]]; out = []
    for k, (ci, shown) in enumerate(words):
        f = np.flatnonzero(w == k)
        out.append([ci, shown, round(f[0]*HOP/SR, 2), round((f[-1]+1)*HOP/SR, 2), round(float(pts[f].mean()), 2)] if len(f) else [ci, shown, None, None, None])
    return out


out = Path("out"); out.mkdir(exist_ok=True); jobs = json.loads(Path("cues.json").read_text(encoding="utf-8"))
print("device", device, flush=True)
for name, job in jobs.items():
    t0 = time.time(); lp = emissions(job["audio"]); np.save(f"emissions_{name}.npy", lp.astype(np.float16)); t1 = time.time(); words = align(lp, job["cues"])
    (out/f"words_{name}.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    print(f"{name}: {len(lp)*HOP/SR:.0f} s of sound, {len(words)} words, model {t1-t0:.0f} s, search {time.time()-t1:.0f} s, median score {np.median([w[4] for w in words if w[4] is not None]):.2f}", flush=True)
print("JOB DONE", flush=True)
