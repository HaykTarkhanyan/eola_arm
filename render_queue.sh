#!/bin/bash
# Renders everything listed in render_queue.txt, one job after the other (free Colab gives one machine at a time). Run in Git Bash:
#   bash render_queue.sh            DRY=1 bash render_queue.sh   only shows what it would do
# A finished line gets "done " in front, so the script can be stopped and started again. A line that fails stays and the next one starts.
# The PC must stay on: it starts every job and fetches the clips. Log: logs/render_queue.log
#
# Lines:  2016 <chapter folder> <low|full> [scenes]        videos 3 to 11, 13, 14, 16
#         newer <chapter folder> <low|full> [--gpu] [--fps N] [scenes]      videos 12 and 15
#         finish <chapter folder>        colour label and names, review page, comparison with Grant's video (runs on this PC)
cd "$(dirname "$0")" || exit 1; mkdir -p logs; L=render_queue.txt; S=skills/3b1b-armenian/scripts; W=$(pwd | sed 's#^/\([a-z]\)/#/mnt/\1/#')
say(){ echo "$(date '+%d %b %H:%M:%S') $*" | tee -a logs/render_queue.log; }
bad=0; n=0
while IFS= read -r line <&3; do
  n=$((n+1)); line=${line%$'\r'}; case "$line" in ""|"#"*|"done "*) continue;; esac
  set -- $line; kind=$1; chapter=$2; shift 2
  case $kind in
    2016)   run=(wsl -d Ubuntu -e bash -lc "python3 -u $W/$S/cloud/render_on_colab.py $W/$chapter hy $*");;
    newer)  run=(wsl -d Ubuntu -e bash -lc "python3 -u $W/$S/cloud/render_newer_on_colab.py $W/$chapter $*");;
    finish) run=(bash -c "python -I -X utf8 $S/finish_clips.py $chapter && python -I -X utf8 $S/make_review_page.py $chapter && python -I -X utf8 $S/compare_with_original.py $chapter");;
    *) say "line $n not understood: $line"; bad=1; continue;;
  esac
  if [ -n "$DRY" ]; then echo "${run[@]}"; continue; fi
  say "start: $line"; "${run[@]}" < /dev/null 2>&1 | tee -a logs/render_queue.log; code=${PIPESTATUS[0]}
  if [ "$code" = 0 ]; then sed -i "${n}s/^/done /" $L; else bad=1; fi
  say "end, code $code: $line"
done 3< <(cat $L)
exit $bad
