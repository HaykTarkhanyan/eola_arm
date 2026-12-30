"""Build <chapter>/review.html: per scene the original frame, the Armenian clip and both texts, for Aik's comments. ~15 s.

python -I -X utf8 make_review_page.py <chapter folder>

One standalone file. The texts come from chapter.json. The script stops when a translation is empty, when it is not what the scene's code says,
or when the clip was made from other code, because then Aik would comment on a text that is not in the clip.
The page keeps its path ("review" in chapter.json, default review.html), so his comments stay attached.
"""
import base64
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eola  # noqa: E402

CSS = """
:root{color-scheme:light}*{box-sizing:border-box}
body{margin:0;font:16px/1.5 'Segoe UI','Noto Sans Armenian',Sylfaen,sans-serif;color:#1c1c1c;background:#fff}
nav{padding:16px 20px;border-bottom:1px solid #ddd;font-size:14px}nav a{display:block;color:#0033A0;text-decoration:none;padding:2px 0}
nav a:hover{text-decoration:underline}main{padding:20px 28px;max-width:1400px}
@media(min-width:1000px){nav{position:fixed;top:0;bottom:0;left:0;width:290px;overflow:auto;border-right:1px solid #ddd;border-bottom:0}main{margin-left:290px}}
summary{font-size:19px;font-weight:600;cursor:pointer;padding:8px 0}details{border-bottom:1px solid #ddd;padding:6px 0 18px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:800px){.pair{grid-template-columns:1fr}}
.pair img,.pair video{width:100%;display:block;background:#000}.cap{font-size:13px;color:#555;margin-bottom:4px}
table{width:100%;border-collapse:collapse;table-layout:fixed;margin-top:10px}td{border-top:1px solid #e5e5e5;padding:6px 8px;vertical-align:top}
.note{margin:8px 0 0;color:#7a4b00}"""


def letters(text):
    """Only the Armenian letters and stress marks, to compare a text with the pieces it is made of in the code."""
    return "".join(re.findall(r"[\u0531-\u0587\u055B\u055C\u055E]", text))


def light(clip, chapter):
    """A smaller copy of a clip for the page, made once. Grids that move fill megabytes even in low quality."""
    small = chapter / "renders" / "page" / clip.name
    if not small.exists() or small.stat().st_mtime < clip.stat().st_mtime:
        small.parent.mkdir(parents=True, exist_ok=True)
        part = small.with_suffix(".part.mp4")        # a run that is cut off must not leave half a clip under the final name
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(clip), "-an", "-vf", "scale=640:-2", "-c:v", "libx264", "-crf", "33", "-preset", "veryfast",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(part)], check=True)
        part.replace(small)
    return small.read_bytes() if small.stat().st_size < clip.stat().st_size else clip.read_bytes()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    chapter = Path(sys.argv[1])
    config = eola.load(chapter)
    original = chapter / config["original"]
    small = chapter / "renders" / "hy_low"   # for a video with many scenes the 1080p clips would make the page too big to send
    low = json.loads((small / "manifest.json").read_text(encoding="utf-8")) if (small / "manifest.json").exists() else {}
    big = sum(p.stat().st_size for p in (chapter / "clips").glob("*.mp4")) * 4 / 3 > 9e6
    code = (chapter / "scenes" / f"{config['source']}_hy.py").read_text(encoding="utf-8")
    clips = chapter / "clips" / "manifest.json"
    made_from = json.loads(clips.read_text(encoding="utf-8")) if clips.exists() else {}
    toc, body, wrong = [], [], []
    for scene in eola.numbered(config):
        n, name = scene["n"], scene["scene"]
        clip = next((chapter / "clips").glob(f"{n} until *.mp4"), None)
        if clip is None:
            raise SystemExit(f"no clip for {n} {name}: render it and run finish_clips.py first")
        if made_from.get(clip.name) != eola.fingerprint(code, name, config.get("spacing", {})):
            wrong.append(f"{n} {name}: the clip was not made from the current code, render it and run finish_clips.py")
        inside = letters(eola.scene_code(code, name))
        for english, armenian in scene["texts"]:
            if english == armenian:   # kept in English on purpose
                continue
            if not letters(armenian) and re.search("[A-Za-z]", english):
                wrong.append(f"{n} {name}: no translation for {english!r}")
            elif letters(armenian) not in inside:
                wrong.append(f"{n} {name}: not in the scene's code: {armenian!r}")
        same = low.get(name, {}).get("code") == eola.fingerprint(code, name, config.get("spacing", {}))
        shown = small / f"{name}.mp4" if big and same and (small / f"{name}.mp4").exists() else clip
        at = scene["still"] if scene["still"] is not None else (scene["from"] + scene["to"]) / 2
        left = eola.still_english(eola.scene_code(code, name), scene["texts"])
        if left:
            wrong.append(f"{n} {name}: still English on screen: {left}")
        jpeg = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(at), "-i", str(original), "-frames:v", "1", "-vf", "scale=854:-1", "-q:v", "5",
                               "-f", "image2pipe", "-c:v", "mjpeg", "-"], capture_output=True, check=True).stdout
        if not jpeg:
            raise SystemExit(f"{n} {name}: no frame of the original at {at} s, check \"still\"")
        picture, video = (base64.b64encode(data).decode() for data in (jpeg, light(shown, chapter) if big else shown.read_bytes()))
        rows = "".join(f"<tr><td>{html.escape(en)}</td><td>{html.escape(hy)}</td></tr>" for en, hy in scene["texts"])
        time_at = f"{int(at) // 60}:{int(at) % 60:02d}"
        note = f'<p class="note">{html.escape(scene["note"])}</p>' if scene["note"] else ""
        toc.append(f'<a href="#s{n}">{n} {name}</a>')
        body.append(f"""<details open id="s{n}"><summary>{n} {name}</summary><div class="pair">
<div><div class="cap">Original at {time_at}</div><img src="data:image/jpeg;base64,{picture}" alt="Original frame at {time_at}"></div>
<div><div class="cap">Armenian clip</div><video controls preload="metadata" src="data:video/mp4;base64,{video}"></video></div></div>
<table><colgroup><col style="width:50%"><col style="width:50%"></colgroup>{rows}</table>{note}</details>""")
    title = f"Chapter {config['number']} in Armenian: scene check"
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><style>{CSS}</style></head><body><nav><strong>Chapter {config['number']}, {html.escape(config['title'])}</strong>{"".join(toc)}</nav>
<main><h1>{title}</h1><p>{len(toc)} scenes with text. Left: a frame of the original. Right: the new clip. The translations are a draft.</p>{"".join(body)}</main></body></html>"""
    if wrong:
        raise SystemExit("page not built:\n  " + "\n  ".join(wrong))
    out = chapter / config.get("review", "review.html")
    out.write_text(page, encoding="utf-8")
    print(f"{out}, {out.stat().st_size / 1e6:.1f} MB, {len(toc)} scenes")


if __name__ == "__main__":
    main()
