"""LL-NP5 v2 · cada fala muda para a tela de que fala. Uso: python3 -I telas_video.py <pasta de trabalho> [stills|capa|final]
Pasta: telas/*.png (telas.py), f/t (TUBO da gravação), f/o (fecho), a1787.wav->gravação em app48.wav, voz2.mp3."""
import sys, os, subprocess, json, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D, MODE = sys.argv[1].rstrip('/') + '/', sys.argv[2]
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..') + '/'
W, H, FPS, SR = 1080, 1920, 30, 48000
BG = (4, 8, 14); WHITE = (245, 247, 250); GREY = (150, 160, 175); GRN = (32, 208, 130)
_f = {}
def F(s, w='ExtraBold'): return _f.setdefault((s, w), ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf', s))
eo = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
ss = lambda x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, x)))
ld = lambda p: Image.open(p).convert('RGB')
# (fonte a=app n=nova, início, fim, pausa antes, tela, legenda)
Q = [('a', 0, 2.55, .05, 'intro', 'Oi, eu sou o Tubo.'), ('a', 2.66, 6.35, .12, 'mostro', 'Me dê um minuto e eu mostro o que o BINDER faz.'),
     ('a', 7.62, 10.18, .3, 'tres', 'Três coisas. O resto você descobre.'),
     ('n', 0, 1.34, .25, 'ler', 'Ler suas cartas.'), ('n', 1.40, 2.78, .3, 'faltam', 'Achar as que faltam.'), ('n', 2.90, 4.22, .3, 'jogar', 'Jogar na sua loja.'),
     ('n', 4.30, 7.67, .4, 'explorar', 'Explorar: cartas de colecionadores e lojas.'), ('n', 7.72, 8.55, .12, 'procura', 'Procura uma?'), ('n', 8.66, 9.74, .1, 'quero', 'Toque em «Quero».'), ('n', 9.84, 12.35, .15, 'msg', 'Suas mensagens ficam no balão, no topo.'),
     ('a', 16.70, 17.5, .4, 'binder', 'Binder'), ('a', 17.60, 19.85, .1, 'valor', 'Sua coleção e quanto ela vale.'), ('a', 19.97, 22.30, .15, 'salva', 'Toda carta que você salva vem para cá.'),
     ('a', 23.45, 24.2, .4, 'lives', 'Lives'), ('a', 24.2, 27.1, .05, 'aovivo', 'Partidas e torneios ao vivo, sem sair do app.'),
     ('a', 28.49, 29.17, .4, 'perfil', 'Perfil'), ('a', 29.17, 32.02, .05, 'foto', 'Sua foto, suas vitórias e as configurações.'),
     ('a', 33.10, 34.22, .4, 'agora', 'Agora é com você.'), ('a', 34.24, 36.09, .1, 'botao', 'Este é o botão que mais importa.'), ('a', 36.09, 39.02, .1, 'aponte', 'Aponte para uma carta e eu digo qual é e quanto vale.')]
t = 0.0; C = []
for a, i, f, g, n, l in Q: t += g; C.append(dict(src=a, i=i, f=f, t0=t, n=n, l=l)); t += f - i
CORPO = math.ceil((t + .9) * FPS) / FPS; NO = 116; TOT = CORPO + NO / FPS
for k, c in enumerate(C): c['ini'] = 0 if k == 0 else c['t0'] - .10
for k, c in enumerate(C): c['fim'] = C[k + 1]['ini'] if k + 1 < len(C) else CORPO
# ---------- áudio
pcm = lambda p, ch=1, af=None: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def nivel(x): h = SR // 50; e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); return np.sqrt((e[e > .03] ** 2).mean())
app, nova = pcm(D + 'app48.wav'), pcm(D + 'voz2.mp3'); nova = nova * (nivel(app) / nivel(nova))
N = int(TOT * SR); voz = np.zeros(N, np.float32)
for c in C:
    x = (app if c['src'] == 'a' else nova)[int(c['i'] * SR):int(c['f'] * SR)].copy(); m = int(.012 * SR); x[:m] *= np.linspace(0, 1, m); x[-m:] *= np.linspace(1, 0, m); k = int(c['t0'] * SR); voz[k:k + len(x)] += x
