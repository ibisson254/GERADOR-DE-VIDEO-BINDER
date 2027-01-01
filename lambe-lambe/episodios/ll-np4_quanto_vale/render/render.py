"""LL-NP4 · montagem. Uso: python3 -I render.py stills|final <pasta_trabalho>
Pasta de trabalho: f/t, f/b, f/g (quadros das gravações do tutorial do app), f/o (fecho), voz110.wav (atempo 1,10)."""
import sys, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
MODE, W_ = sys.argv[1], sys.argv[2].rstrip('/') + '/'
E = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
R = os.path.abspath(E + '../../..') + '/'
W, H, FPS, SR = 1080, 1920, 30, 48000
BG = (4, 8, 14); WHITE = (245, 247, 250); GREY = (150, 160, 175); GRN = (32, 208, 130); SIL = (190, 205, 220)
F = lambda w, s: ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s)
eo = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
ss = lambda x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, x)))
# frase: (ini, fim na voz110, entrada no vídeo, legenda)
SEG = [(0, 1.43, .12, 'Quanto vale essa mítica?'), (1.50, 2.16, 1.62, 'Quanto vale essa mítica?'), (2.27, 2.77, 2.45, 'Chuta.'),
       (2.85, 3.50, 4.30, 'ERROU.'), (3.55, 4.37, 5.02, 'Aponta a câmera.'), (4.44, 5.92, 8.00, 'R$ 15 de referência.'),
       (5.98, 7.88, 10.05, 'Confirma, e ela entra no seu Binder.'), (7.92, 9.23, 12.02, 'Com o valor da coleção.'),
       (9.29, 11.19, 13.75, 'E aquela pilha de cartas na sua casa?'), (11.25, 12.87, 15.85, 'Essa eu ainda não calculei.'),
       (12.91, 14.04, 17.75, 'Baixe o BINDER Vision'), (14.07, 14.91, 18.95, 'Baixe o BINDER Vision')]
CORPO = 20.0; TOT = CORPO + 116 / FPS
ld = lambda p: Image.open(p).convert('RGB')
T = [ld(f'{W_}f/t/{i:03d}.jpg') for i in range(1, len(os.listdir(W_ + 'f/t')) + 1)]
B = [ld(f'{W_}f/b/{i:03d}.jpg') for i in range(1, len(os.listdir(W_ + 'f/b')) + 1)]
G = [ld(f'{W_}f/g/{i:03d}.jpg') for i in range(1, len(os.listdir(W_ + 'f/g')) + 1)]
S = [ld(f'{R}comum/outro/scan/{i:03d}.jpg').crop((178, 152, 902, 1588)) for i in range(45)]
CARD = Image.open(E + 'iron_man_armor_248.png').convert('RGBA')

# ---------- voz
with wave.open(W_ + 'voz110.wav') as w: VZ = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
voz = np.zeros(int(TOT * SR), np.float32)
for a, b, t, _ in SEG:
    x = VZ[int(a * SR):int(b * SR)].copy(); n = int(.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    i = int(t * SR); voz[i:i + len(x)] += x
h = SR // FPS; ENV = np.array([np.sqrt((voz[i:i + h] ** 2).mean()) for i in range(0, len(voz) - h, h)]); ENV = np.clip(ENV / np.percentile(ENV[ENV > .01], 85), 0, 1)

def feather(w, h, m, n):
    a = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1]) / m, 1)[None] * np.minimum(np.minimum(np.arange(h), np.arange(h)[::-1]) / n, 1)[:, None]
    return Image.fromarray((ss_np(a) * 255).astype(np.uint8))
ss_np = lambda y: y * y * (3 - 2 * y)
def tubo(im, t, x, y, w):
    n = len(T); k = int(t * FPS) % (2 * n - 2); k = k if k < n else 2 * n - 2 - k
    f = T[k].copy(); a = np.asarray(f)
    z = a[395:490, 530:650].astype(int); g = (z[..., 1] > 150) & (z[..., 1] - z[..., 0] > 50)      # LED da placa
    ys, xs = np.nonzero(g); cx, cy = (530 + xs.mean(), 395 + ys.mean()) if len(xs) > 8 else (586, 441)
    e = ENV[min(len(ENV) - 1, int(t * FPS))]
    lay = Image.new('L', f.size, 0); ImageDraw.Draw(lay).ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=int(210 * e))
    f.paste(Image.new('RGB', f.size, (60, 255, 150)), (0, 0), lay.filter(ImageFilter.GaussianBlur(13)))
    f = f.crop((0, 0, 1056, 1115)); q = np.asarray(f).astype(int); q = np.maximum(q - np.maximum(q[20:60, 20:60].mean((0, 1)).astype(int) + 3 - np.array(BG), 0), np.array(BG)); f = Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)); hh = int(w * 1115 / 1056); f = f.resize((w, hh), Image.LANCZOS)
    im.paste(f, (int(x), int(y)), feather(w, hh, int(w * .16), int(hh * .055)))
