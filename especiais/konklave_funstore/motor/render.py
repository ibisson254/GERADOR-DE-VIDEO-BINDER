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
def lin(i): return LIN[i]
def wt(i, palavra, k=0):
    """tempo de início da k-ésima palavra que começa por `palavra` na linha i"""
    c = [w['s'] for w in LIN[i]['palavras'] if w['w'].lower().strip('.,!?:;"«»…').startswith(palavra.lower())]
    return c[min(k, len(c) - 1)]

# ---------------- tempos-chave ----------------
T_FIM_FALAS = TL['fim_falas']
T_MAPA0, T_MAPA1 = lin(3)['t0'] - 0.40, lin(4)['t0'] - 0.10          # dentro do tubo (mapa)
T_DADOS0, T_DADOS1 = lin(6)['t0'] - 0.40, lin(6)['t1'] + 0.25        # dentro do tubo (dados)
T_CONT0 = lin(31)['t1'] + 0.60                                       # «CONTINUE?»
T_PERG0 = lin(32)['t1'] + 0.35                                       # pergunta final
TOTAL = T_PERG0 + 3.6
DIVE = 0.45

# ---------------- cenário ----------------
cin = Image.open(D / 'src/cinema.jpg').convert('RGB')
esc = H / cin.height
BGBIG = cin.resize((int(cin.width * esc), H), Image.BILINEAR)      # ampliação simples: o grão é intencional
BGBIG = ImageEnhance.Brightness(BGBIG).enhance(0.62)
BGBIG = np.array(BGBIG)
vig = np.zeros((H, W), np.float32); cv2.ellipse(vig, (W // 2, H // 2 - 100), (720, 1150), 0, 0, 360, 1.0, -1)
vig = cv2.GaussianBlur(vig, (0, 0), 220); vig = (0.45 + 0.55 * vig / vig.max())[..., None]
BX_CENTRO = int(190 * esc - W / 2)                                  # «CINEMAS» ao centro
BX_INI = int(60 * esc - W / 2) if 60 * esc - W / 2 > 0 else 0

FL = Image.open(D / 'src/fliper_cut.png').convert('RGBA')
FLS = 1340 / FL.height; FLW = int(FL.width * FLS)
FLX, FLY = 300, 470
FLIP = FL.resize((FLW, 1340), Image.LANCZOS)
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
    ds.ellipse((FLX + 40, FLY + 1290, FLX + FLW - 20, FLY + 1390), fill=(0, 0, 0, 150))
    ds.ellipse((40, 1745, 700, 1840), fill=(0, 0, 0, 130))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)))
    im.alpha_composite(FLIP, (FLX, FLY))
    return im
BASE_FIX = palco_base(BX_CENTRO)

# ---------------- dupla (sprites do kit) ----------------
SPR = {}
SPS, SPDX, SPDY = 0.85, -10, 845
def sprite(nome):
    if nome not in SPR:
        im = Image.open(D / f'spr/{nome}.png').convert('RGBA')
        im = im.resize((int(W * SPS), int(H * SPS)), Image.LANCZOS)
        c = Image.new('RGBA', (W, H), (0, 0, 0, 0)); c.alpha_composite(im.crop((0, 0, W - max(0, SPDX), H - SPDY)) if False else im, (SPDX if SPDX > 0 else 0, 0)) if False else None
        full = Image.new('RGBA', (W, H + 1200), (0, 0, 0, 0)); full.alpha_composite(im, (max(0, SPDX), SPDY))
        SPR[nome] = full.crop((0, 0, W, H))
    return SPR[nome]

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
          24: 'genial', 29: 'desconf', 32: 'genial'}
def estado_dupla(t):
    l = falante(t)
    if l is None:
        prev = [x for x in LIN if x['t1'] <= t]
        if prev and prev[-1]['quem'] == 'burn' and t - prev[-1]['t1'] < 0.5: return ESTADO.get(prev[-1]['i'], 'olha'), None
        return ('genial' if t > T_CONT0 else 'olha'), None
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
MOANA = moana(95)
CT = Image.open(D / 'src/command_tower.png').convert('RGBA')
PRE = Image.open(D / 'src/konklave_ig.jpg').convert('RGB').crop((726, 1737, 1080, 2212))
BLOGO = Image.open(REPO / 'manaburn/logo/logo_mark.png').convert('RGBA')
TUBO_IMG = Image.open(REPO / 'oraculo/assets/tubo_mestra_v2_916.png').convert('RGB')
TUBO_CROP = (200, 440, 860, 1000); TLED = (587.1, 847.0)