h = SR // FPS; ENV = np.array([np.sqrt((voz[i:i + h] ** 2).mean()) for i in range(0, N - h, h)]); ENV = np.clip(ENV / np.percentile(ENV[ENV > .01], 85), 0, 1)
# ---------- material
T = [ld(f'{D}f/t/{i:03d}.jpg') for i in range(1, len(os.listdir(D + 'f/t')) + 1)]
TELA = {n: ld(f'{D}telas/{n}.png').crop((0, 100, 1080, 2200)) for n in ('explorar', 'binder', 'lives', 'perfil')}
S = [ld(f'{R}comum/outro/scan/{i:03d}.jpg').crop((178, 152, 902, 1588)) for i in range(45)]
CARD = Image.open(R + 'lambe-lambe/episodios/ll-np4_quanto_vale/iron_man_armor_248.png').convert('RGBA')
FUNDO = Image.new('RGB', (W, H), BG); g_ = Image.new('L', (W, H), 0); ImageDraw.Draw(g_).ellipse((40, 400, 1040, 1600), fill=80); FUNDO.paste(Image.new('RGB', (W, H), (16, 150, 95)), (0, 0), g_.filter(ImageFilter.GaussianBlur(170)))
def rr(w, h, r): m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 2 * r, fill=255); return m.resize((w, h), Image.LANCZOS)
PW = 690; PH = round(PW * 2100 / 1080); PX, PY = (W - PW) // 2, 330
def aparelho(src, w):                                 # aparelho pronto, com moldura (RGBA)
    hh = round(w * 2100 / 1080); b = 9; o = Image.new('RGBA', (w + 2 * b, hh + 2 * b), 0); o.paste((70, 84, 100, 255), (0, 0), rr(w + 2 * b, hh + 2 * b, int(w * .085) + b)); s = Image.new('RGB', (1080, 2100), (4, 8, 14))
    if src.size == (1080, 2100): s = src
    else: k = 2100 / src.height; q = src.resize((round(src.width * k), 2100), Image.LANCZOS); s.paste(q, ((1080 - q.width) // 2, 0))
    o.paste(s.resize((w, hh), Image.LANCZOS), (b, b), rr(w, hh, int(w * .085))); return o
AP = {n: aparelho(v, PW) for n, v in TELA.items()}; MINI = {n: aparelho(v, 470) for n, v in TELA.items()}
def scan(u): u = min(43, max(0, u)); i = int(u); return S[i] if u - i < .02 else Image.blend(S[i], S[i + 1], u - i)
def quadro_tubo(t):
    n = len(T); k = int(t * FPS) % (2 * n - 2); k = k if k < n else 2 * n - 2 - k; f = T[k].copy(); a = np.asarray(f)
    z = a[395:490, 530:650].astype(int); g = (z[..., 1] > 150) & (z[..., 1] - z[..., 0] > 50); ys, xs = np.nonzero(g); cx, cy = (530 + xs.mean(), 395 + ys.mean()) if len(xs) > 8 else (586, 441)
    e = ENV[min(len(ENV) - 1, int(t * FPS))]; L = Image.new('L', f.size, 0); ImageDraw.Draw(L).ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=int(210 * e)); f.paste(Image.new('RGB', f.size, (60, 255, 150)), (0, 0), L.filter(ImageFilter.GaussianBlur(13))); return f
def tubo(im, t, x, y, w):
    f = quadro_tubo(t).crop((0, 0, 1056, 1115)); q = np.asarray(f).astype(int); q = np.maximum(q - np.maximum(q[20:60, 20:60].mean((0, 1)).astype(int) + 3 - np.array(BG), 0), 0); f = Image.fromarray(np.clip(q, 0, 255).astype(np.uint8)); hh = int(w * 1115 / 1056); f = f.resize((w, hh), Image.LANCZOS)
    a = np.asarray(f).astype(int); b = ((a[..., 0] > 42) & (a.max(2) > 50)).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))   # corpo bege/metal; o brilho verde fica de fora
    cs, _ = cv2.findContours(b, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); m = np.zeros_like(b); cv2.drawContours(m, [c for c in cs if cv2.contourArea(c) > 900], -1, 255, -1)   # contorno cheio: o ecrã do CRT não fica transparente
    fx = np.minimum(np.minimum(np.arange(w), np.arange(w)[::-1]) / (w * .2), 1)[None]; lum = np.clip((a.max(2) - 8) / 22, 0, 1) * fx * fx * (3 - 2 * fx) * 255   # pescoço, fios e brilho: pela luz
    im.paste(f, (int(x), int(y)), Image.fromarray(np.maximum(cv2.GaussianBlur(m, (0, 0), 1.1), lum.astype(np.uint8))))
