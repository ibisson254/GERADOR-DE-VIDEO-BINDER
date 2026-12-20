"""MB-VIT04 · capa 1080×1920: «QUAL É A SUA COR?» sobre as cinco cartas do episódio (3 em cima, 2 em baixo, inteiras, sem nada por cima),
rodapé BINDER. Tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680). Uso: capa.py <trabalho> <saida.png>"""
import os, sys
from PIL import Image, ImageDraw
sys.argv = [sys.argv[0], sys.argv[1], "still"] + sys.argv[2:]
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import render as R
WK, OUTP = sys.argv[1], sys.argv[3]; W, H = 1080, 1920
img = R.FUNDOS[0].copy(); d = ImageDraw.Draw(img)
cw = 312; ch = round(cw * 1040 / 745); x3 = [(W - 3 * cw - 2 * 28) // 2 + i * (cw + 28) for i in range(3)]; x2 = [W // 2 - cw - 14, W // 2 + 14]
pos = [(x3[0], 500), (x3[1], 500), (x3[2], 500), (x2[0], 500 + ch + 28), (x2[1], 500 + ch + 28)]
for k, (x, y) in zip(["bolt", "counter", "ritual", "akroma", "birds"], pos):
    c = Image.open(f"{WK}/cards/{k}.png").convert("RGBA").resize((cw, ch), Image.LANCZOS)
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 15, fill=255); c.putalpha(m)
    glow = Image.new("RGBA", (cw + 40, ch + 40), R.CARTAS[k]["flash"] + (0,)); ImageDraw.Draw(glow).rounded_rectangle((8, 8, cw + 32, ch + 32), 24, fill=R.CARTAS[k]["flash"] + (90,))
    img.alpha_composite(glow, (x - 20, y - 20)); img.alpha_composite(c, (x, y))
R.tc(d, (W / 2, 330), "QUAL É A SUA", R.F("Bangers", 112), R.BR, 8, "mm")
R.tc(d, (W / 2, 438), "COR?", R.F("Bangers", 140), R.AM, 9, "mm")
L = Image.open(f"{WK}/logo/lockup.png").convert("RGBA"); L = L.resize((200, round(L.height * 200 / L.width)), Image.LANCZOS)
img.alpha_composite(L, ((W - 200) // 2, 1668 - L.height))
img.convert("RGB").save(OUTP)
g = img.convert("RGB").crop((0, 240, 1080, 1680)).resize((540, 720)); g.save(OUTP.replace(".png", "_grelha.png"))
