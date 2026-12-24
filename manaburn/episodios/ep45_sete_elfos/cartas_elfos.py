"""MB-EP45 · imagens a partir dos PNG oficiais do Scryfall (cards/src/{hoof,e1..e7}.png). O texto da carta nunca é redesenhado:
hoof_hl é a mesma carta com o resto da caixa de texto escurecido. Uso, na pasta do kit:  python3 -I cartas_elfos.py"""
import pathlib
from PIL import Image, ImageDraw
S, O = pathlib.Path('cards/src'), pathlib.Path('cards'); W, H = 744, 1040
for k in ['hoof'] + [f'e{i}' for i in range(1, 8)]:
    im = Image.open(S / f'{k}.png').convert('RGBA').resize((W, H), Image.LANCZOS)
    m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 68, fill=255)   # cantos iguais em todas
    im.putalpha(m.resize((W, H), Image.LANCZOS)); im.save(O / f'{k}.png')
c = Image.open(O / 'hoof.png'); esc = Image.new('L', (W, H), 0); d = ImageDraw.Draw(esc); d.rectangle((56, 650, 688, 958), fill=165); d.rounded_rectangle((60, 698, 684, 828), 8, fill=0)
o = c.convert('RGB'); o.paste((12, 16, 12), (0, 0), esc); o = o.convert('RGBA'); o.putalpha(c.getchannel('A')); o.save(O / 'hoof_hl.png')
