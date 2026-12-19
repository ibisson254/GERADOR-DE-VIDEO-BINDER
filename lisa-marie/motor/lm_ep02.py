"""LM-EP02 · piloto sem voz · Elas no Multiverso: «Ela voltou depois de 30 anos» (Margaret Organ-Kean).

Derivado do lm_ep01.py com o mínimo de mudanças: personagem v2 (rosto 2K recortado por recorte_v3/recortar_v2.py),
fundo desenhado (quarto-estúdio do kf2, desfocado e escurecido), as 2 inserções-mestre do kit v2, caixas de fala «LISA»
(sem voz nem Rhubarb, COMPORTAMENTO §6) e uma grelha de cortes no tempo da música.

Sem música: grelha a 100 BPM e clique de metrónomo no lugar da faixa (brief §9). Com --musica: mede o BPM e o 1.º tempo
forte da faixa e encaixa cada evento do plano no tempo mais próximo dessa grelha.

uso:
  python3 -I lisa-marie/motor/lm_ep02.py --camadas DIR --cartas DIR [--musica F.mp3] [--sem-clique]
         [--saida F.mp4] [--previa] [--capa F.png]
"""
import argparse
import json
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
KIT = os.path.join(RAIZ, 'lisa-marie', 'kit', 'personagem_v2')
EP = os.path.join(RAIZ, 'lisa-marie', 'episodios', 'lm-ep02_piloto_margaret_organ_kean')
FPS, W, H, SR = 30, 1080, 1920, 48000

ap = argparse.ArgumentParser()
ap.add_argument('--camadas', required=True)
ap.add_argument('--cartas', required=True)
ap.add_argument('--musica', default=None)
ap.add_argument('--sem-clique', action='store_true', help='sem música: só SFX, sem o clique de metrónomo')
ap.add_argument('--saida', default='LM-EP02_piloto_916.mp4')
ap.add_argument('--previa', action='store_true')
ap.add_argument('--capa', default=None)
ap.add_argument('--corpo', default=None, help='reaproveita um corpo de vídeo já renderizado (só refaz o som)')
ap.add_argument('--fontes', default=None, help='pasta com Anton-Regular.ttf, se não estiver no sistema')
ARGS = ap.parse_args()

CARVAO, MARFIM = (23, 21, 27), (243, 235, 221)
ROSA, PETROLEO = (239, 79, 145), (83, 191, 192)


def _fonte(nome, cands):
    for c in cands:
        if c and os.path.exists(c):
            return c
    raise SystemExit('falta a fonte ' + nome)


ANTON = _fonte('Anton', ['/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',
                         ARGS.fontes and os.path.join(ARGS.fontes, 'Anton-Regular.ttf')])
INTER_B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
INTER_XB = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
INTER_K = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
INTER_SB = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
_fc = {}


def F(p, s):
    if (p, s) not in _fc:
        _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def eout(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


# ---------------------------------------------------------------- grelha do beat
BPM_BASE = 100.0                 # grelha de desenho; com --musica, cada evento vai para o tempo forte real mais próximo
PASSO = 60 / BPM_BASE


def mede_musica(path):
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '22050', '-f', 's16le', '-'])
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 512
    n = len(x) // hop
    e = np.array([np.sqrt((x[i * hop:(i + 1) * hop] ** 2).mean()) for i in range(n)])
    on = np.maximum(0, np.diff(np.log(e + 1e-4), prepend=0))
    on -= on.mean()
    fr = 22050 / hop
    ac = np.correlate(on, on, 'full')[len(on) - 1:]
    lags = np.arange(len(ac)) / fr
    ok = (lags > 60 / 160) & (lags < 60 / 70)
    per = lags[ok][np.argmax(ac[ok])]
    bpm = 60 / per
    k = int(round(per * fr))
    fases = [on[p::k].sum() for p in range(k)]
    t0 = int(np.argmax(fases)) / fr
    return bpm, t0


if ARGS.musica:
    BPM, T0 = mede_musica(ARGS.musica)
else:
    BPM, T0 = BPM_BASE, 0.0
BEAT = 60 / BPM


def B(k):
    """Tempo do evento desenhado no beat k da grelha base, encaixado no tempo forte real mais próximo."""
    alvo = k * PASSO
    if not ARGS.musica:
        return alvo
    n = round((alvo - 0) / BEAT)
    return round(n * BEAT, 4)       # o vídeo começa no 1.º tempo forte (a música entra cortada em T0)


# planos: (nome, beat de início). Alvos do brief §7 encaixados na grelha de 100 BPM.
PLANOS_B = [('abertura', 0), ('lisa_peraí', 3), ('flip_antigas', 8), ('lisa_parou', 16), ('ins_cidade', 20),
            ('lisa_voltou', 26), ('kf3_carta', 29), ('flip_regresso', 32), ('lisa_leitura', 35), ('lisa_pergunta', 40),
            ('ins_vinil', 46)]
FIM_B = 52
PLANOS = [(n, B(k), B(PLANOS_B[i + 1][1]) if i + 1 < len(PLANOS_B) else B(FIM_B)) for i, (n, k) in enumerate(PLANOS_B)]
RESPIRO = 0.3
DUR_CORPO = PLANOS[-1][2] + RESPIRO
T_AGULHA = B(51)                       # «FOI PRO AR» e a agulha (inserção 2, ~3,0 s do clipe)
AGULHA_CLIPE = 3.0

