"""Build SOURCE_NAME_hy.py from Grant's file. All wording lives here, so a changed translation is one line. Under 1 s.

Every swap must match the expected number of times, otherwise the script stops: a change can't get lost silently.
Run: python -I -X utf8 make_hy.py
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
code = (HERE / "SOURCE_NAME_original.py").read_text(encoding="utf-8")


def swap(old, new, count=1):
    global code
    found = code.count(old)
    if found != count:
        raise SystemExit(f"expected {count} match(es), found {found}: {old!r}")
    code = code.replace(old, new)


# Python 2 needs the coding line. Armenian strings stay plain "...", not u"...": this manim refuses unicode strings.
code = "#!/usr/bin/env python2\n# -*- coding: utf-8 -*-\n" + code

# Write the scene code in raw strings (r'...'), then the backslashes look exactly like in Grant's file. Examples:
# swap(r'"How to interpret?"', r'"Ինչպե՞ս մեկնաբանել"')
# swap(r'"Where $\\hat{\\%smath}$ lands"%char', r'"$\\hat{\\%smath}$-ն գնում է այստեղ"%char')
# swap(r'"\\text{ matrix}"', r'"\\text{\\textarmenian{ մատրից}}"')          # inside TexMobject (math mode)
# swap(r'''"``Column space''"''', r'''"«Սյուների տարածություն»"''')                 # text with quote marks: three quotes around it
# swap(r'get_text("3", "rows")', r'get_text("$3$", "տող")')                   # digits in math mode

(HERE / "SOURCE_NAME_hy.py").write_text(code.rstrip() + "\n", encoding="utf-8", newline="\n")
print("wrote SOURCE_NAME_hy.py")
