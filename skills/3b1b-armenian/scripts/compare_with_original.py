"""Find the matching moment in Grant's video for every clip and put the frames side by side (his left, ours right). ~2 min for 18 clips, so run it in the background.

python -I -X utf8 compare_with_original.py <chapter folder> [NN ...]       e.g. 04 11; no numbers: all clips
Pictures go to <chapter>/renders/compare/pairs_*.png

For moments spread over each clip it searches the scene's part of the original ("from" and "to" in chapter.json) for the most similar
frame. The number is the mean difference of small grey frames: under 1 nearly identical, 1-5 usually only the text differs, above that
look closely or suspect a wrong time range. "panel" says which part of the screen shows the scene; title and inset scenes are skipped.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eola  # noqa: E402

W, H, FPS = 128, 72, 5


def frames(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"fps={FPS},scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.int16)


def still(path, seconds, target, crop):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{seconds:.2f}", "-i", str(path), "-vf",
                    f"{crop}scale=800:450:force_original_aspect_ratio=decrease,pad=800:450:(ow-iw)/2:0:color=0x303030", "-frames:v", "1", str(target)], check=True)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    chapter, only = Path(sys.argv[1]), set(sys.argv[2:])
    config = eola.load(chapter)
    original = chapter / config["original"]
    out = chapter / "renders" / "compare"
    out.mkdir(parents=True, exist_ok=True)
    length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(original)], capture_output=True, text=True, check=True).stdout)
    chosen = [s for s in eola.numbered(config) if not only or s["n"] in only]
    unknown = only - {s["n"] for s in chosen}
    wrong = [s["n"] for s in chosen if s["from"] is None or s["to"] is None or not 0 <= s["from"] < s["to"] <= length + 1]
    if unknown or wrong or not chosen:
        raise SystemExit(f"no scene with number {sorted(unknown)}" if unknown else f"from/to missing or outside the video ({length:.0f} s): {wrong}" if wrong else "no numbered scenes")
    for old in out.glob("*.png"):
        old.unlink()
    whole, jobs, rows = frames(original), [], []
    print("clip | length | found in the original | typical difference | pairs: ours -> original (difference)")
    for scene in chosen:
        n = scene["n"]
        clip = next((chapter / "clips").glob(f"{n} until *.mp4"), None)
        if clip is None or scene["panel"] in ("title", "inset"):
            print(f"{n} {scene['scene']}: {'no clip' if clip is None else 'skipped, ' + scene['panel']}")
            continue
        ours, theirs = frames(clip), whole[int(scene["from"] * FPS):int(scene["to"] * FPS)]
        his_crop = our_crop = ""
        if scene["panel"] in ("left", "right"):   # his half screen shows the middle of our frame
            his_crop, our_crop = f"crop=iw/2:ih:{'0' if scene['panel'] == 'left' else 'iw/2'}:0,", "crop=iw/2:ih:iw/4:0,"
            ours = ours[:, :, W // 4:3 * W // 4]
            theirs = theirs[:, :, :W // 2] if scene["panel"] == "left" else theirs[:, :, W // 2:]
        distance = np.array([np.abs(theirs - frame).mean(axis=(1, 2)) for frame in ours])
        best, score = distance.argmin(axis=1), distance.min(axis=1)
        pairs = []
        for k, part in enumerate((0.35, 0.65, 0.97)):
            m = int(len(ours) * part)
            his, mine = out / f"{n}_{k}_his.png", out / f"{n}_{k}_ours.png"
            at = scene["from"] + best[m] / FPS
            jobs += [(original, at, his, his_crop), (clip, m / FPS, mine, our_crop)]
            rows.append((his, mine))
            pairs.append(f"{m / FPS:.1f} -> {at:.1f} ({score[m]:.1f})")
        print(f"{n} {scene['scene'][:36]:36s} | {len(ours) / FPS:5.1f} s | {scene['from'] + best.min() / FPS:.1f}-{scene['from'] + best.max() / FPS:.1f} s | "
              f"{np.median(score):5.2f} | {', '.join(pairs)}", flush=True)
    for job in jobs:   # one after the other, this runs on the laptop
        still(*job)
    for page in range(0, len(rows), 6):
        part = rows[page:page + 6]
        chain = "".join(f"[{2 * i}:v][{2 * i + 1}:v]hstack[r{i}];" for i in range(len(part)))
        chain += "".join(f"[r{i}]" for i in range(len(part))) + ("null" if len(part) == 1 else f"vstack={len(part)}")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *[x for row in part for file in row for x in ("-i", str(file))], "-filter_complex", chain,
                        "-frames:v", "1", str(out / f"pairs_{page // 6 + 1}.png")], check=True)
    for row in rows:
        for file in row:
            file.unlink()
    print("\n".join(str(p) for p in sorted(out.glob("pairs_*.png"))))


if __name__ == "__main__":
    main()