# caixas de fala (tempo de leitura: 0,35 s/palavra, mínimo 1,2 s; ficam até ao corte)
CAIXAS = {
    'lisa_peraí': (4, 'Peraí. Essa carta é de 1996.'),
    'lisa_parou': (16, 'Aí ela parou de ilustrar Magic.'),
    'lisa_voltou': (26, '…ela voltou.'),
    'lisa_leitura': (35, 'Pra mim? Lenda não se aposenta.'),
    'lisa_pergunta': (40, 'Que artista antiga você quer de volta?'),
}
FLIPS = [B(11), B(14)]                 # flip_antigas: Ivory Tower → Autumn Willow → Tranquility


def plano_de(tt):
    for i, (n, a, b) in enumerate(PLANOS):
        if a <= tt < b:
            return i, n, a, b
    n, a, b = PLANOS[-1]
    return len(PLANOS) - 1, n, a, b


# ---------------------------------------------------------------- recursos
FACE_C = (745, 1300)               # centro do rosto na base_X (1536×2752): entre os olhos (y 1260) e a boca (y 1540)
BOCA_DY, QUEIXO_DY = 240, 340      # boca e queixo abaixo do centro, em px da base_X


def _rosto_composto():
    """base_X inteira + zona do rosto de cada expressão (elipse com 45 px de transição): cabelo, roupa e contorno
    ficam sempre os da base, e a Lisa é a mesma em todos os planos."""
    base = Image.open(os.path.join(ARGS.camadas, 'base_X.png')).convert('RGBA')
    m = Image.new('L', base.size, 0)
    ImageDraw.Draw(m).ellipse((230, 980, 1260, 1730), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(45))
    # bordas do recorte que tocam os limites da imagem (ombros, fundo) dissolvem-se em 90 px
    a = np.asarray(base.split()[3], np.float32)
    hh, ww = a.shape
    rx = np.minimum(np.arange(ww), ww - 1 - np.arange(ww)) / 90
    ry = (hh - 1 - np.arange(hh)) / 140
    a = a * np.clip(rx, 0, 1)[None, :] * np.clip(ry, 0, 1)[:, None]
    fade = Image.fromarray(a.astype(np.uint8))
    out = {}
    for n in ('base_X', 'boca_C', 'boca_E', 'olhos_fechados', 'exp_curiosidade', 'exp_surpresa', 'exp_admiracao',
              'exp_ironia', 'exp_pensar'):
        if n == 'base_X':
            im = base.copy()
        else:
            e = Image.open(os.path.join(ARGS.camadas, n + '.png')).convert('RGBA')
            im = base.copy()
            im.paste(e, (0, 0), Image.composite(e.split()[3], Image.new('L', base.size, 0), m))
        im.putalpha(Image.fromarray(np.minimum(np.asarray(im.split()[3]), np.asarray(fade))))
        out[n] = im
    return out


ROSTO = _rosto_composto()
_esc_cache = {}


def rosto_esc(nome, s):
    k = (nome, round(s, 3))
    if k not in _esc_cache:
        im = ROSTO[nome]
        _esc_cache[k] = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return _esc_cache[k]


SOMBRA = {}


def sombra(s):
    if s not in SOMBRA:
        a = rosto_esc('base_X', s).split()[3].filter(ImageFilter.GaussianBlur(26))
        sh = Image.new('RGBA', a.size, (0, 0, 0, 0))
        sh.putalpha(a.point(lambda v: int(v * 0.45)))
        SOMBRA[s] = sh
    return SOMBRA[s]


def C(n):
    return Image.open(os.path.join(ARGS.cartas, n)).convert('RGBA')


CARTA = {'led': C('lion_s_eye_diamond_307.png'), 'ivory': C('ivory_tower_53.png'), 'willow': C('autumn_willow_83.png'),
         'tranq': C('tranquility_261.png'), 'sygg': C('sygg_s_command_244.png')}
CW, CH = CARTA['led'].size

# fundo desenhado: quarto-estúdio do kf2 (só a zona sem a Lisa: discos e candeeiro), desfocado e escurecido
_kf2 = Image.open(os.path.join(KIT, 'keyframes', 'kf2_vinil.png')).convert('RGB').crop((1130, 560, 1536, 1282))
FUNDO = []
for flip_h in (False, True):
    f = _kf2.resize((int(W * 1.08), int(H * 1.08)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
    f = Image.eval(f, lambda v: int(v * 0.78))
    FUNDO.append((f.transpose(Image.FLIP_LEFT_RIGHT) if flip_h else f).convert('RGBA'))


def fundo(tt, var=0):
    f = FUNDO[var]
    dx = int((f.width - W) / 2 + 22 * math.sin(tt / 3.1))
    dy = int((f.height - H) / 2 + 14 * math.cos(tt / 3.7))
    return f.crop((dx, dy, dx + W, dy + H))


# kf3 com a carta do regresso composta na mão (perspetiva nos 4 cantos, oclusão da mão, luz suave)
def _kf3_composto():
    import cv2
    from scipy import ndimage
    kf = np.asarray(Image.open(os.path.join(KIT, 'keyframes', 'kf3_carta_em_branco.png')).convert('RGB')).astype(np.float32)
    quad = np.float32([[247, 648], [487, 610], [568, 962], [305, 996]])
    card = np.asarray(CARTA['sygg'].convert('RGB')).astype(np.float32)
    h, w = card.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), quad)
    war = cv2.warpPerspective(card, M, (kf.shape[1], kf.shape[0]), flags=cv2.INTER_AREA)
    msk = cv2.warpPerspective(np.ones((h, w), np.float32), M, (kf.shape[1], kf.shape[0]))
    ref = np.median(kf[msk > 0.99], axis=0)
    occ = (np.sqrt(((kf - ref) ** 2).sum(2)) > 38) & (msk > 0)
    occ = ndimage.binary_opening(occ, iterations=2)
    lab, n = ndimage.label(occ)
    tam = ndimage.sum(occ, lab, range(1, n + 1))
    occ = ndimage.binary_closing(np.isin(lab, 1 + np.nonzero(tam > 800)[0]), iterations=3)
    pm = Image.new('L', (kf.shape[1], kf.shape[0]), 0)        # polegar e dedos (desenho à mão sobre o kf3)
    ImageDraw.Draw(pm).polygon([(x, y + 500) for x, y in [(225, 445), (255, 425), (300, 413), (350, 417), (388, 435),
                                                          (407, 458), (400, 478), (375, 487), (340, 488), (330, 500),
                                                          (310, 510), (225, 520)]], fill=1)
    occ = occ | (np.asarray(pm) > 0)
    a = ndimage.gaussian_filter(np.clip(msk - occ, 0, 1), 0.8)[..., None]
    war = war * np.array([0.86, 0.9, 0.98]) + np.array([4, 8, 14])
    yy, xx = np.mgrid[0:kf.shape[0], 0:kf.shape[1]]
    luz = np.exp(-(((xx - 380) / 260) ** 2 + ((yy - 700) / 260) ** 2))[..., None] * 28
    out = kf * (1 - a) + (war + luz) * a
    im = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    return im.convert('RGBA')


