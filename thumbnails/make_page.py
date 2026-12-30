"""One standalone page: Grant's thumbnail next to ours, chapter by chapter. ~10 s. python -X utf8 thumbnails/make_page.py"""
import base64, io, urllib.request
from pathlib import Path
from PIL import Image
P = Path(__file__).resolve().parent.parent; HIS = P/"thumbnails/renders/his"; HIS.mkdir(parents=True, exist_ok=True)
C = [("05", "rHLEWRxRGiM", "Եռաչափ ձևափոխություններ", "3D transformations", "The grid behind the title is a frame of Grant's video."),
     ("06", "Ip3X9LOh2dk", "Որոշիչ", "The determinant", ""), ("07", "uQhTuRlWMxw", "Հակադարձ մատրիցներ, Ռանգ, Միջուկ", "Inverse matrices, Rank, Null space", "Null space is միջուկ, as in chapter 0."),
     ("08", "v8VSDg_WQlA", "Ոչ քառակուսի մատրիցներ", "Nonsquare matrices", ""), ("09", "LyGKycYT2v0", "Սկալյար արտադրյալ, Երկակիություն", "Dot products, Duality", ""),
     ("10", "eu6i7WJeinw", "Վեկտորական արտադրյալ", "Cross products", "The picture is a frame of Grant's video."), ("11", "BaM7OCEm3G0", "Վեկտորական արտադրյալը որպես ձևափոխություն", "Cross products as transformations", "The picture is a frame of Grant's video, not the same solid as in his thumbnail."),
     ("12", "jBsC34PxzoM", "Կրամերի կանոն", "Cramer's rule", ""), ("13", "P2LTAUO1TdA", "Հենքի փոփոխություն", "Change of basis", ""), ("14", "PFDu9oVAE-g", "Սեփական վեկտորներ, Սեփական արժեքներ", "Eigenvectors, Eigenvalues", ""),
     ("15", "e50Bj7jn9IQ", "", "A quick trick", "No English sentence in it, so Grant's own can be used as it is."), ("16", "TgKwz5Ikpc8", "Աբստրակտ վեկտորական տարածություններ", "Abstract vector spaces", "")]
def his(video):
    path = HIS/f"{video}.jpg"
    if not path.exists(): path.write_bytes(urllib.request.urlopen(f"https://i.ytimg.com/vi/{video}/maxresdefault.jpg", timeout=20).read())
    return path
def img(path):
    b = io.BytesIO(); Image.open(path).convert("RGB").resize((720, 405), Image.LANCZOS).save(b, "JPEG", quality=88); return "data:image/jpeg;base64,"+base64.b64encode(b.getvalue()).decode()
toc = "".join(f'<li><a href="#c{n}">{n} {hy or en}</a></li>' for n, _, hy, en, _ in C); body = ""
for n, v, hy, en, note in C:
    ours = P/f"thumbnails/png/thumbnail_{n}.png"
    right = f'<figure><img src="{img(ours)}" alt="ours"><figcaption>{hy}</figcaption></figure>' if ours.exists() else f'<figure><p>{"No new one needed" if n == "15" else "still rendering"}</p></figure>'
    body += f'<details open id="c{n}"><summary>Chapter {int(n)}</summary><div class="pair"><figure><img src="{img(his(v))}" alt="Grant"><figcaption>{en}</figcaption></figure>{right}</div>{f"<p>{note}</p>" if note else ""}</details>'
html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Armenian thumbnails, chapters 5 to 16</title><style>
body{{margin:0;font:16px/1.5 "Segoe UI",sans-serif;background:#fff;color:#111}}nav{{padding:16px 20px}}nav ul{{margin:0;padding-left:18px}}nav a{{color:#0033A0}}main{{padding:8px 20px 60px;max-width:1240px}}
summary{{font-size:20px;font-weight:600;cursor:pointer;margin:22px 0 8px}}.pair{{display:flex;flex-wrap:wrap;gap:16px}}figure{{margin:0;flex:1 1 320px}}img{{width:100%;display:block;border:1px solid #ccc}}figcaption{{padding:4px 0;color:#333}}
@media(min-width:1000px){{nav{{position:fixed;top:0;bottom:0;width:250px;overflow:auto;border-right:1px solid #ddd}}main{{margin-left:290px}}}}</style></head><body>
<nav><b>Chapters</b><ul>{toc}</ul></nav><main><h1>Armenian thumbnails, chapters 5 to 16</h1><p>Left Grant's, right ours. The files for YouTube (1920x1080) are in <code>thumbnails/png</code>.</p>{body}</main></body></html>"""
(P/"thumbnails/review.html").write_text(html, encoding="utf-8"); print("page", round(len(html)/1e6, 1), "MB; missing:", [n for n, *_ in C if not (P/f"thumbnails/png/thumbnail_{n}.png").exists()])
