"""MB-VIT03 · capa 1080×1920 (roteiro do fundador): SYLVAN PRIMORDIAL / 7 MANA. 6/8. DESTRÓI.; carta grande, brilho verde atrás,
selo LIBERADO 14/12, rodapé BINDER. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680). Uso: capa.py <trabalho> <saida.png>"""
import os, sys
from PIL import Image, ImageDraw
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import render as R
WK, OUTP = sys.argv[1], sys.argv[3]; W, H = 1080, 1920
img = R.FUNDOS[0].copy(); A = R.A; esc = 0.78; cw, ch = A.W * esc, A.H * esc
lay = A.camada(0.6, 1.0, None).resize((round(cw), round(ch)), Image.LANCZOS)
top = 470; img.alpha_composite(lay, (round((W - cw) / 2), round(top - A.M * esc)))
R.selo(img, 1.0, W / 2, top + A.ch * esc * 0.42, 0.9)
d = ImageDraw.Draw(img)
R.tc(d, (W / 2, 290), "SYLVAN PRIMORDIAL", R.F("Bangers", 112), R.BR, 8, "mm")
x = W / 2; ps = [("7 MANA. ", R.BR), ("6/8. ", R.BR), ("DESTRÓI.", R.VD)]; f = R.F("Bangers", 92)
x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2
for p, c in ps: R.tc(d, (x, 365), p, f, c, 7); x += d.textlength(p, font=f)
L = Image.open(f"{WK}/logo/lockup.png").convert("RGBA"); L = L.resize((260, round(L.height * 260 / L.width)), Image.LANCZOS)
img.alpha_composite(L, ((W - 260) // 2, 1665 - L.height))
img.convert("RGB").save(OUTP)
g = img.convert("RGB").crop((0, 240, 1080, 1680)).resize((540, 720)); g.save(OUTP.replace(".png", "_grelha.png"))
