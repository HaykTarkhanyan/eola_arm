"""Copy finished 1080p clips into clips/ under the team's names and label their colours. ~1 s per clip.

python -I -X utf8 finish_clips.py <chapter folder>

Name: "NN until MM_SS Scene.mp4", MM_SS is where the scene ends in the original ("n" and "to" in chapter.json).
Colours: the old manim writes no colour label. With the label BT.709 (the HD standard) the four colours measured in chapter 8 match
Grant's video, without it they don't. The picture itself is not re-encoded.
A clip is only taken when it was rendered from the scene's current code and spacing (renders/hy_full/manifest.json).
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eola  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
chapter = Path(sys.argv[1])
config = eola.load(chapter)
source = (chapter / "scenes" / f"{config['source']}_hy.py").read_text(encoding="utf-8")
renders, out = chapter / "renders" / "hy_full", chapter / "clips"
out.mkdir(exist_ok=True)
manifest = json.loads((renders / "manifest.json").read_text(encoding="utf-8")) if (renders / "manifest.json").exists() else {}
done, problems, made_from = 0, [], {}
for scene in eola.numbered(config):
    name = scene["scene"]
    current = eola.fingerprint(source, name, config.get("spacing", {}))
    if name not in manifest or not (renders / f"{name}.mp4").exists():
        problems.append(f"{name}: no 1080p render")
        continue
    if manifest[name]["code"] != current:
        problems.append(f"{name}: text, layout or spacing changed since the render")
        continue
    if scene["to"] is None:
        problems.append(f'{name}: no "to" in chapter.json')
        continue
    until = f"{int(scene['to']) // 60:02d}_{int(scene['to']) % 60:02d}"
    target, new = out / f"{scene['n']} until {until} {name}.mp4", out / f"new_{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(renders / f"{name}.mp4"), "-c", "copy", "-bsf:v",
                    "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1", str(new)], check=True)
    new.replace(target)
    made_from[target.name] = current
    done += 1
for clip in out.glob("*.mp4"):   # renamed, renumbered or outdated: out of the editor's way, but not deleted
    if clip.name not in made_from:
        (out / "old").mkdir(exist_ok=True)
        clip.replace(out / "old" / clip.name)
        print("moved to clips/old:", clip.name)
(out / "manifest.json").write_text(json.dumps(made_from, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{done} clips in {out}")
if problems:
    print("NOT delivered, render these again (hy full):", *problems, sep="\n  ")
    sys.exit(1)
