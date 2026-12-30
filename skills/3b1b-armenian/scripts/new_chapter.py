"""Set up the folder for one video: Grant's source at the right version, the original video, the team's sheets, a scene list.

python -I -X utf8 new_chapter.py <playlist number> [--root FOLDER] [--no-video]        ~1-2 min, most of it the video download

Creates <root>/chapter_NN_<slug>/ with scenes/<source>_original.py, scenes/make_hy.py, chapter.json, team_sheets.md, original/original.mp4
and prints what needs attention: missing poses, private imports, scenes without code. Never overwrites a file that exists.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eola  # noqa: E402

SKILL = Path(__file__).resolve().parent.parent
ROOT = Path.home() / "OneDrive" / "Desktop" / "misc" / "3b1b_armenian"
TEAM = ROOT / "drive"
# playlist number: slug, file in eola/, YouTube id, publish date, commit (the one closest to the publish date with all scenes,
# checked 2026-12-30). 12 and 15 are missing on purpose: made in 2019 and 2021 with newer manim versions.
CHAPTERS = {
    5: ("three_dimensional", "footnote", "rHLEWRxRGiM", "2016-08-09", "e5747b3f3b"),
    6: ("determinant", "chapter5", "Ip3X9LOh2dk", "2016-08-10", "e5747b3f3bef8b5be833d59516c4f3965143cea9"),
    7: ("inverse_matrices", "chapter6", "uQhTuRlWMxw", "2016-08-15", "825ff127a517f35041b2def6efe29a8d6358cd4c"),
    8: ("nonsquare", "footnote2", "v8VSDg_WQlA", "2016-08-16", "15731dc9a22b32371de297c84d32a191dfd78667"),
    9: ("dot_products", "chapter7", "LyGKycYT2v0", "2016-08-24", "15731dc9a22b32371de297c84d32a191dfd78667"),
    10: ("cross_products", "chapter8", "eu6i7WJeinw", "2016-09-01", "d101b9b1906e870983d95eb6d046909716c9df5e"),
    11: ("cross_products_2", "chapter8p2", "BaM7OCEm3G0", "2016-09-01", "d101b9b1906e870983d95eb6d046909716c9df5e"),
    13: ("change_of_basis", "chapter9", "P2LTAUO1TdA", "2016-09-11", "c2301e282cb43d2a1e1977a6032b6896c6a549e0"),
    14: ("eigenvectors", "chapter10", "PFDu9oVAE-g", "2016-09-15", "82143e2d64195ddb77e799555f2e03ed1353e5c7"),
    16: ("abstract_vector_spaces", "chapter11", "TgKwz5Ikpc8", "2016-09-24", "73ff0af63de1cd382e1c8552aa1c97d07e4e8744"),
}


def repo_file(path, commit):
    run = subprocess.run(["gh", "api", f"repos/3b1b/manim/contents/{path}?ref={commit}", "-H", "Accept: application/vnd.github.raw"],
                         capture_output=True, text=True, encoding="utf-8")
    if run.returncode:
        raise SystemExit(f"cannot read {path} at {commit}: {run.stderr.strip()}")
    return run.stdout


def texts_elsewhere(source, read_module):
    """Text that this chapter takes from other files of Grant's. Only the chapter's own file is rendered in Armenian."""
    found, own = [], eola.blocks(source)[0]
    for module, names in eola.imports(source):
        if module in ("matrix", "two_d_space"):
            continue
        for name, code in eola.blocks(read_module(module))[0].items():
            if name not in own and (names == "*" or name in names) and re.search(rf"\b{name}\b", re.sub(r"^from .*$", "", source, flags=re.M)):
                texts = eola.shown_texts(code)
                if texts:
                    found.append(f"{name} (eola/{module}.py): {texts[:6]}")
    return found


def team_sheets(number):
    """The team's script translation (C), on-screen texts (T) and animation checklist for this video, as one readable file."""
    import openpyxl
    parts = []
    for file, wanted in (("Գծային Հանրահաշիվ.xlsx", (f"C{number}", f"T{number}")), ("EOLA manim TO-DO.xlsx", (f"Chapter {number}",))):
        path = TEAM / file
        if not path.exists():
            parts.append(f"(not found: {path})")
            continue
        for sheet in openpyxl.load_workbook(path, data_only=True).worksheets:
            if sheet.title.replace("С", "C") not in wanted:   # one sheet name has a Cyrillic letter
                continue
            parts.append(f"\n## {file}, sheet {sheet.title}\n")
            for row in sheet.iter_rows():
                cells = [f"{c.column_letter}: {' '.join(str(c.value).split())}" for c in row if c.value not in (None, True, False)]
                if len(cells) > 1:
                    parts.append(f"- {row[0].row} | " + " | ".join(cells))
    return "# Team sheets\n" + "\n".join(parts) + "\n"


