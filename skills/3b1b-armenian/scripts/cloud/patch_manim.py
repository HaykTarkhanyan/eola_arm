"""Fixes that make the 2016 manim run on a current Ubuntu and write Armenian. Runs on the cloud machine.

python3 patch_manim.py <hy|en>      hy: plain text is Armenian by default; en: only the crash fixes
"""
import re
import sys
from pathlib import Path

MANIM = Path("/content/manim")
language = sys.argv[1]


def replace(name, old, new, count=1):
    path = MANIM / name
    text = path.read_text(encoding="utf-8")
    if text.count(old) != count:
        raise SystemExit(f"PATCH FAILED: {name} has {text.count(old)} matches, expected {count}, for {old!r}")
    path.write_text(text.replace(old, new), encoding="utf-8")


# H.264 refuses odd widths. Seen in the log as "IOError: Broken pipe"
replace("constants.py", '"pixel_shape" : (480, 853),', '"pixel_shape" : (480, 854),')

# numpy >= 1.10 refuses in-place division of integer arrays, and arrows divide these directions in place
path = MANIM / "constants.py"
text, n = re.subn(r"^((?:ORIGIN|UP|DOWN|LEFT|RIGHT|IN|OUT) *= np\.array\(\([^()]*\))\)$", r"\1, dtype=float)", path.read_text(encoding="utf-8"), flags=re.M)
if n != 7:
    raise SystemExit(f"PATCH FAILED: {n} of 7 directions found in constants.py")

# Grant changed the default gap between objects twice in August 2016, so a scene may need another one than its commit has.
# render.py sets EOLA_SPACING for the scenes listed under "spacing" in chapter.json
text, n = re.subn(r"^DEFAULT_MOBJECT_TO_MOBJECT_BUFFER = (.+)$",
                  r"DEFAULT_MOBJECT_TO_MOBJECT_BUFFER = float(os.environ.get('EOLA_SPACING') or (\1))", text, flags=re.M)
if n != 1:
    raise SystemExit(f"PATCH FAILED: {n} spacing defaults found in constants.py")
path.write_text(text, encoding="utf-8")

# Every scene run gets its own LaTeX folder: two workers writing the same formula into one folder can read half a file
replace("constants.py", 'os.path.join(FILE_DIR, "Tex")', 'os.path.join(FILE_DIR, os.environ.get("EOLA_TEX", "Tex"))')

# A failed encoder must fail the scene
path = MANIM / "scene" / "scene.py"
text, n = re.subn(r"^        process\.wait\(\) *$", '        if process.wait() != 0:\n            raise Exception("ffmpeg failed")', path.read_text(encoding="utf-8"), flags=re.M)
if n != 1:
    raise SystemExit(f"PATCH FAILED: {n} places in scene.py that wait for ffmpeg")
path.write_text(text, encoding="utf-8")

# A scene that only shows a still picture becomes a 2 s clip, so its text is not lost
replace("scene/scene.py", "            print \"No frames, so I'm not writing anything\"\n            return\n", "            self.dither(2)\n")

# Grant's private folder was never committed. Chapters import each other, so it is commented out in all of them. If a scene really
# uses it, it fails with a NameError and has to be rebuilt by hand.
for path in (MANIM / "eola").glob("*.py"):
    text, n = re.subn(r"^(from ka_playgrounds\.)", r"# \1", path.read_text(encoding="utf-8"), flags=re.M)
    if n:
        path.write_text(text, encoding="utf-8")
        print("private import commented out in", path.name)

if language == "hy":
    fonts = "\\usepackage[utf8]{inputenc}\n\\usepackage[OT6,T1]{fontenc}\n"
    macros = ("\\newcommand{\\armenian}{\\fontencoding{OT6}\\fontfamily{cmr}\\selectfont}\n\\DeclareTextFontCommand{\\textarmenian}{\\armenian}\n"
              "\\newcommand{\\english}{\\fontencoding{T1}\\fontfamily{cmr}\\selectfont}\n\\DeclareTextFontCommand{\\textenglish}{\\english}\n"
              # a bold vector name in a formula ($\\vec{\\textbf{v}}$) inside an Armenian text would come out as the Armenian letter in the same slot
              "\\let\\textbfwords\\textbf\n\\renewcommand{\\textbf}[1]{\\ifmmode\\textbfwords{\\english #1}\\else\\textbfwords{#1}\\fi}\n\n")
    for name in ("template.tex", "text_template.tex"):
        replace(name, "\\usepackage[utf8x]{inputenc}\n", fonts)
        replace(name, "\\mode<presentation>", macros + "\\mode<presentation>")
    replace("text_template.tex", "\\begin{frame}\n", "\\begin{frame}\n\\armenian\n")
print("PATCH OK")
