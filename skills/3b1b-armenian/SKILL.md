---
name: 3b1b-armenian
description: Recreate the animations of a 3Blue1Brown "Essence of linear algebra" video with Armenian on-screen text, from Grant Sanderson's original Python 2 manim code, rendered on a free Colab machine. Covers setting up a chapter, translating the on-screen text, rendering, comparing with the original video and the review page for comments. Use whenever Aik wants to make, continue, re-render or fix Armenian clips for this series, e.g. "let's do the next 3b1b video", "do the determinant chapter in Armenian", "render the EOLA clips again", "change this translation in chapter 9", "make the clips for the editor", or when he left comments on a chapter's review page. Not for explaining or summarising a 3Blue1Brown video, not for his other manim videos, and not for the voiceover or the editing.
---

# 3Blue1Brown animations in Armenian

Grant gave permission for an Armenian version of the playlist. Scenes that show text are rendered again with Armenian text, everything
else is cut from the original video by the editor. This skill makes the clips for one video.

- Project folder: `~/OneDrive/Desktop/misc/3b1b_armenian`, the repo github.com/HaykTarkhanyan/eola_arm. **It is public.** This skill lives in it too
  (`skills/3b1b-armenian`, linked into `~/.claude/skills`).
- One folder per video: `chapter_NN_<slug>/`. `chapter_08_nonsquare/` is a complete example. The folders `chapter2` to `chapter5 (footnote)` are the
  team's older work, made another way.
- `drive/`, `drive_2/`, original videos, raw renders and review pages stay on this PC (`.gitignore`). The first two hold the team's files and voices.
- `references/chapters.md`: which source file and commit belong to which video, and the two videos this does not cover (12 and 15).
- `references/problems.md`: known crashes, layout of Armenian text, differences from the original. Read it before step 4.
- `references/wording.md`: how recurring phrases were worded so far. Read it before step 3.

**Everything renders on free Colab, never on the laptop** (it needs several GB of LaTeX, and the laptop is short of disk space and RAM).
It costs nothing. Free Colab gives one machine at a time, so run one render at a time, in the background, and keep the PC awake.

All commands are for the Bash tool. Its variables don't survive to the next call, so start each call with these two lines (chapter 9 as the
example, whose source file is `chapter7`):

```bash
S=~/.claude/skills/3b1b-armenian/scripts
C=~/OneDrive/Desktop/misc/3b1b_armenian/chapter_09_dot_products
```

## 1. Set up the chapter (~2 min)

```bash
python -I -X utf8 "$S/new_chapter.py" 9          # the number in the playlist, not in Grant's file names
python -I -X utf8 "$S/original_sheet.py" "$C"    # the original with timestamps, one frame every 4 s
```

The first command creates the folder with Grant's file, the video, `chapter.json` (all scenes with their English texts) and
`team_sheets.md` (what the team has translated). It also prints missing poses and texts that come from another of Grant's files: deal with
both before step 3, see `references/problems.md`.

Look at the overview pictures and fill in `chapter.json` for every scene that appears in the video **and shows text**. A scene without text is
cut from the original, so it needs no number and no render (in chapter 6 that is almost half of them). A scene that inherits its text from
another scene lists none, so check in the video.

| Field | Meaning |
|---|---|
| `n` | Order in the video, `"01"`, `"02"`, ... Empty: not in the video, or no text. Only numbered scenes are rendered |
| `from`, `to` | Seconds in the original between which the scene is visible. A bit too wide is fine |
| `still` | Second of the frame to show on the review page: all text visible |
| `panel` | `full`; `left` or `right` when it shares the screen with 3D footage; `title` when it is only a title over footage; `inset` when it is shown small inside another scene |
| `texts` | Pairs of English and Armenian. Delete pairs that are not on screen (code words like `label`). For text that stays English on purpose, write the same on both sides |
| `note` | Anything the editor or Aik should know |

Look for text in the video that no scene has. Grant made some scenes without committing them. Rebuild such a scene in `make_hy.py` from the
most similar one (`WhatAboutNonsquareMatrices` in chapter 8 is an example) and add an entry for it to `chapter.json` with `"code": true`.

## 2. Check that the old code runs (~10 min, in the background)

```bash
wsl -d Ubuntu -e bash -lc "python3 -u /mnt/c/Users/hayk_/.claude/skills/3b1b-armenian/scripts/cloud/render_on_colab.py /mnt/c/Users/hayk_/OneDrive/Desktop/misc/3b1b_armenian/chapter_09_dot_products en low"
```

It prints a line whenever the job moves on, and ends with the scenes that failed. It stops the machine itself. If it says a machine is
LEFT RUNNING or its end is not confirmed, sort that out before anything else: the message contains the commands that fetch the finished clips
and stop the machine. Don't kill the script while it runs. If it was killed all the same, look at `colab sessions` in WSL.

