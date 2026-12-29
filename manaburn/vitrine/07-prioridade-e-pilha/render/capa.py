"""MB-VIT07 · capa 1080×1920: a pergunta e a pilha de quatro cartas, com a última a entrar em cima. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680).
Uso: capa.py <trabalho> <saida.jpg>"""
import os, sys
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from PIL import ImageDraw
import render as R
OUTP = sys.argv[3]; W = 1080; DY = 742 - R.Y4
img = R.FUNDOS[0].copy(); R.cartas(img, 0.0, [(k, dict(R.slot(i, DY), cx=705), 1, 1.0) for i, k in enumerate(R.ORD)], 1.0)
for i, k in enumerate(R.ORD): R.etiqueta(img, k, i, 1, DY)
d = ImageDraw.Draw(img); R.tc(d, (W / 2, 318), "QUEM RESOLVE", R.F("Bangers", 168), R.BR, 11, "mm"); R.tc(d, (W / 2, 468), "PRIMEIRO?", R.F("Bangers", 168), R.AM, 11, "mm")
y0 = R.Y4 + DY; d.text((210, y0 - 62), "ÚLTIMA A ENTRAR", font=R.F("Geist-Bold", 34), fill=R.AM, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0)); d.text((210, y0 + 3 * R.PASSO + 158), "PRIMEIRA A ENTRAR", font=R.F("Geist-Bold", 34), fill=R.CZ, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
L = R.LOCK; img.alpha_composite(L, ((W - L.width) // 2, 1530)); R.credito(img, R.ORD, 1700)
im = img.convert("RGB"); im.save(OUTP, quality=95, subsampling=0); im.crop((0, 240, 1080, 1680)).resize((540, 720)).save(os.path.join(sys.argv[1], "capa_grelha.png"))
