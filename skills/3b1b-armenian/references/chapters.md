# Which source belongs to which video

Grant numbered his files differently from the playlist. `scripts/new_chapter.py` holds this table; checked in his repo on 2026-12-30.

| Video | Title | File in `eola/` | Published | Commit | Scenes with code, of these with own text |
|---|---|---|---|---|---|
| 5 | Three-dimensional linear transformations | footnote.py | 2016-08-09 | e5747b3f (the file is the same as at 014b7bfd, but two scenes from chapters 4 and 6 need this library) | 17, 11 with text. Rough cut: `chapter_05_three_dimensional/` |
| 6 | The determinant | chapter5.py | 2016-08-10 | e5747b3f | 56, 30 with own text |
| 7 | Inverse matrices, column space and null space | chapter6.py | 2016-08-15 | 825ff127 | 68, 52 |
| 8 | Nonsquare matrices | footnote2.py | 2016-08-16 | 15731dc9 | 18, 18. Done, `chapter_08_nonsquare/` |
| 9 | Dot products and duality | chapter7.py | 2016-08-24 | 15731dc9 | 61, 39 |
| 10 | Cross products | chapter8.py | 2016-09-01 | d101b9b1 "Published chapter 8" | 27, 22 |
| 11 | Cross products in the light of linear transformations | chapter8p2.py | 2016-09-01 | d101b9b1 | 19, 17 |
| 13 | Change of basis | chapter9.py | 2016-09-11 | c2301e28 "Finished chapter 9" | 31, 26 |
| 14 | Eigenvectors and eigenvalues | chapter10.py | 2016-09-15 | 82143e2d | 45, 35 |
| 16 | Abstract vector spaces | chapter11.py | 2016-09-24 | 73ff0af6 "End of EoLA" | 43, 37 |

- 0 to 5 were done by the team before (0 and 1 published, 2 finished but not published, clips for 3, 4 and 5 in `drive_2/`).
- **12 (Cramer's rule, 2019) and 15 (A quick trick for computing eigenvalues, 2021)** were made with newer versions of the library, on Python 3. Each of the
  two chapter folders brings its own `cloud/` (setup, patch, run); start them with `scripts/cloud/render_newer_on_colab.py`. Scene code, versions and
  changes: see the notes in their `chapter.json` and `make_hy.py`. Their videos and clips have 60 frames per second, the others 30.

**What the team has translated** (sheets in `drive/`, counted on 2026-12-30): the script line by line for 0 to 6 and 10, partly for 7, 8, 9, 11 and 12, nothing for 13 to 16.
On-screen text has its own sheet only for 0 to 6, and the one for 6 is almost empty.

**The commit** is the one closest to the publish date that has all scenes. A later one can change the library's defaults, an earlier one misses scenes.

**The default gap between objects** (`DEFAULT_MOBJECT_TO_MOBJECT_BUFFER`) was 0.2 until 15 August 2016, 0.5 on 17 August and 0.1 from 18 August.
Video 8 was made in between: 0.5 matches four of its scenes, 0.2 two, 0.1 the rest. For the others expect one value, but let the comparison decide.
