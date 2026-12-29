#!/bin/bash
# ArmTeX (the OT6 Armenian fonts) is not in Ubuntu 24.04's texlive packages. Install it from the TeX Live archive and prove it works. ~20 s
set -euo pipefail
trap 'echo "ARMTEX FAILED at line $LINENO"' ERR
TREE=$(kpsewhich -var-value TEXMFLOCAL)
mkdir -p "$TREE" /content/armtex
cd /content/armtex
SOURCE=
for url in https://mirrors.ctan.org/systems/texlive/tlnet/archive/armtex.tar.xz \
           https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2023/tlnet-final/archive/armtex.tar.xz; do
  if curl -fsSL --max-time 60 "$url" -o armtex.tar.xz && xz -t armtex.tar.xz; then SOURCE=$url; break; fi
done
[ -n "$SOURCE" ] || { echo "ARMTEX FAILED: no download worked"; exit 1; }
tar -xJf armtex.tar.xz
cp -r fonts tex "$TREE/"
mktexlsr > /dev/null 2>&1
updmap-sys --enable MixedMap=artm.map --enable MixedMap=arss.map > updmap.log 2>&1 || { tail -5 updmap.log; false; }
kpsewhich ot6enc.def > /dev/null
kpsewhich ot6cmr.fd > /dev/null

cat > test.tex <<'TEX'
\documentclass[12pt]{beamer}
\usepackage[english]{babel}
\usepackage[utf8]{inputenc}
\usepackage[OT6,T1]{fontenc}
\usepackage{amsmath}
\newcommand{\armenian}{\fontencoding{OT6}\fontfamily{cmr}\selectfont}
\begin{document}
\begin{frame}\armenian «Սյուների տարածություն»։ Ինչպե՞ս, տող և $2\times 3$ մատրից՝ ծանոթագրությո՜ւն\end{frame}
\end{document}
TEX
latex -interaction=batchmode test.tex > /dev/null || { grep -E "^!" test.log; false; }
if grep -E "^!|Missing character" test.log; then echo "ARMTEX FAILED: errors in the test text"; exit 1; fi
dvisvgm test.dvi -n -v 3 -o test.svg > dvisvgm.log 2>&1 || { tail -5 dvisvgm.log; false; }
GLYPHS=$(grep -c "<use" test.svg)
[ "$GLYPHS" -ge 50 ] || { echo "ARMTEX FAILED: only $GLYPHS letters in the test picture"; exit 1; }
echo "ARMTEX OK, $GLYPHS letters, from $SOURCE"
