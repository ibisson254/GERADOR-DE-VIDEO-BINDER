"""Imagens a partir dos PNG oficiais do Scryfall (cards/src). O texto nunca é redesenhado; _hl é a mesma carta com o resto da caixa escurecido."""
import pathlib
from PIL import Image, ImageDraw
S, O = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
for k in ('snack','hex','off','moon','cam','charm','snare','flock','speaker','wist','bloom'):
    im = Image.open(S / f'{k}.png').convert('RGBA').resize((W, H), Image.LANCZOS)
    m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 68, fill=255)
    im.putalpha(m.resize((W, H), Image.LANCZOS)); im.save(O / f'{k}.png')
for k, livre in {}.items():
    c = Image.open(O / f'{k}.png'); esc = Image.new('L', (W, H), 0); d = ImageDraw.Draw(esc); d.rectangle((52, 652, 692, 962), fill=165); d.rounded_rectangle(livre, 8, fill=0)
    o = c.convert('RGB'); o.paste((10, 14, 22), (0, 0), esc); o = o.convert('RGBA'); o.putalpha(c.getchannel('A')); o.save(O / f'{k}_hl.png')
