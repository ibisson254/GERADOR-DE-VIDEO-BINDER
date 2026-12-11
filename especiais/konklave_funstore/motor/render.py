"""MB-ESP07 · «A Baixada também tem sua mesa» · motor de render (Mana & Burn × TUBO, Konklave FunStore).
Uso: python3 render.py prev t1 t2 …   → out/prev_<t>.png
     python3 render.py video ini fim saida.mp4   → vídeo sem áudio (intervalo em segundos)
Cenário: foto do Cinema Center (fundo, baixa resolução intencional) + foto real do fliper recortada (ecrã).
Personagens: sprites do kit Mana & Burn (spr/), TUBO v2 (oraculo/assets). Nada gerado por IA."""
import json, math, sys, subprocess, pathlib, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps

W, H, FPS = 1080, 1920, 30
D = pathlib.Path(__file__).parent; OUT = D / 'out'; OUT.mkdir(exist_ok=True)
REPO = pathlib.Path('/home/claude/repo')
FONT = '/usr/share/fonts/opentype/inter/'
def F(s, w='Bold'): return ImageFont.truetype(FONT + f'Inter-{w}.otf', int(s))
TL = json.load(open(D / 'timeline.json')); LIN = TL['linhas']
VERDE = (16, 185, 129); FOSF = (0, 255, 65); INK = (5, 10, 16); AMARELO = (255, 216, 74); VERM = (226, 59, 46); BRANCO = (255, 255, 255)
COR = {'tubo': VERDE, 'burn': (240, 90, 70), 'mana': AMARELO}
NOME = {'tubo': 'TUBO', 'burn': 'BURN', 'mana': 'MANA'}

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def smooth(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
_BYID = {l['i']: l for l in LIN}
def lin(i): return _BYID[i]          # v3: i = número da fala na v2 (0–32)
def wt(i, palavra, k=0):
    """tempo de início da k-ésima palavra que começa por `palavra` na linha i"""
    c = [w['s'] for w in lin(i)['palavras'] if w['w'].lower().strip('.,!?:;"«»…').startswith(palavra.lower())]
    return c[min(k, len(c) - 1)]

# ---------------- tempos-chave (v3: recalculados do timeline.json com C1–C6) ----------------
T_FIM_FALAS = TL['fim_falas']
T_MAPA0 = lin(3)['t0'] - 0.40                 # entra no tubo
T_DADOS_CUT = lin(6)['t0'] - 0.20             # mapa → dados, dentro do tubo (C1: sem sair para o palco)
T_TUBO1 = lin(6)['t1'] + 0.25                 # sai do tubo
T_MAPA1, T_DADOS0, T_DADOS1 = T_DADOS_CUT, T_DADOS_CUT, T_TUBO1   # compatibilidade com audio.py
F_FIM = lin(31)['t1']                         # v5: fim da frase da Mana (C12: sem a fala 32)
T_PERG0 = F_FIM + 0.40                        # pergunta da comunidade
T_DESL0, T_DESL1, T_PONTO, TOTAL = F_FIM + 3.40, F_FIM + 3.58, F_FIM + 3.70, F_FIM + 3.85   # fliper desliga → ponto verde
T_CONT0 = 1e9                                 # (v4) sem contagem nem ficha
DIVE = 0.45; ZT = 0.35                        # mergulho no terminal; aproximação entre planos
T_AB = min(2.5, [w['e'] for w in LIN[0]['palavras'] if w['w'].lower().startswith('competitivo')][0])
REF = 357                                     # largura de referência da tipografia do ecrã (v1/v2)

# ---------------- cenário ----------------
cin = Image.open(D / 'src/cinema.jpg').convert('RGB')
esc = H / cin.height
BGBIG = cin.resize((int(cin.width * esc), H), Image.BILINEAR)      # ampliação simples: o grão é intencional
BGBIG = ImageEnhance.Brightness(BGBIG).enhance(0.52)   # v3: 0,62 → 0,52
BGBIG = np.array(BGBIG)
vig = np.zeros((H, W), np.float32); cv2.ellipse(vig, (W // 2, H // 2 - 100), (640, 1050), 0, 0, 360, 1.0, -1)   # v3: vinheta mais fechada
vig = cv2.GaussianBlur(vig, (0, 0), 220); vig = (0.45 + 0.55 * vig / vig.max())[..., None]
BX_CENTRO = int(190 * esc - W / 2)                                  # «CINEMAS» ao centro
BX_INI = int(60 * esc - W / 2) if 60 * esc - W / 2 > 0 else 0

FL = Image.open(D / 'src/fliper_cut.png').convert('RGBA')
FLS = 420 / 160                                   # v3 (plano GERAL): ecrã com 420 px
FLW, FLH = int(FL.width * FLS), int(FL.height * FLS)
FLX, FLY = 620 - 177 * FLS, 650 - 182 * FLS      # centro do ecrã em (620, 650): ecrã abaixo das caixas de 3 linhas
FLIP = FL.resize((FLW, FLH), Image.LANCZOS); FLX, FLY = int(round(FLX)), int(round(FLY))
SX0, SY0, SX1, SY1 = [int(v) for v in (FLX + 97 * FLS, FLY + 122 * FLS, FLX + 257 * FLS, FLY + 242 * FLS)]
SW, SH = SX1 - SX0, SY1 - SY0
SMASK = Image.new('L', (SW, SH), 0); ImageDraw.Draw(SMASK).rounded_rectangle((0, 0, SW - 1, SH - 1), 26, fill=255)
SMASK = SMASK.filter(ImageFilter.GaussianBlur(1.5))
# reflexo da foto (o brilho do vidro fica por cima do conteúdo)
_g = np.array(FLIP.crop((SX0 - FLX, SY0 - FLY, SX1 - FLX, SY1 - FLY)).convert('RGB')).astype(np.float32)
_l = _g.mean(2); GLARE = np.clip((_l - 130) / 90, 0, 1)[..., None] * 0.6
GLARE_RGB = _g

def palco_base(bx):
    bg = BGBIG[:, bx:bx + W].astype(np.float32) * vig
    im = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    ds.ellipse((FLX + int(40 * FLS), FLY + FLH - int(25 * FLS), FLX + FLW - int(20 * FLS), FLY + FLH + int(20 * FLS)), fill=(0, 0, 0, 150))
    ds.ellipse((20, 1745, 780, 1820), fill=(0, 0, 0, 150))       # v3: sombra de contacto da dupla
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    im.alpha_composite(FLIP, (FLX, FLY))
    return im
BASE_FIX = palco_base(BX_CENTRO)

# ---------------- dupla (sprites do kit) ----------------
SPR = {}
SPS, SPDX, SPDY = 1.15, -118, 488      # v3: dupla 1,35× da v2; rostos entre y 1050 e 1300
def sprite(nome):
    if nome not in SPR:
        im = Image.open(D / f'spr/{nome}.png').convert('RGBA')
        im = im.resize((int(W * SPS), int(H * SPS)), Image.LANCZOS)
        c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c.alpha_composite(im.crop((0, 0, W - max(0, SPDX), H - SPDY)) if False else im, (SPDX if SPDX > 0 else 0, 0)) if False else None
        full = Image.new('RGBA', (W, H), (0, 0, 0, 0)); full.alpha_composite(im, dest=(max(0, SPDX), SPDY), source=(max(0, -SPDX), 0))
        SPR[nome] = verde(full)
    return SPR[nome]

def verde(im, x0=100, x1=760):
    """v3: brilho verde do ecrã no lado direito dos sprites (≤ 12 %)"""
    a = np.array(im).astype(np.float32); al = a[..., 3:4] / 255
    g = np.clip((np.arange(im.width) - x0) / (x1 - x0), 0, 1)[None, :, None] * 0.12
    a[..., :3] = a[..., :3] * (1 - g * al) + np.array([0, 255, 120], np.float32) * g * al
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
SPLIT = 337                                         # coluna vazia entre a Mana (esq.) e o Burn (dir.) no sprite
FACE = {'mana': (230, 552), 'burn': (485, 645)}     # centro do rosto no sprite 1080×1920 (medido pela cor da pele)
CLS = 1.9
CLOSE_CACHE = {}
def sprite_close(nome, quem):
    k = (nome, quem)
    if k not in CLOSE_CACHE:
        im = Image.open(D / f'spr/{nome}.png').convert('RGBA')
        a = np.array(im); 
        if quem == 'mana': a[:, SPLIT:, 3] = 0
        else: a[:, :SPLIT, 3] = 0
        im = Image.fromarray(a).resize((int(W * CLS), int(H * CLS)), Image.LANCZOS)
        fx, fy = FACE[quem]; ox, oy = int(540 - fx * CLS), int(1050 - fy * CLS)
        full = Image.new('RGBA', (W, H), (0, 0, 0, 0)); full.alpha_composite(im.crop((max(0, -ox), max(0, -oy), max(0, -ox) + W, max(0, -oy) + H)), (max(0, ox), max(0, oy)))
        CLOSE_CACHE[k] = verde(full, 300, 1000)
    return CLOSE_CACHE[k]
# envelope das vozes (boca e LED)
ENV = {}
for l in LIN:
    a, sr = None, 48000
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', l['arq'], '-f', 's16le', '-ac', '1', '-ar', str(sr), '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = int(sr / FPS); e = [float(np.sqrt(np.mean(x[i:i + n] ** 2))) if len(x[i:i + n]) else 0 for i in range(0, len(x), n)]
    m = max(e) or 1; ENV[l['i']] = [v / m for v in e]
def falante(t):
    for l in LIN:
        if l['t0'] <= t < l['t1']: return l
    return None
def nivel(t):
    l = falante(t)
    if not l: return None, 0.0
    e = ENV[l['i']]; k = int((t - l['t0']) * FPS)
    return l, (e[k] if k < len(e) else 0.0)

# estado da dupla por linha (sprites: choque, manafala, quer, calma, olha, genial, desconf)
ESTADO = {1: 'quer', 4: 'quer', 7: 'desconf', 9: 'quer', 11: 'genial', 14: 'quer', 18: 'genial', 22: 'calma',
          24: 'desconf', 29: 'desconf'}   # v5: fala 32 cortada (C12)
def estado_dupla(t):
    l = falante(t)
    if l is None:
        prev = [x for x in LIN if x['t1'] <= t]
        if prev and prev[-1]['quem'] == 'burn' and t - prev[-1]['t1'] < 0.5: return ESTADO.get(prev[-1]['i'], 'olha'), None
        return 'olha', None   # v5: depois da frase, Mana e Burn a olhar (estado «olha» do kit)
    if l['quem'] == 'burn': return ESTADO.get(l['i'], 'quer'), 'burn'
    if l['quem'] == 'mana': return 'manafala' if l['i'] in (13, 15, 17, 19, 21, 23, 26, 28, 30, 31) else 'calma', 'mana'
    return 'olha', None
def boca(v):
    return 'open' if v > 0.55 else ('mid' if v > 0.22 else 'closed')

# ---------------- conteúdos do ecrã ----------------
def logo_k(r):
    L = Image.open(D / 'src/logo_big.jpg').convert('RGB').crop((540 - 352, 965 - 352, 540 + 352, 965 + 352)).resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    o = L.convert('RGBA'); o.putalpha(m); return o
LOGO_CACHE = {}
def LOGO(r):
    if r not in LOGO_CACHE: LOGO_CACHE[r] = logo_k(r)
    return LOGO_CACHE[r]
def moana(r):
    M = Image.open(D / 'src/moana_fb.jpg').convert('RGB').crop((540 - 212, 580 - 212, 540 + 212, 580 + 212)).resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    o = M.convert('RGBA'); o.putalpha(m); return o
MOANA = moana(300)
KB = {}
CT = Image.open(D / 'src/command_tower.png').convert('RGBA')
PRE = Image.open(D / 'src/konklave_ig.jpg').convert('RGB').crop((726, 1737, 1080, 2212))
BLOGO = Image.open(REPO / 'manaburn/logo/logo_mark.png').convert('RGBA')
TUBO_IMG = Image.open(REPO / 'oraculo/assets/tubo_mestra_v2_916.png').convert('RGB')
TUBO_CROP = (200, 440, 860, 1000); TLED = (587.1, 847.0)

_TG = json.load(open(REPO / 'oraculo/assets/tubo_mestra_v2.json'))
_SCR = _TG['SCR']; _EYES = _TG['EYES']
MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
GLY = '0123456789ABCDEF#*+=<>/:'
_rng = np.random.default_rng(503)
RAIN = [dict(x=k / 17, y=_rng.uniform(0, 300), v=_rng.uniform(40, 90)) for k in range(18)]   # 18 colunas, como x=500..736 passo 14
RAINV = np.load(D / 'src/chuva_loop.npy', mmap_mode='r')
TILE_W, TILE_H, FEA = 540, 640, 40                     # v5: mosaico 2 × 3 (ladrilho 960×720 × 0,889 → glifos ≈18 px)
_TW = np.ones((TILE_H + FEA, TILE_W + FEA), np.float32)
_r = np.linspace(0, 1, FEA)
_TW[:, :FEA] *= _r[None, :]; _TW[:, -FEA:] *= _r[::-1][None, :]; _TW[:FEA, :] *= _r[:, None]; _TW[-FEA:, :] *= _r[::-1][:, None]
_OFF = [0.0, 1.7, 3.1, 0.9, 2.4, 3.8]
def chuva_full(t, inten):
    """v5: chuva do fundador em 1080×1920 sem esticar: mosaico 2 colunas × 3 linhas, com fundido de 40 px e desfasamento de tempo"""
    acc = np.zeros((H + FEA, W + FEA, 3), np.float32); wsum = np.zeros((H + FEA, W + FEA), np.float32)
    for q in range(6):
        cx, cy = q % 2, q // 2
        f = np.asarray(RAINV[ridx(t, _OFF[q])])
        sc = max((TILE_W + FEA) / f.shape[1], (TILE_H + FEA) / f.shape[0])
        r = cv2.resize(f, (int(f.shape[1] * sc) + 1, int(f.shape[0] * sc) + 1), interpolation=cv2.INTER_AREA)
        oy, ox = (r.shape[0] - TILE_H - FEA) // 2, (r.shape[1] - TILE_W - FEA) // 2
        tile = r[oy:oy + TILE_H + FEA, ox:ox + TILE_W + FEA].astype(np.float32)
        y0, x0 = cy * TILE_H, cx * TILE_W
        acc[y0:y0 + TILE_H + FEA, x0:x0 + TILE_W + FEA] += tile * _TW[..., None]
        wsum[y0:y0 + TILE_H + FEA, x0:x0 + TILE_W + FEA] += _TW
    out = acc / np.maximum(wsum, 1e-3)[..., None]
    o = FEA // 2
    return out[o:o + H, o:o + W] * inten   # v4: chuva do vídeo do fundador (0–5,5 s, loop de 4,5 s com fundido de 1 s)
def _vel(t):
    if T_MAPA0 <= t < T_DADOS_CUT: return 0.8          # mapa
    if T_DADOS_CUT <= t < T_TUBO1: return 1.0          # dados
    if t >= F_FIM: return 0.6                          # fim (suave)
    l = falante(t)
    return 1.4 if (l and l['i'] in (2, 8, 16)) else 1.0  # confiante
_DT = 1 / 120
_FASE = np.concatenate([[0.0], np.cumsum([_vel(k * _DT) * _DT for k in range(int((TOTAL + 2) / _DT))])])
def fase(t): return _FASE[min(len(_FASE) - 1, max(0, int(t / _DT)))]
def ridx(t, off=0.0): return int((fase(t) + off) * 24) % len(RAINV)
def chuva(t, w, h, inten=1.0, vel=1.0, jit=0):
    f = np.asarray(RAINV[ridx(t)])   # v5: fase contínua (a velocidade vem de _vel), igual no vidro e no terminal
    a = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) * inten
    if jit: a = np.roll(a, jit, axis=1)
    return a
def sobre_chuva(cont, t, w, h, inten=0.30):
    """v4: prova por cima da chuva (a ~30 %), com uma faixa escura translúcida atrás do conteúdo"""
    base = Image.fromarray(chuva(t, w, h, inten).clip(0, 255).astype(np.uint8)).convert('RGBA')
    bb_ = cont.getchannel('A').getbbox()
    if bb_:
        x0, y0, x1, y1 = bb_; mx, my = int(0.06 * w), int(0.06 * h)
        band = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(band).rounded_rectangle((max(0, x0 - mx), max(0, y0 - my), min(w - 1, x1 + mx), min(h - 1, y1 + my)), int(0.05 * w), fill=(0, 0, 0, 150))
        base.alpha_composite(band.filter(ImageFilter.GaussianBlur(max(1, w // 120))))
    base.alpha_composite(cont)
    return base.convert('RGB')
_FC = {}
def tubo_face(t, w, h, expr='normal', v=0.0, ouvir=False, inten_fix=None):
    """v3: o vidro do fliper é o rosto do TUBO: fundo #050A10 + scanlines, chuva de código fósforo, olhos #10B981.
    Proporções de tubo_frame (mc_render.py) e de tubo_mestra_v2.json (EYES dentro de SCR), escaladas ao ecrã."""
    sc = w / (_SCR[2] - _SCR[0])                       # escala = largura do ecrã ÷ largura do SCR da mestra
    ex0 = min(e[0] for e in _EYES); ex1 = max(e[2] for e in _EYES); k = 0.58 * w / (ex1 - ex0)
    cy = h * 0.47; ecy = (min(e[1] for e in _EYES) + max(e[3] for e in _EYES)) / 2
    eyes = [((e[0] - ex0) * k + w * 0.21, (e[1] - ecy) * k + cy, (e[2] - ex0) * k + w * 0.21, (e[3] - ecy) * k + cy) for e in _EYES]
    jit = int(6 * sc * math.sin(t * 47)) if expr == 'erro' else 0
    # v4: chuva do vídeo do fundador sempre por baixo (a falar: forte e a pulsar com a voz; a ouvir: ~40 %)
    vel = 1.4 if expr == 'confiante' else (0.6 if expr == 'suave' else 1.0)
    inten = 0.40 if (ouvir and expr != 'erro') else 0.70 + 0.30 * v
    if inten_fix is not None: inten = inten_fix
    a = chuva(t, w, h, inten, vel, jit)
    m = np.zeros((h, w), np.float32)
    for e in eyes: cv2.rectangle(m, (int(e[0] - 10 * sc), int(e[1] - 10 * sc)), (int(e[2] + 10 * sc), int(e[3] + 8 * sc)), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(1.0, 6 * sc))
    a *= (1 - 0.85 * m)[..., None]
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im, 'RGBA')
    for y in range(0, h, max(2, int(4 * w / REF))): d.line((0, y, w, y), fill=(0, 0, 0, 70))
    # halo da voz (~12 px)
    if v > 0.05 and not ouvir:
        for e in eyes:
            for r in range(1, 4):
                d.rectangle((e[0] - 4 * r * sc / 2.6, e[1] - 4 * r * sc / 2.6, e[2] + 4 * r * sc / 2.6, e[3] + 4 * r * sc / 2.6), outline=(16, 185, 129, int(70 * v / r)), width=max(1, int(4 * sc / 2.6)))
    lid = 0.0; bt = t % 4.3
    if bt < 0.14: lid = math.sin(bt / 0.14 * math.pi)
    if expr == 'confiante': lid = max(lid, 0.22)
    if expr == 'contas': lid = max(lid, 0.5)
    if expr == 'suave': lid = max(lid, 0.3)
    px = -0.25 if ouvir else 0.0; py = 0.22 if expr == 'contas' else 0.0
    def olhos(dd, cor, dx=0):
        for i, e in enumerate(eyes):
            x0, y0, x1, y1 = e[0] + dx + jit, e[1], e[2] + dx + jit, e[3]
            ew, eh = x1 - x0, y1 - y0
            dd.rectangle((x0, y0, x1, y1), fill=cor)
            pw = ew * 0.30; cx = (x0 + x1) / 2 + px * ew; cyy = (y0 + y1) / 2 + py * eh
            dd.rectangle((cx - pw / 2, cyy - pw / 2, cx + pw / 2, cyy + pw / 2), fill=(4, 18, 12, 255))
            if lid > 0.01:
                hh = (eh + 4 * sc) * lid
                if expr == 'confiante' and lid < 0.5 and i == 1: hh *= 0.4
                dd.rectangle((x0 - 3 * sc, y0 - 3 * sc, x1 + 3 * sc, y0 - 3 * sc + hh), fill=INK + (255,))
                dd.line((x0 - 3 * sc, y0 - 3 * sc + hh, x1 + 3 * sc, y0 - 3 * sc + hh), fill=(16, 185, 129, 160), width=max(1, int(3 * sc)))
    if expr == 'erro':
        lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        olhos(dl, (255, 40, 40, 170), dx=8 * sc); olhos(dl, (0, 255, 65, 170), dx=-8 * sc)
        im = Image.alpha_composite(im.convert('RGBA'), lay).convert('RGB')
        if int(t * 12) % 3 == 0:
            y = random.Random(int(t * 30)).randint(0, h - 20); s_ = im.crop((0, y, w, y + int(18 * sc))); im.paste(s_, (int(14 * sc), y))
    else:
        olhos(d, VERDE + (255,))
    return im

def texto_tela(linhas, w, h, cor=AMARELO, sub=None, fundo=(12, 14, 24), logo=False, pisca=None, t=0):
    z = w / REF                                    # v2: tudo escala com a resolução do conteúdo
    if z < 1.5: sub = None                         # v2 (item 4): em plano geral o «sub» (pequeno demais) sai
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)   # v4: transparente, por cima da chuva
    ys = h / 2 + z * (-(len(linhas) - 1) * 23 - (14 if sub else 0) + (20 if logo else 0))
    if logo:
        r = int(34 * z); lg = LOGO(r); im.paste(lg, (w // 2 - r, int(ys - 95 * z)), lg)
    for k, s in enumerate(linhas):
        if pisca and int(t * 3) % 2 == 1 and k == pisca - 1: continue
        f = F(z * (44 if len(s) <= 12 else (36 if len(s) <= 17 else 28)), 'ExtraBold')
        d.text((w / 2 + 2 * z, ys + k * 48 * z + 3 * z), s, font=f, fill=(0, 0, 0), anchor='mm')
        d.text((w / 2, ys + k * 48 * z), s, font=f, fill=cor, anchor='mm')
    if sub: d.text((w / 2, h - 34 * z), sub, font=F(20 * z, 'SemiBold'), fill=(200, 200, 210), anchor='mm')
    return im

def imagem_tela(img, w, h, fundo=(10, 12, 18), cover=False):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); s = (max if cover else min)(w / img.width, h / img.height) * (1 if cover else 0.92)
    r = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS).convert('RGBA')
    im.alpha_composite(r, ((w - r.width) // 2, (h - r.height) // 2)); return im

def crt(im, t):
    a = np.array(im).astype(np.float32)
    a[1::3] *= 0.78
    a *= 0.96 + 0.04 * math.sin(t * 50)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    v = 1 - 0.35 * (((xx - a.shape[1] / 2) / (a.shape[1] / 2)) ** 2 + ((yy - a.shape[0] / 2) / (a.shape[0] / 2)) ** 2)
    a = a * v[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def ecra(t, w=None, h=None):
    """v4: conteúdo do ecrã; as provas ficam por cima da chuva"""
    w = w or SW; h = h or SH
    r = _ecra(t, w, h)
    return sobre_chuva(r, t, w, h) if r.mode == 'RGBA' else r

def _ecra(t, w, h):
    l, v = nivel(t)
    vt = v if (l and l['quem'] == 'tubo') else 0.0
    def T(expr='normal', ouvir=False): return tubo_face(t, w, h, expr, vt, ouvir)
    i = l['i'] if l else None
    # gancho: carta lida pelo TUBO
    if t < T_AB + 1.5:
        im = sobre_chuva(imagem_tela(CT, w, h), t, w, h, 0.35); d = ImageDraw.Draw(im, 'RGBA')
        y = int((t * 0.9 % 1) * h); d.rectangle((0, y, w, y + 3), fill=FOSF + (200,)); d.rectangle((0, 0, w, y), fill=(0, 255, 65, 28))
        if t > T_AB + 1.0:
            u = (t - T_AB - 1.0) / 0.5; im = Image.blend(im, T(), ease(u))
        return im
    if t >= F_FIM:   # v5: depois da frase, o TUBO nos olhos, suave, a olhar para a câmara, chuva a 40 %
        return tubo_face(t, w, h, 'suave', 0.0, ouvir=False, inten_fix=0.40)
    if i is None:   # entre falas: o estado da fala anterior
        prev = [x for x in LIN if x['t1'] <= t]
        return ecra(prev[-1]['t1'] - 0.02, w, h) if prev else T()
    if i == 10: return T('erro')
    if i in (0, 2, 8, 12, 16, 20, 27):   # TUBO a falar (v3: o vidro é o rosto do TUBO)
        return T('confiante' if i in (2, 8, 16) else ('suave' if i == 20 else ('contas' if i == 27 else 'normal')))
    if i == 9:   # prova: contra-ataque do Burn
        ws = [('mes', ['MESÃO DE', 'COMMANDER']), ('guerra', ['GUERRA DE', 'ESTIRPES']), ('menozada', ['MENOZADA', 'DA KoN']), ('intervalo', ['INSERT', 'COIN'])]
        cur = None
        for p, txt in ws:
            if t >= wt(9, p) - 0.05: cur = (p, txt)
        if cur is None: return T(ouvir=True)
        if cur[0] == 'intervalo': return texto_tela(cur[1], w, h, cor=FOSF, pisca=2, t=t, sub='INTERVALO DA RODADA')
        return texto_tela(cur[1], w, h, logo=True)
    if i == 13 and t >= wt(13, 'tubo') - 0.05:
        if t < wt(13, 'burn') - 0.05: return texto_tela(['TORNEIO', 'JUNTA A MESA'], w, h, cor=VERDE, sub='NO SÁBADO')
        return texto_tela(['COMUNIDADE', 'TRAZ DE VOLTA'], w, h, cor=AMARELO, sub='NO SÁBADO SEGUINTE')
    if i == 17: return texto_tela(['DESDE', '2012'], w, h, logo=True, cor=BRANCO)        # C4: só a data
    if i == 18:
        if t < wt(18, 'conclave') - 0.05: return texto_tela(['KONKLAVE'], w, h, logo=True, cor=BRANCO)
        if t < wt(18, 'lugar') - 0.05: return texto_tela(['CONCLAVE'], w, h, cor=AMARELO, sub='lugar de reunião')
        return imagem_tela(LOGO(int(110 * w / REF)), w, h, fundo=(14, 40, 36))
    if i == 19:
        if t < wt(19, 'moana') - 0.1: return imagem_tela(LOGO(int(110 * w / REF)), w, h, fundo=(14, 40, 36))
        z = w / REF; im = Image.new('RGB', (w, h), (18, 18, 24))
        kb = KB.get('moana', 1.0)
        r = int(95 * z * kb); M2 = MOANA.resize((2 * r, 2 * r), Image.LANCZOS); im.paste(M2, (w // 2 - r, int(10 * z) - (r - int(95 * z))), M2)
        if z >= 1.5:
            d = ImageDraw.Draw(im); d.text((w / 2, h - 44 * z), 'MOANA RAPHAEL', font=F(26 * z, 'ExtraBold'), fill=BRANCO, anchor='mm')
            d.text((w / 2, h - 18 * z), 'DONO DA KONKLAVE', font=F(18 * z, 'Bold'), fill=AMARELO, anchor='mm')
        return im
    if i == 22:
        if t < wt(22, 'pré') - 0.05: return imagem_tela(BLOGO, w, h, fundo=(8, 20, 16))
        if t < wt(22, 'standard') - 0.05: return texto_tela(['PRÉ-RELEASE'], w, h, cor=BRANCO, logo=True)
        return texto_tela(['STANDARD'], w, h, cor=BRANCO, logo=True)
    if i in (30, 31):
        return texto_tela(['DESAFIOS'] if i == 30 else ['MOTIVOS', 'PRA VOLTAR'], w, h, cor=VERDE if i == 30 else AMARELO, logo=True)
    return T(ouvir=True)   # Burn ou Mana a falar sem prova: o TUBO ouve (sem chuva, pupilas à esquerda)

# ---------------- legendas (caixa cinza, texto branco) ----------------
def paginas(l):
    ps, cur = [], []
    for w in l['palavras']:
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        if (w['w'][-1] in '.!?…' and len(txt) > 18) or len(txt) > 52: ps.append(cur); cur = []
    if cur: ps.append(cur)
    k = 0                                      # v2 (item 6): nenhuma página com uma só palavra
    while k < len(ps):
        if len(ps[k]) == 1 and len(ps) > 1:
            if k > 0: ps[k - 1] += ps.pop(k); continue
            ps[1] = ps[0] + ps[1]; ps.pop(0); continue
        k += 1
    out = []
    for k, p in enumerate(ps):
        t1 = ps[k + 1][0]['s'] if k + 1 < len(ps) else l['t1'] + 0.25
        out.append((p[0]['s'] - 0.05, t1, ' '.join(x['w'] for x in p)))
    return out
PAGS = [(l, p) for l in LIN for p in paginas(l)]
def quebra(txt, f, larg):
    ws, ls, cur = txt.split(), [], ''
    for w in ws:
        s = (cur + ' ' + w).strip()
        if f.getlength(s) > larg and cur: ls.append(cur); cur = w
        else: cur = s
    ls.append(cur); return ls
def legenda(im, t, topo=250):
    for l, (a, b, txt) in PAGS:
        if a <= t < b:
            d = ImageDraw.Draw(im, 'RGBA'); f = F(50, 'Bold'); ls = quebra(txt, f, 860)
            hh = 70 + 62 * len(ls)
            d.rounded_rectangle((60, topo, 1020, topo + hh), 26, fill=(28, 30, 36, 225))
            d.text((96, topo + 20), NOME[l['quem']], font=F(30, 'ExtraBold'), fill=COR[l['quem']])
            for k, s in enumerate(ls): d.text((96, topo + 58 + k * 62), s, font=f, fill=BRANCO)
            return
def caixa(im, linhas, topo, cor=BRANCO, tam=56, alfa=235):
    d = ImageDraw.Draw(im, 'RGBA'); f = F(tam, 'ExtraBold')
    hh = 50 + int(tam * 1.18) * len(linhas)
    d.rounded_rectangle((60, topo, 1020, topo + hh), 28, fill=(28, 30, 36, alfa))
    for k, s in enumerate(linhas): d.text((540, topo + 25 + int(tam * 1.18) * k + tam * 0.55), s, font=f, fill=cor, anchor='mm')

# ---------------- dentro do tubo (terminal) ----------------
def terminal_base():
    im = Image.new('RGB', (W, H), INK); d = ImageDraw.Draw(im)
    for y in range(0, H, 6): d.line((0, y, W, y), fill=(9, 16, 22))
    d.text((60, 1760), '● BINDER', font=F(30, 'Bold'), fill=VERDE); d.text((1020, 1760), 'META EM CURTO', font=F(26, 'SemiBold'), fill=(70, 110, 95), anchor='ra')
    return im
TBASE = terminal_base()

# geografia real: estados (click_that_hood) e municípios do RJ (geodata-br, IBGE)
def polys(fn, filtro=None):
    g = json.load(open(D / fn)); out = []
    for f in g['features']:
        if filtro and not filtro(f): continue
        geo = f['geometry']; cs = geo['coordinates'] if geo['type'] == 'MultiPolygon' else [geo['coordinates']]
        for p in cs:
            ring = np.array(p[0], np.float64)
            if len(ring) > 400: ring = ring[::max(1, len(ring) // 400)]
            out.append((f['properties'].get('name', ''), ring))
    return out
UF = polys('geo/br_uf.json'); MUN = polys('geo/rj_mun.json')
RJ = [r for n, r in UF if n.lower().startswith('rio de janeiro')]
NI = [r for n, r in MUN if n == 'Nova Iguaçu']
PIN = (-43.45083, -22.75889)    # Nova Iguaçu (Wikipedia: 22°45′32″S 43°27′03″W); ponto de referência do centro
def bb(rings, m=0.08):
    a = np.vstack(rings); x0, y0 = a.min(0); x1, y1 = a.max(0); dx, dy = x1 - x0, y1 - y0
    return (x0 - dx * m, y0 - dy * m, x1 + dx * m, y1 + dy * m)
BB_BR = (-75.5, -34.5, -33.0, 6.0); BB_RJ = bb(RJ); BB_NI = bb(NI, 0.15)
BB_C = (PIN[0] - 0.05, PIN[1] - 0.05, PIN[0] + 0.05, PIN[1] + 0.05); BB_IC = (PIN[0] - 0.012, PIN[1] - 0.012, PIN[0] + 0.012, PIN[1] + 0.012)
def lerp_bb(a, b, u):
    u = smooth(u)
    ca = ((a[0] + a[2]) / 2, (a[1] + a[3]) / 2); cb = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    sa, sb = max(a[2] - a[0], a[3] - a[1]), max(b[2] - b[0], b[3] - b[1])
    s = math.exp(math.log(sa) * (1 - u) + math.log(sb) * u); c = (ca[0] * (1 - u) + cb[0] * u, ca[1] * (1 - u) + cb[1] * u)
    return (c[0] - s / 2, c[1] - s / 2, c[0] + s / 2, c[1] + s / 2)
MAPA_Y0, MAPA_Y1 = 520, 1480
def projetar(bbx):
    cx, cy = (bbx[0] + bbx[2]) / 2, (bbx[1] + bbx[3]) / 2; k = math.cos(math.radians(cy))
    s = min((W - 120) / ((bbx[2] - bbx[0]) * k), (MAPA_Y1 - MAPA_Y0) / (bbx[3] - bbx[1]))
    return lambda lo, la: (W / 2 + (lo - cx) * k * s, (MAPA_Y0 + MAPA_Y1) / 2 - (la - cy) * s)

def mapa(t):
    L = lin(3)
    kf = [(L['t0'] - 0.3, BB_BR), (wt(3, 'rio'), BB_BR), (wt(3, 'rio') + 0.9, BB_RJ), (wt(3, 'nova'), BB_RJ), (wt(3, 'nova') + 0.8, BB_NI),
          (wt(3, 'centro'), BB_NI), (wt(3, 'centro') + 0.7, BB_C), (wt(3, 'iguaçu', 1), BB_C), (wt(3, 'iguaçu', 1) + 0.7, BB_IC)]
    bbx = kf[0][1]
    for (a, A), (b, B) in zip(kf, kf[1:]):
        if a <= t <= b: bbx = lerp_bb(A, B, (t - a) / max(0.01, b - a)) if A != B else A
        elif t > b: bbx = B
    P = projetar(bbx)
    arr = np.zeros((H, W, 4), np.uint8)   # v5: camada transparente por cima da chuva
    def draw(rings, cor, esp, fill=None):
        for r in rings:
            pts = np.array([P(lo, la) for lo, la in r], np.float32)
            if fill is not None: cv2.fillPoly(arr, [np.round(pts * 4).astype(np.int32)], tuple(fill) + (150,), cv2.LINE_AA, shift=2)
            cv2.polylines(arr, [np.round(pts * 4).astype(np.int32)], True, tuple(cor) + (255,), esp, cv2.LINE_AA, shift=2)
    vis = lambda r: True
    draw([r for n, r in UF], (16, 120, 84), 2)
    if t > wt(3, 'rio') - 0.1:
        draw([r for n, r in MUN], (12, 90, 64), 1)
        draw(RJ, (0, 255, 65), 4, fill=(6, 40, 26))
    if t > wt(3, 'nova') - 0.1: draw(NI, (0, 255, 65), 5, fill=(8, 70, 40))
    if t > wt(3, 'brasil') - 0.1 and t < wt(3, 'rio'):
        u = (t - wt(3, 'brasil')) / 0.5
        draw([r for n, r in UF], (0, 255, 65), 2 if u < 1 else 2)
    # grelha fina nos níveis próximos
    if t > wt(3, 'centro'):
        for k in range(-6, 7):
            x = int(W / 2 + k * 90); cv2.line(arr, (x, MAPA_Y0), (x, MAPA_Y1), (10, 40, 30, 255), 1)
            y = int((MAPA_Y0 + MAPA_Y1) / 2 + k * 90)
            if MAPA_Y0 <= y <= MAPA_Y1: cv2.line(arr, (0, y), (W, y), (10, 40, 30, 255), 1)
    im = Image.fromarray(arr, 'RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    # marcador
    if t > wt(3, 'iguaçu', 1) - 0.2:
        px, py = P(*PIN); u = (t - wt(3, 'iguaçu', 1)) % 1.0
        for rr, aa in ((60 * u + 20, int(160 * (1 - u))),): d.ellipse((px - rr, py - rr, px + rr, py + rr), outline=FOSF + (aa,), width=4)
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=FOSF + (255,)); d.ellipse((px - 34, py - 34, px + 34, py + 34), fill=FOSF + (50,))
    # rótulos de nível (o atual em destaque, os anteriores em cima)
    niveis = [('brasil', 'BRASIL'), ('rio', 'RIO DE JANEIRO'), ('nova', 'NOVA IGUAÇU'), ('centro', 'CENTRO'), (('iguaçu', 1), 'IGUAÇU CENTER')]
    ativos = [n for k, n in niveis if t >= (wt(3, *k) if isinstance(k, tuple) else wt(3, k)) - 0.05]
    for k, n in enumerate(ativos[:-1] if t < wt(3, 'alvo') - 0.1 else []): d.text((60, 440 + k * 44), '› ' + n, font=F(32, 'SemiBold'), fill=(70, 150, 110))
    if ativos:
        d.text((540, 1490), ativos[-1], font=F(84, 'ExtraBold'), fill=BRANCO, anchor='mm')
    else:
        d.text((540, 1490), 'COORDENADAS', font=F(70, 'ExtraBold'), fill=(120, 200, 160), anchor='mm')
    # alvo localizado: ficha do endereço
    ta = wt(3, 'alvo')
    if t > ta - 0.1:
        u = ease((t - ta) / 0.35)
        txt = ['KONKLAVE FUNSTORE', 'IGUAÇU CENTER · LOJA 241', 'NOVA IGUAÇU · RJ']
        d.rounded_rectangle((90, 1170 + 40 * (1 - u), 990, 1430 + 40 * (1 - u)), 20, fill=(5, 20, 14, int(235 * u)), outline=FOSF + (int(255 * u),), width=3)
        nch = int((t - ta) * 40)
        k0 = 0
        for k, s in enumerate(txt):
            vis_s = s[:max(0, nch - k0)]; k0 += len(s)
            d.text((130, 1200 + k * 70 + 40 * (1 - u)), vis_s, font=F(54 if k == 0 else 42, 'ExtraBold' if k == 0 else 'Bold'), fill=FOSF if k == 0 else BRANCO)
    return im

def dados(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im, 'RGBA'); i = 6   # v5: camada transparente
    d.text((60, 260), 'DENTRO DO TUBO · @konklavefunstore', font=F(30, 'SemiBold'), fill=(70, 150, 110))
    passos = [('amostra', 'amostra'), ('standard', 'standard'), ('pré', 'pre'), ('circuito', 'circuito'), ('recap', 'recap')]
    cur = None
    for p, k in passos:
        if t >= wt(i, p) - 0.08: cur = k
    if cur is None: cur = 'amostra'
    u = ease((t - max(wt(i, p) for p, k in passos if k == cur)) / 0.3)
    if cur == 'amostra':
        d.text((540, 820), 'AMOSTRA', font=F(60, 'Bold'), fill=(150, 220, 190), anchor='mm')
        d.text((540, 960), '39', font=F(230, 'ExtraBold'), fill=BRANCO, anchor='mm')
        d.text((540, 1110), 'PUBLICAÇÕES ANALISADAS', font=F(48, 'Bold'), fill=FOSF, anchor='mm')
        d.text((540, 1200), 'não é o tamanho da comunidade', font=F(34, 'Medium'), fill=(150, 160, 170), anchor='mm')
    elif cur == 'pre':
        p = PRE.resize((560, int(560 * PRE.height / PRE.width)), Image.LANCZOS)
        sh = Image.new('RGBA', (p.width + 40, p.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((20, 20, p.width + 20, p.height + 20), fill=VERDE + (110,))
        sh = sh.filter(ImageFilter.GaussianBlur(16)); y0 = 560 + int(40 * (1 - u))
        im.alpha_composite(sh, ((W - sh.width) // 2, y0 - 20)); im.paste(p, ((W - p.width) // 2, y0))
        d = ImageDraw.Draw(im, 'RGBA'); d.text((540, y0 + p.height + 70), 'PRÉ-RELEASE DE MAGIC', font=F(56, 'ExtraBold'), fill=BRANCO, anchor='mm')
        d.text((540, y0 + p.height + 130), 'post da Konklave', font=F(32, 'Medium'), fill=(150, 160, 170), anchor='mm')
    else:
        rot = {'standard': ('STANDARD', 'campeonato'), 'circuito': ('CIRCUITO', 'LigaMagic'), 'recap': ('RECAP DE', 'CAMPEÃO')}[cur]
        d.text((540, 900 + 30 * (1 - u)), rot[0], font=F(120, 'ExtraBold'), fill=BRANCO, anchor='mm')
        d.text((540, 1040 + 30 * (1 - u)), rot[1].upper(), font=F(84, 'ExtraBold'), fill=FOSF, anchor='mm')
        if cur == 'recap':
            n = 1 + sum(1 for k in range(3) if t >= wt(i, 'campeão', k) - 0.05) - 1
            n = max(1, n)
            d.text((540, 1210), '× ' + str(n), font=F(110, 'ExtraBold'), fill=AMARELO, anchor='mm')
    # trilha de itens já mostrados
    feitos = [k for p, k in passos if t >= wt(i, p) - 0.08 and k != 'amostra']
    nomes = {'standard': 'Standard', 'pre': 'Pré-release', 'circuito': 'Circuito LigaMagic', 'recap': 'Recaps'}
    for k, n in enumerate(feitos): d.text((60, 1440 + k * 46), '✓ ' + nomes[n], font=F(34, 'SemiBold'), fill=(80, 200, 140))
    return im

# ---------------- composição (v3: planos GERAL / TUBO / TELA / CLOSE) ----------------
SCX, SCY = (SX0 + SX1) / 2, (SY0 + SY1) / 2           # centro do ecrã no plano GERAL
K_TUBO, K_TELA = 760 / SW, 800 / SW                   # ecrã com 760 / 800 px (≤ 940 em x)
C_ZOOM = (540.0, 860.0)                               # centro do ecrã nos planos TUBO e TELA
K_DIVE = W / SW                                       # mergulho: o ecrã enche a largura
PLANO = {0: 'GERAL', 1: 'CB', 2: 'TUBO', 7: 'GERAL', 8: 'TUBO', 9: 'TELA', 10: 'TUBO', 11: 'CB', 12: 'TUBO',
         13: 'GERAL', 14: 'GERAL', 15: 'CM', 16: 'TUBO', 17: 'TELA', 18: 'TELA', 19: 'TELA', 20: 'TUBO', 21: 'CM',
         22: 'TELA', 23: 'CM', 26: 'CM', 27: 'TUBO', 28: 'CM', 29: 'CB', 30: 'TELA', 31: 'GERAL'}   # v5 (item 4)
FALANTE = {'CB': 'burn', 'CM': 'mana'}
def _mudancas_tela():
    """instantes em que o conteúdo de prova muda (contam como mudança visual)"""
    m = [wt(9, p) for p in ('mes', 'guerra', 'menozada', 'intervalo')] + [wt(13, 'burn'), lin(18)['t0'], wt(18, 'lugar'),
         wt(22, 'pré'), wt(22, 'standard')]
    return sorted(m)
_PAL = sorted([(w['s'], w['e'], w['w']) for l in LIN for w in l['palavras']])
def pausa(x, jan=0.6):
    """v5 (item 3): o corte vai a meio da pausa (≥ 80 ms) mais próxima de x em ±0,6 s; sem pausa, no fim de palavra mais próximo"""
    cand = [((e0 + s1) / 2) for (s0, e0, _), (s1, e1, _) in zip(_PAL, _PAL[1:]) if s1 - e0 >= 0.08 and abs((e0 + s1) / 2 - x) <= jan]
    if cand: return min(cand, key=lambda c: abs(c - x))
    dentro = [w for w in _PAL if w[0] < x < w[1]]
    if not dentro: return x
    return min((dentro[0][1], dentro[0][0]), key=lambda c: abs(c - x))
def _segmentos():
    ordem = [l for l in LIN if l['i'] not in (3, 6)]
    segs = []
    for k, l in enumerate(ordem):
        a = l['t0'] if k else T_AB + 1.0
        b = ordem[k + 1]['t0'] if k + 1 < len(ordem) else TOTAL
        if l['i'] == 2: b = T_MAPA0
        if l['i'] == 7: a = T_TUBO1
        pl = PLANO[l['i']]
        if l['i'] == 13: segs += [(a, wt(13, 'tubo') - 0.05, 'GERAL'), (wt(13, 'tubo') - 0.05, b, 'TELA')]; continue
        if l['i'] == 30:   # v5: corte a meio da pausa entre as duas metades da tese
            b = (l['palavras'][-1]['e'] + ordem[k + 1]['palavras'][0]['s']) / 2
        if l['i'] == 31: a = (ordem[k - 1]['palavras'][-1]['e'] + l['palavras'][0]['s']) / 2
        segs.append((a, b, pl))
    # junta segmentos seguidos com o mesmo plano
    out = []
    for sg in segs:
        if out and out[-1][2] == sg[2] and abs(out[-1][1] - sg[0]) < 1e-6 and sg[0] < lin(30)['t0'] - 0.1: out[-1] = (out[-1][0], sg[1], sg[2])
        else: out.append(sg)
    # regra dos 3 s: alternar a meio (TUBO/CLOSE → GERAL; GERAL → close de quem fala ou TUBO; TELA só onde a prova está parada)
    muda = _mudancas_tela(); fin = []
    for a, b, pl in out:
        if a >= lin(30)['t0'] - 0.1: fin.append((a, b, pl)); continue      # v5: pagamento e fim fora da regra automática
        if pl == 'TELA':
            pts = [a] + [m for m in muda if a + 0.3 < m < b - 0.3] + [b]; cur = a
            for x, y in zip(pts, pts[1:]):
                if y - x > 2.4:
                    m = math.ceil((y - x) / 2.4) - 1
                    for q in range(1, m + 1):
                        mid = x + (y - x) * q / (m + 1); c0, c1 = pausa(mid - 0.45), pausa(mid + 0.45)
                        fin += [(cur, c0, 'TELA'), (c0, c1, 'GERAL')]; cur = c1
            fin.append((cur, b, 'TELA')); continue
        n = 1 if b - a <= 2.9 else math.ceil((b - a) / 2.8)
        if n == 1: fin.append((a, b, pl)); continue
        if pl == 'GERAL':
            l = falante((a + b) / 2); alt = {'burn': 'CB', 'mana': 'CM'}.get(l['quem'] if l else '', 'TUBO')
        else: alt = 'GERAL'
        cs = [a] + [pausa(a + (b - a) * q / n) for q in range(1, n)] + [b]
        for q in range(n):
            fin.append((cs[q], cs[q + 1], pl if q % 2 == 0 else alt))
    return fin
SEGS = _segmentos()
ZFAM = ('GERAL', 'TUBO', 'TELA')
def _kc(pl):
    return (1.0, (SCX, SCY)) if pl == 'GERAL' else ((K_TUBO if pl == 'TUBO' else K_TELA), C_ZOOM)
def plano(t):
    """(plano, k, centro): o plano do instante t; aproximação contínua de ZT s entre GERAL, TUBO e TELA."""
    for n, (a, b, pl) in enumerate(SEGS):
        if a <= t < b:
            k, c = _kc(pl)
            if pl in ZFAM and n and SEGS[n - 1][2] in ZFAM and SEGS[n - 1][2] != pl and t < a + ZT:
                k0, c0 = _kc(SEGS[n - 1][2]); u = smooth((t - a) / ZT)
                k = math.exp(math.log(k0) * (1 - u) + math.log(k) * u); c = (c0[0] + (c[0] - c0[0]) * u, c0[1] + (c[1] - c0[1]) * u)
            return pl, k, c
    return 'GERAL', 1.0, (SCX, SCY)

def _warp(img, k, c, rgba=False):
    M = np.array([[k, 0, c[0] - k * SCX], [0, k, c[1] - k * SCY]], np.float32)
    return Image.fromarray(cv2.warpAffine(np.array(img), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                                          borderValue=(0, 0, 0, 0) if rgba else (0, 0, 0)))

def compor(t, k=1.0, c=None, dupla=True):
    """cenário + fliper + ecrã (sempre renderizado à resolução final) + dupla, com aproximação k pelo centro do ecrã"""
    c = c or (SCX, SCY)
    if t < 9.0: base = palco_base(int(BX_INI + (BX_CENTRO - BX_INI) * smooth(t / 9.0))).convert('RGB')
    else: base = BASE_FIX.convert('RGB')
    if abs(k - 1) > 1e-4 or abs(c[0] - SCX) > 0.5 or abs(c[1] - SCY) > 0.5: base = _warp(base, k, c)
    ww, hh = int(round(SW * k)), int(round(SH * k))
    scr = crt(ecra(t, ww, hh), t)
    ar = np.array(scr).astype(np.float32)
    lf, vf = nivel(t); vt = vf if (lf and lf['quem'] == 'tubo') else 0.0
    if vt > 0: ar *= 1 + 0.22 * vt                     # v4: a tela intensifica com a voz do TUBO
    if t >= T_DESL0: ar = desligar(ar, t, ww, hh)
    g = cv2.resize(GLARE[..., 0], (ww, hh))[..., None]; gr = cv2.resize(GLARE_RGB, (ww, hh))
    ar = ar * (1 - g) + gr * g
    x0, y0 = (SX0 - SCX) * k + c[0], (SY0 - SCY) * k + c[1]
    base.paste(Image.fromarray(ar.clip(0, 255).astype(np.uint8)), (int(round(x0)), int(round(y0))), SMASK.resize((ww, hh), Image.BILINEAR))
    im = base.convert('RGBA')
    if vt > 0.03: im = marquise(im, vt, k, c)            # v4: a marquise acende no ritmo da fala
    if dupla:
        est, quem = estado_dupla(t)
        l, v = nivel(t)
        mb = boca(v) if (l and l['quem'] == 'burn') else 'closed'; mm = boca(v) if (l and l['quem'] == 'mana') else 'closed'
        nome = f'{est}_{mb}_{mm}'
        if not (D / f'spr/{nome}.png').exists(): nome = f'{est}_closed_closed'
        sp = sprite(nome)
        if abs(k - 1) > 1e-4: sp = _warp(sp, k, c, rgba=True)
        im.alpha_composite(sp)
    return im

MQ = (97, 35, 261, 82)                                # marquise do fliper (px na foto original)
def marquise(im, v, k, c):
    x0, y0 = (FLX + MQ[0] * FLS - SCX) * k + c[0], (FLY + MQ[1] * FLS - SCY) * k + c[1]
    x1, y1 = (FLX + MQ[2] * FLS - SCX) * k + c[0], (FLY + MQ[3] * FLS - SCY) * k + c[1]
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dg = ImageDraw.Draw(g)
    pad = 18 * k
    dg.rounded_rectangle((x0 - pad, y0 - pad, x1 + pad, y1 + pad), int(16 * k), fill=(0, 255, 120, int(70 * v)))
    g = g.filter(ImageFilter.GaussianBlur(14 * k))
    dg = ImageDraw.Draw(g); dg.rounded_rectangle((x0, y0, x1, y1), int(6 * k), fill=(0, 255, 120, int(120 * v)))
    out = im.copy(); out.alpha_composite(g); return out

def palco(t): return compor(t)

def close(t, quem):
    bg = compor(t, dupla=False).convert('RGB').filter(ImageFilter.GaussianBlur(4))
    est, _ = estado_dupla(t); l, v = nivel(t)
    b = boca(v) if (l and l['quem'] == quem) else 'closed'
    nome = f'{est}_{b}_closed' if quem == 'burn' else f'{est}_closed_{b}'
    if not (D / f'spr/{nome}.png').exists(): nome = f'{est}_closed_closed'
    im = bg.convert('RGBA'); im.alpha_composite(sprite_close(nome, quem)); return im

def terminal(t, camada, inten):
    """v5: TBASE → chuva do fundador → scanlines → conteúdo; atrás de cada bloco a chuva desce para ≤ 30 %"""
    base = np.array(TBASE).astype(np.float32)
    rain = chuva_full(t, inten)
    al = (np.array(camada.getchannel('A')) > 0).astype(np.uint8)
    m = cv2.dilate(al, np.ones((65, 65), np.uint8)).astype(np.float32)          # margem ≈6 % do bloco
    m = cv2.GaussianBlur(m, (0, 0), max(1, W // 120))
    rain *= (1 - 0.75 * m)[..., None]
    out = base + rain
    out[::6] *= 0.7                                                            # scanlines
    im = Image.fromarray(out.clip(0, 255).astype(np.uint8)).convert('RGBA'); im.alpha_composite(camada)
    return im.convert('RGB')
def env_tubo(t):
    l, v = nivel(t); return v if (l and l['quem'] == 'tubo') else 0.0
def no_tubo(t):
    if t < T_DADOS_CUT: return terminal(t, mapa(t), 0.14 + 0.06 * env_tubo(t))
    return terminal(t, dados(t), 0.22 + 0.08 * env_tubo(t))

def frame(t):
    # dentro do tubo (mapa → dados sem sair para o palco): mergulho a partir do plano em curso
    if T_MAPA0 <= t < T_TUBO1:
        if t < T_MAPA0 + DIVE or t >= T_TUBO1 - DIVE:
            entrada = t < T_MAPA0 + DIVE
            u = smooth((t - T_MAPA0) / DIVE) if entrada else smooth((T_TUBO1 - t) / DIVE)
            pl, k0, c0 = plano(T_MAPA0 - 0.01) if entrada else ('GERAL', 1.0, (SCX, SCY))
            k = math.exp(math.log(k0) * (1 - u) + math.log(K_DIVE) * u); c = (c0[0] + (W / 2 - c0[0]) * u, c0[1] + (H / 2 - c0[1]) * u)
            a = compor(t, k, c, dupla=(k0 == 1.0)).convert('RGB'); kf = smooth((u - 0.55) / 0.45)
            r = Image.blend(a, no_tubo(t), kf)
        else: r = no_tubo(t)
        r = r.convert('RGBA'); legenda(r, t); return r.convert('RGB')
    # abertura (como na v2): carta parada até T_AB, zoom de saída de 1,0 s até ao plano GERAL
    if t < T_AB + 1.0:
        hook = gancho_full(t)
        if t < T_AB: im = hook.convert('RGBA')
        else:
            u = smooth(1 - (t - T_AB) / 1.0)
            im = zoom_tela(palco(t).convert('RGB'), hook, u).convert('RGBA')
    else:
        pl, k, c = plano(t)
        if pl in ('CB', 'CM'): im = close(t, FALANTE[pl])
        else:
            im = compor(t, k, c, dupla=(k < 1.02 or pl == 'GERAL' or (pl in ZFAM and k < 1.0001)))
            if pl != 'GERAL' and k > 1.0001:
                # transição GERAL → TUBO/TELA: a dupla acompanha a aproximação; no plano assente sai do quadro
                prev = [sg for sg in SEGS if sg[1] <= t + 1e-6]
                if k < (K_TUBO if pl == 'TUBO' else K_TELA) - 0.01 and prev and prev[-1][2] == 'GERAL':
                    im = compor(t, k, c, dupla=True)
            KB['moana'] = 1.0
    # textos
    if T_PERG0 <= t:
        u = ease((t - T_PERG0) / 0.4) * (1 - smooth((t - T_DESL0) / (T_DESL1 - T_DESL0)) if t > T_DESL0 else 1)
        if u > 0.01:
            cam = im.copy(); caixa(cam, ['Você já jogou na Konklave?', 'Qual é a sua melhor', 'lembrança de lá?'], 250, tam=58, alfa=240)
            im = Image.blend(im.convert('RGBA'), cam.convert('RGBA'), u)
    elif lin(30)['t0'] - 0.05 <= t < T_PERG0:
        caixa(im, ['A competição dá desafios.'] + (['A comunidade dá', 'motivos pra voltar.'] if t >= lin(31)['t0'] - 0.05 else []), 250, tam=58)
    else:
        legenda(im, t)
    if t >= T_PONTO:   # v5: o quadro escurece para 0,6; o ponto verde fica
        im = Image.fromarray((np.array(im.convert('RGB')).astype(np.float32) * 0.6).astype(np.uint8)).convert('RGBA')
        d = ImageDraw.Draw(im); d.ellipse((SCX - 9, SCY - 9, SCX + 9, SCY + 9), fill=VERDE)
    return im.convert('RGB')

def desligar(ar, t, ww, hh):
    """v5: o vidro achata-se numa linha (T_DESL0→T_DESL1), a linha encolhe até um ponto verde (→T_PONTO)"""
    out = np.zeros_like(ar)
    if t < T_DESL1:
        u = smooth((t - T_DESL0) / (T_DESL1 - T_DESL0)); lh = max(2, int(round(hh * (1 - u))))
        sq = cv2.resize(ar, (ww, lh), interpolation=cv2.INTER_AREA) * (1 + 1.2 * u) + 120 * u
        y0 = (hh - lh) // 2; out[y0:y0 + lh] = sq
    elif t < T_PONTO:
        u = smooth((t - T_DESL1) / (T_PONTO - T_DESL1)); lw = max(18, int(round(ww * (1 - u))))
        x0 = (ww - lw) // 2; out[hh // 2 - 1:hh // 2 + 1, x0:x0 + lw] = (210, 255, 225)
    else:
        cv2.circle(out, (ww // 2, hh // 2), 9, (16, 185, 129), -1, cv2.LINE_AA)
    return out

# v2 (item 2): quadro do gancho, carta inteira acima de y 1540, caixa «info» entre a legenda e a carta
GH_LEG_FIM = None
def gancho_full(t):
    global GH_LEG_FIM
    im = Image.new('RGBA', (W, H), (4, 6, 10, 255))
    if GH_LEG_FIM is None:
        l = LIN[0]; f = F(50, 'Bold'); n = len(quebra(paginas(l)[0][2], f, 860)); GH_LEG_FIM = 250 + 70 + 62 * n
    iy0 = GH_LEG_FIM + 14; ih = 18 + 54 + 56 + 56 + 14; iy1 = iy0 + ih
    cy0 = iy1 + 26; ch = 1540 - cy0; cw = int(ch * CT.width / CT.height)
    card = CT.resize((cw, ch), Image.LANCZOS)
    cx0 = (W - cw) // 2
    im.alpha_composite(card, (cx0, cy0))
    d = ImageDraw.Draw(im, 'RGBA')
    y = cy0 + int(((t * 0.9) % 1) * ch); d.rectangle((cx0, y, cx0 + cw, y + 4), fill=FOSF + (200,))
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov); do.rectangle((cx0, cy0, cx0 + cw, y), fill=(0, 255, 65, 26)); im.alpha_composite(ov)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    do.rounded_rectangle((60, iy0, 1020, iy1), 26, fill=(28, 30, 36, 225))
    im.alpha_composite(ov); d = ImageDraw.Draw(im)
    d.text((540, iy0 + 18 + 27), 'KONKLAVE FUNSTORE', font=F(48, 'ExtraBold'), fill=BRANCO, anchor='mm')
    d.text((540, iy0 + 18 + 54 + 28), 'NOVA IGUAÇU · RJ', font=F(46, 'ExtraBold'), fill=BRANCO, anchor='mm')
    d.text((540, iy0 + 18 + 54 + 56 + 26), 'MANA & BURN × TUBO · ESPECIAL', font=F(39, 'Bold'), fill=AMARELO, anchor='mm')   # v3: maiúscula ≥ 28 px
    legenda(im, t)
    return im.convert('RGB')

def zoom_tela(palco_img, tela_img, u, ecra_hd=None):
    """u=0 → palco inteiro; u=1 → o ecrã do fliper ocupa o quadro (mergulho).
    v2: com ecra_hd (conteúdo do ecrã em alta resolução) cola-o no ecrã ampliado, sem fundido."""
    sx = W / SW; sc = 1 + (sx - 1) * u
    cx, cy = (SX0 + SX1) / 2, (SY0 + SY1) / 2
    M = np.array([[sc, 0, W / 2 - cx * sc + (cx - W / 2) * (1 - u) * sc / sc], [0, sc, H / 2 - cy * sc + (cy - H / 2) * (1 - u)]], np.float32)
    M[0, 2] = (1 - u) * 0 + u * (W / 2 - cx * sc) + (1 - u) * (cx - cx * sc) * 1
    M[1, 2] = u * (H / 2 - cy * sc) + (1 - u) * (cy - cy * sc)
    a = cv2.warpAffine(np.array(palco_img), M, (W, H), flags=cv2.INTER_LINEAR)
    if ecra_hd is not None:
        x0, y0 = M[0, 0] * SX0 + M[0, 2], M[1, 1] * SY0 + M[1, 2]; ww, hh = int(round(SW * sc)), int(round(SH * sc))
        if ww > SW * 1.05:
            e = ecra_hd.resize((ww, hh), Image.LANCZOS)
            ar = np.array(e).astype(np.float32)
            g = cv2.resize(GLARE[..., 0], (ww, hh))[..., None]; gr = cv2.resize(GLARE_RGB, (ww, hh))
            ar = ar * (1 - g) + gr * g
            m = SMASK.resize((ww, hh), Image.BILINEAR)
            base = Image.fromarray(a); base.paste(Image.fromarray(ar.clip(0, 255).astype(np.uint8)), (int(round(x0)), int(round(y0))), m)
            a = np.array(base)
        return Image.fromarray(a)
    k = smooth((u - 0.55) / 0.45)
    return Image.fromarray(cv2.addWeighted(a, 1 - k, np.array(tela_img.convert('RGB')), k, 0))

if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'prev':
        for s in sys.argv[2:]:
            frame(float(s)).save(OUT / f'prev_{float(s):06.2f}.png')
    elif modo == 'video':
        a, b, saida = float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', saida], stdin=subprocess.PIPE)
        n0, n1 = int(round(a * FPS)), int(round(b * FPS))
        for n in range(n0, n1):
            p.stdin.write(frame(n / FPS).tobytes())
        p.stdin.close(); p.wait()
    print('TOTAL', round(TOTAL, 2))
