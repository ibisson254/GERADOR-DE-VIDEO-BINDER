"""MB-VIT15 · capa 1080×1920 da versão Korvold: Korvold por cima de Harrow na pilha e «QUEM RESOLVE PRIMEIRO?». O que importa fica dentro do recorte 3:4 (y 240–1680).
Uso: capa_korvold.py <trabalho korvold> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080; R.YS = (1264, 964)
img = R.FUNDOS[0].copy(); R.cartas(img, 0.0, [("harrow", R.slot(0), 1, 1.3), ("korvold", R.slot(1), 1, 1.5)]); R.rot_(img, 0, 1, "A"); R.rot_(img, 1, 1, "B"); d = ImageDraw.Draw(img)
R.linha(d, 378, [("QUEM RESOLVE", R.BR)], 170, 960, 11); R.linha(d, 560, [("PRIMEIRO?", R.AM)], 250, 960, 13)
R.caixa(img, 1540, [("O CUSTO ", R.BR), ("TAMBÉM DISPARA!", R.AM)], R.AM, 1, 92, 112, 110, 970)
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1690)); R.credN(img, ["harrow", "korvold"], 1826)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
