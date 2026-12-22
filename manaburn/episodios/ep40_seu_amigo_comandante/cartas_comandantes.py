"""MB-EP40 · imagens do episódio, só a partir dos PNG oficiais do Scryfall. Nada é redesenhado: a carta sai inteira (cantos sobre fundo escuro na TV);
símbolos de mana = recorte dos terrenos de Foundations (como no MB-EP39); rostos da coluna da TV = recorte redondo da arte da própria carta.
Uso, na pasta do kit:  python3 -I cartas_comandantes.py   (lê cards/src/, escreve cards/)"""
import pathlib
from PIL import Image, ImageDraw
SRC, OUT = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
def disco(im, cx, cy, r, tam, traco):
    d = im.crop((cx - r, cy - r, cx + r, cy + r)).resize((840, 840), Image.LANCZOS)
    m = Image.new('L', (1680, 1680), 0); ImageDraw.Draw(m).ellipse((8, 8, 1672, 1672), fill=255); m = m.resize((840, 840), Image.LANCZOS)
    o = Image.new('RGBA', (840, 840), (0, 0, 0, 0)); o.paste(d, (0, 0), m)
    ImageDraw.Draw(o).ellipse((6, 6, 834, 834), outline=traco, width=14); return o.resize((tam, tam), Image.LANCZOS)
for k, f in {'azul': 'island_275', 'vermelho': 'mountain_279', 'verde': 'forest_280', 'preto': 'swamp_277', 'branco': 'plains_272'}.items():
    disco(Image.open(SRC / f'{f}.png').convert('RGBA').resize((W, H), Image.LANCZOS), 372, 804, 140, 400, (20, 16, 14, 255)).save(OUT / f'simb_{k}.png')
C = {'yshtola': ('y_shtola_night_s_blessed_7', 388, 196, 80), 'edgar': ('edgar_markov_36', 382, 200, 80),
     'urdragon': ('the_ur_dragon_48', 288, 206, 88), 'atraxa': ('atraxa_praetors_voice_28', 342, 196, 74)}
for k, (f, x, y, r) in C.items():
    c = Image.open(SRC / f'{f}.png').convert('RGBA').resize((W, H), Image.LANCZOS); c.save(OUT / f'{k}.png')
    t = Image.new('RGBA', (W, H), (8, 12, 20, 255)); t.alpha_composite(c); t.save(OUT / f'tv_{k}.png')
    disco(c, x, y, r, 300, (233, 225, 200, 255)).save(OUT / f'rosto_{k}.png')
t = Image.new('RGBA', (W, H), (8, 12, 20, 255))                       # fim: as quatro cartas inteiras, 2 × 2
for k, (x, y) in zip(C, [(8, 8), (376, 8), (8, 524), (376, 524)]): t.alpha_composite(Image.open(OUT / f'{k}.png').resize((360, 503), Image.LANCZOS), (x, y))
t.save(OUT / 'tv_quatro.png')
t = Image.new('RGBA', (W, H), (12, 18, 30, 255))                    # abertura: roda dos cinco símbolos, sem carta
for k, (x, y) in zip(('branco', 'azul', 'preto', 'vermelho', 'verde'), [(372, 190), (600, 420), (515, 740), (229, 740), (144, 420)]):
    t.alpha_composite(Image.open(OUT / f'simb_{k}.png').resize((250, 250), Image.LANCZOS), (x - 125, y - 60))
t.save(OUT / 'tv_vazia.png')
