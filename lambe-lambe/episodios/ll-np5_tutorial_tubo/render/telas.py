"""Prints do app com avatares, nomes e dados de teste trocados. Uso: python3 -I telas.py <pasta dos prints> <pasta de saída> <quadro do TUBO 1080x1115>"""
import sys, glob
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
U, O = sys.argv[1] + '/', sys.argv[2] + '/'
RB = '/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf'
def ft(s, w): f = ImageFont.truetype(RB, s); f.set_variation_by_axes([w, 100] if f.get_variation_axes()[0]['name'] in (b'Weight', 'Weight') else [100, w]); return f
ab = lambda n: ImageOps.exif_transpose(Image.open(glob.glob(U + n + '-image.jpg')[0])).convert('RGB')
EXP, BIN, LIV, PER = ab('108bf534'), ab('681b2449'), ab('4b29c85e'), ab('e6d337d7')
def disco(im, cx, cy, r, src):
    s = src.resize((2 * r, 2 * r), Image.LANCZOS); m = Image.new('L', (8 * r, 8 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 8 * r - 1, 8 * r - 1), fill=255); im.paste(s, (cx - r, cy - r), m.resize((2 * r, 2 * r), Image.LANCZOS))
def pessoa(bg, fg):
    a = Image.new('RGB', (480, 480), bg); d = ImageDraw.Draw(a); d.ellipse((160, 95, 320, 255), fill=fg); d.ellipse((75, 290, 405, 640), fill=fg); return a
TUBO = Image.open(sys.argv[3]).convert('RGB').crop((215, 45, 875, 705))      # cabeça do TUBO na gravação do tutorial
P = [pessoa((36, 84, 120), (150, 200, 230)), pessoa((96, 62, 120), (214, 180, 236)), pessoa((126, 82, 40), (240, 204, 150)), pessoa((28, 98, 80), (150, 224, 196))]
def loja(bg=(24, 40, 58), fg=(120, 200, 230)):
    a = Image.new('RGB', (480, 480), bg); d = ImageDraw.Draw(a); d.rectangle((140, 230, 340, 350), outline=fg, width=18); d.polygon([(120, 230), (150, 140), (330, 140), (360, 230)], fill=fg); d.rectangle((215, 275, 265, 350), fill=fg); return a
def troca(im, box, xy, s, f, cor, anchor='lm', bg=None):
    d = ImageDraw.Draw(im); d.rectangle(box, fill=bg or im.getpixel((box[0], box[1]))); d.text(xy, s, font=f, fill=cor, anchor=anchor)
W = (245, 247, 250); G = (150, 160, 175)
for im in (EXP, BIN, LIV): disco(im, 926, 2095, 40, TUBO)
disco(PER, 927, 2095, 43, TUBO)
# Explorar
e = EXP; disco(e, 137, 559, 74, TUBO); disco(e, 796, 559, 74, loja()); disco(e, 1016, 559, 74, P[1])
for x, s, c in ((357, 'BINDER', W), (796, 'Loja', W), (1015, 'Jogador', W)): troca(e, (x - 108, 655, min(1079, x + 108), 718), (min(x, 1004), 686), s, ft(38, 400), c, 'mm')
for x, y, a in ((76, 819, P[0]), (594, 819, P[2]), (594, 1939, P[3])): disco(e, x, y, 39, a); troca(e, (x + 62, y - 46, x + 330, y + 2), (x + 68, y - 22), 'Colecionador', ft(38, 500), W)
disco(e, 76, 1939, 39, loja()); troca(e, (138, 1893, 450, 1941), (144, 1917), 'Loja', ft(38, 500), W)
# Binder
b = BIN; fundo = b.getpixel((20, 1245)); ImageDraw.Draw(b).rectangle((40, 1190, 305, 1300), fill=fundo)
for x, a in ((100, P[0]), (172, P[1]), (245, P[2])): disco(b, x, 1245, 54, Image.new('RGB', (9, 9), fundo)); disco(b, x, 1245, 48, a)
# Lives: rosto, aviso de ligação perdida e nome do canal
l = LIV; v = l.crop((0, 285, 1080, 1376)).filter(ImageFilter.GaussianBlur(38)); l.paste(v, (0, 285))
d = ImageDraw.Draw(l); d.ellipse((465, 755, 615, 905), fill=(20, 26, 36), outline=W, width=5); d.polygon([(520, 792), (520, 868), (582, 830)], fill=W)
troca(l, (40, 1598, 700, 1668), (46, 1630), 'Canal de Magic', ft(45, 400), G); troca(l, (385, 1735, 712, 1805), (548, 1770), 'Binder do canal', ft(41, 700), W, 'mm')
# Perfil
p = PER; a = np.asarray(p)[:, :, ::-1].copy(); m = np.zeros(a.shape[:2], np.uint8); reg = a[485:565, 335:612].max(2); m[485:565, 335:612] = cv2.dilate((reg > 175).astype(np.uint8) * 255, np.ones((11, 11), np.uint8))
a = cv2.inpaint(a, m, 9, cv2.INPAINT_TELEA); z = cv2.GaussianBlur(a[470:575, 325:625], (0, 0), 5); k = cv2.GaussianBlur((m[470:575, 325:625] > 0).astype(np.float32), (0, 0), 6)[..., None]; a[470:575, 325:625] = (a[470:575, 325:625] * (1 - k) + z * k).astype(np.uint8)
p = PER = Image.fromarray(a[:, :, ::-1].copy()); d = ImageDraw.Draw(p); d.text((343, 523), 'Você', font=ft(76, 700), fill=W, anchor='lm'); disco(p, 175, 551, 118, TUBO)
def taca(cy):
    import math
    R = 47; pts = [(124 + R * math.cos(math.radians(22.5 + 45 * i)), cy + R * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]; d.polygon(pts, fill=(12, 20, 30)); c = (240, 200, 110)
    d.pieslice((104, cy - 46, 144, cy + 12), 0, 180, fill=c); d.arc((92, cy - 22, 114, cy + 4), 60, 300, fill=c, width=5); d.arc((134, cy - 22, 156, cy + 4), 240, 120, fill=c, width=5); d.rectangle((120, cy + 8, 128, cy + 22), fill=c); d.rectangle((108, cy + 20, 140, cy + 27), fill=c)
taca(1181); taca(1412)
bgp = p.getpixel((700, 1117)); troca(p, (236, 1085, 800, 1146), (242, 1117), 'Campeonato', ft(46, 600), W, bg=bgp); troca(p, (236, 1146, 800, 1198), (242, 1171), 'Loja', ft(41, 400), (215, 222, 232), bg=bgp); troca(p, (236, 1344, 800, 1404), (242, 1374), 'Campeonato', ft(46, 600), W, bg=bgp)
d.rectangle((0, 1794, 1079, 2004), fill=bgp)                                   # aviso do telemóvel sobre a tela
for x, s, c in ((117, 'Fundador', (200, 208, 220)), (359, 'Coleção', (200, 208, 220)), (601, 'Negociador', (120, 132, 148))): d.text((x, 1822), s, font=ft(36, 400), fill=c, anchor='mm')
d.text((46, 1930), 'Cartas', font=ft(60, 700), fill=W, anchor='lm')
for n, im in (('explorar', EXP), ('binder', BIN), ('lives', LIV), ('perfil', PER)): im.save(O + n + '.png')
s = Image.new('RGB', (4 * 540, 1170))
for i, im in enumerate((EXP, BIN, LIV, PER)): s.paste(im.resize((540, 1170), Image.LANCZOS), (i * 540, 0))
s.save(O + 'folha.jpg', quality=92)
