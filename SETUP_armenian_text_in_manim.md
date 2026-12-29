# Armenian text in the old Python 2 manim

Copy of the Notion page "Գծային անիմացիա" (last edited 2023-09-11), saved 2026-12-29.
Original: https://shudadi-shudada.notion.site/5a1781356c144e80bb6985feca06d95d

## Install

```sh
apt install sox ffmpeg libcairo2 libcairo2-dev
apt install texlive-full
git clone https://github.com/3b1b/manim
git checkout 3b07461b1aab2832bee11ede82aae8641024c6a   # as written on the page; one character short of a full hash
# chapter 3: ef8461bc73e7af4593d4c1b764f6f64888bb17b1
virtualenv -p python2 env
source env/bin/activate
pip install -r requirements.txt
```

## Changes needed for Armenian

Reference commit: https://github.com/vmart20/eola_chapter2/commit/e507b971e939516f6da57ce1c9e32725b451f927

1. In `template.tex` add:

   ```tex
   \usepackage[utf8]{inputenc}
   \usepackage[OT6,T1]{fontenc}

   \newcommand{\armenian}{\fontencoding{OT6}\fontfamily{cmr}\selectfont}
   \DeclareTextFontCommand{\textarmenian}{\armenian}
   ```

2. In the text template (`tex_template.txt` on the page, `text_template.tex` in the repos) remove
   `\usepackage[utf8x]{inputenc}` and add the same lines as above.

3. At the top of every chapter file that uses Armenian:

   ```py
   #!/usr/bin/env python2
   # -*- coding: utf-8 -*-
   ```

4. In `mobject/tex_mobject.py` add `import codecs` and change `open(result, "w")` to
   `codecs.open(result, "w", "utf-8")`.

5. Write Armenian text as `u"\\textarmenian{զրո}"`.

6. Put the `PiCreature`, speech and thought bubble and video icon files into `files/images`
   (`files.zip` on the Notion page; `eola_arm` already has these images).

## Render

```sh
python extract_scene.py -w example_scenes.py SquareToCircle
```

## Spacing problems in text

```py
words1 = TextMobject([
    "\\textenglish{$\\vec{\\textbf{v}}$}",
    u"-ն",
    u" և ",
    "\\textenglish{$\\vec{\\textbf{w}}$}",
    u"-ն",
    u" «գծորեն կախված»",
    u" են"
], separate_list_arg_with_spaces=False)
```
