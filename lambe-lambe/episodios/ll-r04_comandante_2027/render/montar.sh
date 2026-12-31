#!/bin/sh
# Uso: sh montar.sh <cartas> <saida> → video final em <saida>/final.mp4 (−14 LUFS, pico ≤ −1 dBTP)
set -e; H="$(cd "$(dirname "$0")" && pwd)"; python3 "$H/render.py" "$1" "$2"; python3 "$H/capa.py" "$1" "$2"; cd "$2"
G=$(ffmpeg -hide_banner -i batida.wav -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2} END{printf "%.2f", -14-v}')
ffmpeg -y -v error -i batida.wav -af "volume=${G}dB,volume=1.1dB,aresample=192000,alimiter=limit=0.62:attack=2:release=40:level=false,aresample=48000" bat14.wav
ffmpeg -y -v error -f concat -safe 0 -i l.txt -i bat14.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart final.mp4