def rr(im, r):
    m = Image.new('L', (im.width * 2, im.height * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.height - 1), r * 2, fill=255); return m.resize(im.size, Image.LANCZOS)
def halo(im, box, col, a=120, bl=34, g=12):
    x0, y0, x1, y1 = map(int, box); p = bl * 3 + g; lay = Image.new('L', (x1 - x0 + 2 * p, y1 - y0 + 2 * p), 0)
    ImageDraw.Draw(lay).rounded_rectangle((p - g, p - g, lay.width - p + g, lay.height - p + g), 36, fill=int(a)); lay = lay.filter(ImageFilter.GaussianBlur(bl))
    im.paste(Image.new('RGB', lay.size, col), (x0 - p, y0 - p), lay)
def carta(im, cx, cy, w, rot=0, al=1.0, luz=110):
    w = max(8, int(w)); c = CARD.resize((w, int(w * CARD.height / CARD.width)), Image.LANCZOS)
    if luz and abs(rot) < 2: halo(im, (cx - c.width / 2, cy - c.height / 2, cx + c.width / 2, cy + c.height / 2), SIL, luz)
    if rot: c = c.rotate(rot, Image.BICUBIC, expand=True)
    m = c.getchannel('A').point(lambda v: int(v * al)); im.paste(c.convert('RGB'), (int(cx - c.width / 2), int(cy - c.height / 2)), m)
def wrap(s, f, mw):
    out, cur = [], ''
    for p in s.split():
        if f.getlength((cur + ' ' + p).strip()) > mw and cur: out.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    return out + [cur]
def legenda(im, t):
    c = [s for s in SEG if s[2] <= t + .04] or SEG[:1]
    a, b, t0, s = c[-1]
    if s == 'Baixe o BINDER Vision': t0 = 17.75
    if s == SEG[0][3]: t0 = -1                         # o gancho já está escrito no quadro 0
    sz = 150 if s == 'ERROU.' else 78; k = eo((t + .04 - t0) / .16); f = F('ExtraBold', int(sz * (.9 + .1 * k))); L = wrap(s, f, 980); d = ImageDraw.Draw(im)
    lh = int(sz * 1.16); y = 268 - lh * (len(L) - 1) / 2
    for l in L: d.text((540, y), l, font=f, fill=WHITE, anchor='mm'); y += lh
def chip(im, cx, cy, s, k, sel=0):
    if k <= 0: return
    f = F('ExtraBold', 58); w, hh = 276, 112; y = cy + (1 - k) * 50; d = ImageDraw.Draw(im)
    d.rounded_rectangle((cx - w / 2, y - hh / 2, cx + w / 2, y + hh / 2), 30, fill=(30, 38, 50), outline=(120, 135, 155) if not sel else WHITE, width=3 if not sel else 6)
    d.text((cx, y), s, font=f, fill=WHITE, anchor='mm')
def scan_img(u):
    i = int(u); i = min(43, max(0, i)); a = u - i; return S[i] if a < .02 else Image.blend(S[i], S[i + 1], a)
def fone(im, f, x, y, w):
    hh = int(w * f.height / f.width); im.paste(f.resize((w, hh), Image.LANCZOS), (int(x), int(y)), rr(Image.new('L', (w, hh)), int(w * .085)))
