"""MB-EP39 · imagens do episódio, só a partir dos PNG oficiais do Scryfall (terrenos básicos de Foundations, arte de Rebecca Guay):
carta inteira, símbolo de mana recortado do próprio terreno (disco) e tela da TV com esse símbolo grande. Nada é redesenhado.
Uso, na pasta do kit:  python3 -I cartas_cor.py   (lê cards/src/, escreve cards/)"""
import pathlib
from PIL import Image, ImageDraw, ImageFilter
SRC, OUT = pathlib.Path('cards/src'), pathlib.Path('cards')
C = {'azul': 'island_275', 'vermelho': 'mountain_279', 'verde': 'forest_280', 'preto': 'swamp_277', 'branco': 'plains_272'}
W, H = 744, 1040
for k, f in C.items():
    c = Image.open(SRC / f'{f}.png').convert('RGBA').resize((W, H), Image.LANCZOS); c.save(OUT / f'{k}.png')
    cx, cy, r = 372, 804, 140                                  # centro do símbolo na caixa de texto
    d = c.crop((cx - r, cy - r, cx + r, cy + r)).resize((840, 840), Image.LANCZOS)
    m = Image.new('L', (1680, 1680), 0); ImageDraw.Draw(m).ellipse((8, 8, 1672, 1672), fill=255); m = m.resize((840, 840), Image.LANCZOS)
    disco = Image.new('RGBA', (840, 840), (0, 0, 0, 0)); disco.paste(d, (0, 0), m)
    ImageDraw.Draw(disco).ellipse((6, 6, 834, 834), outline=(20, 16, 14, 255), width=14)
    disco.resize((400, 400), Image.LANCZOS).save(OUT / f'simb_{k}.png')
    arte = c.crop((56, 118, 688, 576)); s = H / arte.height    # fundo: a arte da mesma carta, desfocada e escura
    t = arte.resize((int(arte.width * s), H), Image.LANCZOS); x = (t.width - W) // 2
    t = t.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(9)).convert('RGB').point(lambda v: int(v * .5)).convert('RGBA')
    g = disco.resize((660, 660), Image.LANCZOS); t.alpha_composite(g, ((W - 660) // 2, (H - 660) // 2)); t.save(OUT / f'tv_{k}.png')
# roda de cores oficial, no sentido do relógio: branco, azul, preto, vermelho, verde
t = Image.new('RGBA', (W, H), (12, 18, 30, 255))
for k, (x, y) in zip(('branco', 'azul', 'preto', 'vermelho', 'verde'), [(372, 190), (600, 420), (515, 740), (229, 740), (144, 420)]):
    t.alpha_composite(Image.open(OUT / f'simb_{k}.png').resize((250, 250), Image.LANCZOS), (x - 125, y - 60))
t.save(OUT / 'tv_todas.png')
