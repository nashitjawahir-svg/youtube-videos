#!/bin/bash
# Natural narrator: voice model + speech checker. Usage: bash blocky/setup_voice.sh
set -e; B=https://github.com/k2-fsa/sherpa-onnx/releases/download; mkdir -p /opt/ytmaker/pocket; cd /opt/ytmaker/pocket
for x in tts-models/sherpa-onnx-pocket-tts-2026-01-26 asr-models/sherpa-onnx-whisper-base.en; do n=$(basename $x); [ -d $n ] || { curl -sSfL -o $n.tar.bz2 $B/$x.tar.bz2; tar xjf $n.tar.bz2; rm $n.tar.bz2; }; done
/opt/ytmaker/venv/bin/pip -q install sherpa-onnx praat-parselmouth scipy; ls
