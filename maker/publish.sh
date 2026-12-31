#!/bin/bash
# Force-pushes only the current video + thumbnail to the `media` branch, so the repo stays small.
set -e; cd "$(dirname "$0")/.."; R=$(git remote get-url origin); S=$(date +%Y%m%d-%H%M%S); T=$(mktemp -d)
 for b in ${@:-build}; do mkdir -p $T/$S/$(basename $b); cp $b/video.mp4 $b/thumbnail.jpg $T/$S/$(basename $b)/; done
cd $T; git init -qb media; git add .; git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Current video"; git push -qf "$R" media
B=https://raw.githubusercontent.com/${R#https://github.com/}; B=${B%.git}/media/$S; sleep 3
cd $S; for f in */*; do curl -sfo /dev/null --retry 5 --retry-all-errors "$B/$f"; echo "$B/$f"; done