KF3 = _kf3_composto()


class Clipe:
    """Inserção 720p do kit, ampliada para 1080×1920 (≈1,5×), lida quadro a quadro a 30 fps."""

    def __init__(self, path, ss):
        self.path, self.ss, self.proc, self.ult = path, ss, None, None

    def reset(self):
        self.proc = None

    def quadro(self):
        if self.proc is None:
            vf = f'fps={FPS},scale={W}:-2:flags=lanczos,crop={W}:{H},eq=saturation=0.92'
            pre = ['-ss', str(max(0.0, self.ss))]
            self.proc = subprocess.Popen(['ffmpeg', '-v', 'error'] + pre + ['-i', self.path, '-vf', vf, '-f', 'rawvideo',
                                          '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        raw = self.proc.stdout.read(W * H * 3)
        if len(raw) == W * H * 3:
            self.ult = Image.frombytes('RGB', (W, H), raw).convert('RGBA')
        return self.ult.copy()


INS1 = Clipe(os.path.join(KIT, 'insercoes', 'ins1_cidade.mp4'), 0.2)
P8 = [p for p in PLANOS if p[0] == 'ins_vinil'][0]
INS2 = Clipe(os.path.join(KIT, 'insercoes', 'ins2_vinil.mp4'), AGULHA_CLIPE - (T_AGULHA - P8[1]))


# ---------------------------------------------------------------- Lisa
def T(x, y): return np.array([[1, 0, x], [0, 1, y], [0, 0, 1]], float)
def Sc(s): return np.array([[s, 0, 0], [0, s, 0], [0, 0, 1]], float)


def pinta(canvas, img, M):
    inv = np.linalg.inv(M)
    canvas.alpha_composite(img.transform((W, H), Image.AFFINE, tuple(inv[:2].ravel()), resample=Image.BICUBIC))


def lisa(frame, tt, nome, s, fx, fy, punch=1.0, tremor=0.0):
    """Rosto v2 em recorte: respiração (0,5 %, 3 s), punch-in, tremor de câmara. (fx, fy) = centro do rosto no ecrã."""
    resp = 1 + 0.005 * math.sin(2 * math.pi * tt / 3.0)
    img = rosto_esc(nome, s)
    cx, cy = FACE_C[0] * s, FACE_C[1] * s
    ox = tremor * math.sin(tt * 97) if tremor else 0
    oy = tremor * math.cos(tt * 83) if tremor else 0
    # o corpo «respira» a partir de baixo; o punch-in é da câmara, à volta do centro do ecrã
    cam = T(W / 2, H / 2) @ Sc(punch) @ T(-W / 2 + ox, -H / 2 + oy)
    L = T(fx, fy + (img.height - cy) * (1 - resp)) @ Sc(resp) @ T(-cx, -cy)
    pinta(frame, sombra(round(s, 3)), cam @ T(-16, 20) @ L)
    pinta(frame, img, cam @ L)
    g = Image.new('RGBA', (W, 420), CARVAO + (255,))
    g.putalpha(Image.linear_gradient('L').resize((W, 420)).point(lambda v: int(235 * (v / 255) ** 1.5)))
    frame.alpha_composite(g, (0, H - 420))


PISCAR = []                        # piscadelas irregulares (2–4 s), 3–4 quadros, fora das trocas de expressão
_rng = np.random.default_rng(19122026)


def _piscadelas():
    for n, a, b in PLANOS:
        if not n.startswith('lisa_'):
            continue
        t = a + 0.9 + _rng.uniform(0, 0.5)
        while t < b - 0.3:
            PISCAR.append((t, int(_rng.integers(3, 5))))
            t += _rng.uniform(2.0, 4.0)


_piscadelas()


def piscando(tt):
    for t0, nq in PISCAR:
        if t0 <= tt < t0 + nq / FPS:
            return True
    return False


# ---------------------------------------------------------------- cartas e Flip 3D (como no lm_ep01)
def _persp(pa, pb):
    A = []
    for (x, y), (X, Y) in zip(pa, pb):
        A += [[x, y, 1, 0, 0, 0, -X * x, -X * y], [0, 0, 0, x, y, 1, -Y * x, -Y * y]]
    return tuple(np.linalg.solve(np.array(A, float), np.array(pb).reshape(8)))


def painel(frame, img, ang, cx, cy, esc=1.0, sombra_a=165):
    w0, h0 = int(img.width * esc), int(img.height * esc)
    src = img if esc == 1.0 else img.resize((w0, h0), Image.LANCZOS)
    a = math.radians(ang)
    ww = max(2, int(w0 * abs(math.cos(a))))
    persp = 0.12 * math.sin(a)
    s2 = src.resize((ww, h0), Image.LANCZOS) if ww != w0 else src
    if ang:
        hl, hr = h0 * (1 - max(0, persp)), h0 * (1 + min(0, persp))
        d = (h0 - hl) / 2, (h0 - hr) / 2
        s2 = s2.transform((ww, h0), Image.PERSPECTIVE,
                          _persp([(0, d[0]), (ww, d[1]), (ww, h0 - d[1]), (0, h0 - d[0])], [(0, 0), (ww, 0), (ww, h0), (0, h0)]),
                          Image.BICUBIC)
    sh = Image.new('RGBA', (ww + 80, h0 + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 54, ww + 40, h0 + 54), int(30 * esc), fill=(0, 0, 0, sombra_a))
    frame.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)), (int(cx - ww / 2 - 40), int(cy - h0 / 2 - 40)))
    frame.alpha_composite(s2, (int(cx - ww / 2), int(cy - h0 / 2)))


