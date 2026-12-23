"""MB-EP43: telas da TV SAL (744x1040): obituário, cartas por revelar, dano na pilha hoje, logótipo oficial de Star Wars (cards/starwars_logo.png, do fundador) e o título da série. Desenho simples, sem geração de imagem.
Uso, na pasta do kit:  python3 telas_regras.py"""
import os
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
for y in (290, 475, 660, 845):
    d.rectangle((40, y, W - 40, y + 160), fill=(34, 48, 66)); d.text((95, y + 80), '†', font=F(110), fill='white', anchor='mm')
    d.rectangle((160, y + 42, 460, y + 118), fill=(10, 14, 20)); d.rectangle((490, y + 42, 680, y + 118), fill=(10, 14, 20))
im.save('cards/tv_obito.png')
im, d = fundo(); caixa(d, 90, 230, 'UM DE CADA LADO?', 66)
for x in (34, 386):
    d.rounded_rectangle((x, 330, x + 324, 782), 20, fill=(22, 27, 36), outline=(141, 151, 166), width=10); d.text((x + 162, 556), '?', font=F(290), fill=CLARO, anchor='mm')
im.save('cards/tv_vazias.png')
im, d = fundo(); caixa(d, 30, 210, '', 60)
d.text((W / 2, 74), 'HOJE', font=F(62), fill=(98, 216, 126), anchor='mm'); d.text((W / 2, 152), 'SAIU, NÃO BATE', font=F(82), fill='white', anchor='mm')
c = Image.open('cards/mogg.png').convert('RGBA'); c = c.resize((560, int(560 * c.height / c.width)), Image.LANCZOS); im.paste(c, ((W - 560) // 2, 234), c); im.save('cards/tv_pilha.png')
LOGO = 'cards/starwars_logo.png'
if not os.path.exists(LOGO):   # moldura só para prévia; o montar_ab.py recusa montar sem o ficheiro
    LOGO = 'cards/logo_em_falta.png'; m = Image.new('RGBA', (892, 134), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.rectangle((3, 3, 888, 130), outline=(255, 90, 78, 255), width=6); d.text((446, 67), 'LOGO EM FALTA', font=F(76), fill=(255, 90, 78, 255), anchor='mm'); m.save(LOGO)
# ecrã preto, igual ao fundo do ficheiro enviado
im = Image.new('RGBA', (W, H), (0, 0, 0, 255)); lg = Image.open(LOGO).convert('RGBA'); k = min(700 / lg.width, 800 / lg.height)
lg = lg.resize((round(lg.width * k), round(lg.height * k)), Image.LANCZOS); im.alpha_composite(lg, ((W - lg.width) // 2, (H - lg.height) // 2)); im.convert('RGB').save('cards/tv_starwars.png')
for nome, burn in (('tv_titulo', 1), ('tv_mana', 0)):
    im, d = fundo(); d.text((W / 2, 250), 'MANA', font=F(300, 'Bangers'), fill=(242, 235, 218), anchor='mm')
    if burn: d.text((W / 2, 470), '&', font=F(180, 'Bangers'), fill=(242, 235, 218), anchor='mm'); d.text((W / 2, 690), 'BURN', font=F(300, 'Bangers'), fill=(242, 235, 218), anchor='mm')
    im = im.convert('RGBA'); lg = Image.open('logo/logo_mark.png').convert('RGBA'); lg = lg.crop(lg.getbbox()); k = 100 / max(lg.size)
    im.alpha_composite(lg.resize((int(lg.width * k), int(lg.height * k)), Image.LANCZOS), (210, 890)); ImageDraw.Draw(im).text((330, 940), 'BINDER', font=F(62), fill='white', anchor='lm'); im.convert('RGB').save(f'cards/{nome}.png')
