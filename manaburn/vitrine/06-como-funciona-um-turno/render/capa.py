"""MB-VIT06 · capa 1080×1920: título, carta virada do quadro 0 e a promessa. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.png>"""
import os, sys
from PIL import Image, ImageDraw
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import render as R
WK, OUTP = sys.argv[1], sys.argv[3]; W, H = 1080, 1920
img = R.FUNDOS[0].copy(); R.carta(img, 0.0, "fire", W / 2, 1030, 600, rot=85, ka=1.0, sway=0); d = ImageDraw.Draw(img)
R.tc(d, (W / 2, 330), "MAGIC SEM MISTÉRIO", R.F("Bangers", 84), R.AM, 8, "mm")
R.tc(d, (W / 2, 462), "COMO FUNCIONA", R.F("Bangers", 150), R.BR, 10, "mm"); R.tc(d, (W / 2, 610), "UM TURNO?", R.F("Bangers", 170), R.BR, 10, "mm")
R.tc(d, (W / 2, 1420), "5 FASES EM 47 SEGUNDOS", R.F("Bangers", 96), R.AM, 8, "mm")
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1510)); R.credito(img, ["fire"], 1712)
img.convert("RGB").save(OUTP); g = img.convert("RGB").crop((0, 240, 1080, 1680)).resize((540, 720)); g.save(OUTP.replace(".png", "_grelha.png"))
