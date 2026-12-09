"""Capa MB-EP32 (Blightsteel Colossus) (Paradoxo V3): paradoxo em duas linhas grandes, carta reconhecível, uma só cor de destaque (amarelo),
selo curto, rodapé MANA & BURN. Tudo legível no recorte 3:4 da grelha (y 240–1680). Uso: FONTES=… python3 capa.py"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; YEL = (255, 216, 74); INK = (18, 14, 12); WHITE = (250, 246, 236)
F = lambda s: ImageFont.truetype(os.path.join(os.environ.get("FONTES", "/home/claude/work/fonts"), "Bangers.ttf"), s)
im = Image.new("RGBA", (W, H), INK + (255,))
c = Image.open("blightsteel_colossus.png").convert("RGBA"); c = c.resize((W, int(c.height * W / c.width)), Image.LANCZOS)
im.alpha_composite(c, (0, 200))
g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
for y in range(860, H): gd.line((0, y, W, y), fill=INK + (int(242 * min(1, (y - 860) / 170)),))
im.alpha_composite(g); d = ImageDraw.Draw(im)
def txt(xy, s, size, fill, stroke=12, anchor="mm"): d.text(xy, s, font=F(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=INK)
txt((W / 2, 1150), "40 DE VIDA.", 205, WHITE, stroke=14)
gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(gl).text((W / 2, 1385), "E MORTO?", font=F(250), fill=YEL + (170,), anchor="mm")
im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(26))); d = ImageDraw.Draw(im)
txt((W / 2, 1385), "E MORTO?", 250, YEL, stroke=14)
d.rounded_rectangle((640, 300, 1010, 392), 16, fill=INK + (235,), outline=YEL, width=5)
txt((825, 347), "11 VENENO", 66, YEL, stroke=0)
d.rectangle((0, 1572, W, H), fill=INK); d.line((0, 1572, W, 1572), fill=YEL, width=6)
txt((60, 1619), "MANA & BURN · EP. 32", 62, YEL, stroke=0, anchor="lm"); txt((W - 60, 1619), "PARADOXO", 62, WHITE, stroke=0, anchor="rm")
os.makedirs("out", exist_ok=True)
im.convert("RGB").save("out/MB_EP32_CAPA.png"); g3 = im.convert("RGB").crop((0, 240, W, 1680)); g3.save("out/MB_EP32_CAPA_grelha.png")
g3.resize((270, 360), Image.LANCZOS).save("out/MB_EP32_CAPA_grelha_miniatura.png"); print("ok")
