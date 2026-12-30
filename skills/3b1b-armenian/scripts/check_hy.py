"""Check the Armenian scene file on this PC before a cloud run is spent on it. ~3 s. Run it after every make_hy.py.

python -I -X utf8 check_hy.py <chapter folder>

1. Python 2 syntax (needs Python 3.10 for its lib2to3: `py -3.10`)
2. colours: Grant colours words with highlight_by_tex("exact English text"). Translate only the text and the colour is gone, without an error
3. English that is still on screen in the numbered scenes
4. the Armenian lint
Exit code 1 when 1 or 2 finds something, when English is left that chapter.json does not list as kept, or when the lint fails.
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eola  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
chapter = Path(sys.argv[1])
config = eola.load(chapter)
file = chapter / "scenes" / f"{config['source']}_hy.py"
source = file.read_text(encoding="utf-8")
original = (chapter / "scenes" / f"{config['source']}_original.py").read_text(encoding="utf-8")
bad = not eola.numbered(config)
if bad:
    print('no scene is numbered in chapter.json: fill in "n" first')

parse = ("import sys, warnings; warnings.simplefilter('ignore'); from lib2to3 import pygram, pytree; from lib2to3.pgen2 import driver; "
         "driver.Driver(pygram.python_grammar, convert=pytree.convert).parse_file(sys.argv[1], encoding='utf-8')")
run = subprocess.run(["py", "-3.10", "-X", "utf8", "-c", parse, str(file)], capture_output=True, text=True, encoding="utf-8")
if run.returncode:
    bad = True
    print("SYNTAX:", (run.stderr.strip().splitlines() or ["py -3.10 did not run"])[-1])

for scene in eola.numbered(config):
    name, label = scene["scene"], f"{scene['n']} {scene['scene']}"
    code = eola.scene_code(source, name)
    before = set(eola.lost_colours(eola.scene_code(original, name)))   # Grant's own calls that never matched
    for text in eola.lost_colours(code):
        if text not in before:
            bad = True
            print(f'COLOUR LOST in {label}: by_tex("{text}") matches no part of a text')
    kept = {english for english, armenian in scene["texts"] if english == armenian}
    left = [t for t in eola.shown_texts(code) if not re.search(f"[{eola.ARMENIAN}]", t) and t not in kept
            and re.search("[A-Za-z]", re.sub(r"\\+text\{det\}", "", t))]        # "det" is notation, it stays
    if left:
        bad = True
        print(f"STILL ENGLISH in {label}: {left}")

lines = chapter / "renders" / "armenian_lines.txt"
lines.parent.mkdir(exist_ok=True)
lines.write_text("\n".join(x.strip() for x in source.splitlines() if re.search(f"[{eola.ARMENIAN}]", x)) + "\n", encoding="utf-8")
lint = Path.home() / ".claude" / "skills" / "armenian-style-guide" / "scripts" / "lint_armenian.py"
run = subprocess.run([sys.executable, "-X", "utf8", str(lint), "--style", str(lines)], capture_output=True, text=True, encoding="utf-8")
print("LINT:", (run.stdout + run.stderr).strip())
bad = bad or run.returncode != 0
print("not ready to render" if bad else "ready to render")
sys.exit(bad)
