"""MB-VIT13 · capa 1080×1920: Viscera Seer e «HABILIDADE ATIVADA». Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080
img = R.FUNDOS[0].copy(); R.carta(img, 0.0, "seer", W / 2, 1032, 560, ka=1.0, sway=0, marca=R.regra(9.0, seta=8.0, custo=8.0, efeito=8.0)); d = ImageDraw.Draw(img)
R.linha(d, 330, [("HABILIDADE", R.BR)], 170, 1000, 11); R.linha(d, 510, [("ATIVADA?", R.AM)], 250, 1000, 13)
R.caixa(img, 1446, [("VOCÊ ATIVA. ", R.BR), ("VOCÊ PAGA.", R.AM)], R.AM, 1, 80, 100, 130, 950)
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1566)); R.credito(img, "seer", 1712)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
