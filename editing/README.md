# From voice recording to finished video

First used for chapter 5 (`chapter_05_three_dimensional/edit.py`). The recordings, captions and videos are not in this repo.

1. **Captions.** Join the recordings into one black video, upload it to YouTube (unlisted, language Armenian) and download the captions as `captions.sbv`.
   `split_captions.py` cuts them back into the single recordings. They keep the retakes, and also a few syllables nobody said.
2. **Time of every word.** `align_on_colab.py` (free T4, about 30 s for 15 minutes of sound). A word with a score below -5 was most likely never said.
3. **Room noise.** `room_tone.py` makes an even bed of noise from the clean pauses of the same recording. It fills every gap, so the background never drops to silence.
4. **Where the picture stands still.** `still_map.py`: a longer pause there can't be seen.
5. **The edit list, by hand:** `edit.py` in the chapter's folder. Which take of each sentence, which picture, and where it waits, runs slower or is replaced by a longer clip.
   `python edit.py . x plan` prints the timeline.
   `checks.py takes` finds where a take really begins and ends, `checks.py speed` finds slowed-down movement: thin moving lines should run at their own
   speed, and the extra time belongs where nothing moves. Look for English words in Grant's dissolves at the beginning and end of every piece of his video.
6. **The video.** `build_on_colab.py <project> <chapter folder> low`, later `full` for 1080p. `assemble.py` only carries out the list. Start it in WSL. Afterwards `checks.py sound`.