def tubo_tela(t, w, h, expr='normal', v=0.0):
    x0, y0, x1, y1 = TUBO_CROP
    zoom = 1.0
    if expr == 'confiante': zoom = 1.06
    cw, ch = (x1 - x0) / zoom, (y1 - y0) / zoom; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + (8 if expr == 'contas' else 0)
    sc = min(w / cw, h / ch) if False else max(w / cw, h / ch)
    cw2, ch2 = w / sc, h / sc
    im = TUBO_IMG.crop((int(cx - cw2 / 2), int(cy - ch2 / 2), int(cx + cw2 / 2), int(cy + ch2 / 2))).resize((w, h), Image.BILINEAR)
    d = ImageDraw.Draw(im, 'RGBA')
    lx = (TLED[0] - (cx - cw2 / 2)) * sc; ly = (TLED[1] - (cy - ch2 / 2)) * sc
    cor = (255, 50, 40) if expr == 'erro' else (40, 255, 120)
    a = int(60 + 195 * v) if v > 0.02 else 50
    for rr, aa in ((18, a // 4), (10, a // 2), (5, a)): d.ellipse((lx - rr, ly - rr, lx + rr, ly + rr), fill=cor + (aa,))
    if expr == 'erro':
        arr = np.array(im); sh = 6 + int(4 * math.sin(t * 40))
        arr[..., 0] = np.roll(arr[..., 0], sh, 1); arr[..., 1] = np.roll(arr[..., 1], -sh, 1)
        arr = (arr * np.array([1.2, 0.75, 0.75])).clip(0, 255).astype(np.uint8)
        im = Image.fromarray(arr)
        if int(t * 12) % 3 == 0:
            y = random.Random(int(t * 30)).randint(0, h - 20); s = im.crop((0, y, w, y + 18)); im.paste(s, (14, y))
    if expr == 'contas': im = ImageEnhance.Brightness(im).enhance(0.85)
    if expr == 'suave': im = ImageEnhance.Brightness(im).enhance(1.05)
    return im

def texto_tela(linhas, w, h, cor=AMARELO, sub=None, fundo=(12, 14, 24), logo=False, pisca=None, t=0):
    im = Image.new('RGB', (w, h), fundo); d = ImageDraw.Draw(im)
    for y in range(0, h, 4): d.line((0, y, w, y), fill=tuple(max(0, c - 6) for c in fundo))
    ys = h / 2 - (len(linhas) - 1) * 23 - (14 if sub else 0) + (20 if logo else 0)
    if logo:
        lg = LOGO(34); im.paste(lg, (w // 2 - 34, int(ys - 95)), lg)
    for k, s in enumerate(linhas):
        if pisca and int(t * 3) % 2 == 1 and k == pisca - 1: continue
        f = F(44 if len(s) <= 12 else (36 if len(s) <= 17 else 28), 'ExtraBold')
        d.text((w / 2 + 2, ys + k * 48 + 3), s, font=f, fill=(0, 0, 0), anchor='mm')
        d.text((w / 2, ys + k * 48), s, font=f, fill=cor, anchor='mm')
    if sub: d.text((w / 2, h - 34), sub, font=F(20, 'SemiBold'), fill=(200, 200, 210), anchor='mm')
    return im

def imagem_tela(img, w, h, fundo=(10, 12, 18), cover=False):
    im = Image.new('RGB', (w, h), fundo); s = (max if cover else min)(w / img.width, h / img.height) * (1 if cover else 0.92)
    r = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.LANCZOS)
    im.paste(r, ((w - r.width) // 2, (h - r.height) // 2), r if r.mode == 'RGBA' else None); return im

def crt(im, t):
    a = np.array(im).astype(np.float32)
    a[1::3] *= 0.78
    a *= 0.96 + 0.04 * math.sin(t * 50)
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
    v = 1 - 0.35 * (((xx - a.shape[1] / 2) / (a.shape[1] / 2)) ** 2 + ((yy - a.shape[0] / 2) / (a.shape[0] / 2)) ** 2)
    a = a * v[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def ecra(t, w=None, h=None):
    """conteúdo do ecrã do fliper no instante t"""
    w = w or SW; h = h or SH
    l, v = nivel(t)
    vt = v if (l and l['quem'] == 'tubo') else 0.0
    def T(expr='normal'): return tubo_tela(t, w, h, expr, vt)
    i = l['i'] if l else None
    # gancho: carta lida pelo TUBO
    if t < lin(0)['t0'] + 1.3:
        im = imagem_tela(CT, w, h, fundo=(6, 10, 14)); d = ImageDraw.Draw(im, 'RGBA')
        y = int((t * 0.9 % 1) * h); d.rectangle((0, y, w, y + 3), fill=FOSF + (200,)); d.rectangle((0, 0, w, y), fill=(0, 255, 65, 28))
        if t > lin(0)['t0'] + 0.8:
            u = (t - lin(0)['t0'] - 0.8) / 0.5; im = Image.blend(im, T(), ease(u))
        return im
    if i in (0, 2, 5, 8, 12, 16, 27): return T('confiante' if i in (2, 8, 16) else ('contas' if i == 27 else 'normal'))
    if i == 10: return T('erro')
    if i == 9:   # contra-ataque do Burn
        ws = [('mes', ['MESÃO DE', 'COMMANDER']), ('guerra', ['GUERRA DE', 'ESTIRPES']), ('menozada', ['MENOZADA', 'DA KoN']), ('intervalo', ['INSERT', 'COIN'])]
        cur = None
        for p, txt in ws:
            if t >= wt(9, p) - 0.05: cur = (p, txt)
        if cur is None: return T()
        if cur[0] == 'intervalo': return texto_tela(cur[1], w, h, cor=FOSF, pisca=2, t=t, sub='INTERVALO DA RODADA')
        return texto_tela(cur[1], w, h, logo=True)
    if i == 13:  # Mana
        if t < wt(13, 'tubo') - 0.05: return T()
        if t < wt(13, 'burn') - 0.05: return texto_tela(['TORNEIO', 'JUNTA A MESA'], w, h, cor=VERDE, sub='NO SÁBADO')
        return texto_tela(['COMUNIDADE', 'TRAZ DE VOLTA'], w, h, cor=AMARELO, sub='NO SÁBADO SEGUINTE')
    if i == 17:
        if t < wt(17, 'card') - 0.05: return texto_tela(['DESDE', '2012'], w, h, logo=True, cor=BRANCO)
        if t < wt(17, 'magic') - 0.05: return texto_tela(['CARD GAME', 'BOARD GAME', 'BRINQUEDO'], w, h, cor=BRANCO)
        return texto_tela(['MAGIC · POKÉMON', 'YU-GI-OH!', 'DIGIMON · RIFTBOUND'], w, h, cor=AMARELO)
    if i == 18:
        if t < wt(18, 'conclave') - 0.05: return texto_tela(['KONKLAVE'], w, h, logo=True, cor=BRANCO)
        if t < wt(18, 'lugar') - 0.05: return texto_tela(['CONCLAVE'], w, h, cor=AMARELO, sub='lugar de reunião')
        return imagem_tela(LOGO(110), w, h, fundo=(14, 40, 36))
    if i in (19, 20) or (l is None and lin(19)['t0'] < t < lin(21)['t0']):
        if i == 19 and t < wt(19, 'moana') - 0.1: return imagem_tela(LOGO(110), w, h, fundo=(14, 40, 36))
        im = Image.new('RGB', (w, h), (18, 18, 24)); im.paste(MOANA, (w // 2 - 95, 10), MOANA)
        d = ImageDraw.Draw(im); d.text((w / 2, h - 44), 'MOANA RAPHAEL', font=F(26, 'ExtraBold'), fill=BRANCO, anchor='mm'); d.text((w / 2, h - 18), 'DONO DA KONKLAVE', font=F(18, 'Bold'), fill=AMARELO, anchor='mm'); return im
    if i == 21 or i == 23: return imagem_tela(LOGO(110), w, h, fundo=(14, 40, 36))
    if i == 22:
        if t < wt(22, 'pré') - 0.05: return imagem_tela(BLOGO, w, h, fundo=(8, 20, 16))
        if t < wt(22, 'standard') - 0.05: return texto_tela(['PRÉ-RELEASE'], w, h, cor=BRANCO, logo=True)
        return texto_tela(['STANDARD'], w, h, cor=BRANCO, logo=True)
    if i == 24:
        if t < wt(24, 'binder') - 0.05: return imagem_tela(LOGO(110), w, h, fundo=(14, 40, 36))
        im = Image.new('RGB', (w, h), (8, 20, 16)); lg = LOGO(70); im.paste(lg, (w // 2 - 160, h // 2 - 70), lg)
        b = BLOGO.resize((120, 120)); im.paste(b, (w // 2 + 40, h // 2 - 60), b)
        ImageDraw.Draw(im).text((w / 2 - 10, h / 2), '×', font=F(50, 'ExtraBold'), fill=BRANCO, anchor='mm'); return im
    if i == 25: return T('suave')
    if i in (26, 28, 29): return T('contas') if i != 29 else imagem_tela(LOGO(110), w, h, fundo=(14, 40, 36))
    if i in (30, 31):
        return texto_tela(['DESAFIOS'] if i == 30 else ['MOTIVOS', 'PRA VOLTAR'], w, h, cor=VERDE if i == 30 else AMARELO, logo=True)
    if t >= T_CONT0:
        n = max(0, 9 - int((t - T_CONT0) / 0.55))
        if i == 32 and t > wt(32, 'ficha') - 0.1: n_txt = 'CREDIT 1'
        else: n_txt = str(n)
        im = Image.new('RGB', (w, h), (8, 8, 14)); d = ImageDraw.Draw(im)
        if int(t * 2.5) % 2 == 0 or n_txt.startswith('CREDIT'): d.text((w / 2, 52), 'CONTINUE?', font=F(50, 'ExtraBold'), fill=AMARELO, anchor='mm')
        d.text((w / 2, 128), n_txt, font=F(64 if n_txt.isdigit() else 38, 'ExtraBold'), fill=BRANCO, anchor='mm')
        lg = LOGO(24); im.paste(lg, (w // 2 - 24, h - 62), lg); return im
    # entre falas: o que estava antes
    prev = [x for x in LIN if x['t1'] <= t]
    if prev: return ecra(prev[-1]['t1'] - 0.02, w, h)
    return T()

# ---------------- legendas (caixa cinza, texto branco) ----------------
def paginas(l):
    ps, cur = [], []
    for w in l['palavras']:
        cur.append(w)
        txt = ' '.join(x['w'] for x in cur)
        if (w['w'][-1] in '.!?…' and len(txt) > 18) or len(txt) > 52: ps.append(cur); cur = []
    if cur: ps.append(cur)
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
    arr = np.array(TBASE).copy()
    def draw(rings, cor, esp, fill=None):
        for r in rings:
            pts = np.array([P(lo, la) for lo, la in r], np.float32)
            if fill is not None: cv2.fillPoly(arr, [np.round(pts * 4).astype(np.int32)], fill, cv2.LINE_AA, shift=2)
            cv2.polylines(arr, [np.round(pts * 4).astype(np.int32)], True, cor, esp, cv2.LINE_AA, shift=2)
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
            x = int(W / 2 + k * 90); cv2.line(arr, (x, MAPA_Y0), (x, MAPA_Y1), (10, 40, 30), 1)
            y = int((MAPA_Y0 + MAPA_Y1) / 2 + k * 90)
            if MAPA_Y0 <= y <= MAPA_Y1: cv2.line(arr, (0, y), (W, y), (10, 40, 30), 1)
    im = Image.fromarray(arr); d = ImageDraw.Draw(im, 'RGBA')
    # marcador
    if t > wt(3, 'iguaçu', 1) - 0.2:
        px, py = P(*PIN); u = (t - wt(3, 'iguaçu', 1)) % 1.0
        for rr, aa in ((60 * u + 20, int(160 * (1 - u))),): d.ellipse((px - rr, py - rr, px + rr, py + rr), outline=FOSF + (aa,), width=4)
        d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=FOSF + (255,)); d.ellipse((px - 34, py - 34, px + 34, py + 34), fill=FOSF + (50,))
    # rótulos de nível (o atual em destaque, os anteriores em cima)
    niveis = [('brasil', 'BRASIL'), ('rio', 'RIO DE JANEIRO'), ('nova', 'NOVA IGUAÇU'), ('centro', 'CENTRO'), (('iguaçu', 1), 'IGUAÇU CENTER')]
    ativos = [n for k, n in niveis if t >= (wt(3, *k) if isinstance(k, tuple) else wt(3, k)) - 0.05]
    for k, n in enumerate(ativos[:-1] if t < wt(3, 'referência') - 0.1 else []): d.text((60, 440 + k * 44), '› ' + n, font=F(32, 'SemiBold'), fill=(70, 150, 110))
    if ativos:
        d.text((540, 1580), ativos[-1], font=F(84, 'ExtraBold'), fill=BRANCO, anchor='mm')
    else:
        d.text((540, 1560), 'COORDENADAS', font=F(70, 'ExtraBold'), fill=(120, 200, 160), anchor='mm')
    # alvo localizado: ficha do endereço
    ta = wt(3, 'alvo')
    if t > ta - 0.1:
        u = ease((t - ta) / 0.35)
        txt = ['KONKLAVE FUNSTORE', 'IGUAÇU CENTER · LOJA 241', 'NOVA IGUAÇU · RJ']
        d.rounded_rectangle((90, 1205 + 40 * (1 - u), 990, 1475 + 40 * (1 - u)), 20, fill=(5, 20, 14, int(235 * u)), outline=FOSF + (int(255 * u),), width=3)
        nch = int((t - ta) * 40)
        k0 = 0
        for k, s in enumerate(txt):
            vis_s = s[:max(0, nch - k0)]; k0 += len(s)
            d.text((130, 1240 + k * 70 + 40 * (1 - u)), vis_s, font=F(54 if k == 0 else 42, 'ExtraBold' if k == 0 else 'Bold'), fill=FOSF if k == 0 else BRANCO)
    # referência local: a foto antiga do cinema numa janela do terminal
    tr = wt(3, 'referência')
    if t > tr - 0.1:
        u = ease((t - tr) / 0.4)
        ph = cin.resize((780, int(780 * cin.height / cin.width)), Image.BILINEAR)
        win = Image.new('RGBA', (820, ph.height + 100), (5, 20, 14, 245)); dw = ImageDraw.Draw(win)
        dw.rectangle((0, 0, 819, ph.height + 99), outline=FOSF, width=3); dw.text((20, 18), 'IGUAÇU CENTER · REGISTRO ANTIGO', font=F(34, 'Bold'), fill=FOSF)
        win.paste(ph, (20, 80))
        win = win.resize((int(win.width * (0.85 + 0.15 * u)), int(win.height * (0.85 + 0.15 * u))))
        win.putalpha(Image.eval(win.getchannel('A'), lambda a: int(a * u)))
        im = im.convert('RGBA'); im.alpha_composite(win, ((W - win.width) // 2, 470)); im = im.convert('RGB')
    return im

def dados(t):
    im = TBASE.copy().convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA'); i = 6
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
    return im.convert('RGB')

# ---------------- composição ----------------
def palco(t):
    if t < 9.0:   # panorâmica lenta no início
        bx = int(BX_INI + (BX_CENTRO - BX_INI) * smooth(t / 9.0)); im = palco_base(bx)
    else: im = BASE_FIX.copy()
    scr = crt(ecra(t), t).convert('RGB')
    arr = np.array(scr).astype(np.float32)
    arr = arr * (1 - GLARE) + GLARE_RGB * GLARE
    scr = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    im.paste(scr, (SX0, SY0), SMASK)
    # brilho do ecrã no chão/rosto
    est, quem = estado_dupla(t)
    l, v = nivel(t)
    mb = boca(v) if (l and l['quem'] == 'burn') else 'closed'; mm = boca(v) if (l and l['quem'] == 'mana') else 'closed'
    if mb != 'closed' and mm != 'closed': mm = 'closed'
    nome = f'{est}_{mb}_{mm}'
    if not (D / f'spr/{nome}.png').exists(): nome = f'{est}_closed_closed'
    im.alpha_composite(sprite(nome))
    return im

def frame(t):
    # mergulhos: palco ↔ terminal
    def mergulho(t, ta, tb, fn_in):
        if ta <= t < ta + DIVE:   # entrada
            u = smooth((t - ta) / DIVE); a = palco(t).convert('RGB'); b = fn_in(t)
            return zoom_tela(a, b, u)
        if tb - DIVE <= t < tb:   # saída
            u = smooth((tb - t) / DIVE); a = palco(t).convert('RGB'); b = fn_in(t)
            return zoom_tela(a, b, u)
        if ta + DIVE <= t < tb - DIVE: return fn_in(t)
        return None
    for ta, tb, fn in ((T_MAPA0, T_MAPA1, mapa), (T_DADOS0, T_DADOS1, dados)):
        r = mergulho(t, ta, tb, fn)
        if r is not None:
            r = r.convert('RGBA'); legenda(r, t); return r.convert('RGB')
    # gancho: começa dentro do ecrã e abre
    if t < 1.2:
        u = smooth(1 - t / 1.2); a = palco(t).convert('RGB'); b = crt(ecra(t, W, int(W * SH / SW)), t)
        full = Image.new('RGB', (W, H), (4, 6, 10)); full.paste(b, (0, (H - b.height) // 2))
        im = zoom_tela(a, full, u).convert('RGBA')
    else:
        im = palco(t)
        # micro push-in no grito do Burn (sem cortar o fliper: máx. 2 %)
        p = 1.0
        for i in (1, 11):
            if lin(i)['t0'] <= t < lin(i)['t0'] + 0.25: p = 1 + 0.02 * math.sin(math.pi * (t - lin(i)['t0']) / 0.25)
        if p > 1.0001:
            im = im.resize((int(W * p), int(H * p)), Image.BILINEAR).crop((int(W * (p - 1) / 2), int(H * (p - 1) / 2), int(W * (p - 1) / 2) + W, int(H * (p - 1) / 2) + H))
    # textos
    if T_PERG0 <= t:
        u = ease((t - T_PERG0) / 0.4)
        caixa(im, ['Você já jogou na Konklave?', 'Qual é a sua melhor', 'lembrança de lá?'], 250, tam=58, alfa=int(240 * u))
    elif lin(30)['t0'] - 0.05 <= t < T_CONT0 + 0.6:
        caixa(im, ['A competição dá desafios.'] + (['A comunidade dá', 'motivos pra voltar.'] if t >= lin(31)['t0'] - 0.05 else []), 250, tam=58)
    else:
        legenda(im, t)
    if t < 0.9:  # selo do especial no quadro 0
        d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((60, 1620, 1020, 1730), 24, fill=(28, 30, 36, 230))
        d.text((540, 1675), 'MANA & BURN × TUBO · ESPECIAL', font=F(44, 'ExtraBold'), fill=AMARELO, anchor='mm')
    return im.convert('RGB')

def zoom_tela(palco_img, tela_img, u):
    """u=0 → palco inteiro; u=1 → o ecrã do fliper ocupa o quadro (mergulho)."""
    sx = W / SW; sc = 1 + (sx - 1) * u
    cx, cy = (SX0 + SX1) / 2, (SY0 + SY1) / 2
    M = np.array([[sc, 0, W / 2 - cx * sc + (cx - W / 2) * (1 - u) * sc / sc], [0, sc, H / 2 - cy * sc + (cy - H / 2) * (1 - u)]], np.float32)
    M[0, 2] = (1 - u) * 0 + u * (W / 2 - cx * sc) + (1 - u) * (cx - cx * sc) * 1
    M[1, 2] = u * (H / 2 - cy * sc) + (1 - u) * (cy - cy * sc)
    a = cv2.warpAffine(np.array(palco_img), M, (W, H), flags=cv2.INTER_LINEAR)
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
