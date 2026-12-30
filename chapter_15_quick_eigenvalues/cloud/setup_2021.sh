#!/bin/bash
# Prepare a fresh Colab machine (Ubuntu, root) for Grant's library of May 2021 (ManimGL). About 6 min, mostly LaTeX packages (estimate).
# bash setup_2021.sh
# Everything of this library goes to /content/m21. Make the bundle in the project folder (Git Bash or WSL) and unpack it in /content:
#   B=$(mktemp -d) && cp chapter_15_quick_eigenvalues/{cloud/*,chapter.json,scenes/quick_eigen_*.py} skills/3b1b-armenian/scripts/{eola.py,cloud/install_armtex.sh} $B/
#   cp -r skills/3b1b-armenian/assets/images $B/ && cp thumbnails/png/thumbnail_14.png $B/images/eigen_thumbnail.png && tar -czf $B.tgz -C $B . && echo $B.tgz
# Then: bash setup_2021.sh && python3 patch_2021.py hy && python3 -u run_2021.py low --fps 15
set -u
MANIM=d54b79615427c71d39b0dd9c6d76b131020ee5a2    # 3b1b/manim, 7 May 2021 23:07:49, half a minute after the commit below
VIDEOS=67c4220c57387c1f4eadadd85657cf1c92a2849f   # 3b1b/videos, 7 May 2021 "Finished with the quick_eigen project"
ROOT=/content/m21
PY=$ROOT/venv/bin/python
export PYTHONUTF8=1 FONTCONFIG_PATH=/etc/fonts
cd /content || exit 1
mkdir -p $ROOT
log() { echo "[$(date +%T)] $*"; }
fail() { log "SETUP FAILED: $*"; exit 1; }
[ -f install_armtex.sh ] || fail "install_armtex.sh is missing"
[ -f images/Bubbles_speech.svg ] && [ -d images/PiCreature ] || fail "images/ is missing"
[ -f images/eigen_thumbnail.png ] || fail "images/eigen_thumbnail.png is missing (a copy of thumbnails/png/thumbnail_14.png)"

log "1/7 apt update"
apt-get update -qq || fail "apt update"

log "2/7 LaTeX, ffmpeg, the font of Text() (CMU Serif), OpenGL without a screen"
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended \
  texlive-fonts-extra texlive-science cm-super tipa dvisvgm ffmpeg xz-utils \
  fontconfig fonts-cmu libegl1 libgl1 libegl-mesa0 libgl1-mesa-dri libglib2.0-0 libx11-6 libxext6 libxrender1 \
  > apt.log 2>&1 || { tail -5 apt.log; fail "apt packages"; }
fc-list | grep -q "CMU Serif" || fail "font CMU Serif not found"

log "3/7 Python 3.9 and packages of spring 2021"
# numpy has to stay old: the library compares arrays of different lengths, which newer versions refuse
command -v uv > /dev/null || python3 -m pip install -q uv==0.13.17 || fail "uv"
uv venv -q --managed-python --python 3.9.25 $ROOT/venv || fail "Python 3.9"
# --exclude-newer keeps the packages that these ones pull in at the same age
uv pip install -q --python $PY --only-binary :all: --exclude-newer 2022-05-01 \
  numpy==1.20.3 scipy==1.6.3 Pillow==8.2.0 matplotlib==3.4.2 moderngl==5.6.4 glcontext==2.3.6 manimpango==0.2.3 \
  mapbox-earcut==0.12.10 PyYAML==5.4.1 colour==0.1.5 tqdm==4.60.0 pydub==0.25.1 validators==0.18.2 \
  > pip.log 2>&1 || { tail -15 pip.log; fail "Python packages"; }
$PY -c "
import colour, mapbox_earcut, matplotlib, moderngl, numpy, PIL, pydub, scipy, tqdm, validators, yaml, manimpango
assert 'CMU Serif' in manimpango.list_fonts(), 'Pango does not see CMU Serif'" || fail "imports"

log "4/7 the library and Grant's scenes"
for name in manim:$MANIM videos:$VIDEOS; do
  rm -rf "$ROOT/${name%%:*}" && mkdir -p "$ROOT/${name%%:*}"
  curl -fsSL --max-time 300 "https://codeload.github.com/3b1b/${name%%:*}/tar.gz/${name##*:}" | tar -xz -C "$ROOT/${name%%:*}" --strip-components=1 \
    && [ "${PIPESTATUS[0]}" = 0 ] || fail "download of ${name%%:*}"
done
[ -f $ROOT/manim/manimlib/tex_templates/tex_template.tex ] && [ -f $ROOT/videos/custom/characters/pi_creature.py ] || fail "files of the library"

log "5/7 Armenian fonts for LaTeX"
bash install_armtex.sh || fail "ArmTeX"
for package in standalone.cls dsfont.sty tipa.sty relsize.sty calligra.sty wasysym.sty ragged2e.sty physics.sty microtype.sty pifont.sty; do
  kpsewhich $package > /dev/null || fail "LaTeX package $package"
done

log "6/7 pictures"
# This library looks for a pose as <mode>.svg in its own folder, the old one for PiCreatures_<mode>.svg
mkdir -p $ROOT/images/vector $ROOT/images/pi $ROOT/images/raster
cp images/Bubbles_*.svg $ROOT/images/vector/ && cp images/eigen_thumbnail.png $ROOT/images/raster/ || fail "pictures"
for file in images/PiCreature/PiCreatures_*.svg; do
  cp "$file" "$ROOT/images/pi/$(basename "${file/PiCreatures_/}")" || fail "$file"
done
[ -f $ROOT/images/pi/plain.svg ] || fail "poses"

log "7/7 OpenGL"
# Colab has NVIDIA's EGL library but does not announce it, so EGL would draw on the processor
if nvidia-smi > /dev/null 2>&1; then
  mkdir -p /usr/share/glvnd/egl_vendor.d
  echo '{"file_format_version": "1.0.0", "ICD": {"library_path": "libEGL_nvidia.so.0"}}' > /usr/share/glvnd/egl_vendor.d/10_nvidia.json
  export LD_LIBRARY_PATH=/usr/lib64-nvidia:${LD_LIBRARY_PATH:-}
fi
$PY - <<'PYTHON' || fail "OpenGL"
import moderngl
ctx = moderngl.create_standalone_context(require=330, backend="egl", libgl="libGL.so.1", libegl="libEGL.so.1")
one, two = (ctx.framebuffer(color_attachments=ctx.texture((64, 64), 4), depth_attachment=ctx.depth_renderbuffer((64, 64))) for _ in range(2))
one.clear(1.0, 0.0, 0.0, 1.0)
two.clear(0.0, 0.0, 0.0, 1.0)
ctx.copy_framebuffer(two, one)
assert two.read(components=4)[:4] == b"\xff\x00\x00\xff", "copying a picture failed"
print("OpenGL", ctx.version_code, "on", ctx.info["GL_RENDERER"])
if "llvmpipe" in ctx.info["GL_RENDERER"]:
    print("NO GRAPHICS CARD: drawing on the processor, several times slower")
PYTHON
log "SETUP OK"
