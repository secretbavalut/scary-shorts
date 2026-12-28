#!/bin/bash
# One-time setup in a fresh workspace: fonts, python packages, voice + speech-check models (~500 MB, from GitHub releases).
set -e
K=$(cd "$(dirname "$0")" && pwd); M=${MODELS:-$HOME/shorts-models}; mkdir -p "$M" ~/.fonts
cp "$K"/../fonts/*.ttf ~/.fonts/ && fc-cache -f
pip install -q --break-system-packages cairocffi opencv-python-headless scipy kokoro-onnx soundfile sherpa-onnx 2>&1 | grep -i error || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$M/$f" ] || { curl -sSL --fail --retry 3 -o "$M/$f.part" $B/$f && mv "$M/$f.part" "$M/$f"; }; done
[ -d "$M/sherpa-onnx-whisper-base.en" ] || curl -sSL --fail --retry 3 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 | tar xj -C "$M"
[ -d "$M/sherpa-onnx-zipformer-small-en-2023-06-26" ] || curl -sSL --fail --retry 3 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-zipformer-small-en-2023-06-26.tar.bz2 | tar xj -C "$M"
echo setup ok
