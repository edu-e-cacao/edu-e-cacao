#!/bin/bash
# Prepara a maquina do zero. Uso: bash instala.sh   (rode da pasta ferramenta)
set -e
A=$(cd "$(dirname "$0")"; pwd); mkdir -p /home/claude /root/.fonts
cp "$A"/*.ttf /root/.fonts/; fc-cache -f >/dev/null 2>&1 || true
for d in ep1 ep2 ser; do mkdir -p /home/claude/$d; cp -r "$A/$d/." /home/claude/$d/; done
mkdir -p /home/claude/ep1/{dl,aud,cast} /home/claude/ser/{out,fin,eps}
pip install --break-system-packages -q numpy scipy opencv-python-headless cairocffi soundfile librosa pyworld praat-parselmouth sherpa-onnx scikit-image 2>&1 | tail -1
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
python3 - <<'P'
import cv2,glob,os
for d in('ep1/parts','ep1/r3d','ser/set'):
  for f in glob.glob(f'/home/claude/{d}/*.webp'):cv2.imwrite(f[:-5]+'.png',cv2.imread(f,cv2.IMREAD_UNCHANGED),[cv2.IMWRITE_PNG_COMPRESSION,1]);os.remove(f)
P
cd /home/claude/ep1/dl
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
for q in tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8; do n=$(basename $q); [ -d $n ] || { curl -sL $G/$q.tar.bz2 | tar xj; }; done
cd /home/claude/ep2; gcc -O3 -march=native -ffast-math -shared -fPIC -o ras.so ras.c -lm
cd /home/claude/ser; [ -f out/bed0.npy ] || python3 beds.py >/dev/null 2>&1
echo INSTALADO
