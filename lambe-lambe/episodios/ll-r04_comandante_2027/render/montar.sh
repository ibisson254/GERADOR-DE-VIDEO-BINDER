#!/bin/sh
# Uso: sh montar.sh <cartas> <saida> → <saida>/final.mp4 (6 s, mudo) e capa.jpg
set -e; H="$(cd "$(dirname "$0")" && pwd)"; python3 "$H/render.py" "$1" "$2"; python3 "$H/capa.py" "$1" "$2"
