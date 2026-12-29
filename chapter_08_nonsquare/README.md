# Chapter 8 in Armenian

Chapter 8, "Nonsquare matrices as transformations between dimensions" (4:27, https://www.youtube.com/watch?v=v8VSDg_WQlA).
Done on 2026-12-29, the first chapter made with Grant's original code on a free Colab machine.

| Path | What it is |
|---|---|
| `clips/` | The 18 Armenian clips, 1080p, 25 fps, named the way the team does it: `NN until MM_SS SceneName.mp4` |
| `chapter.json` | Scenes in the order of the video, times, texts, notes, spacing |
| `scenes/make_hy.py` | All text changes as checked replacements. **Edit the wording here** (and in `chapter.json`) |
| `scenes/footnote2_original.py`, `footnote2_hy.py` | Grant's file at commit `15731dc9`, and the Armenian file built from it |

The original video, raw renders and the review page (`review.html`) are not in git, the skill makes them again.

The scripts and all lessons from this chapter are in `skills/3b1b-armenian`.

## Differences from Grant's video, and what they come from

- **Wider matrix brackets and gaps in six scenes:** the library's default gap between objects was 0.2 until 15 August 2016, 0.5 on the 17th and
  0.1 from the 18th, and this video came out on the 16th. Its scenes use all three values. `"spacing"` in `chapter.json` holds them:
  0.5 for the four with matrices (04, 10, 11, 15), 0.2 for the two with the class (02, 03), 0.1 for the rest.
- **Slightly different colours:** the old manim writes no colour label. With the label BT.709 the four measured colours match his.
- **"Line of dots remains evenly spaced"** is in the code but was cut from the video. Our clip 16 ends with it, so cut before the text.
- "2d space" is in the code (start of clip 15) but not in the video.

## Translations

First draft, not reviewed. Terms follow the team's earlier chapters and sheets where they exist
(մուտք / ելք, հենքային վեկտոր, գծային թաղանթ, "î-ն գնում է այստեղ", սյուների տարածություն). The Armenian lint finds 0 errors.
