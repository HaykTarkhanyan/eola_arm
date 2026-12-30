# Problems already met, and what fixes them

The scripts handle everything marked *(built in)*. The rest needs an eye.

## Crashes

| In the log | Cause | Fix |
|---|---|---|
| `ImportError: ka_playgrounds...` | Grant's private folder, never committed | *(built in)* the import is commented out. A `NameError` afterwards means a scene really uses it: rebuild that part by hand |
| `IOError: Broken pipe`, above it `width not divisible by 2` | Low quality was 853 pixels wide | *(built in)* 854 |
| `ufunc 'divide' output ... same_kind` | Directions like `LEFT` were integer arrays | *(built in)* `dtype=float` |
| `sequence item 0: expected string, list found` | The library of early August 2016 breaks on `TextMobject(["a", "b"])` | `TextMobject(*["a", "b"])`, see the end of chapter 5's `make_hy.py` |
| "det" comes out in Armenian letters | Latin words in `TextMobject` | `\\textenglish{det}` |
| A vector name in a sentence comes out as `վ` instead of a bold v | `$\\vec{\\textbf{v}}$` in a `TextMobject` used the Armenian font | *(built in)* since 2026-12-30: `\textbf` inside a formula switches to the Latin font |
| `'TexMobject' object has no attribute 'expression'` | `add_transformable_label` in the library of early August 2016 | Set `label.expression = label.args[0]` before the call, see scene 20 of chapter 6 |
| `AssertionError` in `tex_mobject.py` | An Armenian string written as `u"..."` | Plain `"..."`. The team's older chapters use `u"..."` with a patched library; don't copy that |
| `IOError: No file matching ...PiCreatures_x.svg` | A pose is missing | Get the SVG from github.com/CaftBotti/manim_pi_creatures. It must have exactly 6 `<path>` elements (eyes, pupils, body, mouth) |
| `OSError: File exists: files/Tex` | Two workers created folders at once on a fresh machine | *(built in)* |
| `ot6enc.def not found`, `Unicode character ... not set up` | ArmTeX is missing, or Armenian outside the Armenian font | *(built in)* for plain text. Inside `TexMobject` write `\\text{\\textarmenian{...}}` |
| A clip is 2 s of a still picture | The scene only adds objects and has no animation ("Rank 3" in chapter 7) | *(built in)* That is on purpose: the editor holds it as long as needed |
| `LaTeX: n errors` in the job log | A letter or symbol is missing in the picture, the old manim goes on without it | Fix the text of that scene |
| `Paragraph ended before \align* was complete` | Grant's formulas in three quotes end with an empty line. His own videos have it too (upright x, y, z at 1:18 of chapter 6) | Leave it, if the picture matches his |
| The last thing a scene adds is not in the clip | The scene had an animation before, and nothing was recorded after the last `self.add` | `self.dither(2)` at the end |
| A scene is "ok" but text is missing or in the wrong colour | `TextMobject("a", "b")` renders the parts separately and counts letters | Check how the scene colours its text, see "Colours" below |

Grant's `extract_scene.py` always exits with 0. Trust the last lines of `render_on_colab.py` and `summary.json`.

## Layout of Armenian text

- **Digits in math mode** (`"$1$"`). The "1" of the Armenian font looks like an "l".
- **Width.** One Armenian letter is about 0.32 units wide at normal size, spaces included (measured on three clips): 22 letters fill half the frame, 40 all of it.
- **Length.** Armenian is often 1.5 to 2 times as long. Titles wrap at the LaTeX page width: put them in `\\mbox{...}` and shrink them
  with `title.scale_to_fit_width(2*SPACE_WIDTH - 2)` right after the title is created. Some scenes have that line, in others add it (it also enlarges short titles).
  Text next to an object can leave the frame (14.2 units wide): scale it and place it again (`brace.put_at_tip(words)`).
- **Titles from `add_title`** are 1.5 times normal size. Above about 30 Armenian letters they run off both sides: pass `scale_factor = 1.25` or less.
- **Half-screen scenes.** Side by side with 3D footage, only the middle 7 units of our frame are visible. Aim for 6.
- **Colours by part number** (videos 6 to 8). In "Span of columns" the coloured word is part `[0]`, in «Սյուների գծային թաղանթ» it is part `[1]`: change the number.
- **Colours by text** (videos 9 to 16). `highlight_by_tex("our choice", YELLOW)` looks for a part with exactly this text and does nothing if there is none.
  Change the text there too, including spaces at the end. `check_hy.py` reports calls that no longer match.
- **Text from another file.** `new_chapter.py` lists classes and functions that a chapter imports together with their text. Only the chapter's own file is
  rendered in Armenian, so copy such a class or function into the `_hy` file (after the imports) and translate the copy. "det" for the determinant can stay.
- **Bubbles** shrink their content to fit the width, not the height. Two lines (`\\\\` in the scene code) usually look better than small text, more than three can overflow.
- **Latin words** such as a web address: `\\textenglish{...}`.

## Differences from the video

- **Gaps, matrix brackets, distance between Pi creatures** differ: the scene was rendered with another default gap. Try 0.1, 0.2 and 0.5 under `"spacing"` in
  `chapter.json` (`"spacing": {"MatrixInTheWild": 0.5}`) and keep the value with the lowest number in `compare_with_original.py`. Judge by measuring, not by eye:
  on chapter 8 a wrong value looked fine until the number went up.
- **Colours** slightly off: the BT.709 label is missing, `finish_clips.py` adds it. In chapter 8 four measured colours matched with it. Look at the colours in every chapter all the same.
- **A scene in the video that is not in the code** ("What about nonsquare matrices?" in chapter 8): rebuild it from the closest scene. Grant's usual poses for a
  student who asks are `raise_left_hand` and `raise_right_hand`.
- **Other numbers in the video than in the code.** Scene 19 of chapter 6 (`NegativeDeterminantTransformation2`) ends at (2, 1), (-1, -2) in his video and somewhere else
  in his file; the random matrix of chapter 5 is another case. `compare_with_original.py` showed it: 11.8, where the other scenes had 0.2 to 5. Look at every number above 8.
- **Text in the code that is not in the video:** Grant cut it. Note it in `chapter.json`, so nobody translates or edits it.
- **3D footage** (scenes that are only `pass` in the code) can't be rendered here. It is cut from the original in the edit, and our Armenian title covers his English one.
- **Pauses:** he stretched moments to fit his voice. Our clips keep the length from the code; the editor does the same for the Armenian voice.
- **Plus and equals signs with missing strokes** in the low-quality draft: strokes thinner than one pixel. They are there in 1080p.
