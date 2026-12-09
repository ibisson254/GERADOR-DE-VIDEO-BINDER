"""MB-ESP06 · capa (pedido do fundador 09/12/2026): FRANK MILLER / 1957–2026, carta Fight to the Death central,
fundo preto alto contraste, selo COM KLAUS JANSON, rodapé MANA & BURN. Sem piada, sem GENIAL/EXAGERO."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 1080, 1920; WK = "/home/user/work"
BF = lambda s: ImageFont.truetype(f"{WK}/fonts/Bangers.ttf", s); GB = lambda s: ImageFont.truetype(f"{WK}/fonts/Geist-Bold.ttf", s)
AM = (255, 216, 74)
im = Image.new("RGBA", (W, H), (0, 0, 0, 255)); d = ImageDraw.Draw(im)
# luz dura atrás da carta (alto contraste)
g = Image.new("L", (W, H), 0); ImageDraw.Draw(g).ellipse((90, 420, 990, 1500), fill=120); g = g.filter(ImageFilter.GaussianBlur(120))
im.paste((70, 66, 60), (0, 0), g)
c = Image.open(f"{WK}/cards/fight_mar90.png").convert("RGBA"); cw = 740; c = c.resize((cw, int(cw * 1040 / 744)), Image.LANCZOS)
x, y = (W - cw) // 2, 480
sh = c.getchannel("A").point(lambda a: int(a * 0.85)).filter(ImageFilter.GaussianBlur(30)); im.paste((0, 0, 0), (x + 18, y + 26), sh)
im.alpha_composite(c, (x, y))
d = ImageDraw.Draw(im)
d.text((W / 2, 230), "FRANK MILLER", font=BF(168), fill=(255, 255, 255), anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((W / 2, 370), "1957 – 2026", font=GB(78), fill=AM, anchor="mm")
# selo COM KLAUS JANSON (canto inferior direito da carta)
s = Image.new("RGBA", (440, 120), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
ds.rounded_rectangle((0, 0, 439, 119), 18, fill=(200, 24, 30), outline=(255, 255, 255), width=6)
ds.text((220, 62), "COM KLAUS JANSON", font=BF(64), fill=(255, 255, 255), anchor="mm")
s = s.rotate(-5, Image.BICUBIC, expand=True); im.alpha_composite(s, (W - s.width - 40, y + c.height - 70))
d.rectangle((0, 1720, W, H), fill=(0, 0, 0))
d.text((W / 2, 1790), "MANA & BURN", font=BF(96), fill=(240, 232, 210), anchor="mm")
d.text((W / 2, 1868), "Arte da carta: Frank Miller & Klaus Janson · © Marvel · © Wizards of the Coast", font=GB(22), fill=(160, 160, 160), anchor="mm")
im.convert("RGB").save(f"{WK}/MB_ESP06_CAPA.png")
# grelha do perfil (recorte central 3:4)
g = im.convert("RGB").crop((0, (H - 1440) // 2, W, (H + 1440) // 2)); g.save(f"{WK}/MB_ESP06_CAPA_grelha.png")
print("ok")