def flip(frame, ant, nova, t0, tt, cx, cy, esc=1.0, dur=0.34):
    k = (tt - t0) / dur
    if k >= 1:
        painel(frame, nova, 0, cx, cy, esc)
    elif k < 0.5:
        painel(frame, ant, ease(k * 2) * 90, cx, cy, esc)
    else:
        painel(frame, nova, -90 + ease((k - .5) * 2) * 90, cx, cy, esc)


_fundo_carta = {}


def fundo_carta(k):
    """Fundo das cartas em ecrã cheio: a própria arte, muito desfocada e escura (nada de banco de imagens)."""
    if k not in _fundo_carta:
        c = CARTA[k].convert('RGB').crop((60, 110, 685, 580)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
        _fundo_carta[k] = Image.eval(c, lambda v: int(v * 0.38)).convert('RGBA')
    return _fundo_carta[k].copy()


# ---------------------------------------------------------------- texto
def txt_impacto(frame, linhas, y, size, cores=None, t0=None, tt=None, sombra_=True):
    d = ImageDraw.Draw(frame, 'RGBA')
    k = 1.0 if t0 is None else eout((tt - t0) / 0.12)
    for i, l in enumerate(linhas):
        sz = size
        while d.textlength(l, font=F(ANTON, sz)) > W - 120:
            sz -= 2
        f = F(ANTON, sz)
        cor = (cores[i] if cores else MARFIM)
        yy = y + (1 - k) * 18
        if sombra_:
            d.text((W / 2 + 4, yy + 6), l, font=f, fill=(0, 0, 0, int(170 * k)), anchor='ma')
        d.text((W / 2, yy), l, font=f, fill=cor + (int(255 * k),), anchor='ma')
        y += int(sz * 1.08)
    return y


def selo(frame, txt, cx, y, fundo_=ROSA, cor=CARVAO, size=34, t0=None, tt=None):
    k = 1.0 if t0 is None else eout((tt - t0) / 0.15)
    if k <= 0:
        return
    d = ImageDraw.Draw(frame, 'RGBA')
    f = F(INTER_K, size)
    w = d.textlength(txt, font=f) + 44
    off = (1 - k) * 14
    d.rounded_rectangle((cx - w / 2, y + off, cx + w / 2, y + size + 30 + off), 10, fill=fundo_ + (int(250 * k),))
    d.text((cx, y + (size + 30) / 2 + off), txt, font=f, fill=cor + (int(255 * k),), anchor='mm')


def credito(frame, linha1, y, t0=None, tt=None):
    k = 1.0 if t0 is None else eout((tt - t0) / 0.2)
    d = ImageDraw.Draw(frame, 'RGBA')
    d.text((W / 2, y), linha1, font=F(INTER_B, 30), fill=MARFIM + (int(235 * k),), anchor='ma')


def rodape(frame):
    ImageDraw.Draw(frame, 'RGBA').text((W / 2, 1712), 'Cartas © Wizards of the Coast · conteúdo de fã não oficial',
                                       font=F(INTER_SB, 22), fill=MARFIM + (170,), anchor='mm')


def bug(frame):
    d = ImageDraw.Draw(frame, 'RGBA')
    d.rounded_rectangle((60, 150, 342, 206), 12, fill=CARVAO + (200,))
    d.ellipse((78, 170, 94, 186), fill=ROSA)
    d.text((108, 160), 'LISA MARIE NO AR', font=F(INTER_B, 26), fill=MARFIM + (230,))


def caixa(frame, txt, t0, tt, cx, y, boca):
    """Caixa de fala editorial: marfim, texto carvão, rótulo LISA em rosa, cauda para a boca, pop de 3 quadros."""
    if tt < t0:
        return
    nq = int((tt - t0) * FPS)
    esc = [0.92, 0.96, 0.985][nq] if nq < 3 else 1.0
    f = F(INTER_XB, 54)
    tmp = ImageDraw.Draw(Image.new('RGB', (1, 1)))
    palavras, linhas, cur = txt.split(), [], ''
    for p in palavras:
        if tmp.textlength((cur + ' ' + p).strip(), font=f) > 820:
            linhas.append(cur)
            cur = p
        else:
            cur = (cur + ' ' + p).strip()
    linhas.append(cur)
    larg = max(tmp.textlength(l, font=f) for l in linhas) + 76
    alt = 62 + len(linhas) * 64 + 26
    pad = 60
    im = Image.new('RGBA', (int(larg) + 2 * pad, alt + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, y0 = pad, pad
    # cauda: triângulo da borda de cima da caixa em direção à boca
    bx = max(x0 + 70, min(x0 + larg - 70, boca[0] - (cx - larg / 2) + pad))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 10, x0 + larg, y0 + alt + 10), 26, fill=(0, 0, 0, 120))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.polygon([(bx - 26, y0 + 4), (bx + 26, y0 + 4), (bx + 6, y0 - 46)], fill=MARFIM + (255,))
    d.rounded_rectangle((x0, y0, x0 + larg, y0 + alt), 26, fill=MARFIM + (255,))
    d.text((x0 + 38, y0 + 20), 'LISA', font=F(INTER_K, 26), fill=ROSA + (255,))
    yy = y0 + 58
    for l in linhas:
        d.text((x0 + 38, yy), l, font=f, fill=CARVAO + (255,))
        yy += 64
    if esc != 1.0:
        im = im.resize((int(im.width * esc), int(im.height * esc)), Image.BICUBIC)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(y - pad * esc)))
    return (cx - larg / 2, y, cx + larg / 2, y + alt)


