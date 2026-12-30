#!/bin/bash
# Prepare a fresh Colab machine (Ubuntu, root) for Grant's library of March 2019 (manimlib, drawn with Cairo). About 6 min, mostly LaTeX packages (estimate).
# bash setup_2019.sh
# The library goes to /content/m19. render_newer_on_colab.py makes the bundle and starts this script. By hand, in the project folder (Git Bash or WSL):
#   B=$(mktemp -d) && cp chapter_12_cramers_rule/{cloud/*,chapter.json,scenes/cramer_*.py} skills/3b1b-armenian/scripts/{eola.py,cloud/install_armtex.sh} $B/
#   cp -r skills/3b1b-armenian/assets/images $B/ && cp thumbnails/png/thumbnail_06.png $B/images/eola5_thumbnail.png
#   cp thumbnails/png/thumbnail_07.png $B/images/eola6_thumbnail.png && cp thumbnails/png/thumbnail_09.png $B/images/eola7_thumbnail.png
#   tar -czf $B.tgz -C $B . && echo $B.tgz        and unpack it in /content
# Then: bash setup_2019.sh && python3 patch_2019.py hy && python3 -u run_2019.py low
set -u
MANIM=7d9336f9ffda06283aa841d2cca023c7b2b5bea2   # 3b1b/manim, 17 March 2019 "Tweaks to Cramer's rule animations for video publication"
ROOT=/content/m19
PY=$ROOT/python/bin/python
export PYTHONUTF8=1
cd /content || exit 1
mkdir -p $ROOT
log() { echo "[$(date +%T)] $*"; }
fail() { log "SETUP FAILED: $*"; exit 1; }
[ -f install_armtex.sh ] || fail "install_armtex.sh is missing"
[ "$(ls images/PiCreature/PiCreatures_*.svg 2> /dev/null | wc -l)" -ge 30 ] || fail "the Pi creatures in images/PiCreature are missing"
for number in 5 6 7; do   # the scene PrerequisiteKnowledge shows them; Grant's chapters 5, 6, 7 are the videos 6, 7, 9
  [ -f images/eola${number}_thumbnail.png ] || fail "images/eola${number}_thumbnail.png is missing (\"extra_images\" in chapter.json)"
done

log "1/6 apt update"
apt-get update -qq || fail "apt update"

log "2/6 LaTeX, ffmpeg, dvisvgm"
# fonts-extra has dsfont and calligra, science has physics, cm-super gives clean outlines
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended \
  texlive-fonts-extra texlive-science cm-super tipa dvisvgm ffmpeg xz-utils bzip2 \
  > apt.log 2>&1 || { tail -5 apt.log; fail "apt packages"; }

log "3/6 Python 3.7 with cairo"
# From conda-forge and not with uv: pycairo has no ready-made package for Python 3.7 on PyPI, uv would have to compile it
curl -fsSL --max-time 120 https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C /usr/local bin/micromamba || fail "micromamba"
/usr/local/bin/micromamba create -y -q -p $ROOT/python -c conda-forge python=3.7.12 pip=22.3.1 pycairo=1.20.1 > conda.log 2>&1 || { tail -15 conda.log; fail "Python 3.7"; }

log "4/6 Python packages"
# The versions in his requirements.txt, with two exceptions: pycairo (1.17.1 there, it needs a cairo of 2018), and opencv without windows,
# because the normal one wants X11. The library loads opencv, but these scenes don't use it. sympy is not in his list, one scene needs it
$PY -m pip install -q --no-warn-script-location --only-binary numpy,scipy,Pillow,opencv-python-headless \
  numpy==1.15.0 scipy==1.1.0 Pillow==5.2.0 colour==0.1.5 tqdm==4.24.0 pydub==0.23.0 opencv-python-headless==3.4.3.18 sympy==1.4 mpmath==1.1.0 \
  > pip.log 2>&1 || { tail -15 pip.log; fail "Python packages"; }

log "5/6 the library"
rm -rf /content/m19/manim && mkdir -p $ROOT/manim
curl -fsSL --max-time 300 "https://codeload.github.com/3b1b/manim/tar.gz/$MANIM" | tar -xz -C $ROOT/manim --strip-components=1 \
  && [ "${PIPESTATUS[0]}" = 0 ] || fail "download of the library"
[ -f $ROOT/manim/manimlib/tex_template.tex ] && [ -f $ROOT/manim/manimlib/files/Bubbles_speech.svg ] || fail "files of the library"
mkdir -p $ROOT/media/designs/PiCreature $ROOT/media/designs/raster_images
cp images/PiCreature/*.svg $ROOT/media/designs/PiCreature/ && cp images/eola?_thumbnail.png $ROOT/media/designs/raster_images/ || fail "pictures"
(cd $ROOT/manim && MEDIA_DIR=$ROOT/media $PY -c "
import numpy, manimlib.config, manimlib.extract_scene, manimlib.stream_starter
from big_ol_pile_of_manim_imports import *
import sympy
assert numpy.__version__ == '1.15.0', numpy.__version__") || fail "imports"

log "6/6 Armenian fonts for LaTeX"
bash install_armtex.sh || fail "ArmTeX"
for package in standalone.cls setspace.sty dsfont.sty tipa.sty relsize.sty mathrsfs.sty calligra.sty wasysym.sty ragged2e.sty physics.sty microtype.sty; do
  kpsewhich $package > /dev/null || fail "LaTeX package $package"
done
log "SETUP OK"
