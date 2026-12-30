#!/bin/bash
# maker/make.sh stories/x.json [--sheet]
set -e; cd "$(dirname "$0")/.."; mkdir -p build
/opt/ytmaker/venv/bin/python maker/audio.py "$1" build
NODE_PATH=$(npm root -g) node maker/render.js "$1" build $2
[ "$2" = --sheet ] || ffprobe -v error -show_entries format=duration,size -of default=nw=1 build/video.mp4