def etiqueta_leitura(frame, x, y, t0, tt):
    k = eout((tt - t0) / 0.2)
    if k <= 0:
        return
    d = ImageDraw.Draw(frame, 'RGBA')
    f = F(INTER_K, 24)
    w = d.textlength('LEITURA DA LISA', font=f) + 32
    d.rounded_rectangle((x, y, x + w, y + 44), 8, fill=PETROLEO + (int(240 * k),))
    d.text((x + w / 2, y + 22), 'LEITURA DA LISA', font=f, fill=CARVAO + (int(255 * k),), anchor='mm')


GRAO = [Image.fromarray(np.random.default_rng(s).normal(128, 40, (H // 2, W // 2)).clip(0, 255).astype(np.uint8)).resize((W, H))
        for s in range(6)]


def grao(frame, f):
    g = GRAO[f % 6].convert('RGBA')
    g.putalpha(16)
    return Image.alpha_composite(frame, g)


def punch(tt, t_beat, alvo=1.05):
    return 1.0 + (alvo - 1.0) * ease((tt - t_beat) / 0.15) if tt >= t_beat else 1.0


# ---------------------------------------------------------------- composição
def plano_lisa(tt, a, b, nome):
    kb, txt = CAIXAS[nome]
    tc = B(kb)
    if nome == 'lisa_peraí':          # GP; curiosidade quando a caixa entra
        im = fundo(tt, 0)
        expr = 'exp_curiosidade' if tt >= tc else 'base_X'
        s, fx, fy, pk = 0.83, 690, 830, B(5)
        tremor = 0
    elif nome == 'lisa_parou':        # médio-curto; pensar
        im = fundo(tt, 1)
        expr = 'exp_pensar'
        s, fx, fy, pk = 0.62, 500, 960, B(17)
        tremor = 0
    elif nome == 'lisa_voltou':       # GP; surpresa contida (boca E) com tremor curto
        im = fundo(tt, 0)
        expr = 'exp_surpresa'
        s, fx, fy, pk = 0.83, 560, 830, B(27)
        tremor = 1.6 if tt - a < 0.35 else 0
    elif nome == 'lisa_leitura':      # médio-curto; admiração, as duas artes em miniatura
        im = fundo(tt, 1)
        expr = 'exp_admiracao'
        s, fx, fy, pk = 0.60, 540, 1010, B(36)
        tremor = 0
    else:                             # GP para a câmara; ironia → boca C na pergunta
        im = fundo(tt, 0)
        expr = 'boca_C' if B(42) <= tt < B(42) + 0.4 else 'exp_ironia'
        s, fx, fy, pk = 0.83, 520, 830, B(41)
        tremor = 0
    if piscando(tt):
        expr = 'olhos_fechados'
    lisa(im, tt, expr, s, fx, fy, punch(tt, pk, 1.05), tremor)
    if nome == 'lisa_peraí':          # a carta em miniatura à frente, do lado para onde ela olha
        painel(im, CARTA['led'], -8 * (1 - eout((tt - a) / 0.3)), 175, 700, 0.30, sombra_a=170)
    if nome == 'lisa_leitura':
        kk = eout((tt - a) / 0.25)
        painel(im, CARTA['led'], 0, 330, 420 + (1 - kk) * 40, 0.29, sombra_a=150)
        painel(im, CARTA['sygg'], 0, 750, 420 + (1 - kk) * 40, 0.29, sombra_a=150)
        selo(im, '1996', 330, 590, PETROLEO, size=28)
        selo(im, '2026', 750, 590, ROSA, size=28)
    # caixa por baixo do queixo, cauda para a boca; nunca tapa boca nem olhos
    z = punch(tt, pk, 1.05)
    boca = (W / 2 + (fx - 25 * s - W / 2) * z, H / 2 + (fy + BOCA_DY * s - H / 2) * z)
    queixo = H / 2 + (fy + QUEIXO_DY * s - H / 2) * z
    caixa(im, txt, tc, tt, W / 2, int(queixo + 58), boca)
    if nome == 'lisa_leitura' and tt >= tc:
        etiqueta_leitura(im, 120, int(queixo) - 6, tc, tt)
    bug(im)
    if nome == 'lisa_peraí':
        d = ImageDraw.Draw(im, 'RGBA')
        k = eout((tt - a) / 0.25) * (1 - eout((tt - (b - 0.3)) / 0.3))
        d.rounded_rectangle((60, 220, 60 + 470 * k, 262), 8, fill=CARVAO + (210,))
        if k > 0.9:
            d.text((80, 228), 'ELAS NO MULTIVERSO', font=F(INTER_K, 24), fill=PETROLEO)
    return im


def frame(f):
    tt = f / FPS
    i, nome, a, b = plano_de(tt)
    tl = tt - a
    if tt >= PLANOS[-1][2]:                                # respiro de 0,3 s antes do fecho
        im = INS2.quadro()
        k = 1 - (tt - PLANOS[-1][2]) / RESPIRO
        im = Image.blend(Image.new('RGBA', (W, H), CARVAO + (255,)), im, max(0, k) * 0.7 + 0.3)
        txt_impacto(im, ['FOI PRO AR.'], 1270, 150, [ROSA])
        return grao(im, f)
    if nome == 'abertura':
        im = fundo_carta('led')
        esc = 1.0
        z = 1.0 + 0.02 * tl / (b - a)
        painel(im, CARTA['led'], 0, W / 2, 1000, esc * z)
        txt_impacto(im, ['QUEM PINTOU', 'SUMIU QUASE 30 ANOS'], 150, 104, [MARFIM, ROSA])
        selo(im, 'MIRAGE · 1996', W / 2 - 170, 1548, MARFIM, CARVAO, size=32)
        selo(im, 'LISTA RESERVADA', W / 2 + 175, 1548, PETROLEO, CARVAO, size=32)
        credito(im, 'Lion\'s Eye Diamond · Arte: Margaret Organ-Kean', 1636)
        rodape(im)
    elif nome == 'flip_antigas':
        seq = [('ivory', 'Ivory Tower · Antiquities · 1994'), ('willow', 'Autumn Willow · Homelands · 1995'),
               ('tranq', 'Tranquility · Tempest · 1997')]
        j = 0 if tt < FLIPS[0] else (1 if tt < FLIPS[1] else 2)
        im = fundo_carta(seq[j][0])
        cx, cy, esc = W / 2, 960, 0.92
        if j == 0:
            flip(im, CARTA['led'], CARTA['ivory'], a, tt, cx, cy, esc)
        else:
            flip(im, CARTA[seq[j - 1][0]], CARTA[seq[j][0]], FLIPS[j - 1], tt, cx, cy, esc)
        txt_impacto(im, ['MARGARET ORGAN-KEAN'], 150, 96, [MARFIM])
        selo(im, '+20 CARTAS · 1994–1997', W / 2, 270, ROSA, CARVAO, size=40, t0=B(9), tt=tt)
        t_lab = a if j == 0 else FLIPS[j - 1]
        selo(im, seq[j][1], W / 2, 1460, MARFIM, CARVAO, size=30, t0=t_lab + 0.2, tt=tt)
        credito(im, 'Arte: Margaret Organ-Kean', 1550, t_lab + 0.2, tt)
        rodape(im)
    elif nome == 'ins_cidade':
        im = INS1.quadro()
        z = 1.0 + 0.04 * tl / (b - a)
        if z != 1:
            im = im.resize((int(W * z), int(H * z)), Image.BICUBIC).crop((int(W * (z - 1) / 2), int(H * (z - 1) / 2),
                                                                         int(W * (z - 1) / 2) + W, int(H * (z - 1) / 2) + H))
        g = Image.new('RGBA', (W, H), CARVAO + (70,))
        im.alpha_composite(g)
        y = 520
        for k, (palavra, cor) in enumerate((('30', ROSA), ('ANOS', MARFIM), ('DEPOIS…', MARFIM))):
            tk = B(20 + k)
            if tt >= tk:
                y = txt_impacto(im, [palavra], y, 230 if k == 0 else 190, [cor], t0=tk, tt=tt)
            else:
                y += int((230 if k == 0 else 190) * 1.08)
    elif nome == 'kf3_carta':
        z = 1.0 + 0.06 * ease(tl / (b - a))
        cx, cy = 410, 800                                        # centro da carta no kf3 (2K)
        ww, hh = W / z, H / z
        x0 = min(max(0, 0 + (cx - 0) * (1 - 1 / z)), KF3.width - ww)
        y0 = min(max(0, 0 + (cy - 0) * (1 - 1 / z)), KF3.height - hh)
        im = KF3.crop((int(x0), int(y0), int(x0 + ww), int(y0 + hh))).resize((W, H), Image.BICUBIC)
        selo(im, 'LORWYN ECLIPSED · 2026', W / 2, 1480, ROSA, CARVAO, size=38, t0=a + 0.1, tt=tt)
    elif nome == 'flip_regresso':
        im = fundo_carta('sygg')
        flip(im, CARTA['led'], CARTA['sygg'], a, tt, W / 2, 960, 0.92)
        txt_impacto(im, ['1996 → 2026'], 150, 96, [MARFIM])
        selo(im, 'Sygg\'s Command · Lorwyn Eclipsed · 2026', W / 2, 1460, MARFIM, CARVAO, size=30, t0=a + 0.3, tt=tt)
        credito(im, 'Arte: Margaret Organ-Kean', 1550, a + 0.3, tt)
        rodape(im)
    elif nome == 'ins_vinil':
        im = INS2.quadro()
        g = Image.new('RGBA', (W, H), CARVAO + (40,))
        im.alpha_composite(g)
        if tt >= B(47):
            txt_impacto(im, ['SAIU DO ARQUIVO.'], 1150, 120, [MARFIM], t0=B(47), tt=tt)
        if tt >= T_AGULHA:
            txt_impacto(im, ['FOI PRO AR.'], 1270, 150, [ROSA], t0=T_AGULHA, tt=tt)
    else:
        im = plano_lisa(tt, a, b, nome)
    return grao(im, f)


# ---------------------------------------------------------------- som: música (ou clique), SFX do motor
def gera_sfx(dur):
    tot = np.zeros(int(dur * SR), np.float32)
    rng = np.random.default_rng(7)

    def tt_(d): return np.arange(int(d * SR)) / SR

    def add(s, t0, g=1.0):
        i = int(t0 * SR)
        if i < len(tot):
            tot[i:i + len(s)] += (s * g)[:len(tot) - i]

    x = tt_(0.6)                                                 # impacto da abertura: grave + ruído curto
    imp = np.sin(2 * np.pi * (55 + 40 * np.exp(-x * 20)) * x) * np.exp(-x * 6) * 0.9
    imp += np.convolve(rng.normal(0, 1, len(x)), np.ones(12) / 12, 'same') * np.exp(-x * 30) * 0.35
    x = tt_(0.07)                                                # pop da caixa
    pop = np.sin(2 * np.pi * (700 + 900 * x / 0.07) * x) * np.exp(-x * 55) * 0.35
    x = tt_(0.3)                                                 # whoosh do Flip
    wh = np.convolve(rng.normal(0, 1, len(x)), np.ones(30) / 30, 'same') * np.sin(np.pi * x / 0.3) ** 2 * 0.5
    x = tt_(0.04)                                                # clique da agulha
    agulha = (rng.normal(0, 1, len(x)) * np.exp(-x * 160) * 0.8 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 80) * 0.5)
    x = tt_(0.25)                                                # batida de palavra (30 / ANOS / DEPOIS)
    bat = np.sin(2 * np.pi * (90 + 60 * np.exp(-x * 25)) * x) * np.exp(-x * 14) * 0.55
    add(imp, 0.0)
    for nome, (kb, _) in CAIXAS.items():
        add(pop, B(kb))
    for t in [PLANOS[2][1]] + FLIPS + [[p for p in PLANOS if p[0] == 'flip_regresso'][0][1]]:
        add(wh, t - 0.02)
    for k in range(3):
        add(bat, B(20 + k), 0.8)
    add(bat, B(47), 0.6)
    add(agulha, T_AGULHA)
    # estalido de vinil a partir da agulha, que liga ao fecho e se apaga em 1,5 s depois do corte
    t_ini, t_fim = T_AGULHA, DUR_CORPO + 1.5
    n = int((t_fim - t_ini) * SR)
    cr = np.zeros(n, np.float32)
    idx = rng.integers(0, n, int((t_fim - t_ini) * 38))
    cr[idx] = rng.normal(0, 1, len(idx)) * 0.5
    cr = np.convolve(cr, np.exp(-np.arange(40) / 6), 'same')
    cr += np.convolve(rng.normal(0, 1, n), np.ones(8) / 8, 'same') * 0.012
    env = np.clip((np.arange(n) / SR) / 0.05, 0, 1) * np.clip((t_fim - t_ini - np.arange(n) / SR) / 1.5, 0, 1)
    add(cr * env, t_ini, 0.6)
    return tot


def clique(dur):
    tot = np.zeros(int(dur * SR), np.float32)
    x = np.arange(int(0.03 * SR)) / SR
    for k in range(int(DUR_CORPO / PASSO) + 1):
        t = k * PASSO
        f0 = 1500 if k % 4 == 0 else 1000
        s = np.sin(2 * np.pi * f0 * x) * np.exp(-x * 160) * (0.22 if k % 4 == 0 else 0.14)
        i = int(t * SR)
        tot[i:i + len(s)] += s[:max(0, len(tot) - i)]
    return tot


def lufs(sig):
    """LUFS integrado (BS.1770) pela medição do ffmpeg."""
    tmp = ARGS.saida.replace('.mp4', '_med.wav')
    escreve(tmp, sig)
    out = subprocess.run(['ffmpeg', '-v', 'info', '-i', tmp, '-af', 'ebur128', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    os.remove(tmp)
    v = [l for l in out.splitlines() if l.strip().startswith('I:')]
    return float(v[-1].split()[1])


def escreve(path, sig):
    with wave.open(path, 'w') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(sig, -1, 1) * 32767).astype(np.int16).tobytes())


def audio(path, dur):
    sfx = gera_sfx(dur)
    if ARGS.musica:
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(T0), '-i', ARGS.musica, '-t', str(dur), '-ac', '1',
                                       '-ar', str(SR), '-f', 's16le', '-'])
        fundo_ = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
        fundo_ = np.pad(fundo_, (0, max(0, len(sfx) - len(fundo_))))[:len(sfx)]
        x = np.arange(len(sfx)) / SR
        fundo_ *= np.minimum(1, x / 0.05) * np.clip((dur - x) / 1.5, 0, 1)
        alvo_fundo = -17.0                                          # a música conduz: −16 a −18 LUFS
    elif ARGS.sem_clique:
        fundo_, alvo_fundo = None, None
    else:
        fundo_, alvo_fundo = clique(dur), -24.0                    # clique só como guia de ritmo
    if fundo_ is not None:
        fundo_ *= 10 ** ((alvo_fundo - lufs(fundo_)) / 20)
        mix = fundo_ + sfx * 10 ** ((-19 - lufs(sfx)) / 20)
    else:
        mix = sfx
    escreve(path, master(mix))


