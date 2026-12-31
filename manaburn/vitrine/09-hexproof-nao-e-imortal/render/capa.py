"""MB-VIT09 · capa 1080×1920: a carta com o escudo e «HEXPROOF NÃO É IMORTAL!». Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080
img = R.FUNDOS[0].copy(); R.escudo(img, 0.0, 1.0, 0.0, cy=1095, r=474); R.carta(img, 0.0, "bogle", W / 2, 1115, 590, ka=1.0, sway=0); d = ImageDraw.Draw(img)
R.tc(d, (W / 2, 356), "HEXPROOF", R.F("Bangers", 268), R.BR, 13, "mm"); R.tc(d, (W / 2, 566), "NÃO É IMORTAL!", R.F("Bangers", 170), R.AM, 11, "mm")
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1604)); R.credito(img, ["bogle"], 1762)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