def cabeca(im, t):                                    # TUBO num avatar redondo, a falar, com o balão ao lado
    f = quadro_tubo(t).crop((215, 45, 875, 705)).resize((216, 216), Image.LANCZOS); m = Image.new('L', (864, 864), 0); ImageDraw.Draw(m).ellipse((0, 0, 863, 863), fill=255); d = ImageDraw.Draw(im)
    e = ENV[min(len(ENV) - 1, int(t * FPS))]; r = 114 + 5 * e; d.ellipse((158 - r, 196 - r, 158 + r, 196 + r), fill=(32 if e > .15 else 60, 208 if e > .15 else 72, 130 if e > .15 else 88)); im.paste(f, (50, 88), m.resize((216, 216), Image.LANCZOS))
def quebra(s, f, mw):
    L, c = [], ''
    for p in s.split():
        if f.getlength((c + ' ' + p).strip()) > mw and c: L.append(c); c = p
        else: c = (c + ' ' + p).strip()
    return L + [c]
def balao(im, t, c):
    for sz in (62, 56, 50, 46):
        L = quebra(c['l'], F(sz), 640)
        if len(L) <= 2: break
    k = eo((t - c['ini']) / .15); x = 300; lh = int(sz * 1.18); hh = max(150, lh * len(L) + 56); y = 196 - hh // 2; d = ImageDraw.Draw(im)
    d.polygon([(x + 6, 176), (x + 6, 216), (x - 24, 200)], fill=(34, 42, 54)); d.rounded_rectangle((x, y, 1030, y + hh), 36, fill=(34, 42, 54))
    for i, l in enumerate(L): d.text((x + 36 + (1 - k) * 18, 196 + (i - (len(L) - 1) / 2) * lh), l, font=F(sz), fill=WHITE, anchor='lm')
def cola(im, o, cx, cy, rot=0, al=1.0):
    if rot: o = o.rotate(rot, Image.BICUBIC, expand=True)
    m = o.getchannel('A'); m = m.point(lambda v: int(v * al)) if al < 1 else m; im.paste(o.convert('RGB'), (int(cx - o.width / 2), int(cy - o.height / 2)), m)
px = lambda x: PX + x * PW / 1080; py = lambda y: PY + (y - 100) * PW / 1080
def fone(im, n, dx=0): o = AP[n]; im.paste(o.convert('RGB'), (int(PX - 9 + dx), PY - 9), o.getchannel('A'))
def fone_scan(im, u, dx=0): o = aparelho(scan(u), PW); im.paste(o.convert('RGB'), (int(PX - 9 + dx), PY - 9), o.getchannel('A'))
def lupa(im, img, box, cy, k, w=940):                 # recorte ampliado da própria tela
    if k <= .01: return
    p = img.crop(box); w = int(w * (.75 + .25 * k)); hh = int(w * p.height / p.width); x, y = 540 - w // 2, int(cy - hh / 2); L = Image.new('L', (W, H), 0); ImageDraw.Draw(L).rounded_rectangle((x - 16, y - 8, x + w + 16, y + hh + 28), 50, fill=int(235 * k)); im.paste((0, 0, 0), (0, 0), L.filter(ImageFilter.GaussianBlur(28)))
    m = rr(w, hh, 34).point(lambda v: int(v * k)); im.paste((110, 128, 150), (x - 3, y - 3), rr(w + 6, hh + 6, 37).point(lambda v: int(v * k))); im.paste(p.resize((w, hh), Image.LANCZOS), (x, y), m)