This renders Grant's untouched file. It separates two kinds of problems: a scene that fails here fails because of the old code, a scene
that fails only later fails because of the Armenian text. Translate (step 3) while it runs.

## 3. Translate

Load the `armenian-style-guide` skill first. Take wording in this order: Aik in this conversation, `references/wording.md`, `team_sheets.md`,
the style guide's glossary. The team's sheets are drafts with open questions in them, so check terms. For videos 13, 14 and 16 the team has
translated nothing: everything is your draft, so expect a longer list of questions for Aik.

Write the replacements in `scenes/make_hy.py` and the same texts into `chapter.json`. **In videos 9 to 16 Grant colours words by their exact
English text** (`highlight_by_tex("our choice", YELLOW)`), so translate the text there too, or the colour is gone without an error. Then:

```bash
python -I -X utf8 "$C/scenes/make_hy.py" && python -I -X utf8 "$S/check_hy.py" "$C"
```

`check_hy.py` finds syntax slips, lost colours, English that is still on screen and lint errors in seconds. Don't start a cloud run before it says
"ready to render".

Keep the code as it is apart from text and the layout it needs. The layout rules (digits, long titles, half screens, word order and
colours) are in `references/problems.md`. Keep a list of the wordings you are unsure about: Aik decides those.

## 4. Render the Armenian scenes in low quality (~8 min)

The command from step 2 with `hy low`. Scene names after it render only those scenes. A LATEX ERROR in the output means a missing letter or
symbol: fix it. Then look at every scene:

```bash
python -I -X utf8 "$S/contact_sheet.py" "$C/renders/hy_low" --english "$C/renders/en_low"
```

"Rendered" does not mean "right". Look for cut or touching text, wrong colours, missing letters, and moments between the four shown when
a scene has several texts. Fix and render the affected scenes again.

**Show Aik one short low-quality clip before the full render** (open the mp4). He wants to see one case early, not all of them.

## 5. Render in 1080p and compare with Grant's video (~12 min)

Same command with `hy full`, then:

```bash
python -I -X utf8 "$S/finish_clips.py" "$C"             # names for the editor and the colour label
python -I -X utf8 "$S/compare_with_original.py" "$C"    # his frames left, ours right, with a difference number. ~2 min: in the background
```

Look at all the pairs. Gaps that differ come from the default spacing, which is set per scene in `chapter.json`
(`references/problems.md`, "Differences from the video"). After a change compare the numbers again; don't judge spacing by eye alone.

The script renders two scenes at once only when their lengths are known from step 4 and fit in the RAM. A video with more than about 40
scenes can pass the 50 minute limit in 1080p: the script then brings back what is finished and names the missing scenes for a second run.

## 6. Review page

```bash
python -I -X utf8 "$S/make_review_page.py" "$C"
python -I ~/.claude/skills/html-review/scripts/review.py open "$(cygpath -w "$C/review.html")"
```

The page is only built when every text on it is the text in the clip. Its path stays the same, so comments survive a rebuild.

In the reply, list the wordings you are unsure about in a short table with your question for each. When Aik says "check my comments":

1. Read them with the `html-review` skill.
2. Change the text in `make_hy.py` **and** in `chapter.json`.
3. Run `make_hy.py` and `check_hy.py` (step 3). Without this the old text is rendered again.
4. Render only those scenes, low first if the layout could change: `hy full Scene1 Scene2`.
5. `finish_clips.py`, `compare_with_original.py "$C" 04 11` for their numbers, `make_review_page.py`.
6. Answer each comment in its thread.

**Several chapters in one go:** list the jobs in `render_queue.txt` at the top of the project and run `bash render_queue.sh`. Before a long render,
`scripts/check_names.py <scenes/..._hy.py> <commit>` finds names this version of the library doesn't have (one unknown name breaks the whole file; `VGroup` only
exists from September 2016). **Videos 12 and 15** need newer versions of manim: their folders bring their own `cloud/`, started with `scripts/cloud/render_newer_on_colab.py`.

## 7. Finish

- Add confirmed wordings to `references/wording.md` with the date, and new problems to `references/problems.md`. That is what makes the next video faster.
- Decisions about Armenian in general also go into the `armenian-style-guide` skill, as its own rules say.
- Tell Aik what the editor still needs: the 3D parts from the original, pauses for the voiceover, clips to cut earlier, script lines without a translation.
- Update the table of videos in the project README.
- Commit and push the chapter folder and changes to this skill in the project repo. Look at `git status` first: it is public, so nothing from the
  team's Drive, no names or addresses of other people, no keys. Write a session log to its `_work_sessions/`.
- `colab sessions` in WSL must show no machine of ours.
