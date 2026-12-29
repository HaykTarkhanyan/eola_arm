# Decisions

Numbered, newest on top. Superseded entries stay, marked as such.

## 2. This repo is the home of the whole project

- **Date / status:** 2026-12-30, active.
- **Decision:** chapters, the skill, decisions and session logs live here. The team's Drive files, original videos and raw renders stay out of git.
- **Why:** Aik: "lets have everything there". The project had started in his private notes repo, which was only a temporary place.
- **Alternatives rejected:** committing the Drive files too: they hold other people's voices and comments, and the repo is public. A new repo:
  chapters 2 to 5 are already here.
- **What would change this:** the team wanting to share the sheets or recordings here as well.

## 1. Clips are rendered with Grant's 2016 code on free Colab

- **Date / status:** 2026-12-30, active.
- **Decision:** the skill `3b1b-armenian` makes the clips for one video: Grant's Python 2 manim at the commit closest to the publish date, on a free
  Colab CPU machine, with the text changes as checked replacements in one file per chapter.
- **Why:** the clips have to look like the original with only the text changed. Setup plus a 1080p render takes about 12 minutes for 18 scenes.
- **Checked:** chapter 8 against the original at three moments per clip, chapter 10 in English (26 of 26 scenes), single scenes of 7 and 9, two
  independent reviews, and the Colab script against a simulated Colab with 12 situations. Not yet: a complete new chapter in Armenian.
- **Alternatives rejected:** porting the scenes to today's manim: up to 78 scenes per chapter to rewrite, and the look would change. The older setup
  with `texlive-full`: Ubuntu 24.04 has neither Python 2 nor the Armenian LaTeX font any more.
- **What would change this:** Colab dropping free CPU machines, or conda-forge dropping Python 2.7.