def painel(im, f, y, w=1000, box=None):
    if box: f = f.crop(box)
    hh = int(w * f.height / f.width); p = f.resize((w, hh), Image.LANCZOS); im.paste(p, ((W - w) // 2, int(y)), rr(p, 44)); return hh
def nota(im, s, y): ImageDraw.Draw(im).text((540, y), s, font=F('Medium', 32), fill=GREY, anchor='mm')

def pilha(im, t, t0):
    for i in range(16):
        k = eo((t - t0 - i * .045) / .28)
        if k <= 0: continue
        rng = np.random.default_rng(i + 5); w, hh = 400, 556; c = Image.new('RGBA', (w * 2, hh * 2), 0); d = ImageDraw.Draw(c)
        d.rounded_rectangle((4, 4, w * 2 - 5, hh * 2 - 5), 44, fill=(24, 32, 44, 255), outline=(120, 138, 158, 255), width=5); d.rounded_rectangle((50, 50, w * 2 - 51, hh * 2 - 51), 30, outline=(58, 74, 94, 255), width=5)
        c = c.resize((w, hh), Image.LANCZOS).rotate(rng.uniform(-13, 13), Image.BICUBIC, expand=True)
        cx, cy = 540 + rng.uniform(-70, 70) + (1 - k) * 900 * (-1) ** i, 800 - i * 5; im.paste(c.convert('RGB'), (int(cx - c.width / 2), int(cy - c.height / 2)), c.getchannel('A'))
    k = eo((t - t0 - .85) / .2)
    if k > 0: ImageDraw.Draw(im).text((540, 735), 'R$ ?', font=F('ExtraBold', int(170 * (.7 + .3 * k))), fill=WHITE, anchor='mm', stroke_width=10, stroke_fill=(10, 16, 24))

def cena(t):
    im = Image.new('RGB', (W, H), BG)
    if t < 4.3:
        tubo(im, t, 205, 1205, 670); k = eo((t + .25) / .4); carta(im, 540, 715 + 4 * np.sin(t * 1.6), 505 * (.94 + .06 * k) + t * 4)
        for i, s in enumerate(('R$ 5', 'R$ 50', 'R$ 150')): chip(im, 220 + i * 320, 1152, s, eo((t - 1.62 - i * .2) / .2), sel=(2.75 < t and int((t - 2.75) / .22) % 3 == i))
    elif t < 5.55:
        z = 1 + .03 * ss((t - 4.3) / 1.25); w = int(1040 * z); sh = 14 * np.exp(-(t - 4.3) * 9) * np.sin((t - 4.3) * 70); tubo(im, t, 540 - w / 2 + sh, 470, w)
    elif t < 10.75:
        # câmara (quadros 10–22, já com a carta reconhecida) esticada; a passagem para o resultado vai à velocidade real
        u = 10 + 12 * (t - 5.55) / 1.95 if t < 7.5 else min(37, 22 + (t - 7.5) * 30)
        k = eo((t - 5.55) / .3); fone(im, scan_img(u), 540 - 330, 372 + (1 - k) * 500, 660)
        q = eo((t - 8.05) / .25) * (1 - eo((t - 10.0) / .2))
        if q > .01:                                      # lupa: os mesmos píxeis do valor lido pelo app
            p = S[37].crop((50, 1024, 676, 1178)); w = int(960 * (.7 + .3 * q)); hh = int(w * p.height / p.width); p = p.resize((w, hh), Image.LANCZOS)
            x, y = 540 - w // 2, 1400 - hh // 2; halo(im, (x, y, x + w, y + hh), (0, 0, 0), 230 * q, 30, 16); im.paste(p, (x, y), rr(p, 30).point(lambda v: int(v * q)))
        if t > 10.1:                                     # indica o toque em Confirmar
            r = 30 + 70 * ss((t - 10.1) / .5); lay = Image.new('L', (W, H), 0); ImageDraw.Draw(lay).ellipse((600 - r, 1556 - r, 600 + r, 1556 + r), outline=int(255 * (1 - ss((t - 10.35) / .35))), width=9); im.paste(Image.new('RGB', (W, H), WHITE), (0, 0), lay)
        if 8.3 < t: nota(im, 'Leitura real de 24/10/2026 · o valor é uma referência', 1720)
    elif t < 13.6:
        u = t - 10.75; k = eo(u / .3); f = B[min(len(B) - 1, int(u * FPS))].copy()
        av = (830, 600, 1010, 740); f.paste(f.crop(av).filter(ImageFilter.GaussianBlur(16)), av[:2])
        painel(im, f, 960 + (1 - k) * 500, 1000, (30, 10, 1050, 765))
        q = ss((u - .35) / .6)
        if q < 1: carta(im, 540 + (397 - 540) * q, 660 + (1580 - 660) * q, 400 * (1 - .87 * q), al=1 - max(0, q - .8) * 5, luz=110 * (1 - q))
        if u > .95:
            r = 50 + 90 * ss((u - .95) / .4); lay = Image.new('L', (W, H), 0); ImageDraw.Draw(lay).ellipse((397 - r, 1612 - r, 397 + r, 1612 + r), outline=int(230 * (1 - ss((u - .95) / .45))), width=8); im.paste(Image.new('RGB', (W, H), GRN), (0, 0), lay)
            tubo(im, t, 300, 400, 480) if u > 1.0 else None
    elif t < 17.45:
        tubo(im, t, 205, 1190, 670); pilha(im, t, 13.65)
    else:
        u = t - 17.45; k = eo(u / .3); f = G[min(len(G) - 1, int(u * FPS))].copy()
        av = (830, 940, 1010, 1080); f.paste(f.crop(av).filter(ImageFilter.GaussianBlur(16)), av[:2])
        painel(im, f, 900 + (1 - k) * 500, 1000, (30, 292, 1050, 1100)); tubo(im, t, 325, 420, 430)
        d = ImageDraw.Draw(im); q = eo((t - 18.95) / .2)
        if q > 0: d.text((540, 368 + (1 - q) * 20), 'Android · link na bio', font=F('Bold', 54), fill=WHITE, anchor='mm')
    return im
def frame(t):
    if t >= CORPO: return ld(f'{W_}f/o/{min(116, int(round((t - CORPO) * FPS)) + 1):03d}.jpg')
    im = cena(t); legenda(im, t); return im

def audio():
    N = len(voz); raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '4.6', '-i', R + 'oraculo/musica/tubo_tema.mp3', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    m = np.frombuffer(raw, np.float32).reshape(-1, 2)[:N].copy()                  # a banda entra cheia (12,6 s do tema) com o valor, aos 8,0 s
    at = np.convolve((np.abs(voz) > .01).astype(np.float32), np.ones(int(.25 * SR)) / (.25 * SR), 'same') if False else None
    act = np.zeros(N, np.float32)
    for a, b, t, _ in SEG: act[max(0, int((t - .12) * SR)):int((t + b - a + .1) * SR)] = 1
    n = int(.16 * SR); c = np.cumsum(np.r_[np.zeros(n), act, np.zeros(n)]); act = ((c[2 * n:] - c[:-2 * n]) / (2 * n))[:N]
    m *= (10 ** (-20 * act / 20) * .62)[:, None]; fd = int(.5 * SR); m[-fd:] *= np.linspace(1, 0, fd)[:, None]; m[:600] *= np.linspace(0, 1, 600)[:, None]
    fx = np.zeros(N, np.float32); tt = lambda d: np.arange(int(d * SR)) / SR; rng = np.random.default_rng(1)
    def put(x, t, g): i = int(t * SR); x = x[:N - i]; fx[i:i + len(x)] += (x * g).astype(np.float32)
    x = tt(.7); thump = np.sin(2 * np.pi * 58 * x * (1 - .25 * x)) * np.exp(-x * 6); x = tt(.06); tick = np.sin(2 * np.pi * 1500 * x) * np.exp(-x * 90)
    x = tt(.4); wh = np.convolve(rng.normal(0, 1, len(x)), np.ones(14) / 14, 'same') * np.sin(np.pi * x / .4) ** 2; x = tt(.9); ding = (np.sin(2 * np.pi * 880 * x) + .6 * np.sin(2 * np.pi * 1320 * x)) * np.exp(-x * 6)
    x = tt(1.9); sc = np.sin(2 * np.pi * np.cumsum(300 + 500 * x / 1.9) / SR) * .5 * (1 + np.sin(2 * np.pi * 9 * x)) * np.sin(np.pi * x / 1.9)
    x = tt(.35); bz = np.sign(np.sin(2 * np.pi * 110 * x)) * np.exp(-x * 7)
    put(thump, 0, .5); [put(tick, 1.62 + i * .2, .22) for i in range(3)]; [put(tick, 2.75 + i * .22, .14) for i in range(7)]; put(bz, 4.26, .1); put(thump, 4.3, .4)
    put(wh, 5.4, .22); put(sc, 5.6, .05); put(ding, 7.85, .16); put(tick, 10.1, .3); put(wh, 10.65, .2); put(ding, 11.7, .1); [put(tick, 13.65 + i * .045, .1) for i in range(16)]; put(wh, 17.35, .2)
    y = m + (voz * 1.5)[:, None] + fx[:, None]; y = y / max(1, np.abs(y).max()) * .95
    with wave.open(W_ + 'mix.wav', 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y * 32767).astype(np.int16).tobytes())

if MODE == 'stills':
    ts = [0, 1.2, 3.1, 4.6, 5.3, 6.5, 7.9, 9.2, 10.3, 11.2, 12.8, 14.3, 16.5, 18.2, 19.5, 22.5]; m = Image.new('RGB', (8 * 300, 2 * 534))
    for i, t in enumerate(ts): m.paste(frame(t).resize((296, 526), Image.LANCZOS), (i % 8 * 300, i // 8 * 534))
    m.save(W_ + 'stills.jpg', quality=92)
elif MODE == 'capa':
    im = Image.new('RGB', (W, H), BG); tubo(im, .8, 190, 1120, 700); carta(im, 540, 800, 455); d = ImageDraw.Draw(im)
    d.text((540, 385), 'QUANTO VALE?', font=F('ExtraBold', 118), fill=WHITE, anchor='mm'); im.save(W_ + 'LL-NP4_CAPA.png')
    im.crop((0, 240, 1080, 1680)).resize((270, 360), Image.LANCZOS).save(W_ + 'capa_mini.png')
else:
    audio(); n = int(round(TOT * FPS))
    L = subprocess.run(['ffmpeg', '-hide_banner', '-i', W_ + 'mix.wav', '-af', 'loudnorm=I=-14:TP=-2.5:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    import json; j = json.loads(L[L.rindex('{'):]); ln = f"loudnorm=I=-14:TP=-2.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', W_ + 'mix.wav', '-af', ln, '-ar', '48000', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{n / FPS:.3f}', W_ + 'LL-NP4_FINAL.mp4'], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); sys.exit(p.wait())
