"""MB-EP42: telas da TV SAL (744x1040): caixas de deck (1, 2 e 3) e o logótipo do BINDER na fala 14. Desenho simples, sem geração de imagem.
Uso, na pasta do kit:  python3 telas_promessas.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
W, H = 744, 1040; TRACO = (5, 10, 16)
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist-Bold.ttf')
F = lambda s: ImageFont.truetype('/tmp/Geist-Bold.ttf', s)


def fundo():
    im = Image.new('RGB', (W, H), (22, 32, 46)); d = ImageDraw.Draw(im)
    d.ellipse((-60, 120, W + 60, H - 60), fill=(44, 62, 84)); im = im.filter(ImageFilter.GaussianBlur(70)); d = ImageDraw.Draw(im)
    for y in range(0, H, 8): d.line((0, y, W, y), fill=(18, 26, 38), width=2)
    return im


def deck(im, x, y, w, cor, rotulo):
    """caixa de deck: corpo, tampa, lado em perspetiva e etiqueta cinza"""
    d = ImageDraw.Draw(im); h = int(w * 1.32); p = int(w * .2); t = int(h * .27)
    esc = lambda k: tuple(int(c * k) for c in cor)
    d.polygon([(x + w, y), (x + w + p, y - p // 2), (x + w + p, y + h - p // 2), (x + w, y + h)], fill=esc(.55), outline=TRACO, width=7)
    d.polygon([(x, y), (x + p, y - p // 2), (x + w + p, y - p // 2), (x + w, y)], fill=esc(1.25) if max(cor) < 200 else cor, outline=TRACO, width=7)
    d.rectangle((x, y, x + w, y + h), fill=cor, outline=TRACO, width=7)
    d.rectangle((x, y, x + w, y + t), fill=esc(.82), outline=TRACO, width=7)
    d.ellipse((x + w / 2 - w * .09, y + t - w * .09, x + w / 2 + w * .09, y + t + w * .09), fill=(216, 210, 192), outline=TRACO, width=6)
    linhas = rotulo.split('\n'); s = int(w * .21)
    while max(d.textlength(l, font=F(s)) for l in linhas) > w * .86: s -= 1
    yy = y + t + (h - t) * .56 - (len(linhas) - 1) * s * .6
    d.rectangle((x + w * .04, yy - s * .85, x + w * .96, yy + (len(linhas) - 1) * s * 1.2 + s * .85), fill=(58, 58, 62))
    for l in linhas: d.text((x + w / 2, yy), l, font=F(s), fill='white', anchor='mm'); yy += s * 1.2


AZUL, VERDE, VERM = (52, 104, 158), (52, 122, 84), (158, 62, 54)
im = fundo(); deck(im, 170, 290, 350, AZUL, 'DECK'); im.save('cards/tv_deck1.png')
im = fundo(); deck(im, 40, 340, 285, AZUL, 'DECK'); deck(im, 392, 340, 285, VERDE, 'RESERVA'); im.save('cards/tv_deck2.png')
im = fundo(); deck(im, 60, 130, 260, AZUL, 'DECK'); deck(im, 400, 130, 260, VERDE, 'RESERVA'); deck(im, 222, 590, 270, VERM, 'RESERVA\nDA RESERVA'); im.save('cards/tv_deck3.png')
im = fundo().convert('RGBA'); lg = Image.open('logo/logo_mark.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); k = 470 / max(lg.size)
lg = lg.resize((int(lg.width * k), int(lg.height * k)), Image.LANCZOS); im.alpha_composite(lg, ((W - lg.width) // 2, 200))
d = ImageDraw.Draw(im); d.text((W / 2, 810), 'BINDER', font=F(150), fill='white', anchor='mm'); im.convert('RGB').save('cards/tv_logo.png')
# fala 1, «eu já sei o dia»: folha de calendário com interrogação (sem número: a data só aparece na fala 11)
im = fundo(); d = ImageDraw.Draw(im)
d.rounded_rectangle((90, 190, W - 90, 850), 34, fill=(216, 210, 192), outline=TRACO, width=9); d.rounded_rectangle((90, 190, W - 90, 350), 34, fill=(200, 66, 56), outline=TRACO, width=9)
for x in (230, W - 230): d.rounded_rectangle((x - 16, 140, x + 16, 240), 14, fill=(154, 163, 178), outline=TRACO, width=6)
d.text((W / 2, 280), 'O DIA', font=F(96), fill='white', anchor='mm'); d.text((W / 2, 610), '?', font=F(430), fill=(58, 58, 62), anchor='mm'); im.save('cards/tv_dia.png')
