"""MB-VIT15 · capa 1080×1920 do Reel: a pilha inclinada (Lembas por cima da Fanatical Offering) e «O CUSTO TAMBÉM DISPARA?». Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho reel> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080; R.YS = (1264, 964)
img = R.FUNDOS[0].copy(); R.cartas(img, 0.0, [("offering", R.slot(0), 1, 1.2), ("lembas", R.slot(1), 1, 1.4)]); R.rot_(img, 0, 1); R.rot_(img, 1, 1); d = ImageDraw.Draw(img)
R.linha(d, 378, [("O CUSTO TAMBÉM", R.BR)], 170, 960, 11); R.linha(d, 560, [("DISPARA?", R.AM)], 250, 960, 13)
R.caixa(img, 1540, [("QUEM ", R.BR), ("RESOLVE PRIMEIRO?", R.AM)], R.AM, 1, 92, 112, 110, 970)
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1690)); R.cred2(img, 1826)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
