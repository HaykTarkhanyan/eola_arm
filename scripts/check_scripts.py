"""Checks the spoken scripts: every subtitle row covered, Armenian style lint, reading time against the time in Grant's video. ~5 s.

python -X utf8 scripts/check_scripts.py [07 08 ...]
scripts/chapter_NN.txt has one line per sentence or two: "first row-last row | Armenian". The rows are those of sheet CNN in the team's workbook
(drive/*.xlsx, only on Aik's PC), which holds the English subtitles with their times. Rows left over from another chapter are listed in LEFTOVER.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LINT = Path.home() / ".claude/skills/armenian-style-guide/scripts/lint_armenian.py"
LEFTOVER = {"14": 217, "15": 154}       # from this row on the sheet repeats another chapter
ENGLISH = {"04": 3, "06": 3, "07": 3, "08": 3}      # column with the English text, 2 in the others
SPEED = 14.5                            # letters a second, spaces included: the recording of chapter 3


def seconds(cell):
    """12.5, or the text "0 : 12" in chapter 4"""
    out = 0.0
    for part in str(cell or 0).split(":"): out = out * 60 + float(part)
    return out


def rows(number):
    """{row: (start, seconds, English, the team's Armenian)}"""
    import openpyxl
    if not hasattr(rows, "book"):
        books = [openpyxl.load_workbook(f, read_only=True, data_only=True) for f in (ROOT / "drive").glob("*.xlsx") if not f.name.startswith("~")]
        rows.book = next(b for b in books if "Տերմին" in b.sheetnames)
    sheet = next(s for s in rows.book.worksheets if s.title.replace("С", "C") == f"C{int(number)}")      # chapter 10 has a Cyrillic С
    e, found = ENGLISH.get(number, 2), {}
    for i, r in enumerate(sheet.iter_rows(values_only=True), 1):
        if i == 1 or not r[e] or i >= LEFTOVER.get(number, 10**6):
            continue
        team = next((str(c) for c in ((r[7], r[4]) if number == "07" else (r[5], r[4]) if number == "04" else (r[e + 1],)) if c and str(c).strip(" -")), "")
        found[i] = (seconds(r[0]), seconds(r[1]), " ".join(str(r[e]).split()), " ".join(team.split()))
    return found


def script(number):
    """[(first row, last row, Armenian)]"""
    out = []
    for line in (HERE / f"chapter_{number}.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            span, text = line.split("|", 1)
            a, _, b = span.strip().partition("-")
            out.append((int(a), int(b or a), text.strip()))
    return out


def spoken(text):
    """Rough number of letters when read aloud: digits and symbols are words."""
    return len(re.sub(r"[՞՛՜«»(),\[\]]", "", text)) + 5 * len(re.findall(r"\d", text)) + 6 * len(re.findall(r"[=×²³ⁿ√±]", text))


def main(numbers):
    bad = 0
    for number in numbers:
        sheet, lines = rows(number), script(number)
        covered = {i for a, b, _ in lines for i in range(a, b + 1)}
        missing = sorted(set(sheet) - covered)
        order = [f"{a}-{b}" for (_, last, _), (a, b, _) in zip(lines, lines[1:]) if a < last or b < a]      # sharing one row is fine: a sentence can end inside it
        speech, long = 0, []
        starts = [sheet[a][0] for a, _, _ in lines] + [max(s + d for s, d, *_ in sheet.values())]
        for (a, b, text), t, t2 in zip(lines, starts, starts[1:]):
            need = spoken(text) / SPEED; speech += need
            if need > 1.5 * max(t2 - t, 0.1) and need - (t2 - t) > 2.5:
                long.append(f"{a}-{b} ({need:.0f} s for {t2 - t:.0f} s)")
        total = starts[-1] - starts[0]
        print(f"chapter {number}: {len(lines)} pieces for {len(sheet)} rows; speech about {speech / 60:.1f} min, Grant {total / 60:.1f} min")
        if missing or order: bad = 1; print("   MISSING", missing, "OVERLAP", order)
        if long: print("   long:", ", ".join(long))
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / f"chapter_{number}.txt"; f.write_text("\n".join(f"{t}" for *_, t in lines), encoding="utf-8")
            run = subprocess.run([sys.executable, "-I", "-X", "utf8", str(LINT), "--style", str(f)], capture_output=True, text=True, encoding="utf-8")
            bad |= run.returncode
            for line in run.stdout.splitlines():
                m = re.search(r"\.txt:(\d+):(.*)", line)
                if m: print(f"   lint, rows {lines[int(m[1]) - 1][0]}-{lines[int(m[1]) - 1][1]}:{m[2]}")
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or [f.stem[8:] for f in sorted(HERE.glob("chapter_*.txt"))]))
