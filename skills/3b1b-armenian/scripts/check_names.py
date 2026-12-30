"""Names in capitals that a scene file uses but neither it nor the library of that commit defines. One unknown name breaks the whole file. ~5 s.

python -X utf8 check_names.py <scenes/..._hy.py> <commit> [other library files, e.g. eola/chapter5.py]
A name the library builds at run time (TEAL and the other plain colours) is reported although it exists.
"""
import re, sys, urllib.request
file, commit, *more = sys.argv[1:]
code = open(file, encoding="utf-8").read(); bare = re.sub(r'"""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|#[^\n]*', '""', code)
lib = ""
for f in ["constants.py", "helpers.py", "topics/characters.py", "topics/geometry.py", "eola/two_d_space.py", "eola/matrix.py", "mobject/svg_mobject.py", "topics/functions.py", "topics/number_line.py", *more]:
    try: lib += urllib.request.urlopen(f"https://raw.githubusercontent.com/3b1b/manim/{commit}/{f}", timeout=15).read().decode()
    except Exception as e: print("not read:", f, e)
used = set(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", bare)); known = set(re.findall(r"\b[A-Z][A-Z0-9_]{2,}\b", lib))
print("unknown names:", sorted(n for n in used-known if n != "CONFIG" and not re.search(rf"^{n}\s*=", code, re.M)) or "none")
