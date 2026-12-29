#!/bin/bash
# Prepare a fresh Colab machine (Ubuntu) for Grant's Python 2 manim. ~5 min, mostly LaTeX packages.
# bash setup.sh <commit>
set -u
COMMIT=${1:?commit}
cd /content
log() { echo "[$(date +%T)] $*"; }
fail() { log "SETUP FAILED: $*"; exit 1; }

log "1/5 apt update"
apt-get update -qq || fail "apt update"

log "2/5 LaTeX, ffmpeg, dvisvgm"
# fonts-extra has dsfont; cm-super gives clean outlines for the English text
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
  texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-fonts-recommended \
  texlive-fonts-extra texlive-science cm-super tipa dvisvgm ffmpeg xz-utils \
  > apt.log 2>&1 || { tail -5 apt.log; fail "LaTeX packages"; }

log "3/5 Python 2.7"
# Ubuntu 24.04 has no python2 package any more, conda-forge still does
curl -fsSL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C /usr/local bin/micromamba || fail "micromamba"
micromamba create -y -q -p /opt/py2 -c conda-forge python=2.7 pip > conda.log 2>&1 || { tail -5 conda.log; fail "python 2.7"; }
ln -sf /opt/py2/bin/python /usr/local/bin/py2

log "4/5 Python packages"
py2 -m pip install -q --no-warn-script-location aggdraw==1.3.11 colour==0.1.2 numpy==1.11.0 \
  Pillow==3.4.2 progressbar==2.3 scipy==0.17.1 tqdm==4.7.1 > pip.log 2>&1 || { tail -15 pip.log; fail "python packages"; }
py2 -c "import aggdraw, colour, numpy, PIL, progressbar, scipy, tqdm" || fail "imports"

log "5/5 manim at $COMMIT, Armenian fonts"
[ -d manim ] || git clone -q https://github.com/3b1b/manim.git || fail "clone"
git -C manim checkout -q "$COMMIT" || fail "checkout"
bash install_armtex.sh || fail "ArmTeX"
kpsewhich dsfont.sty tipa.sty > /dev/null || fail "dsfont or tipa"
log "SETUP OK"
