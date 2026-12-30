# Where the project stands and how to go on

Paused by Aik on 31 December 2026. Read this first, then `README.md` (state of every video) and `skills/3b1b-armenian/SKILL.md` (the method).
Keep it current: delete what is done.

## 1. Render what is left (no decisions needed)

All scenes of all chapters are translated and were checked as a low-quality draft. What is missing is 1080p, and it is one command in Git Bash, 5 to 6 hours,
the PC stays on:

```bash
bash render_queue.sh
```

The jobs are in `render_queue.txt`, a finished line gets `done` in front, and the script can be stopped and started again. Afterwards, per chapter:

1. Look at `renders/hy_full/sheets/` (`python -I -X utf8 skills/3b1b-armenian/scripts/contact_sheet.py <chapter>/renders/hy_full`), above all at the places below.
2. Look at the numbers of the comparison above 8 in `logs/render_queue.log`.
3. Open the review page for Aik, commit `clips/`, delete the line in this file.

Changed after the draft, so not seen as a picture yet:

| Chapter | Look at |
|---|---|
| 3 | `NextVideo`: the title must fit with a margin. The clip in `renders/hy_full` is a wrong version until the queue has run |
| 11 | `Prerequisites`: three-line title below the yellow heading. Its clip in `clips/` is still the wrong version |
| 13 | `Prerequisites`, `WorkOutInverseComputation`, `SpeakingDifferentLanguages`, `AskAboutTranslation`, `RemindOfCoordinates` |
| 14 | `ChangeToEigenBasis`, `EigenvalueNegativeOneHalf`, `RevisitExampleTransformation`, `VectorKnockedOffSpan` |
| 16 | `IntroducePolynomialSpace` crashed in the draft and was repaired; `FromVectorsToFunctions`, `CompareTermsInLinearAlgebraToFunction`, `HigherDimensionalVectorsNumerically`, `ListAxioms`, `CalcStudentsKnowThatDerivIsLinear` |
| 12 | The labels "Անհայտ մուտքային վեկտոր", x and y must have a dark background, not a coloured one (`SolvingASystemWithOrthonormalMatrix`, `TransformingAreas...`) |

## 2. Waiting for Aik

- **Chapter 5**, `chapter_05_three_dimensional/rough_3.mp4` (on Aik's PC): joints in the voice at 0:57, 0:59 and 3:26.
  Q1: leave out the extra sentence about materials in the description at the end? (left out now) Q2: title at 1:06 «Եռաչափ ձևափոխություն»? Q3: is the cut to the full grid at 2:18 fine?
- **Chapter 3**, `chapter_03_linear_transformations/rough_2.mp4`: the voice changes between two recordings at 2:32, 2:41 and 2:51; is the still grid at about 3:08-3:14 too long?
  Q4: leave out the extra sentence at the end here too?
- **Title of chapter 11:** the thumbnail says «Վեկտորական արտադրյալը որպես ձևափոխություն», chapters 9 and 10 announce «...գծային ձևափոխությունների տեսանկյունից».
- **Spoken scripts of 7, 8, 9, 11 to 16:** written by Claude and compared with the English by two reviewers (31 December), not read by a native speaker yet.
  Compared with the finished videos 0, 1, 2 and the recordings of 3 and 5 on the same day: «ես» changed to «մենք» (DECISIONS #6), the terms agree.
  Page for comments: `python -X utf8 scripts/make_page.py`, then open `scripts/review.html`. Open wordings: `scripts/open_wordings.txt` (W1 to W15).
- **Comments on the review pages:** `thumbnails/review.html`, `chapter_06_...`, `chapter_07_...`, `chapter_08_...`, `chapter_09_.../review.html`, later the others. They are saved next to the page as `*.comments.json`.
  All open wordings: `skills/3b1b-armenian/references/wording.md`.
- **Chapter 2** has been finished since October 2025 and is not published.

## 3. After the answers

- **Scripts:** change `scripts/chapter_NN.txt`, run `python -X utf8 scripts/check_scripts.py`, then `make_page.py`. It also writes `scripts/paste/CN.txt`:
  one line per row of the team's sheet, to paste into the Armenian column from row 2 on. The team's sheet itself has not been changed.
- **Chapter 5 in 1080p:** its scenes with `render_on_colab.py ... hy full`, then in WSL `python3 -u editing/build_on_colab.py . chapter_05_three_dimensional full` → `video_1080p.mp4`.
- **Chapter 3 in 1080p:** the same build command with `chapter_03_linear_transformations`, after the queue has made the new `NextVideo`.
- A changed wording: one line in the chapter's `scenes/make_hy.py`, then render that scene again (scene names can be given to both cloud scripts).

## 4. What needs people

- **Voice recordings** for 4 and 6 to 16. Every one has a complete script in `scripts/`. Aik should read a chapter before it is recorded.
  4, 6 and 10 are the team's own translations, edited to match the finished videos. They hold the team's text, so `scripts/chapter_04.txt`, `_06` and `_10` are only on Aik's PC. The sung formula in 15 (row 60) stays Grant's.
- When a recording is there: `editing/README.md`, model `chapter_03_linear_transformations/edit.py` (two recordings) or chapter 5's (one).
- The clips of chapter 4 are the team's older ones. Their words match the script (15 of 20 looked at, 31 December); the pictures were not compared with Grant's.

## Only on Aik's PC, not in this public repo

Voice recordings and team files (`drive/`, `drive_2/`), captions and word times (`voice_for_youtube/`), Grant's videos (`chapter_*/original/`, can be downloaded again),
drafts and raw renders (`chapter_*/renders/`, can be rendered again), the rough cuts (`rough_*.mp4`, can be built again from `edit.py`).
