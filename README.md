# Essence of linear algebra in Armenian

Armenian version of 3Blue1Brown's playlist, made with Grant Sanderson's permission.
Channel: https://www.youtube.com/@3blue1brown12

Scenes that show text are rendered again with Armenian text from Grant's own code (https://github.com/3b1b/manim, folder `eola/`, 2016).
Everything else comes from the original videos.

**Paused on 31 December 2026. How to go on: `NEXT_STEPS.md`.**

## Videos

| Video | State |
|---|---|
| 0 Preface, 1 Vectors | published |
| 2 Linear combinations, span, basis | video finished in October 2025, not published. Code in `chapter2/` |
| 3 Linear transformations | rough cut being reviewed: `chapter_03_linear_transformations/`. The team's older code is in `chapter_3_4/` and `chapter_3_final/` |
| 4 Matrix multiplication | clips rendered, voice not recorded. Code in `chapter_3_4/` |
| 5 Three-dimensional transformations | rough cut being reviewed: `chapter_05_three_dimensional/`. The team's older code is in `chapter5 (footnote)/` |
| 6 The determinant | clips rendered, translation not reviewed yet: `chapter_06_determinant/`. Voice not recorded |
| 8 Nonsquare matrices | clips rendered, translation not reviewed yet: `chapter_08_nonsquare/` |
| 7, 9 to 16 | scenes translated, drafts checked: `chapter_07_...` and so on. In 1080p: 7, 9, 11 (one scene again); the others with `render_queue.sh`. Voice not recorded. 12 and 15 were made with newer versions of manim and have their own cloud setup |

The thumbnails for 5 to 14 and 16 are in `thumbnails/`. The one for 15 has no words, so Grant's own fits.

## Spoken scripts

`scripts/chapter_NN.txt` holds the Armenian voice-over text of 7, 8, 9 and 11 to 16, sentence by sentence with the row numbers of the team's sheet.
4, 6 and 10 are the team's own translations and are not in this repo.
`check_scripts.py` checks that nothing is missing, the style and the reading time against Grant's video. Drafts, not approved yet.

## Making the clips for another video

`skills/3b1b-armenian/` holds the whole method: scripts, the Armenian LaTeX setup, all Pi creature poses, and notes on every problem met so far.
It is written as a skill for Claude Code, and `SKILL.md` reads as instructions for people too. It renders on a free Google Colab machine, because
the 2016 code needs Python 2.

The way chapters 2 to 5 were made (a Linux machine with `texlive-full`) is described in `SETUP_armenian_text_in_manim.md`.

## Editing

`editing/` turns a voice recording, our clips and the original video into the finished video. See its README.

## On Aik's PC only

`.gitignore` keeps these out of the repo: `drive/` and `drive_2/` (the team's sheets, voice recordings and finished videos), `repos/` (older repos),
the original videos and raw renders.
