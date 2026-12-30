"""One page with all spoken scripts for comments, and one text file per chapter to paste into the team's sheet. ~5 s.

python -X utf8 scripts/make_page.py      -> scripts/review.html, scripts/paste/CNN.txt (both only on this PC: the page also shows the team's text)
A paste file has one line per row of the sheet, from row 2 on: the Armenian stands in the first row of its sentence, the other rows stay empty.
"""
import html
from pathlib import Path

from check_scripts import HERE, rows, script

esc, parts, toc = html.escape, [], []
(HERE / "paste").mkdir(exist_ok=True)
for file in sorted(HERE.glob("chapter_*.txt")):
    n = file.stem[8:]; sheet, lines = rows(n), script(n); title = file.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
    column = {}
    for a, b, text in lines: column[a] = (column.get(a, "") + " " + text).strip()
    (HERE / f"paste/C{int(n)}.txt").write_text("\n".join(column.get(i, "") for i in range(2, max(sheet) + 1)) + "\n", encoding="utf-8")
    team = any(sheet[i][3] for i in sheet)
    body = "".join(f'<tr><td>{int(sheet[a][0] // 60)}:{int(sheet[a][0] % 60):02d}<br><small>{a}{"-" + str(b) if b > a else ""}</small></td><td lang="hy">{esc(text)}</td>'
                   f'<td>{esc(" ".join(sheet[i][2] for i in range(a, b + 1) if i in sheet))}</td>' + (f'<td lang="hy">{esc(" ".join(sheet[i][3] for i in range(a, b + 1) if i in sheet and sheet[i][3]))}</td>' if team else "") + "</tr>"
                   for a, b, text in lines if text)
    cols = '<col style="width:64px"><col style="width:36%"><col>' + ('<col style="width:27%">' if team else "")
    parts.append(f'<details open id="c{n}"><summary>{int(n)}. {esc(title)}</summary><table><colgroup>{cols}</colgroup><tr><th>Time, rows</th><th>New script</th><th>Grant</th>{"<th>Team&#39;s draft</th>" if team else ""}</tr>{body}</table></details>')
    toc.append(f'<li><a href="#c{n}">{int(n)}. {esc(title)}</a></li>')
words = [[c.strip() for c in l.split("|")] for l in (HERE / "open_wordings.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
parts.insert(0, '<details open id="w"><summary>Wordings to decide</summary><table><colgroup><col style="width:66px"><col style="width:96px"><col style="width:28%"><col style="width:26%"><col></colgroup><tr><th>ID</th><th>Chapter</th><th>Now</th><th>Other option</th><th>About</th></tr>'
             + "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in w) + "</tr>" for w in words) + "</table></details>")
toc.insert(0, '<li><a href="#w">Wordings to decide</a></li>')
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Armenian scripts, chapters 4 and 6 to 16</title><style>
#w td{{font-size:16px;color:#111}}body{{margin:0;font:16px/1.55 "Segoe UI",Sylfaen,sans-serif;background:#fff;color:#111}}nav{{padding:16px 20px}}nav ul{{margin:8px 0 0;padding-left:18px}}nav a{{color:#0033A0}}main{{padding:8px 20px 60px}}
summary{{font-size:20px;font-weight:600;cursor:pointer;margin:24px 0 8px}}table{{border-collapse:collapse;table-layout:fixed;width:100%}}td,th{{border-top:1px solid #ddd;padding:8px 10px;text-align:left;vertical-align:top;overflow-wrap:anywhere}}
td:nth-child(2){{font-size:18px}}td:nth-child(3),td:nth-child(4){{color:#555;font-size:14px}}small{{color:#888}}@media(min-width:1000px){{nav{{position:fixed;top:0;bottom:0;width:240px;overflow:auto;border-right:1px solid #ddd}}main{{margin-left:280px}}}}</style></head><body>
<nav><b>Chapters</b><ul>{"".join(toc)}</ul></nav><main><h1>Armenian scripts, chapters 4 and 6 to 16</h1><p>For reading aloud, in the voice of the finished videos. Chapters 4, 6 and 10 are the team's sentences, edited; the others are new. Select text and press C to comment.</p>{"".join(parts)}</main></body></html>"""
(HERE / "review.html").write_text(page, encoding="utf-8")
print(f"review.html {len(page.encode()) / 1e6:.1f} MB, {len(parts) - 1} chapters")
