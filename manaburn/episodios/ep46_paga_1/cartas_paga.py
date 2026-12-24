"""MB-EP46 · imagens a partir dos PNG oficiais do Scryfall (cards/src/{rhy,sol,cult,signet}.png). O texto nunca é redesenhado:
rhy_hl é a mesma carta com o resto da caixa de texto escurecido. Uso, na pasta do kit:  python3 -I cartas_paga.py"""
import pathlib
from PIL import Image, ImageDraw
S, O = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
for k in ('rhy', 'sol', 'cult', 'signet'):
    im = Image.open(S / f'{k}.png').convert('RGBA').resize((W, H), Image.LANCZOS)
    m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 68, fill=255)
    im.putalpha(m.resize((W, H), Image.LANCZOS)); im.save(O / f'{k}.png')
c = Image.open(O / 'rhy.png'); esc = Image.new('L', (W, H), 0); d = ImageDraw.Draw(esc); d.rectangle((52, 648, 692, 962), fill=165); d.rounded_rectangle((56, 690, 688, 816), 8, fill=0)
o = c.convert('RGB'); o.paste((8, 14, 24), (0, 0), esc); o = o.convert('RGBA'); o.putalpha(c.getchannel('A')); o.save(O / 'rhy_hl.png')