def anel(im, x, y, r, u):                             # dois pulsos a indicar o toque
    L = Image.new('L', (W, H), 0); d = ImageDraw.Draw(L)
    for j in (0, .45):
        v = u - j
        if 0 < v < .7: q = r * (.65 + .6 * ss(v / .7)); d.ellipse((x - q, y - q, x + q, y + q), outline=int(255 * (1 - v / .7)), width=9)
    im.paste(WHITE, (0, 0), L)
BOX = lambda a, b, c, d: (a, b - 100, c, d - 100)      # coordenadas do print completo
TAB = {'explorar': 153, 'binder': 345, 'lives': 733, 'perfil': 927}

def cena(t, c):
    im = FUNDO.copy(); n = c['n']; u = t - c['ini']; k = eo(u / .28); dx = (1 - k) * 420
    if n in ('intro', 'mostro'):
        a = eo((t + .35) / .5); z = ss(u / .5) if n == 'mostro' else 0; w = 1.2 * math.sin(t * 1.3)
        for nm, sx, rot in (('explorar', -1, 9), ('perfil', 1, -9)): cola(im, MINI[nm], 540 + sx * (265 + 25 * z) * a, 930 - 40 * z + 6 * math.sin(t * 1.5 + sx), rot + w * sx)
        cola(im, MINI['binder'], 540, 840 - 60 * z, 0); tubo(im, t, 540 - 330, 1135 + 20 * z, 660)
        s = c['l']; f = F(92 if n == 'intro' else 66); L = quebra(s, f, 980); d = ImageDraw.Draw(im)
        for i, l in enumerate(L): d.text((540, 205 + (i - (len(L) - 1) / 2) * f.size * 1.16), l, font=f, fill=WHITE, anchor='mm')
        return im
    if n == 'tres':
        for i, (nm, rt) in enumerate((('scan', 'Ler'), ('explorar', 'Achar'), ('perfil', 'Jogar'))):
            q = eo((u - .05 - i * .22) / .3)
            if q <= 0: continue
            o = aparelho(S[20], 300) if nm == 'scan' else MINI[nm].resize((318, round(MINI[nm].height * 318 / MINI[nm].width)), Image.LANCZOS); x = 190 + i * 350; cola(im, o, x, 900 + (1 - q) * 300, 0, q); d = ImageDraw.Draw(im)
            if q > .6: d.ellipse((x - 46, 1232, x + 46, 1324), fill=WHITE); d.text((x, 1278), str(i + 1), font=F(58), fill=(8, 14, 22), anchor='mm'); d.text((x, 1385), rt, font=F(54), fill=WHITE, anchor='mm')
    elif n == 'ler': fone_scan(im, 10 + 9 * u, dx)
    elif n == 'faltam': fone(im, 'explorar', dx); lupa(im, TELA['explorar'], BOX(540, 1655, 1060, 1835), 1290, eo((u - .3) / .25), 860)
    elif n == 'jogar': fone(im, 'perfil', dx); lupa(im, TELA['perfil'], BOX(20, 930, 1060, 1282), 1010, eo((u - .3) / .25))
    elif n == 'explorar': fone(im, 'explorar', dx); anel(im, px(TAB['explorar']), py(2095), 62, u - .3)
    elif n == 'procura': fone(im, 'explorar'); lupa(im, TELA['explorar'], BOX(30, 105, 1060, 265), 470, eo(u / .2))
    elif n == 'quero': fone(im, 'explorar'); q = eo(u / .2); lupa(im, TELA['explorar'], BOX(540, 1655, 1060, 1835), 1290, q, 860); anel(im, 540 - 430 + (978 - 540) * 860 / 520, 1290 + (1782 - 1745) * 860 / 520, 135, u - .25)
    elif n == 'msg': fone(im, 'explorar'); lupa(im, TELA['explorar'], BOX(30, 105, 1060, 265), 470, eo((u - .1) / .2)); anel(im, 540 - 470 + (1000 - 30) * 940 / 1030, 470, 76, (u - .35) % 1.15)
    elif n == 'binder': fone(im, 'binder', dx); anel(im, px(TAB['binder']), py(2095), 62, u - .25)
    elif n == 'valor': fone(im, 'binder'); lupa(im, TELA['binder'], BOX(20, 300, 1060, 510), 560, eo((u - .15) / .25))
    elif n == 'salva':
        fone(im, 'binder'); q = ss((u - .15) / .75); x0, y0, x1, y1 = 540, 820, px(800), py(1880); w = int(520 + (452 * PW / 1080 - 520) * q)
        o = CARD.resize((w, int(w * CARD.height / CARD.width)), Image.LANCZOS)
        if q < 1: cola(im, o, x0 + (x1 - x0) * q, y0 + (y1 - y0) * q, 8 * math.sin(math.pi * q), eo(u / .15))
        else: anel(im, x1, y1 - 60, 150, u - .9)
    elif n == 'lives': fone(im, 'lives', dx); anel(im, px(TAB['lives']), py(2095), 62, u - .25)
    elif n == 'aovivo':
        fone(im, 'lives'); lupa(im, TELA['lives'], BOX(20, 1400, 1060, 1850), 1240, eo((u - .1) / .25) * (1 - eo((u - 1.55) / .2))); lupa(im, TELA['lives'], BOX(20, 105, 1060, 265), 480, eo((u - 1.6) / .25))
    elif n == 'perfil': fone(im, 'perfil', dx); anel(im, px(TAB['perfil']), py(2095), 62, u - .25)
    elif n == 'foto':
        fone(im, 'perfil'); lupa(im, TELA['perfil'], BOX(20, 400, 1060, 700), 660, eo((u - .05) / .2) * (1 - eo((u - .85) / .15))); lupa(im, TELA['perfil'], BOX(20, 940, 1060, 1500), 1010, eo((u - .9) / .2) * (1 - eo((u - 1.85) / .15))); anel(im, px(974), py(173), 70, (u - 1.9) % 1.15 if u > 1.9 else -1)
    elif n in ('agora', 'botao'):
        fone(im, 'binder', dx if n == 'agora' else 0); q = eo((u - (.2 if n == 'agora' else -1)) / .3); r = 78 + (62 if n == 'botao' else 0) * ss(u / .4) + 5 * math.sin(t * 7); x, y = px(539), py(2095) - (80 * ss(u / .4) if n == 'botao' else 0)
        L = Image.new('L', (W, H), 0); ImageDraw.Draw(L).ellipse((x - r * 1.5, y - r * 1.5, x + r * 1.5, y + r * 1.5), fill=int(150 * q)); im.paste((16, 185, 129), (0, 0), L.filter(ImageFilter.GaussianBlur(40)))
        b = TELA['binder'].crop(BOX(472, 2028, 607, 2163)).resize((int(2 * r), int(2 * r)), Image.LANCZOS); m = Image.new('L', (b.width * 2,) * 2, 0); ImageDraw.Draw(m).ellipse((2, 2, b.width * 2 - 3, b.width * 2 - 3), fill=int(255 * q)); im.paste(b, (int(x - r), int(y - r)), m.resize(b.size, Image.LANCZOS)); anel(im, x, y, r * 1.5, (u - .2) % 1.15)
    elif n == 'aponte':
        v = 10 + 12 * u / 1.35 if u < 1.35 else min(37, 22 + (u - 1.35) * 30); fone_scan(im, v, dx * .5)
        q = eo((u - 1.95) / .25); lupa(im, S[37], (50, 1024, 676, 1178), 1330, q); d = ImageDraw.Draw(im)
        if q > .5: d.text((540, 1745), 'Leitura real de 24/10/2026 · valor de referência', font=F(32, 'Medium'), fill=GREY, anchor='mm')
    cabeca(im, t); balao(im, t, c); return im
