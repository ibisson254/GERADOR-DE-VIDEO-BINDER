"""MB-VIT15 · capa 1080×1920: Lembas e «O CUSTO TAMBÉM DISPARA?», na composição da capa da MB-VIT14. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080
img = R.FUNDOS[0].copy(); R.carta(img, 0.0, "lembas", W / 2, 1078, 540, ka=1.0, sway=0); d = ImageDraw.Draw(img)
R.linha(d, 378, [("O CUSTO TAMBÉM", R.BR)], 170, 960, 11); R.linha(d, 560, [("DISPARA?", R.AM)], 260, 1000, 13)
R.carimbo(img, 1, 0, 1030, [("SACRIFICADO!", R.VM)], R.VM, 92)
R.caixa(img, 1492, [("CUSTO ", R.BR), ("»", R.AM), (" GATILHO ", R.BR), ("»", R.AM), (" PILHA", R.BR)], R.AM, 1, 84, 100, 130, 950)
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1686)); R.credito(img, "lembas", 1838)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
