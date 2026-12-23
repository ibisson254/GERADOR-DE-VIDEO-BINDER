"""MB-EP41: telas da TV SAL (744x1040). Só recortes das cartas oficiais (nada redesenhado) e informação em caixa cinza.
Precisa em cards/: hare.png (fdn/15), tremors.png (moc/285), ficha.png (tfdn/5), PNG do Scryfall.
Uso, na pasta do kit:  python3 telas_coelhos.py"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from fontTools.ttLib import TTFont
W, H = 744, 1040
f = TTFont('node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor = None; f.save('/tmp/Geist-Bold.ttf')
F = lambda s: ImageFont.truetype('/tmp/Geist-Bold.ttf', s)
hare, tremors, ficha = (Image.open(f'cards/{n}.png').convert('RGBA').resize((W, H), Image.LANCZOS) for n in ('hare', 'tremors', 'ficha'))
ARTE = (56, 116, 688, 578)                       # janela da arte no PNG de 744x1040


def fundo(carta):
    a = carta.convert('RGB').crop(ARTE); k = H / a.height
    a = a.resize((int(a.width * k), H), Image.LANCZOS); x = (a.width - W) // 2
    return ImageEnhance.Brightness(a.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(14))).enhance(0.42).convert('RGBA')


def caixa(im, y, linhas, alt=None):
    """linhas = [(texto, corpo)]; caixa cinza translúcida, letra branca, centrada."""
    d0 = ImageDraw.Draw(im); alts = [int(s * 1.12) for _, s in linhas]; h = alt or sum(alts) + 48
    cx = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(cx).rectangle((24, y, W - 24, y + h), fill=(58, 58, 62, 232))
    im.alpha_composite(cx); d = ImageDraw.Draw(im); yy = y + (h - sum(alts)) // 2
    for (t, s), a in zip(linhas, alts):
        while d.textlength(t, font=F(s)) > W - 90: s -= 2
        d.text((W / 2, yy + a / 2 + 4), t, font=F(s), fill=(0, 0, 0, 150), anchor='mm'); d.text((W / 2, yy + a / 2), t, font=F(s), fill='white', anchor='mm'); yy += a
    return h


# 1) custo: aproximação à carta real (nome e custo), com o resto escurecido
x0, y0, w = 452, 22, 272; r = (x0, y0, x0 + w, y0 + int(w * H / W))
im = hare.copy(); esc = Image.new('RGBA', im.size, (5, 10, 16, 80)); ImageDraw.Draw(esc).rounded_rectangle((600, 50, 700, 108), 26, fill=(0, 0, 0, 0))
im.alpha_composite(esc); im.crop(r).resize((W, H), Image.LANCZOS).convert('RGB').save('cards/tv_custo.png')


# 2) contador: coelho 1, 2 e 3, cada um com as fichas que traz (0, 1, 2)
def contador(n):
    im = fundo(hare); cw = 222; ch = int(cw * H / W); fw = 150; fh = int(fw * H / W)
    for k in range(n):
        x = 22 + k * 239; im.alpha_composite(hare.resize((cw, ch), Image.LANCZOS), (x, 70))
        for j in range(k): im.alpha_composite(ficha.resize((fw, fh), Image.LANCZOS), (x + (36 if k == 1 else 6 + j * 62), 412 + j * 54))
    caixa(im, 740, [(f'{n} coelho' + ('s' if n > 1 else ''), 84), (['0 fichas', '1 ficha 1/1', '3 fichas 1/1'][n - 1], 84)])
    im.convert('RGB').save(f'cards/tv_c{n}.png')


for n in (1, 2, 3): contador(n)
# 3) números grandes
im = fundo(tremors); caixa(im, 210, [('9?', 430), ('de dano', 100)]); im.convert('RGB').save('cards/tv_9.png')
im = fundo(hare); caixa(im, 210, [('36', 430), ('de dano com 8 coelhos', 62)]); im.convert('RGB').save('cards/tv_36.png')
im = fundo(hare); caixa(im, 210, [('VIDA: 4', 180), ('40 − 36', 100)], 520); im.convert('RGB').save('cards/tv_vida4.png')
