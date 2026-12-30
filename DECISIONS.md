# Decisions

Numbered, newest on top. Superseded entries stay, marked as such.

## 6. The narrator says «մենք», not «ես»

- **Date / status:** 2026-12-31, active. The team's own rule, found while comparing the new scripts with the finished videos.
- **Decision:** Grant's "I" becomes «մենք» in the voice and in narrator texts on screen. His personal memories become neutral sentences («Սա առաջին անգամ սովորելիս...»).
  Characters (students, the mathematician, quotes) keep «ես».
- **Why:** the team decided it earlier. In the finished videos 0, 1, 2 and the recordings of 3 and 5 the narrator says «ես» in one sentence only
  (chapter 3: «ես ձեզ տալիս եմ կամայական վեկտոր»).
- **Alternatives rejected:** «ես» as in the English, which the first version of the scripts had in 80 lines.
- **What would change this:** Aik deciding otherwise for the whole series.

## 5. Movements in the edit run at their own speed

- **Date / status:** 2026-12-31, active. Refines #3.
- **Decision:** moving grids and vectors play at normal speed; the extra time for the longer Armenian voice goes into moments when nothing moves.
- **Why:** in the first rough cut of chapter 3, slowed-down grids with blended frames showed every thin line twice (2:36 to 3:10).
- **Alternatives rejected:** blending frames (double lines); showing frames twice (small jerks); computed in-between frames (not tried, risky for thin crossing lines).
- **What would change this:** a place without any still moment. Slower camera movements in 3D scenes, as in chapter 5, stay possible.

## 4. Videos 12 and 15 are rendered with the manim of their own year

- **Date / status:** 2026-12-31, active.
- **Decision:** 12 uses the library of March 2019, 15 the OpenGL version of May 2021, each with its own setup in the chapter's `cloud/`, at Grant's 60 frames per second.
- **Why:** the clips must look like his. Both setups worked on a free Colab machine at the first try: 18 of 18 and 21 of 21 scenes.
- **Alternatives rejected:** rewriting the scenes for the 2016 library or for today's manim: 39 scenes, and the look would change.
- **What would change this:** Python 3.7 or the old packages disappearing from conda-forge or PyPI.

## 3. The edit is decided by hand, sentence by sentence

- **Date / status:** 2026-12-30, active.
- **Decision:** where the Armenian voice is longer than Grant's picture, each place is judged separately: hold a still picture, slow a camera movement, let a
  longer clip play, or show another fitting picture. The chapter's `edit.py` holds these choices and the scripts in `editing/` only carry them out. Gaps are
  filled with room noise from the same recording.
- **Why:** Aik: it "needs judgement not code". In the finished chapter 2, 7.6 % of the half seconds are completely silent, because its gaps have no room noise.
- **Alternatives rejected:** a linear program that spread the extra time by cost, written and dropped the same day. Speeding up the voice.
- **What would change this:** many chapters in a row where the hand-made choices follow the same rule.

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
