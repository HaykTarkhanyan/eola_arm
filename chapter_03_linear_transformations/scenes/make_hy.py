"""Build chapter3_hy.py from Grant's file: only the scenes whose clips from the team need a repair:
broken matrices (rotation, shear) and a title as wide as the screen (next video). Under 1 s.

The other clips of this chapter are the team's (drive_2/Chapter 3/animations). Wording as in their clips.
Run: python -I -X utf8 make_hy.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "chapter3_original.py").read_text(encoding="utf-8")


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


code = "#!/usr/bin/env python2\n# -*- coding: utf-8 -*-\n" + code
swap(r'"title" : "$90^\\circ$ rotation counterclockwise"', r'"title" : "$90^\\circ$ պտույտ ժամսլաքին հակառակ"')
swap("""\"title" : "``Shear''\"""", r'"title" : "«Շեղում» \\\\ («սահք»)"')
swap("Next video: Matrix multiplication as composition", "\\\\mbox{Հաջորդ տեսանյութը. «Մատրիցների արտադրյալը որպես համադրություն»}")
swap("        title.to_edge(UP)\n        rect = Rectangle(width = 16, height = 9, color = BLUE)", "        title.scale_to_fit_width(2*SPACE_WIDTH - 1.2)\n        title.to_edge(UP)\n        rect = Rectangle(width = 16, height = 9, color = BLUE)")
# The numbers keep their size when they move into the matrix: match the height of the column, not its width
swap("ApplyMethod(coords.replace, col)", "ApplyMethod(coords.replace, col, 1)")
for name in "TextMobject", "TexMobject":
    code = code.replace(name + "([", name + "(*[")
(HERE / "chapter3_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote chapter3_hy.py")
