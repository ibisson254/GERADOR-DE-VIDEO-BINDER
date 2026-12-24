"""MB-EP44 · imagens do episódio, a partir dos PNG oficiais do Scryfall e de uma foto CC BY. O texto da carta nunca é redesenhado:
o destaque de uma habilidade é só o resto da caixa de texto escurecido (cane_h1, cane_h2, cane_h2b).
Uso, na pasta do kit:  python3 -I cartas_bengala.py   (lê cards/src/{cane,food,feldon}.png e doce.jpg, escreve cards/)"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
SRC, OUT = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist.ttf')
F = lambda s: ImageFont.truetype('/tmp/Geist.ttf', s)
C = {k: Image.open(SRC / f'{k}.png').convert('RGBA').resize((W, H), Image.LANCZOS) for k in ('cane', 'food', 'feldon')}
for k, c in C.items(): c.save(OUT / f'{k}.png')
TXT = (50, 646, 696, 952)                                            # caixa de texto da carta
def destaca(nome, *zonas):
    m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); d.rectangle(TXT, fill=165)
    for z in zonas: d.rounded_rectangle(z, 8, fill=0)
    esc = Image.new('RGBA', (W, H), (14, 12, 16, 255)); o = C['cane'].copy(); o.paste(Image.composite(esc, o, m).convert('RGB'), (0, 0), m.point(lambda v: 255 if v else 0))
    o.putalpha(C['cane'].getchannel('A')); o.save(OUT / f'{nome}.png')
destaca('cane_h1', (54, 656, 692, 756)); destaca('cane_h2', (54, 758, 692, 858)); destaca('cane_h2b', (484, 758, 632, 797))
foto = Image.open(SRC / 'doce.jpg').convert('RGB')                    # 982×1024 → recorte 744:1040, só o doce no copo
w = int(foto.height * W / H); x = 175; foto.crop((x, 0, x + w, foto.height)).resize((W, H), Image.LANCZOS).save(OUT / 'doce.png')
def tv(nome, forte):                                                  # pergunta A/B: a ficha e o doce, inteiros
    t = Image.new('RGB', (W, H), (16, 24, 36)); d = ImageDraw.Draw(t)
    for j, (k, l, s) in enumerate((('food', 'A', 'FICHA'), ('doce', 'B', 'DOCE'))):
        im = Image.open(OUT / f'{k}.png').convert('RGBA').resize((352, 492), Image.LANCZOS); x = 12 + j * 368
        if j == forte: d.rectangle((x - 8, 262, x + 360, 770), fill=(255, 255, 255))
        t.paste(im, (x, 270), im)
        d.text((x + 176, 150), l, font=F(190), fill='white', anchor='mm'); d.text((x + 176, 850), s, font=F(86), fill='white', anchor='mm')
    t.save(OUT / f'{nome}.png')
tv('tv_a', 0); tv('tv_b', 1)
