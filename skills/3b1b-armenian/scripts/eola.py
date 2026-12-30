"""Shared by the other scripts: reading chapter.json and reading Grant's Python 2 files, which Python 3 can't import."""
import hashlib
import io
import json
import re
import tokenize
from pathlib import Path

ARMENIAN = "\u0531-\u0587"
POSES = {p.stem.split("_", 1)[1] for p in (Path(__file__).resolve().parent.parent / "assets" / "images" / "PiCreature").glob("*.svg")}


def load(chapter):
    config = json.loads((Path(chapter) / "chapter.json").read_text(encoding="utf-8"))
    numbers = [s["n"] for s in config["scenes"] if s["n"]]
    double = sorted({n for n in numbers if numbers.count(n) > 1})
    if double:
        raise SystemExit(f"chapter.json: number used twice: {', '.join(double)}")
    return config


def numbered(config):
    """The scenes this chapter delivers, in the order of the video."""
    return sorted((s for s in config["scenes"] if s["n"] and s["code"]), key=lambda s: s["n"])


def blocks(source):
    """{name: code} of every class and function at the top level, and the rest of the file as one string."""
    found, rest, name = {}, [], None
    for line in source.splitlines(keepends=True):
        start = re.match(r"(?:class|def)[ \t]+(\w+)", line)
        if start:
            name = start[1]
            found[name] = line
        elif name and (line[:1].isspace() or not line.strip() or line.startswith((")", "#"))):
            found[name] += line
        else:
            name = None
            rest.append(line)
    return found, "".join(rest)


def classes(source):
    """{class name: (list of parent names, its code)} in the order of the file."""
    result = {}
    for name, code in blocks(source)[0].items():
        header = re.match(r"class[ \t]+\w+[ \t]*(?:\(([^)]*)\))?[ \t]*:", code)
        if header:
            result[name] = ([p.strip() for p in (header[1] or "").split(",")], code)
    return result


def imports(source):
    """[(eola module, names or "*")]"""
    return [(module, "*" if names.strip() == "*" else [n.strip() for n in names.split(",")])
            for module, names in re.findall(r"^from eola\.(\w+) import (.+)$", source, re.M)]


def runnable(source, read_module):
    """{scene: can it be rendered?}. True with its own construct(), or one inherited from a scene in this or another eola file.

    read_module("chapter5") returns the source of eola/chapter5.py. Scenes that are only `pass` were made outside manim."""
    inherited = {}
    for module, names in imports(source):
        found = runnable(read_module(module), read_module)
        inherited.update({n: found[n] for n in (found if names == "*" else names) if n in found})
    result = {}
    for name, (parents, code) in classes(source).items():
        result[name] = bool(re.search(r"^\s+def construct\(", code, re.M)) or any(result.get(p, inherited.get(p, False)) for p in parents)
    return result


def scene_code(source, name):
    """The code of a scene together with its parents in the same file."""
    found = classes(source)
    if name not in found:
        return ""
    parents, code = found[name]
    return "".join(scene_code(source, p) for p in parents if p != name) + code


def fingerprint(source, name, spacing):
    """Changes when anything this scene is made of changes: its code, its parents, helpers of the file, its spacing."""
    everything, rest = blocks(source)
    scenes = runnable(source, lambda module: "")
    helpers = "".join(code for other, code in everything.items() if not scenes.get(other))
    parts = [scene_code(source, name), helpers, rest, str(spacing.get(name))]
    return hashlib.sha1("|".join(re.sub(r"\s*\n", "\n", p) for p in parts).encode("utf-8")).hexdigest()[:12]


def strings(code):
    """[(string literal as written, what stands before it)] without dictionary keys. Works on Python 2 code."""
    tokens = [t for t in tokenize.generate_tokens(io.StringIO(code).readline) if t.type not in (tokenize.NL, tokenize.COMMENT)]
    result = []
    for i, token in enumerate(tokens[:-1]):
        if token.type == tokenize.STRING and tokens[i + 1].string != ":":
            result.append((re.sub(r"^[a-zA-Z]*(\"\"\"|'''|\"|')(.*)\1$", r"\2", token.string, flags=re.S), [t.string for t in tokens[max(0, i - 2):i]]))
    return result


def still_english(code, texts):
    """Texts on screen without Armenian. Not counted: pairs that are the same on both sides in chapter.json, and "det", which is notation."""
    kept = {english for english, armenian in texts if english == armenian}
    return [t for t in shown_texts(code) if not re.search(f"[{ARMENIAN}]", t) and t not in kept
            and re.search("[A-Za-z]", re.sub(r"\\+text\{det\}", "", t))]


def shown_texts(code):
    """The English words a piece of code shows on screen: strings that still have letters without their TeX commands."""
    texts = []
    for raw, before in strings(code):
        if before[-1:] == ["="] and before[0].endswith(("_mode", "_name", "color")) or before[:1] == ["change_mode"] or before[0:1] and before[0].endswith("by_tex"):
            continue
        plain = re.sub(r"\\\\+(?:begin|end)\{[a-z*]+\}|\\\\+[A-Za-z]+|%\w|\\n", " ", raw)
        if raw in {"int", "float", "words"} or re.fullmatch("[pu-z]{2,3}", raw) or "=" in plain and not re.search(r"[A-Za-z]{3,}", plain):      # code words, formulas
            continue
        if not re.search(r"[A-Za-z]{2,}", plain) or re.fullmatch(r"[a-z]+(_[a-z0-9]+)+", raw) or raw in POSES | {"left", "right", "speech", "thought"}:
            continue
        shown = " ".join(raw.replace("\\\\\\\\", " ").split())   # that is a line break in the scene code
        if shown not in texts:
            texts.append(shown)
    return texts


def lost_colours(code):
    """Strings in *_by_tex("...") calls that are not a part of any text in the same code. Such a call does nothing, silently."""
    parts, wanted = set(), []
    for raw, before in strings(code):
        if before[-1:] == ["("] and before[0].endswith("by_tex"):
            wanted.append(raw)
        else:
            parts.add(raw)
    return sorted({w for w in wanted if w not in parts})
