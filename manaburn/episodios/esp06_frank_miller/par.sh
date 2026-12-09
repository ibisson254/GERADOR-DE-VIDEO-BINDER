#!/bin/sh
# render paralelo em 4 partes + concat
OUT=$1; N=$(python3 -c "import render_fm as r;print(int(round(r.TOTAL*r.FPS)))")
Q=$(( (N+3)/4 )); rm -f parts.txt
for k in 0 1 2 3; do python3 render_fm.py video part$k.mp4 $((k*Q)) $(((k+1)*Q)) > log$k.txt 2>&1 & echo "file 'part$k.mp4'" >> parts.txt; done; wait
ffmpeg -y -v error -f concat -safe 0 -i parts.txt -c copy $OUT && echo done $OUT
