#!/bin/bash
# Force-pushes only the current video + thumbnail to the `media` branch, so the repo stays small.
set -e; cd "$(dirname "$0")/.."; R=$(git remote get-url origin); S=$(date +%Y%m%d-%H%M%S); T=$(mktemp -d)
mkdir $T/$S; cp build/video.mp4 build/thumbnail.jpg $T/$S/
cd $T; git init -qb media; git add .; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Current video"; git push -qf "$R" media
B=https://raw.githubusercontent.com/${R#https://github.com/}; B=${B%.git}/media/$S; sleep 3
for f in video.mp4 thumbnail.jpg; do curl -sfo /dev/null --retry 5 --retry-all-errors "$B/$f"; echo "$B/$f"; done
