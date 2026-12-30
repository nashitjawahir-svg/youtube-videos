#!/bin/bash
# Installs the voice engine outside the repo. Safe to re-run.
set -e
D=${YT_CACHE:-/opt/ytmaker}; mkdir -p $D; cd $D
[ -x venv/bin/python ] || python3 -m venv venv
venv/bin/python -c "import kokoro_onnx,soundfile" 2>/dev/null || venv/bin/pip -q install kokoro-onnx==0.7.0 soundfile numpy
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s $f ] || (curl -sfL -o $f.part $U/$f && mv $f.part $f) & done; wait
ls -la $D
