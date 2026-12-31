#!/bin/bash
# maker/make.sh stories/x.json [--sheet]
set -e; cd "$(dirname "$0")/.."; B=${BUILD:-build}; mkdir -p $B
/opt/ytmaker/venv/bin/python maker/audio.py "$1" $B
NODE_PATH=$(npm root -g) node maker/render.js "$1" $B $2
[ "$2" = --sheet ] || ffprobe -v error -show_entries format=duration,size -of default=nw=1 $B/video.mp4
