"""MB-ESP08 v3: a legenda da última fala do Burn por cima do fecho oficial do scanner, que fica inteiro (3,87 s). Só soma o texto enquanto ele fala.
Uso, na pasta do kit:  python3 fecho_legenda.py outro_binder_916.mp4 fecho_legenda.mp4   e depois juntar_fecho.py com o fecho_legenda.mp4"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist.ttf'); F = ImageFont.truetype('/tmp/Geist.ttf', 70)
PARTES = (('Senão eu ataco a ', '#FFFFFF'), ('SUA vó!', '#FFD84A')); Y = 1215
im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); tot = sum(d.textlength(t, font=F) for t, _ in PARTES); x = (1080 - tot) / 2
d.rectangle((34, Y - 66, 1046, Y + 66), fill=(30, 30, 34, 240))
for t, c in PARTES: d.text((x, Y), t, font=F, fill=c, anchor='lm'); x += d.textlength(t, font=F)
im.save('_leg_fecho.png')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', sys.argv[1], '-i', '_leg_fecho.png', '-filter_complex', "[0:v][1:v]overlay=enable='between(t,0.08,2.05)',format=yuv420p[v]",
                '-map', '[v]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-r', '30', sys.argv[2]], check=True)
