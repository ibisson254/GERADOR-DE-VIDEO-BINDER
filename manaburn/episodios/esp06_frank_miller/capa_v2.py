"""MB-ESP06 v2 · capa: FRANK MILLER / 1957–2026, carta central, selo COM KLAUS JANSON, rodapé MANA & BURN; tudo dentro do recorte 3:4
da grelha (1080×1440 central, y 240–1680). Gera também o teste da grelha."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; WK = "/home/user/work"
BF = lambda s: ImageFont.truetype(f"{WK}/fonts/Bangers.ttf", s); GB = lambda s: ImageFont.truetype(f"{WK}/fonts/Geist-Bold.ttf", s)
AM = (255, 216, 74)
im = Image.new("RGBA", (W, H), (0, 0, 0, 255))
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((140, 520, 940, 1500), fill=130); im.paste((80, 74, 64), (0, 0), g.filter(ImageFilter.GaussianBlur(120)))
c = Image.open(f"{WK}/cards/fight_mar90.png").convert("RGBA"); cw = 600; c = c.resize((cw, int(cw * 1040 / 744)), Image.LANCZOS)
x, y = (W - cw) // 2, 560
sh = Image.new("L", c.size, 0); ImageDraw.Draw(sh).rounded_rectangle((0, 0, c.width, c.height), 30, fill=230)
im.paste((0, 0, 0), (x + 16, y + 24), sh.filter(ImageFilter.GaussianBlur(26))); im.alpha_composite(c, (x, y))
d = ImageDraw.Draw(im)
d.text((W / 2, 360), "FRANK MILLER", font=BF(158), fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((W / 2, 480), "1957 – 2026", font=GB(70), fill=AM, anchor="mm")
s = Image.new("RGBA", (430, 112), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
ds.rounded_rectangle((0, 0, 429, 111), 18, fill=(200, 24, 30), outline=(255, 255, 255), width=6)
ds.text((215, 58), "COM KLAUS JANSON", font=BF(62), fill=(255, 255, 255), anchor="mm")
s = s.rotate(-5, Image.BICUBIC, expand=True); im.alpha_composite(s, (W - s.width - 60, y + c.height - 150))
d.text((W / 2, 1600), "MANA & BURN", font=BF(92), fill=(240, 232, 210), anchor="mm")
d.text((W / 2, 1810), "Arte da carta: Frank Miller & Klaus Janson · © Marvel · © Wizards of the Coast", font=GB(22), fill=(150, 150, 150), anchor="mm")
im = im.convert("RGB"); im.save(f"{WK}/MB_ESP06_V2_CAPA.png")
gr = im.crop((0, 240, W, 1680)); gr.save(f"{WK}/MB_ESP06_V2_CAPA_grelha_3x4.png")
# teste da grelha: 3 miniaturas 3:4 lado a lado, como no perfil
t = Image.new("RGB", (3 * 360 + 8, 480), (255, 255, 255)); m = gr.resize((360, 480), Image.LANCZOS)
for i in range(3): t.paste(m if i == 1 else Image.new("RGB", (360, 480), (40, 40, 40)), (i * 364, 0))
t.save(f"{WK}/MB_ESP06_V2_CAPA_teste_grelha.png"); print("ok")
