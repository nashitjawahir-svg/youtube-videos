#!/bin/bash
# Fresh machine -> ready to render. Usage: bash horror5/setup.sh   (repo must be at /home/user/youtube-videos)
set -e
mkdir -p /opt/b3d/a /opt/b3d/h; cd /opt/b3d
[ -x v/bin/python ] || python3.13 -m venv v
v/bin/pip -q install bpy==5.3.1 scipy pillow opencv-python-headless
cd h; B=https://raw.githubusercontent.com/makehumancommunity/makehuman/master/makehuman/data
for f in 3dobjs/base.obj rigs/default.mhskel rigs/default_weights.mhw; do curl -sf -m 90 -o $(basename $f) $B/$f; done
[ -d mh ] || git clone -q --depth 1 --filter=blob:none --sparse https://github.com/makehumancommunity/makehuman mh
cd mh && git sparse-checkout set --no-cone '/makehuman/data/targets/macrodetails/'
ls makehuman/data/targets/macrodetails | wc -l
