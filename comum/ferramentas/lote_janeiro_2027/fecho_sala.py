"""Fecho do MB-ESP09: cópia do fecho oficial. A gravação real do scanner fica intacta; na fase da logo troca só a frase
«organize seus decks» por «organize sua coleção» e soma a assinatura Mana & Burn. Uso: python3 fecho_esp09.py entrada.mp4 saida.mp4"""
import subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist.ttf')
import glob
b = [x for x in glob.glob('node_modules/**/*angers*latin-400*.woff2', recursive=True) if 'ext' not in x][0]; f = TTFont(b); f.flavor = None; f.save('/tmp/Bangers.ttf')
G, B = ImageFont.truetype('/tmp/Geist.ttf', 36), ImageFont.truetype('/tmp/Bangers.ttf', 84)
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
X = np.frombuffer(r, np.uint8).reshape(-1, 1920, 1080, 3).copy()
def camada(txt, y, fonte, cor):
    m = Image.new('L', (1080, 1920)); ImageDraw.Draw(m).text((540, y), txt, font=fonte, fill=255, anchor='mm'); return np.asarray(m, np.float32)[..., None] / 255, np.array(cor, np.float32)
M1, C1 = camada('Escaneie suas cartas e organize sua coleção.', 1173, G, (244, 241, 232)); M2, C2 = camada('MANA & BURN', 560, B, (224, 180, 58))
n0 = None
for i in range(int(1.45 * 30), len(X)):
    a = min(1, max(0, (X[i, 1150:1198, 170:910].max() - 12) / 225.)); logo = min(1, max(0, (X[i, 1040:1100, 240:560].max() - 12) / 235.))
    if X[i, 300:900, 270:290].mean() > 14 or X[i, 1640:1720].max() > 60: continue            # ainda é o scanner
    n0 = n0 or i; q = X[i].astype(np.float32); q[1146:1203, 150:930] = q[1146:1203, 60:61]
    for M, C, k in ((M1, C1, a), (M2, C2, logo)): q = q * (1 - M * k) + C * M * k
    X[i] = np.clip(q, 0, 255)
M3, C3 = camada('Demonstração real do app, com outra carta', 118, ImageFont.truetype('/tmp/Geist.ttf', 38), (244, 241, 232))
for i in range(4, n0 or 0):
    k = min(1, (i - 3) / 5., ((n0 or 0) - i) / 5.); X[i] = np.clip(X[i].astype(np.float32) * (1 - M3 * k) + C3 * M3 * k, 0, 255)
print('logo a partir do quadro', n0, 'de', len(X))
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '10', '-pix_fmt', 'yuv420p', sys.argv[2]], stdin=subprocess.PIPE)
p.stdin.write(X.tobytes()); p.stdin.close(); p.wait()
