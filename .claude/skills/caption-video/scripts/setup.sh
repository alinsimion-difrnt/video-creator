#!/usr/bin/env bash
# Instaleaza bibliotecile si descarca modelele de vorbire (~830 MB, o singura data).
set -u
M="${CAPTION_MODELS:-$HOME/.cache/caption-video}"; mkdir -p "$M"; cd "$M"
command -v ffmpeg >/dev/null || echo "LIPSESTE ffmpeg: instaleaza-l inainte de a continua."
pip install --break-system-packages -q numpy pillow opencv-python-headless onnxruntime sherpa-onnx 2>/dev/null \
  || pip install -q numpy pillow opencv-python-headless onnxruntime sherpa-onnx || exit 1
B=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
get(){ # nume fisier-de-verificat
  [ -e "$2" ] && return 0
  curl -fsSL --retry 2 -o "$1.part" "$B/$1" || { echo "NU S-A PUTUT DESCARCA $1"; rm -f "$1.part"; return 1; }
  case "$1" in *.tar.bz2) tar xjf "$1.part" && rm -f "$1.part";; *) mv "$1.part" "$1";; esac; }
ok=0
get silero_vad.onnx silero_vad.onnx || ok=1
get sherpa-onnx-whisper-turbo.tar.bz2 sherpa-onnx-whisper-turbo/turbo-tokens.txt || ok=1
get sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12.tar.bz2 \
    sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12/tokens.txt || ok=1
[ $ok = 0 ] && echo "GATA: $M" || echo "MODELE INCOMPLETE: vezi sectiunea 'Fara modele' din SKILL.md"
exit $ok