def limita(x, teto):
    """Limitador com antecipação de 5 ms (envolvente de mínimo + média), sem distorção audível nos SFX curtos."""
    from scipy import ndimage
    n = int(0.005 * SR)
    g = np.minimum(1.0, teto / np.maximum(np.abs(x), 1e-9))
    g = ndimage.minimum_filter1d(g, 2 * n + 1)
    g = np.convolve(g, np.ones(n) / n, 'same')
    return np.clip(x * g, -teto, teto)


def master(x, alvo=-14.0, teto_db=-2.0):
    """Ganho por bisseção até o sinal limitado medir −14 LUFS (±0,1); teto de amostra −2 dBFS (pico verdadeiro < −1 dBTP)."""
    teto = 10 ** (teto_db / 20)
    x = x / max(1e-6, np.abs(x).max())
    lo, hi = -10.0, 40.0
    for _ in range(14):
        mid = (lo + hi) / 2
        l = lufs(limita(x * 10 ** (mid / 20), teto))
        if abs(l - alvo) < 0.1:
            break
        lo, hi = (mid, hi) if l < alvo else (lo, mid)
    return limita(x * 10 ** (mid / 20), teto)


# ---------------------------------------------------------------- saída
GRELHA = {'bpm': round(BPM, 2), 'bpm_base': BPM_BASE, 't0_musica': round(T0, 3), 'musica': os.path.basename(ARGS.musica) if ARGS.musica else None,
          'planos': [{'plano': n, 'ini': round(a, 3), 'fim': round(b, 3), 'beat_base': k} for (n, a, b), (_, k) in zip(PLANOS, PLANOS_B)],
          'caixas': [{'plano': n, 'entra': round(B(kb), 3), 'sai': round([p for p in PLANOS if p[0] == n][0][2], 3), 'texto': t,
                      'palavras': len(t.split()), 'min_leitura_s': round(max(1.2, 0.35 * len(t.split())), 2)}
                     for n, (kb, t) in CAIXAS.items()],
          'flips': [round(x, 3) for x in FLIPS], 'agulha_foi_pro_ar': round(T_AGULHA, 3), 'respiro': RESPIRO,
          'dur_corpo': round(DUR_CORPO, 3), 'piscadelas': [round(p[0], 2) for p in PISCAR]}

