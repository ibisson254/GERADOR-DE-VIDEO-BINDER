set -e
cd /home/claude/w/kit; OUT=/home/claude/w/entrega; R=2026-12-26_0000_manaburn_vitrine-vito-primeiro-deck_v1; REP=/home/claude/repo
ffmpeg -y -loglevel error -framerate 30 -i frames/%05d.jpg -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -r 30 kit.mp4
python3 juntar_fecho.py kit.mp4 fecho_legenda.mp4 saida.mp4; cp saida.mp4 $OUT/MB_VIT05_vitrine-vito-primeiro-deck_v1_original.mp4
python3 -I $REP/comum/qc/qc_video.py saida.mp4 --frente manaburn 2>&1 | tail -8
ffmpeg -v error -y -i saida.mp4 -an -c:v libx264 -preset medium -b:v 1420k -passlogfile /tmp/pl -pass 1 -f null /dev/null
ffmpeg -v error -y -i saida.mp4 -c:v libx264 -preset medium -b:v 1420k -maxrate 3500k -bufsize 5000k -passlogfile /tmp/pl -pass 2 -pix_fmt yuv420p -c:a copy -movflags +faststart $OUT/$R.mp4
cp capa.jpg $OUT/${R}_capa.jpg; cp burn.mp3 $OUT/${R}_voz_burn.mp3; cp mana.mp3 $OUT/${R}_voz_mana.mp3; cp ../voz/B_2.mp3 $OUT/${R}_voz_burn_take-alternativo.mp3; cp ../voz/M_1.mp3 $OUT/${R}_voz_mana_take-alternativo.mp3
ffmpeg -v error -i $OUT/$R.mp4 -f null - && echo decodifica; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $OUT/$R.mp4
ffmpeg -hide_banner -i $OUT/$R.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -hide_banner -i $OUT/$R.mp4 -vf "blackdetect=d=0.3,freezedetect=n=0.0005:d=1.2" -af silencedetect=-45dB:d=0.6 -f null - 2>&1 | grep -E "black_start|freeze_|silence_" || echo "sem pretos, congelados nem silêncios"
ffmpeg -v error -y -i $OUT/$R.mp4 -vf "fps=1,scale=270:-1,tile=8x4:padding=6" -frames:v 1 $OUT/${R}_contact-sheet.jpg
ffmpeg -v error -y -i $OUT/$R.mp4 -vf "select='between(n,40,47)+between(n,546,552)+between(n,760,770)+between(n,804,809)',scale=200:-1,tile=11x3" -vsync 0 -frames:v 1 /tmp/trans.jpg