def frame(n):
    t = n / FPS
    if t >= CORPO - 1e-6: return ld(f'{D}f/o/{min(NO, n - round(CORPO * FPS) + 1):03d}.jpg')
    return cena(t, [c for c in C if c['ini'] <= t + 1e-6][-1])
NT = round(CORPO * FPS) + NO
print('corpo', round(CORPO, 2), 'total', round(NT / FPS, 2)); print(' '.join(f"{c['n']}:{c['ini']:.2f}" for c in C))
if MODE == 'stills':
    ts = [0] + [c['ini'] + (c['fim'] - c['ini']) * .62 for c in C] + [C[16]['ini'] + .6, C[16]['fim'] - .3, C[19]['fim'] - .3]; m = Image.new('RGB', (8 * 250, 3 * 445))
    for i, t in enumerate(ts): m.paste(frame(int(t * FPS)).resize((246, 437), Image.LANCZOS), (i % 8 * 250, i // 8 * 445))
    m.save(D + 'v2stills.jpg', quality=92)
elif MODE == 'capa':
    im = FUNDO.copy()
    for nm, sx, rot in (('explorar', -1, 9), ('perfil', 1, -9)): cola(im, MINI[nm], 540 + sx * 265, 1010, rot)
    cola(im, MINI['binder'], 540, 950); tubo(im, 2, 210, 1090, 660); 
    L = Image.new('L', (W, H), 0); ImageDraw.Draw(L).rectangle((0, 0, W, 560), fill=255); im.paste(BG, (0, 0), L.filter(ImageFilter.GaussianBlur(40))); d = ImageDraw.Draw(im); d.text((540, 345), 'O APP EM', font=F(118), fill=WHITE, anchor='mm'); d.text((540, 470), '1 MINUTO', font=F(118), fill=WHITE, anchor='mm'); im.save(D + 'LL-NP5_CAPA.png')
else:
    mus = pcm(R + 'oraculo/musica/tubo_tema_original.mp3', 2, 'loudnorm=I=-16:TP=-2').reshape(-1, 2)[:N].copy(); act = np.zeros(N, np.float32)
    for c in C: act[max(0, int((c['t0'] - .12) * SR)):int((c['t0'] + c['f'] - c['i'] + .2) * SR)] = 1
    n = int(.15 * SR); cs = np.cumsum(np.r_[np.zeros(n), act, np.zeros(n)].astype(np.float64)); act = ((cs[2 * n:] - cs[:-2 * n]) / (2 * n))[:N]; act = np.pad(act, (0, N - len(act))); mus *= (.62 * 10 ** (-act))[:, None].astype(np.float32); f = int(.6 * SR); mus[-f:] *= np.linspace(1, 0, f)[:, None]
    fx = np.zeros(N, np.float32); rng = np.random.default_rng(1); x = np.arange(int(.3 * SR)) / SR; wh = np.convolve(rng.normal(0, 1, len(x)), np.ones(14) / 14, 'same') * np.sin(np.pi * x / .3) ** 2; x = np.arange(int(.05 * SR)) / SR; tk = np.sin(2 * np.pi * 1400 * x) * np.exp(-x * 90)
    for c in C:
        s, g = (wh, .14) if c['n'] in ('tres', 'ler', 'faltam', 'jogar', 'explorar', 'binder', 'lives', 'perfil', 'agora', 'aponte') else (tk, .12); i = int(max(0, c['ini'] - .05) * SR); fx[i:i + len(s)] += (s * g).astype(np.float32)
    mix = mus + (voz * 1.1 + fx)[:, None]; wv = D + 'mix5.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', wv], input=mix.astype(np.float32).tobytes(), check=True)
    L = subprocess.run(['ffmpeg', '-hide_banner', '-i', wv, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(L[L.rindex('{'):])
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-af', f"volume={-14 - float(j['input_i']):.2f}dB,alimiter=limit=0.76:level=false", '-ar', '48000', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{NT / FPS:.3f}', D + 'LL-NP5_Tutorial_Colecionador.mp4'], stdin=subprocess.PIPE)
    for i in range(NT): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
