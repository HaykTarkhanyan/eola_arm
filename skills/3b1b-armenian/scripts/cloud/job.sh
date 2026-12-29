#!/bin/bash
# Runs detached on the cloud machine. Log: /content/job.log. The last line starts with JOB.
# bash job.sh <commit> <module> <hy|en> <low|full> <workers> <Scene> [Scene ...]
COMMIT=$1; MODULE=$2; LANGUAGE=$3; QUALITY=$4; WORKERS=$5; shift 5
mkdir -p /content/out && cd /content
cp "$MODULE.py" chapter.json out/   # what these clips are made from
bash setup.sh "$COMMIT" || { echo "JOB FAILED: setup"; exit 1; }
{ mkdir -p manim/files/images && cp -r images/. manim/files/images/ && cp "$MODULE.py" manim/eola/; } || { echo "JOB FAILED: files"; exit 1; }
python3 patch_manim.py "$LANGUAGE" || { echo "JOB FAILED: patch"; exit 1; }
python3 -u render.py "$MODULE" "$QUALITY" "$WORKERS" "$@" || { echo "JOB FAILED: render"; exit 1; }
echo "JOB DONE"
