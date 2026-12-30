"""MB-VIT08 · capa 1080×1920: a carta e a palavra INICIATIVA. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080
img = R.FUNDOS[0].copy(); R.carta(img, 0.0, "knight", W / 2, 1140, 640, ka=1.0, sway=0); d = ImageDraw.Draw(img)
R.tc(d, (W / 2, 352), "INICIATIVA", R.F("Bangers", 262), R.AM, 13, "mm"); R.tc(d, (W / 2, 556), "BATE PRIMEIRO!", R.F("Bangers", 152), R.BR, 11, "mm")
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1590)); R.credito(img, ["knight"], 1742)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
