"""Cut YouTube's captions of the joined recording back into the single recordings. Under 1 s.

Usage: split_captions.py <voice_for_youtube folder>
Writes captions.json: per recording a list of [start, end, text], times counted from the start of that recording.
"""
import csv, json, re, sys
from pathlib import Path

folder = Path(sys.argv[1])
sec = lambda h, m, s: int(h)*3600+int(m)*60+float(s)
cues = []
for block in re.split(r"\r?\n\r?\n", (folder / "captions.sbv").read_text(encoding="utf-8-sig").strip()):
    head, *text = block.splitlines()
    m = re.fullmatch(r"(\d+):(\d+):([\d.]+),(\d+):(\d+):([\d.]+)", head.strip())
    if not m: raise SystemExit(f"not a caption: {block[:80]!r}")
    cues.append((sec(*m.groups()[:3]), sec(*m.groups()[3:]), " ".join(text).strip()))
rows = list(csv.DictReader(open(folder / "manifest.csv", encoding="utf-8"))); out = {}
for r in rows:
    a, b = float(r["start_sec"]), float(r["end_sec"])
    mine = [[round(s-a, 3), round(min(e, b)-a, 3), t] for s, e, t in cues if a <= (s+min(e, s+4))/2 < b and t]
    out[r["seq"]] = {"file": r["title"], "id": r["id"], "cues": mine}
    print(f'{r["seq"]} {r["id"]:10s} {r["title"]:40s} {len(mine):4d} captions, {sum(len(t) for *_, t in mine):6d} letters')
lost = len([c for c in cues if c[2]])-sum(len(v["cues"]) for v in out.values())
if lost: raise SystemExit(f"{lost} captions belong to no recording")
(folder / "captions.json").write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding="utf-8")
