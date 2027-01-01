"""Capas LL-NP5/NP6. Uso: python3 -I capas.py <pasta com colec.png e loja.png: 1080x1115 do TUBO na gravação (y 285)>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W = sys.argv[1] + '/'
for src, out, a, b in (('colec', 'LL-NP5_CAPA', 'O APP EM', '1 MINUTO'), ('loja', 'LL-NP6_CAPA', 'SUA LOJA', 'NO CELULAR')):
    im = Image.new('RGB', (1080, 1920), (7, 11, 15)); t = Image.open(W + src + '.png').convert('RGB').crop((0, 0, 1056, 1115)).resize((1010, 1066), Image.LANCZOS)
    m = Image.new('L', t.size, 0); ImageDraw.Draw(m).rectangle((60, 40, 950, 1030), fill=255); im.paste(t, (35, 690), m.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(im)
    for s, y in ((a, 420), (b, 565)): d.text((540, y), s, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf', 140), fill=(245, 247, 250), anchor='mm')
    im.save(W + out + '.png')
