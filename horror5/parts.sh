#!/bin/bash
# parts.sh <workers> <part>... : render whole parts in ~10 s pieces, then join each to build/v<part>.mp4 (no sound)
cd "$(dirname "$0")"; W=$1; shift; export OMP_NUM_THREADS=1 Q=${Q:-final} PY=/opt/b3d/v/bin/python; mkdir -p build
for p in "$@"; do rm -f build/p${p}_*.mp4; python3 -c "
import json;d=json.load(open('out/$p.json'))['dur'];n=max(1,round(d/10));b=[round(d*i/n*24)/24 for i in range(n)]+[d]
for a,c in zip(b,b[1:]):print($p,repr(a),repr(c))"; done | xargs -P $W -L1 sh -c '$PY comp.py $0 $1 $2 >/dev/null || echo "FAIL $0 $1"'
for p in "$@"; do ls build/p${p}_*.mp4 | sort | sed "s/^build\/\(.*\)/file '\1'/" > build/l$p.txt; ffmpeg -v error -y -f concat -safe 0 -i build/l$p.txt -c copy build/v$p.mp4
 echo "part $p video $(ffprobe -v error -show_entries format=duration -of csv=p=0 build/v$p.mp4) sound $(python3 -c "import json;print(json.load(open('out/$p.json'))['dur'])")"; done