def write_new(path, text):
    if path.exists():
        print(f"kept as it is: {path.name}")
    else:
        path.write_text(text, encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("number", type=int)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--no-video", action="store_true")
    args = parser.parse_args()
    if args.number not in CHAPTERS:
        raise SystemExit(f"video {args.number} is not covered. Covered: {sorted(CHAPTERS)}. See references/chapters.md")
    slug, name, video, published, commit = CHAPTERS[args.number]
    folder = args.root / f"chapter_{args.number:02d}_{slug}"
    for sub in ("scenes", "original", "renders", "clips"):
        (folder / sub).mkdir(parents=True, exist_ok=True)

    source = repo_file(f"eola/{name}.py", commit)
    write_new(folder / "scenes" / f"{name}_original.py", source)
    template = (SKILL / "assets" / "make_hy_template.py").read_text(encoding="utf-8")
    write_new(folder / "scenes" / "make_hy.py", template.replace("SOURCE_NAME", name))

    read_module = lru_cache(lambda module: repo_file(f"eola/{module}.py", commit))   # chapters inherit scenes from each other
    scenes = [{"n": "", "scene": scene, "code": code, "from": None, "to": None, "still": None,
               "panel": "full", "texts": [[text, ""] for text in eola.shown_texts(eola.classes(source)[scene][1])], "note": ""} for scene, code in eola.runnable(source, read_module).items()]
    write_new(folder / "chapter.json", json.dumps({
        "number": args.number, "title": slug.replace("_", " "), "youtube": f"https://www.youtube.com/watch?v={video}", "published": published,
        "source": name, "commit": commit, "original": "original/original.mp4", "spacing": {}, "scenes": scenes}, ensure_ascii=False, indent=1) + "\n")
    write_new(folder / "team_sheets.md", team_sheets(args.number))

    if not args.no_video and not (folder / "original" / "original.mp4").exists():
        # Picture and sound in two calls, one connection each: YouTube refused the sound (403) when both came in one call, and blocked
        # everything for two hours ("confirm you're not a bot") after several connections at once
        folder_o = folder / "original"
        for name, wanted in ("picture", "bv*[height<=1080][ext=mp4]"), ("sound", "ba[ext=m4a]"):
            subprocess.run(["yt-dlp", "-q", "--no-warnings", "-N", "1", "-f", wanted, "-o", str(folder_o / f"{name}.%(ext)s"),
                            f"https://www.youtube.com/watch?v={video}"], check=True)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(folder_o / "picture.mp4"), "-i", str(folder_o / "sound.m4a"),
                        "-map", "0:v", "-map", "1:a", "-c", "copy", str(folder_o / "original.mp4")], check=True)
        for part in "picture.mp4", "sound.m4a":        # they are in original.mp4 now
            (folder_o / part).unlink()

    print(f"\n{folder}")
    print(f"scenes: {len(scenes)}, with code: {sum(s['code'] for s in scenes)}, with English text: {sum(bool(s['texts']) for s in scenes)}")
    print("not rendered (3D footage, made in the editor, or only a helper):", ", ".join(s["scene"] for s in scenes if not s["code"]) or "none")
    asked = set(re.findall(r"(?:change_mode, *|target_mode *= *|change_mode\()\"([a-z_0-9]+)\"", source)) | (set(re.findall(r"\"([a-z_0-9]+)\"", source)) & eola.POSES)
    print("poses used:", ", ".join(sorted(asked)) or "none", "| not in the skill's assets:", ", ".join(sorted(asked - eola.POSES)) or "none")
    print("text from other files, which stays English unless you copy that class or function into the _hy file:", *texts_elsewhere(source, read_module) or ["none"], sep="\n  ")
    gaps = re.findall(r"^(?:SMALL_BUFF|MED_BUFF|LARGE_BUFF|DEFAULT_MOBJECT_TO_MOBJECT_BUFFER) = .+$", repo_file("constants.py", commit), re.M)
    print("spacing at this commit:", "; ".join(gaps))
    print(f"free disk space: {shutil.disk_usage(folder).free / 1e9:.1f} GB")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