if ARGS.capa:
    im = fundo(0.0, 0)
    lisa(im, 0.0, 'exp_curiosidade', 0.83, 680, 720)      # tudo dentro do corte 3:4 da grelha (y 240–1680)
    painel(im, CARTA['led'], -6, 215, 930, 0.40, sombra_a=190)
    txt_impacto(im, ['30 ANOS', 'DEPOIS'], 1215, 200, [ROSA, MARFIM])
    bug(im)
    im.convert('RGB').save(ARGS.capa)
    print('capa', ARGS.capa)
    sys.exit(0)

if ARGS.previa:
    marcos = sorted({round(a + 0.05, 2) for n, a, b in PLANOS} | {round((a + b) / 2, 2) for n, a, b in PLANOS} |
                    {round(B(kb) + 0.5, 2) for kb, _ in CAIXAS.values()} | {round(x + 0.5, 2) for x in FLIPS} |
                    {round(T_AGULHA + 0.2, 2), round(DUR_CORPO - 0.05, 2)})
    fr = []
    for tt in marcos:
        INS1.reset(), INS2.reset()
        _, nome, a, b = plano_de(tt)
        clip = INS1 if nome == 'ins_cidade' else (INS2 if nome == 'ins_vinil' or tt >= PLANOS[-1][2] else None)
        if clip:
            ss0 = clip.ss
            clip.ss = ss0 + (tt - a)
        im = frame(int(tt * FPS)).convert('RGB').resize((270, 480))
        if clip:
            clip.ss = ss0
        ImageDraw.Draw(im).text((6, 6), f'{tt:.2f}s', fill=(255, 255, 0), font=F(INTER_B, 18))
        fr.append(im)
    n = len(fr)
    col = 8
    folha = Image.new('RGB', (270 * col, 480 * ((n + col - 1) // col)), CARVAO)
    for k, im in enumerate(fr):
        folha.paste(im, ((k % col) * 270, (k // col) * 480))
    folha.save(ARGS.saida.replace('.mp4', '_folha.jpg'), quality=88)
    json.dump(GRELHA, open(ARGS.saida.replace('.mp4', '_grelha.json'), 'w'), indent=1, ensure_ascii=False)
    print('prévia ok', f'{DUR_CORPO:.2f} s', len(marcos), 'quadros')
    sys.exit(0)

corpo_mp4 = ARGS.corpo or ARGS.saida.replace('.mp4', '_corpo.mp4')
wav = ARGS.saida.replace('.mp4', '_audio.wav')
if not ARGS.corpo:
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS),
                             '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', corpo_mp4],
                            stdin=subprocess.PIPE)
    for f in range(int(round(DUR_CORPO * FPS))):
        proc.stdin.write(frame(f).tobytes())
    proc.stdin.close()
    proc.wait()
outro = os.path.join(RAIZ, 'comum', 'outro', 'outro_binder_916.mp4')
d_out = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', outro]))
dur = DUR_CORPO + d_out
audio(wav, dur)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', corpo_mp4, '-i', outro, '-i', wav, '-filter_complex',
                '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                '-ar', '48000', '-shortest', '-movflags', '+faststart', ARGS.saida], check=True)
if not ARGS.corpo:
    os.replace(corpo_mp4, ARGS.saida.replace('.mp4', '_corpo.mp4'))
json.dump(GRELHA, open(ARGS.saida.replace('.mp4', '_grelha.json'), 'w'), indent=1, ensure_ascii=False)
print('render:', ARGS.saida, f'{dur:.2f} s')
