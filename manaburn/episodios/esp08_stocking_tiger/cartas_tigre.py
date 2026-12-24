"""MB-ESP08 · imagens do episódio. Cartas: PNG oficiais do Scryfall, sem alterar arte nem texto; o destaque é só o resto da caixa de texto escurecido.
O booster e a meia são desenho próprio, genérico, no traço da sala (não imitam embalagem oficial).
Uso, na pasta do kit:  python3 -I cartas_tigre.py   (lê cards/src/{tiger,golem}.png, escreve cards/)"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
SRC, OUT = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist.ttf')
F = lambda s: ImageFont.truetype('/tmp/Geist.ttf', s)
C = {k: Image.open(SRC / f'{k}.png').convert('RGBA').resize((W, H), Image.LANCZOS) for k in ('tiger', 'golem')}
for k, c in C.items(): c.save(OUT / f'{k}.png')
TXT = (62, 652, 680, 918)                                            # caixa de texto da carta
def destaca(nome, *zonas):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); d.rectangle(TXT, fill=165)
    for z in zonas: d.rounded_rectangle(z, 8, fill=0)
    o = C['tiger'].copy(); o.paste((14, 12, 16, 255), (0, 0), m); o.putalpha(C['tiger'].getchannel('A')); o.save(OUT / f'{nome}.png')
destaca('tiger_h1', (68, 676, 676, 750)); destaca('tiger_h2', (68, 752, 660, 860))
destaca('tiger_h2a', (472, 754, 594, 789), (68, 789, 193, 823)); destaca('tiger_h2b', (194, 789, 364, 823))
def tv(nome, forte):                                                  # pergunta A/B: as duas cartas, inteiras
    t = Image.new('RGB', (W, H), (16, 24, 36)); d = ImageDraw.Draw(t)
    for j, (k, l, s) in enumerate((('tiger', 'A', 'ATACA'), ('golem', 'B', 'BLOQUEIA'))):
        im = C[k].resize((352, 492), Image.LANCZOS); x = 12 + j * 368
        if j == forte: d.rectangle((x - 8, 262, x + 360, 770), fill=(255, 255, 255))
        t.paste(im, (x, 270), im)
        d.text((x + 176, 150), l, font=F(190), fill='white', anchor='mm'); d.text((x + 176, 850), s, font=F(72), fill='white', anchor='mm')
    t.save(OUT / f'{nome}.png')
tv('tv_a', 0); tv('tv_b', 1)
