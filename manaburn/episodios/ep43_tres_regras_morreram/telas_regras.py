"""MB-EP43: telas da TV SAL (744x1040): obituário, cartas por revelar, dano no segundo bloqueador e o título da série. Desenho simples, sem geração de imagem.
Uso, na pasta do kit:  python3 telas_regras.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
W, H = 744, 1040; VERM = (255, 90, 78); CINZA = (58, 58, 62); CLARO = (201, 207, 216)
for nome, orig in (('Geist', 'node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'), ('Bangers', 'node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2')):
    f = TTFont(orig); f.flavor = None; f.save(f'/tmp/{nome}.ttf')
F = lambda s, n='Geist': ImageFont.truetype(f'/tmp/{n}.ttf', s)


def fundo():
    im = Image.new('RGB', (W, H), (22, 32, 46)); d = ImageDraw.Draw(im)
    d.ellipse((-60, 120, W + 60, H - 60), fill=(44, 62, 84)); im = im.filter(ImageFilter.GaussianBlur(70)); d = ImageDraw.Draw(im)
    for y in range(0, H, 8): d.line((0, y, W, y), fill=(18, 26, 38), width=2)
    return im, d


def caixa(d, y0, y1, t, s, cor='white'):
    d.rectangle((24, y0, W - 24, y1), fill=CINZA); d.text((W / 2, (y0 + y1) / 2), t, font=F(s), fill=cor, anchor='mm')


im, d = fundo(); caixa(d, 90, 250, 'OBITUÁRIO', 112)
for y in (340, 560, 780):
    d.rectangle((40, y, W - 40, y + 160), fill=(34, 48, 66)); d.text((95, y + 80), '†', font=F(110), fill='white', anchor='mm')
    d.rectangle((160, y + 42, 460, y + 118), fill=(10, 14, 20)); d.rectangle((490, y + 42, 680, y + 118), fill=(10, 14, 20))
im.save('cards/tv_obito.png')
im, d = fundo(); caixa(d, 90, 230, 'UM DE CADA LADO?', 76)
for x in (34, 386):
    d.rounded_rectangle((x, 330, x + 324, 782), 20, fill=(22, 27, 36), outline=(141, 151, 166), width=10); d.text((x + 162, 556), '?', font=F(290), fill=CLARO, anchor='mm')
im.save('cards/tv_vazias.png')
for nome, a, b in (('tv_dano_a', '4', '2'), ('tv_dano_b', '0', '6')):
    im, d = fundo(); caixa(d, 60, 200, 'ANTES' if a == '4' else 'HOJE', 104)
    for y, r, n in ((260, '1º BLOQUEADOR', a), (640, '2º BLOQUEADOR', b)):
        d.rectangle((24, y, W - 24, y + 340), fill=(34, 48, 66)); d.text((W / 2, y + 56), r, font=F(66), fill=CLARO, anchor='mm')
        d.text((W / 2, y + 212), n, font=F(250), fill=VERM if n != '0' else (125, 135, 150), anchor='mm')
    im.save(f'cards/{nome}.png')
for nome, burn in (('tv_titulo', 1), ('tv_mana', 0)):
    im, d = fundo(); d.text((W / 2, 250), 'MANA', font=F(300, 'Bangers'), fill=(242, 235, 218), anchor='mm')
    if burn: d.text((W / 2, 470), '&', font=F(180, 'Bangers'), fill=(242, 235, 218), anchor='mm'); d.text((W / 2, 690), 'BURN', font=F(300, 'Bangers'), fill=(242, 235, 218), anchor='mm')
    im = im.convert('RGBA'); lg = Image.open('logo/logo_mark.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); k = 100 / max(lg.size)
    im.alpha_composite(lg.resize((int(lg.width * k), int(lg.height * k)), Image.LANCZOS), (210, 890)); ImageDraw.Draw(im).text((330, 940), 'BINDER', font=F(62), fill='white', anchor='lm'); im.convert('RGB').save(f'cards/{nome}.png')
