"""Texto da última fala por cima do fecho oficial do scanner, que fica inteiro (3,87 s): só soma texto, nunca altera a gravação.
Uso, na pasta do kit:  python3 fecho_legenda.py outro_binder_916.mp4 fecho_legenda.mp4 FIM 'texto *destaque*|segunda linha' [Y]"""
import subprocess, sys, re
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist.ttf'); F = ImageFont.truetype('/tmp/Geist.ttf', 58)
ent, sai, FIM, txt = sys.argv[1:5]; Y = int(sys.argv[5]) if len(sys.argv) > 5 else 1215; LIN = txt.split('|')
im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rectangle((34, Y - 24, 1046, Y + 74 * len(LIN) + 16), fill=(30, 30, 34, 240))
for n, l in enumerate(LIN):
    P = [(p.strip('*'), '#FFD84A' if p.startswith('*') else '#FFFFFF') for p in re.findall(r'\*[^*]+\*|[^*]+', l)]
    x = (1080 - sum(d.textlength(t, font=F) for t, _ in P)) / 2
    for t, c in P: d.text((x, Y + 33 + 74 * n), t, font=F, fill=c, anchor='lm'); x += d.textlength(t, font=F)
im.save('_leg_fecho.png')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', ent, '-i', '_leg_fecho.png', '-filter_complex', f"[0:v][1:v]overlay=enable='between(t,0.08,{FIM})',format=yuv420p[v]",
                '-map', '[v]', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-r', '30', sai], check=True)
