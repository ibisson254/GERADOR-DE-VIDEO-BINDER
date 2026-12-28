"""5 cores de Magic × 5 personagens de anime (Lambe-lambe, Reel 9:16). Motor: lambe-lambe/kit_video. Zero créditos externos.
Uso: python3 reel.py <voz/> <figuras/> <cartas/> <saida.mp4> [--quadros t1,t2,... <pasta>] [--capa capa.png] [--audio-so]"""
import sys, os, json, subprocess, multiprocessing as mp
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.environ.get('BINDER_RAIZ') or os.path.normpath(os.path.join(AQUI, '../../..'))
sys.path.insert(0, os.path.join(RAIZ, 'lambe-lambe/kit_video')); sys.path.insert(0, AQUI)
import cv2, motor_video as V
from motor_video import Peca, T, caixa, matte, colar, rasgo_alpha, cl, ease_io, CW, CH, PRETO
from voz import F as FALAS
cv2.setNumThreads(1)                       # antes de qualquer uso: o fork do Pool bloqueia com o OpenCV multitarefa
VOZ, FIGS, CARTAS, SAIDA = [os.path.abspath(a) for a in sys.argv[1:5]]
D = json.load(open(VOZ + '/dur.json')); FPS = 30
COR = dict(R=(43, 54, 216), U=(214, 128, 44), B=(34, 26, 30), W=(206, 232, 243), G=(74, 152, 24))          # BGR do papel
NOME = dict(R='Vermelho', U='Azul', B='Preto', W='Branco', G='Verde')

# ------------------------------------------------------------------ tempos: a voz manda
PAUSA = dict(h4=.12, n1=.32, n2=.10, n3=.12, s1=.32, s2=.12, s3=.28, l1=.32, l2=.08, l3=.16, t1=.32, t2=.12, t3=.10, q1=.35, q2=.18, q3=.18, g1=.62, g2=.42, g3=.14, c1=1.45, c2=.14)
t0, S = .10, {}
for i, *_ in FALAS:
    t0 += PAUSA.get(i, .05); S[i] = t0; t0 += D[i]
E_ = {i: S[i] + D[i] for i in S}
DUR = round((t0 + .75) * FPS) / FPS
fr = lambda i, k: S[i] + D[i] * k          # instante a uma fração da fala

# ------------------------------------------------------------------ folhas de cor com raios e meios-tons
def papel_cor(w, h, cor, seed, raios=True, foco=.46, claro=.13):
    k = V.M.kraft(w, h, seed % 3, seed).astype(np.float32).mean(2, keepdims=True)
    p = np.zeros((h, w, 3), np.float32) + cor
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); dx, dy = xx - w / 2, yy - h * foco
    if raios:
        a = (np.degrees(np.arctan2(dy, dx)) + 360) % 24
        m = cv2.GaussianBlur((a < 12).astype(np.float32), (0, 0), 1.2)[..., None]
        alvo = 255. if sum(cor) < 560 else 0.
        p = p * (1 - m * claro) + alvo * m * claro * (1 if alvo else .55)
    r = np.sqrt(dx ** 2 + dy ** 2) / (h * .62)                                 # retícula de serigrafia nas bordas
    u, v = (xx + yy) / 1.4142 % 15 - 7.5, (xx - yy) / 1.4142 % 15 - 7.5
    pt = cv2.GaussianBlur((np.hypot(u, v) < np.clip((r - .55) * 11, 0, 7)).astype(np.float32), (0, 0), .8)[..., None]
    p = p * (1 - pt * .22)
    p += (k - k.mean()) * .28
    return np.clip(p, 0, 255).astype(np.uint8)
def folha_cor(cor, seed, w=1010, h=1560, raios=True, ang=0., mais=None):
    img = papel_cor(w, h, COR.get(cor, cor), seed, raios)
    if mais is not None: img = mais(img)
    return matte(lambda b: colar(b, img, rasgo_alpha(w, h, 12, 50 + seed), CW / 2, CH / 2, ang))

# ------------------------------------------------------------------ recortes à tesoura com margem branca (figuras e adesivos)
def recorte(rgba, larg, margem=13, sombra=True):
    h = int(rgba.shape[0] * larg / rgba.shape[1]); im = cv2.resize(rgba, (larg, h), interpolation=cv2.INTER_AREA)
    m = margem + 34; im = cv2.copyMakeBorder(im, m, m, m, m, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0))
    a = im[..., 3].astype(np.float32) / 255
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margem + 1,) * 2)
    borda = cv2.GaussianBlur(cv2.dilate(a, k), (0, 0), 1.1)
    H, W = a.shape; pap = cv2.resize(cv2.imread(os.path.join(V.KIT, 'kit_papel.png')), (W, H)).astype(np.float32).mean(2, keepdims=True); pap = (pap - pap.mean()) * .22
    rgb = np.where(a[..., None] > 0, im[..., :3], 0).astype(np.float32) * a[..., None] + np.array((236, 243, 246), np.float32) * (1 - a[..., None]) + pap
    if sombra:
        sh = cv2.GaussianBlur(np.roll(borda, (14, 8), (0, 1)), (0, 0), 9) * .5
        al = borda + sh * (1 - borda); rgb = rgb * (borda / np.maximum(al, 1e-3))[..., None]
    else: al = borda
    return np.clip(rgb, 0, 255).astype(np.float32), al.astype(np.float32), (0, 0)
FIG = {n: cv2.imread(f'{FIGS}/{n}.png', cv2.IMREAD_UNCHANGED) for n in 'naruto senku light tanjiro goku'.split()}
def pedra(f):
    g = cv2.cvtColor(f[..., :3], cv2.COLOR_BGR2GRAY).astype(np.float32); r = np.random.default_rng(4)
    n = cv2.GaussianBlur(r.normal(0, 1, g.shape).astype(np.float32), (0, 0), 2.2) * 34 + cv2.GaussianBlur(r.normal(0, 1, g.shape).astype(np.float32), (0, 0), 22) * 260
    g = np.clip(70 + g * .47 + n, 18, 235); o = f.copy(); o[..., :3] = np.stack([g * .93, g * .99, g], -1).clip(0, 255).astype(np.uint8)
    for s in range(9):                                                        # fendas
        x, y = r.uniform(230, 770), r.uniform(260, 1080)
        for _ in range(9):
            x2, y2 = x + r.normal(0, 34), y + r.uniform(8, 36); cv2.line(o, (int(x), int(y)), (int(x2), int(y2)), (28, 28, 28, 255), 5, cv2.LINE_AA); x, y = x2, y2
    o[..., 3] = f[..., 3]; return o
def silhueta(f, cor=(20, 14, 12)): o = f.copy(); o[..., :3] = cor; return o

# ------------------------------------------------------------------ textos (o corpo ajusta-se à largura do papel)
import html as _h, re, io
from fontTools.ttLib import TTFont
from PIL import ImageFont
_b = io.BytesIO(); _f = TTFont(os.path.join(V.KIT, 'fontes/archivo-black-latin-400-normal.woff2')); _f.flavor = None; _f.save(_b)
def cabe(txt, fs, larg, ls=-1.5):
    linhas = [_h.unescape(re.sub('<[^>]+>', '', x)).upper() for x in txt.split('<br>')]
    w100 = max(ImageFont.truetype(io.BytesIO(_b.getvalue()), 100).getlength(x) for x in linhas); n = max(map(len, linhas))
    return int(min(fs, (larg - ls * n) / w100 * 100))
# ------------------------------------------------------------------ adesivos (HTML → PNG transparente)
MN = f"<style>@font-face{{font-family:MN;src:url('file://{RAIZ}/abismo/kit/mana/mana.ttf')}}</style>"
MCOR = dict(W='#FBF6D3', U='#A9DDF7', B='#CBC2BF', R='#FAAA8F', G='#9BD3AE'); GL = dict(W='&#xe600;', U='&#xe601;', B='&#xe602;', R='&#xe603;', G='&#xe604;')
_ad = {}
def adesivo(chave, html, w, h): _ad[chave] = (V.html_camada(MN + html, w, h))
for c in 'WUBRG':
    adesivo('m' + c, f'<div style="position:absolute;left:6px;top:6px;width:288px;height:288px;border-radius:50%;background:{MCOR[c]};box-shadow:inset 0 0 0 9px {PRETO};display:flex;align-items:center;justify-content:center;font:205px MN;color:#120d0b">{GL[c]}</div>', 300, 300)
def estrela(n, R, r, cx, cy): return ' '.join(f'{cx + (R if i % 2 == 0 else r) * np.cos(np.pi * i / n - 1.57):.1f},{cy + (R if i % 2 == 0 else r) * np.sin(np.pi * i / n - 1.57):.1f}' for i in range(2 * n))
def explode(txt, fs, fundo, cor, n=14, w=760, h=520, sub=''):
    fs = cabe(txt, fs, w * .70, -2)
    return (f'<svg style="position:absolute" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g transform="translate({w/2} {h/2}) scale(1 {h/w}) translate({-w/2} {-w/2})"><polygon points="{estrela(n, w*.49, w*.39, w/2, w/2)}" fill="{fundo}" stroke="{PRETO}" stroke-width="11" stroke-linejoin="round"/></g></svg>'
            f'<div style="position:absolute;width:{w}px;height:{h}px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-family:AB;line-height:.95;text-transform:uppercase;letter-spacing:-2px;color:{cor};font-size:{fs}px">{txt}{sub}</div>')
for k, tx, fs in (('grita', 'Grita!', 92), ('chora', 'Chora!', 92), ('cai', 'Cai!', 104), ('levanta', 'Levanta!', 78), ('grita2', 'GRITA!!', 116)):
    adesivo(k, explode(tx, fs, '#FFD84A' if k != 'grita2' else '#fff', PRETO if k != 'grita2' else '#D8362B', w=500, h=330), 500, 330)
adesivo('ciencia', explode('Ciência!', 112, '#FFD84A', PRETO, w=780, h=440), 780, 440)
adesivo('mundo', explode('O mundo<br>é meu', 74, '#D3202A', '#fff', w=600, h=380), 600, 380)
adesivo('coracao', f'<svg width="330" height="300" viewBox="0 0 330 300"><path d="M165 280 C40 190 14 130 24 84 C40 14 130 6 165 74 C200 6 290 14 306 84 C316 130 290 190 165 280Z" fill="#E61E6E" stroke="{PRETO}" stroke-width="11"/></svg>', 330, 300)
adesivo('mais1', f'<div style="position:absolute;left:6px;top:6px;width:328px;height:208px;border-radius:30px;background:#fff;box-shadow:inset 0 0 0 11px {PRETO};display:flex;align-items:center;justify-content:center;font:108px AB;letter-spacing:-5px;color:#0B7F3C">+1/+1</div>', 340, 220)
adesivo('goku', explode('Goku!', 190, '#fff', '#F26A1B', n=18, w=1000, h=470), 1000, 470)
adesivo('ganhou', explode('Ganhou!', 158, '#FFD84A', PRETO, n=18, w=1000, h=460), 1000, 460)
adesivo('interr', f'<svg width="900" height="1000" viewBox="0 0 900 1000"><text x="450" y="860" text-anchor="middle" font-family="AB" font-size="1050" fill="#19B45F" stroke="{PRETO}" stroke-width="16">?</text></svg>', 900, 1000)

t = {}
AM = '<span style="color:#FFD84A">'; K_ = '<span class="k">'; Z = '</span>'
LEG = dict(h1=f'5 cores de {K_}Magic: The Gathering{Z}', h2=f'e 5 personagens de {K_}anime{Z}', h3='que combinam com suas<br>respectivas personalidades.', h4=f'Mas o último {K_}ganha de todos eles!{Z}',
           n1=f'Vermelho é o {K_}Naruto!{Z}', n2=f'Grita, chora, cai, levanta…<br>{K_}e grita de novo.{Z}', n3='E desistir? Ele nem sabe<br>o que é isso.',
           s1='O mundo inteiro virou pedra.<br>E o que fez o Senku?', s2=f'{K_}Ciência!{Z}', s3=f'Azul resolve tudo<br>{K_}com a cabeça.{Z}',
           l1=f'Agora, dê um caderno<br>pro {K_}Light Yagami…{Z}', l2='e ele já quer<br>mandar no mundo.', l3=f'Preto é isso: {K_}poder,{Z}<br>custe o que custar.',
           t1=f'Já o Tanjiro tem {K_}pena{Z} até do<br>demônio que derrotou.', t2=f'Branco {K_}protege{Z}<br>todo mundo.', t3='Até pra quem não merece.',
           q1='Agora, a última…', q3a='Quem combina com isso?', q3b=f'Alguém que sempre acha um jeito<br>de {K_}superar os próprios limites.{Z}',
           g2a='E por que ele ganha de todos?', g2b=f'Porque o verde<br>{K_}cresce todo turno!{Z}', g3=f'E o Goku {K_}também.{Z}')
for k, s in LEG.items():
    n = len(s.replace(K_, '').replace(Z, '')); fs = 58 if '<br>' in s else (64 if n < 24 else 54)
    fs = cabe(s, 66, 860)
    t['leg_' + k] = caixa(930, 170, T(s, fs, w=920, extra='line-height:1.04;letter-spacing:-1.5px;'))
def et(k, txt, w, h, fs, cor=PRETO, **kw): t[k] = caixa(w, h, T(txt, cabe(txt, fs, w - 90, -1), cor, w=w - 20, extra='white-space:nowrap;' + kw.get('extra', '')))
for c in 'RUBWG': et('cor' + c, NOME[c], 640, 150, 118 if c != 'R' else 104, '#fff')
for k, a, b in (('naruto', 'Naruto', 'Naruto Uzumaki'), ('senku', 'Senku', 'Senku Ishigami · Dr. Stone'), ('light', 'Light', 'Light Yagami · Death Note'), ('tanjiro', 'Tanjiro', 'Tanjiro Kamado · Demon Slayer'), ('goku', 'Goku', 'Goku · Dragon Ball')):
    t['nome_' + k] = caixa(820, 180, f'<div style="position:relative;width:820px;text-align:center"><div style="font-family:AB;text-transform:uppercase;font-size:104px;line-height:.95;letter-spacing:-2px;color:#fff">{a}</div><div style="font-family:Geist;font-weight:700;font-size:32px;color:#FFD84A;margin-top:4px">{b if k != "naruto" else "Naruto Uzumaki · Naruto"}</div></div>')
ARTE = dict(chandra=('Chandra, Fire Artisan', 'Ryota-H', '119★'), jace=('Jace, Wielder of Mysteries', 'Toshiaki Takayama', '54★'), liliana=('Liliana, Dreadhorde General', 'Yoshitaka Amano', '97★'), gideon=('Gideon Blackblade', 'Tada', '13★'), nissa=('Nissa, Who Shakes the World', 'Hitowa', '169★'))
for k, (n, a, num) in ARTE.items():
    t['art_' + k] = caixa(700, 90, f'<div style="position:relative;width:700px;text-align:center;font-family:Geist;font-weight:700;font-size:31px;line-height:1.15;color:{PRETO}">{n}<br><span style="font-weight:500;font-size:28px">Arte: {a} · War of the Spark ({num})</span></div>')
et('tit1', '5 cores', 640, 190, 160); t['tit1b'] = caixa(860, 130, T('de Magic', cabe('de Magic', 118, 610), '#fff', w=850, extra='white-space:nowrap;'))
et('tit2', '5 personagens', 940, 160, 116); t['tit2b'] = caixa(700, 130, T('de anime', cabe('de anime', 118, 610), '#fff', w=690, extra='white-space:nowrap;'))
t['ult'] = caixa(940, 330, T(f'O último ganha<br>{AM}de todos!{Z}', cabe('O último ganha', 112, 860), '#fff', w=940))
et('limite', 'Limite', 300, 84, 58, '#fff')
for k, s in (('v1', 'Crescimento'), ('v2', 'Instinto'), ('v3', 'Evolução')): et(k, s, 900, 200, 124)
for i in (1, 2, 3): et(f'turno{i}', f'Turno {i}', 380, 100, 68, '#fff')
t['naoluta'] = caixa(940, 180, T(f'{AM}Não é luta.{Z}<br>É a cor que mais combina.', cabe('É a cor que mais combina.', 62, 850), '#fff', w=940))
t['cta1'] = caixa(930, 300, T(f'Qual dos cinco<br>{AM}é você?{Z}', cabe('Qual dos cinco', 122, 840), '#fff', w=930))
for c, n in zip('RUBWG', ('Naruto', 'Senku', 'Light', 'Tanjiro', 'Goku')):
    t['op' + c] = caixa(560, 108, f'<div style="position:relative;width:560px;text-align:left;padding-left:26px;box-sizing:border-box;font-family:AB;text-transform:uppercase;font-size:70px;line-height:1;letter-spacing:-1px;color:{PRETO}">{n}</div>')
t['cta2'] = caixa(940, 230, T(f'Marca o amigo<br>que é {K_}igualzinho!{Z}', cabe('que é igualzinho!', 88, 850), w=940))
t['cred'] = caixa(940, 120, '<div style="position:relative;width:940px;text-align:center;font-family:Geist;font-weight:500;font-size:26px;line-height:1.25;color:#fff">Conteúdo de fã não oficial. Desenhos nossos.<br>Personagens dos seus titulares. Cartas © Wizards of the Coast.</div>')
V.render_textos()
png = lambda k: V._TX[_ad[k]]

import hashlib, pickle
def guarda(fn, tx=None):
    def g(*a, **k):
        h = hashlib.sha1(fn.__name__.encode())
        for i, x in enumerate(list(a) + sorted(k.items())):
            if tx == i and isinstance(x, int): x = V._TX[x]
            if isinstance(x, tuple) and len(x) == 2 and x[0] == 'tx': x = V._TX[x[1]]
            h.update(x.tobytes() if isinstance(x, np.ndarray) else repr(getattr(x, '__name__', x)).encode())
        c = os.path.join(os.environ.get('BINDER_CACHE', '/tmp/ll_cache'), h.hexdigest() + '.pkl')
        if os.path.exists(c): return pickle.load(open(c, 'rb'))
        r = fn(*a, **k); os.makedirs(os.path.dirname(c), exist_ok=True); pickle.dump(r, open(c, 'wb'), 4); return r
    return g
V.peca_folha, folha_cor, recorte, V.peca_carta_recortada = guarda(V.peca_folha, 5), guarda(folha_cor), guarda(recorte), guarda(V.peca_carta_recortada)

# ------------------------------------------------------------------ peças vivas (papel em stop-motion; não se «cozem» no muro)
class Viva(Peca):
    """f(t, st) → st: anima depois de colar. fim: quando a cena seguinte já a tapou."""
    def __init__(s, *a, fim=0, f=None, ini=None, **k): super().__init__(*a, **k); s.f = f; s.assenta = max(s.assenta, fim + .55); s.fim = fim
    def estado(s, t):
        st = super().estado(t)
        if st is None or t >= s.assenta: return st if st is None or s.f is None else s.f(s.assenta, dict(st))
        return s.f(t, dict(st)) if s.f else st
def bole(amp=1.1, fase=0, pulsos=(), forca=.05):
    """tremor de recorte a 7,5 qps + pulso de escala nas palavras"""
    def f(t, st):
        q = int(t * 7.5) + fase; st['ang'] += amp * (.9, -.5, .35, -1.0)[q % 4]; st['cy'] += (0, -5, 2, -3)[q % 4]
        for p in pulsos:
            if 0 <= t - p < .45: st['esc'] *= 1 + forca * V.mola(t - p + 1e-4) * np.exp(-2 * (t - p)) + forca * .3
        return st
    return f
L = []
def add(P, cx, cy, t0, dur=.26, **k):
    vivo = k.pop('fim', None); f = k.pop('f', None)
    p = Viva(P, cx, cy, t0, dur, fim=vivo or t0, f=f, **k) if (f or vivo) else Peca(P, cx, cy, t0, dur, **k)
    L.append(p); return p
def cena(P, imp, dur=.30, **k): return add(P, 540, 945, imp - dur, dur, **{**dict(de=(0, -1900), rot0=-4, z0=1.12, som='grande'), **k})
def legenda(k, ti, y=1418, seed=None): add(V.peca_folha(960, 178, 'creme', (seed or len(L)) % 40 + 1, (-.7, .6, -.3)[len(L) % 3], t['leg_' + k]), 540, y, ti - .16, .16, de=(0, 420), rot0=3, z0=1.05, som='leve')
def tag(P, cx, cy, ti, ang=0., som='pop', dur=.12, **k): return add(P, cx, cy, ti - dur, dur, modo='pop', ang=ang, som=som, **k)
def strip(k, w, h, tipo, seed, claro=False, ang=0.): return V.peca_folha(w, h, tipo, seed, ang, t[k], claro)
def carta(n, larg=640, ang=0., seed=1): return V.peca_carta_recortada(f'{CARTAS}/{n}.png', larg, ang, seed)
def mana(c, larg): return recorte(png('m' + c), larg, 10)

# ---- ABERTURA: carta real em tela cheia no quadro 0; cinco cartas, cinco personagens, a promessa
L += [Peca(folha_cor('R', 1), 540, 945, 0, modo='fixa'), Peca(carta('chandra', 700, -1.5, 1), 540, 775, 0, modo='fixa')]
L += [Peca(recorte(png('mR'), 124, 9), 540, 238, 0, modo='fixa', ang=8), Peca(V.peca_folha(960, 178, 'creme', 9, .6, t['leg_h1']), 540, 1418, 0, modo='fixa')]
for i, (n, c, a) in enumerate((('jace', 'U', 1.6), ('liliana', 'B', -1.2), ('gideon', 'W', 1.4), ('nissa', 'G', -1.0))):
    ti = .48 + i * .40
    add(carta(n, 700, a, 2 + i), 540, 775, ti - .2, .2, de=((-1100, 1100)[i % 2], -200), rot0=(-14, 14)[i % 2], z0=1.1)
    tag(recorte(png('m' + c), 124, 9), 540, 238, ti + .06, ang=(-6, 8)[i % 2], som='nada')
for i, (n, c) in enumerate((('naruto', 'R'), ('senku', 'U'), ('light', 'B'), ('tanjiro', 'W'))):
    ti = S['h2'] + .02 + i * .40
    cena(folha_cor(c, 3 + i), ti, .2, de=((1200, 0), (-1200, 0), (0, -1900), (1200, 0))[i])
    add(recorte(FIG[n], 960), 540, 790, ti + .03 - .16, .16, de=((1200, 0), (-1200, 0), (0, -1900), (1200, 0))[i], rot0=6, z0=1.05, som='nada')
    if i == 0: legenda('h2', ti + .08)
    else: add(V.peca_folha(960, 178, 'creme', 8, .6, t['leg_h2']), 540, 1418, ti + .02 - .16, .16, de=((1200, 0), (-1200, 0), (0, -1900), (1200, 0))[i], rot0=2, z0=1.02, som='nada')
x = S['h3'] + .05
cena(V.peca_folha(1010, 1560, 'kraft', 6), x)
add(strip('tit1', 640, 190, 'amarelo', 4, ang=-3), 400, 420, x + .02, .2, de=(-900, 0))
add(strip('tit1b', 700, 150, 'preto', 5, True, 2), 610, 585, x + .26, .2, de=(900, 0))
for i, c in enumerate('RUBWG'): tag(mana(c, 172), 166 + i * 187, 800, x + .62 + i * .09, ang=(-8, 5, -4, 7, -6)[i], som='pop')
add(strip('tit2', 950, 170, 'creme', 9, ang=2), 540, 1010, x + 1.12, .2, de=(900, 0))
add(strip('tit2b', 700, 150, 'preto', 11, True, -2), 540, 1175, x + 1.34, .2, de=(-900, 0))
legenda('h3', x + .5)
x = S['h4'] + .02; fimh = S['n1']
cena(folha_cor((26, 20, 16), 12), x)
Q = recorte(png('interr'), 760, 14)
add(Q, 540, 700, x + .02, .2, de=(0, 1500), fim=fimh, f=bole(2.2, 0, (fr('h4', .55),), .10))
add(strip('ult', 960, 340, 'preto', 13, True, -1.5), 540, 1180, fr('h4', .42), .2, de=(0, 900), som='grande')
legenda('h4', x + .1)

# ---- personagens
def cabecalho(c, ti):
    add(strip('cor' + c, 640, 160, 'preto', 20 + ord(c) % 9, True, -1.4), 620, 345, ti, .18, de=(900, -100), som='papel')
    tag(mana(c, 236), 205, 350, ti + .30, ang=-8)
def nome(k, ti, seed): add(V.peca_folha(840, 190, 'preto', seed, 1.2, t['nome_' + k], True), 540, 1232, ti, .18, de=(0, 700), rot0=-4, z0=1.05)
def prova(n, ti, seed, fimc):
    add(carta(n, 690, (-1.5, 1.5)[seed % 2], seed), 540, 700, ti - .22, .22, de=((-1200, 1200)[seed % 2], -300), rot0=(-16, 16)[seed % 2], z0=1.15, som='grande')
    add(V.peca_folha(730, 104, 'creme', seed + 9, .5, t['art_' + n]), 540, 1262, ti + .06, .16, de=(0, 500), rot0=2, z0=1.02, som='leve')

# 1 · NARUTO · vermelho: explosivo, palavras a bater
x = S['n1'] - .08; fim = S['s1'] - .1
cena(folha_cor('R', 14), x); pal = [fr('n2', k) for k in (.02, .24, .42, .55, .80)]
add(recorte(FIG['naruto'], 1010), 540, 830, x - .02, .24, de=(0, 1700), rot0=-10, fim=fim, f=bole(1.6, 0, [S['n1'] + .5] + pal, .07))
cabecalho('R', x + .02); nome('naruto', fr('n1', .45), 3); legenda('n1', S['n1'] + .1)
legenda('n2', S['n2'])
for k, ti, (cx, cy), a in zip(('grita', 'chora', 'cai', 'levanta', 'grita2'), pal, ((235, 590), (850, 640), (215, 985), (840, 960), (540, 600)), (-10, 9, 12, -8, -4)):
    tag(recorte(png(k), 430 if k != 'grita2' else 720, 9), cx, cy, ti + .06, ang=a, dur=.1)
legenda('n3', S['n3']); prova('chandra', fr('n3', .36), 3, fim)

# 2 · SENKU · azul: entra de pedra, a ciência devolve a cor
x = S['s1'] - .08; fim = S['l1'] - .1
cena(folha_cor((120, 126, 128), 15), x)
add(recorte(pedra(FIG['senku']), 930), 540, 850, x - .02, .26, de=(0, -1700), rot0=5, som='grande')
legenda('s1', S['s1'] + .06); nome('senku', fr('s1', .74), 5)
y = S['s2'] - .02
cena(folha_cor('U', 16), y - .17, .16, de=(0, 1900))
add(recorte(FIG['senku'], 930), 540, 850, y - .1, .12, de=(0, 60), rot0=0, z0=1.25, fim=fim, f=bole(1.0, 1, (y + .02, S['s3'] + .1), .10), som='nada')
cabecalho('U', y + .10); nome('senku', y - .08, 5); tag(recorte(png('ciencia'), 700, 9), 560, 560, y + .10, ang=-6, dur=.1, som='nada'); legenda('s2', y + .05)
legenda('s3', S['s3']); prova('jace', fr('s3', .50), 4, fim)

# 3 · LIGHT · preto: escuro, lento, a carta de Amano fecha
x = S['l1'] - .08; fim = S['t1'] - .1
def clarao(img):                                                              # luz vermelha por trás, como candeeiro
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]].astype(np.float32); g = np.exp(-(((xx - 505) / 430) ** 2 + ((yy - 640) / 520) ** 2))[..., None]
    return np.clip(img + g * np.array((40, 22, 165), np.float32) * .85, 0, 255).astype(np.uint8)
cena(folha_cor('B', 17, mais=clarao), x, .34)
def espreita(t, st, x=x): st = bole(.5, 2, (fr('l2', .75),), .05)(t, st); st['esc'] *= 1 + .045 * cl((t - x) / 5); return st
add(recorte(FIG['light'], 980), 540, 850, x + .06, .34, de=(0, 1700), rot0=2, fim=fim, f=espreita)
cabecalho('B', x + .1); legenda('l1', S['l1'] + .24); nome('light', fr('l1', .62), 7)
legenda('l2', S['l2']); tag(recorte(png('mundo'), 560, 9), 745, 590, fr('l2', .62), ang=8)
legenda('l3', S['l3']); prova('liliana', fr('l3', .34), 5, fim)

# 4 · TANJIRO · branco: calmo, coração
x = S['t1'] - .08; fim = S['q1'] - .1
cena(folha_cor('W', 18), x, .34)
add(recorte(FIG['tanjiro'], 1000), 540, 840, x + .06, .3, de=(-1300, 0), rot0=-6, fim=fim, f=bole(.7, 3, (fr('t1', .42), S['t2'] + .5), .05))
cabecalho('W', x + .1); legenda('t1', S['t1'] + .24); nome('tanjiro', fr('t1', .30), 9)
tag(recorte(png('coracao'), 250, 9), 850, 610, fr('t1', .45), ang=10); tag(recorte(png('coracao'), 170, 9), 215, 640, fr('t1', .72), ang=-14); tag(recorte(png('coracao'), 130, 9), 905, 870, fr('t1', .88), ang=-6)
legenda('t2', S['t2']); prova('gideon', fr('t2', .42), 6, fim); legenda('t3', S['t3'])

# 5 · GOKU: a contagem, as três palavras, a silhueta que passa do limite, o silêncio e a revelação
x = S['q1'] - .08
cena(V.peca_folha(1010, 1560, 'kraft', 6), x)
for i, (c, (cx, cy)) in enumerate(zip('RUBW', ((300, 480), (780, 480), (300, 900), (780, 900)))): tag(mana(c, 330), cx, cy, x + .10 + i * .11, ang=(-7, 6, 5, -8)[i])
def respira(t, st): st['esc'] *= 1 + .07 * np.sin(t * 9); return st
legenda('q1', S['q1'] + .08); add(recorte(png('mG'), 460, 14), 540, 690, fr('q1', .60), .14, modo='pop', som='pop', fim=S['q2'], f=respira)
x = S['q2'] - .05
cena(folha_cor('G', 19), x); cabecalho('G', x + .1)
for k, kk, cy, w, h, tp in (('v1', .26, 640, 960, 210, 'creme'), ('v2', .55, 900, 800, 210, 'amarelo'), ('v3', .80, 1160, 960, 210, 'creme')):
    add(strip(k, w, h, tp, 22 + cy % 7, ang=(-2, 2, -2)[cy % 3]), 540, cy, fr('q2', kk) - .2, .2, de=((-1100, 1100)[cy % 2], 0), som='grande')
x = S['q3'] - .05; LIM = 640
cena(folha_cor((52, 104, 22), 21), x)
cresce_ = [fr('q3', k) for k in (.36, .56, .74, .90)]
def sobe(t, st):
    n = sum(ease_io(cl((t - c) / .16)) for c in cresce_)
    st = bole(1.0 + n * .5, 0, cresce_, .06)(t, st); st['esc'] *= .52 + .145 * n; st['cy'] += 330 - 92 * n; return st
SIL = recorte(silhueta(FIG['goku']), 1010, 12)
SIL = (np.where(SIL[0].mean(2, keepdims=True) > 110, np.array((110, 255, 150), np.float32), SIL[0]), SIL[1], (0, 0))   # contorno verde vivo
add(SIL, 540, 850, x + .02, .2, de=(0, 1500), fim=S['g1'], f=sobe)
risco = np.zeros((26, 1000, 4), np.uint8)
for i in range(0, 1000, 62): risco[4:22, i:i + 40] = (255, 255, 255, 255)
add((np.full((26, 1000, 3), 255, np.float32), risco[..., 3].astype(np.float32) / 255, (0, 0)), 540, LIM, fr('q3', .30), .12, modo='pop', som='pop')
add(strip('limite', 310, 92, 'preto', 31, True, -3), 215, LIM - 66, fr('q3', .32), .14, de=(-500, 0))
legenda('q3a', S['q3'] + .22); legenda('q3b', fr('q3', .31))
# revelação
x = S['g1'] - .02; fim = S['c1'] - .05
def disco():
    n = 2300; yy, xx = np.mgrid[0:n, 0:n].astype(np.float32) - n / 2; a = (np.degrees(np.arctan2(yy, xx)) + 360) % 20
    m = cv2.GaussianBlur((a < 10).astype(np.float32), (0, 0), 1.5)[..., None]; r = np.hypot(xx, yy)[..., None] / (n / 2)
    p = np.array((60, 172, 24), np.float32) * (1 - m) + np.array((120, 236, 176), np.float32) * m; p = p * (1.1 - .35 * r)
    u, v = (xx + yy) / 1.414 % 18 - 9, (xx - yy) / 1.414 % 18 - 9
    pt = (np.hypot(u, v) < np.clip((r[..., 0] - .35) * 15, 0, 8)).astype(np.float32)[..., None]
    return np.clip(p * (1 - pt * .25), 0, 255), (r[..., 0] < .995).astype(np.float32), (0, 0)
def gira(t, st, x=x): st['ang'] = (t - x) * 14 * (1 + .5 * cl((t - S['g3']) * 2)); return st
add(disco(), 540, 960, x - .2, .1, modo='pop', som='nada', fim=fim, f=gira)
TG = [fr('g2', k) for k in (.62, .76, .90)]
def supera(t, st):
    n = sum(ease_io(cl((t - c) / .14)) for c in [S['g3'] + .1]); e = 1 + .06 * cl((t - x) / 3) + .24 * n
    st = bole(1.3, 0, [x + .02, S['g3'] + .1], .09)(t, st); st['esc'] *= e; st['cy'] += 60 * n; return st
GK = recorte(FIG['goku'], 1080, 16)
gk = add(GK, 540, 800, x - .14, .14, de=(0, 700), rot0=0, z0=.6, fim=fim, f=supera, som='grande')
tag(recorte(png('goku'), 960, 12), 540, 1215, x + .10, ang=-3, dur=.12, som='grande')
add(strip('corG', 640, 160, 'preto', 27, True, -1.4), 620, 330, x + .30, .18, de=(900, -100)); tag(mana('G', 236), 205, 335, x + .52, ang=-8)
legenda('g2a', S['g2'])
# prova: a carta verde e os marcadores
z = fr('g2', .46)
add(carta('nissa', 690, 1.5, 8), 540, 700, z - .22, .22, de=(1200, -300), rot0=16, z0=1.15, som='grande')
nissa = L[-1]
add(V.peca_folha(730, 104, 'creme', 17, .5, t['art_nissa']), 540, 1262, z + .04, .16, de=(0, 500), rot0=2, z0=1.02, som='leve')
legenda('g2b', z + .06)
# volta ao Goku maior do que o cartaz
y = S['g3'] + .02
add(disco(), 540, 960, y - .14, .08, modo='pop', som='nada', fim=fim, f=gira)
def maior(t, st):
    n = [ease_io(cl((t - c) / .13)) for c in (y + .28, y + .56, y + .84)]
    st = bole(1.2, 0, (y, y + .28, y + .56, y + .84), .06)(t, st); st['esc'] *= .80 + .16 * sum(n); st['cy'] += 40 * sum(n); return st
add(GK, 540, 830, y - .1, .12, de=(0, 500), rot0=0, z0=.7, fim=S['c1'] + .3, f=maior, som='grande')
for i, (c, cx, cy) in enumerate(((y + .28, 205, 470), (y + .56, 875, 430), (y + .84, 185, 720))): tag(recorte(png('mais1'), (330, 330, 290)[i], 11), cx, cy, c + .05, ang=(-10, 9, 7)[i], dur=.1)
legenda('g3', y + .06)
W_ = y + 1.12
tag(recorte(png('ganhou'), 860, 13), 540, 1210, W_, ang=-4, dur=.12, som='grande')
add(strip('naoluta', 980, 196, 'preto', 33, True, .6), 540, 1418, W_ + .16, .14, de=(0, 500), som='leve')

# ---- chamada
x = S['c1'] - .02
cena(V.peca_folha(1010, 1560, 'preto', 8), x)
add(strip('cta1', 940, 310, 'preto', 35, True), 540, 430, x + .04, .12, modo='carimbo', som='papel')
for i, c in enumerate('RUBWG'):
    yy = 670 + i * 128
    add(V.peca_folha(580, 112, 'creme', 36 + i, (-.8, .7, -.5, .9, -.6)[i], t['op' + c]), 610, yy, x + .18 + i * .13, .16, de=((-900, 900)[i % 2], 0), rot0=4, som='papel')
    tag(mana(c, 124), 250, yy, x + .40 + i * .13, ang=(-6, 5)[i % 2], som='nada')
add(strip('cta2', 960, 240, 'amarelo', 42, ang=-1.2), 540, 1385, S['c2'] + .12, .2, de=(0, 700), som='grande')
add(V.peca_folha(1000, 104, 'preto', 44, 0, t['cred'], True), 540, 1560, S['c2'] + .3, .14, modo='carimbo', som='nada')
L.sort(key=lambda p: p.t0)

# ------------------------------------------------------------------ câmara e render em blocos paralelos
MUDA = [S['g1'], S['g3'] + .3, S['g3'] + .58, S['g3'] + .86, W_]
bat = sorted(p.impacto() for p in L if p.modo == 'bate' and p.som != 'nada')
MURO = V.muro()
def quadros(idx, emite):
    base = MURO.copy(); baked = 0
    for i in idx:
        tt = i / FPS
        while baked < len(L) and tt >= L[baked].assenta:
            p = L[baked]; base = V.desenha(base, p, p.estado(p.assenta), inplace=True); baked += 1
        out = base.copy(); viv = L[baked:]
        cob = 0                                                                 # nada abaixo da última cobertura total assente
        for j, p in enumerate(viv):
            if p.w > 990 and p.h > 1500 and tt > p.t0 + p.dur + .8 and p.al.min() >= 0: cob = j
        for p in viv[cob:] if cob and viv[cob].w > 2000 else viv:
            st = p.estado(tt)
            if st is not None: out = V.desenha(out, p, st, inplace=True)
        s = 1.025 + .022 * ((tt % 2.6) / 2.6)
        z = .16 * (1 - ease_io(cl((tt - .06) / .45))); s += z
        fy = CH / 2 + (800 - CH / 2) * (z / .16); sx = sy = 0
        for b in bat:
            d = tt - b
            if 0 <= d < .2: k = np.exp(-18 * d); sx += 3 * k * np.sin(90 * d); sy += 5 * k * np.cos(80 * d)
        for b in MUDA:
            d = tt - b
            if 0 <= d < .45: k = np.exp(-8 * d); sx += 13 * k * np.sin(70 * d); sy += 17 * k * np.cos(62 * d); s += .035 * k
        Mc = np.float32([[s, 0, CW / 2 - s * CW / 2 + sx], [0, s, CH / 2 - s * fy + sy]])
        emite(i, cv2.warpAffine(np.clip(out, 0, 255).astype(np.uint8), Mc, (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))
def bloco(a):
    n, i0, i1 = a; o = f'{SAIDA}.b{n}.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-threads', '1', '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
    quadros(range(i0, i1), lambda i, f: ff.stdin.write(f.tobytes())); ff.stdin.close(); ff.wait(); return o

# ------------------------------------------------------------------ som: voz + efeitos do kit + pulso de papel (sintetizado; sem trilha de outra frente)
def audio(total, wav, sr=48000):
    import soundfile as sf
    from scipy.signal import resample_poly, butter, sosfilt
    n = int(total * sr); voz = np.zeros(n, np.float32)
    for i in S:
        x, r = sf.read(f'{VOZ}/{i}.wav'); x = resample_poly(x, sr, r).astype(np.float32); a = int(S[i] * sr); voz[a:a + len(x)] += x[:n - a]
    voz = sosfilt(butter(2, 85, 'hp', fs=sr, output='sos'), voz); pres = sosfilt(butter(2, [2500, 6500], 'bp', fs=sr, output='sos'), voz); voz = voz + .35 * pres
    e = np.sqrt(sosfilt(butter(1, 12, 'lp', fs=sr, output='sos'), voz ** 2).clip(1e-9)); g = np.where(e > .06, (e / .06) ** -.45, 1.0); voz = voz * g; voz /= np.abs(voz).max()
    # efeitos do kit (papel, cola, adesivo)
    class P_: pass
    ev = []
    for p in L:
        if p.som == 'nada' or p.modo == 'fixa': continue
        q = P_(); q.modo, q.dur, q.som = 'bate' if p.som in ('papel', 'grande', 'leve') else p.modo, p.dur, {'leve': 'papel'}.get(p.som, p.som)
        ti = p.t0 + p.dur if p.modo in ('bate', 'pop') else p.t0; q.impacto = lambda ti=ti: ti; q.t0 = p.t0; ev.append(q)
    V.sfx(ev, total, wav + '.fx.wav'); fx, _ = sf.read(wav + '.fx.wav'); os.remove(wav + '.fx.wav'); fx = fx[:, 0].astype(np.float32); fx = np.pad(fx, (0, max(0, n - len(fx))))[:n]
    # pulso: bumbo de cartão, palma de papel e areia; cresce por personagem, cala-se antes do Goku, volta a dobrar
    rng = np.random.default_rng(7); ritmo = np.zeros(n, np.float32); x = np.arange(int(.32 * sr)) / sr
    bumbo = np.sin(2 * np.pi * (48 * x + 9 * (1 - np.exp(-28 * x)))) * np.exp(-x / .09); r_ = rng.normal(0, 1, len(x))
    palma = sosfilt(butter(2, [900, 5200], 'bp', fs=sr, output='sos'), r_) * (np.exp(-x / .035) + .6 * np.exp(-((x - .018) / .006) ** 2)); areia = sosfilt(butter(2, 6500, 'hp', fs=sr, output='sos'), r_) * np.exp(-x / .022)
    def poe(s, ti, g):
        a = int(ti * sr)
        if 0 <= a < n: m = min(len(s), n - a); ritmo[a:a + m] += s[:m].astype(np.float32) * g
    def troco(a, b, nivel, bpm):
        q = 60 / bpm / 4; k = 0
        while a + k * q < b:
            ti = a + k * q; m = k % 16
            if m in (0, 6, 8) or (nivel > 3 and m == 14): poe(bumbo, ti, .8)
            if nivel > 0 and m in (4, 12): poe(palma, ti, .30)
            if nivel > 1 and m % 2 == 0: poe(areia, ti, .10)
            if nivel > 3 and m % 2: poe(areia, ti, .08)
            k += 1
    troco(0, S['h4'] - .1, 2, 112); troco(S['n1'] - .08, S['s1'] - .1, 2, 112); troco(S['s3'], S['l1'] - .1, 2, 112); troco(S['l1'] - .08, S['t1'] - .1, 0, 84)
    troco(S['t1'] - .08, S['q1'] - .1, 1, 100); troco(S['q2'] - .05, E_['q2'], 2, 112); troco(S['g1'] - .02, total - .5, 4, 124)
    # subida até ao limite e silêncio; pancada grave na revelação
    a, b = S['q3'], E_['q3'] + .12; m = int((b - a) * sr); xs = np.arange(m) / sr; u = xs / (b - a)
    sub = np.sin(2 * np.pi * np.cumsum(90 + 330 * u ** 2) / sr) * u ** 2 * .20 + sosfilt(butter(2, [700, 7000], 'bp', fs=sr, output='sos'), rng.normal(0, 1, m)) * u ** 3 * .22
    ritmo[int(a * sr):int(a * sr) + m] += sub.astype(np.float32); fx[int((b) * sr):int((S['g1'] - .16) * sr)] *= .1
    xb = np.arange(int(1.5 * sr)) / sr; boom = np.sin(2 * np.pi * (38 * xb + 14 * (1 - np.exp(-11 * xb)))) * np.exp(-xb / .42) + sosfilt(butter(2, 2600, 'lp', fs=sr, output='sos'), rng.normal(0, 1, len(xb))) * np.exp(-xb / .16) * .5
    poe(boom, S['g1'] - .02, 1.1); poe(boom, W_, .7)
    ev_ = sosfilt(butter(1, 5, 'lp', fs=sr, output='sos'), np.abs(voz)); duck = 1 - .62 * np.clip(ev_ / .07, 0, 1)
    fade = np.clip((total - np.arange(n) / sr) / .6, 0, 1)
    mix = voz * .92 + (fx * .62 + ritmo * .34) * duck; mix = np.tanh(mix * 1.5) * fade
    mix *= 10 ** (-7.2 / 20) / np.abs(mix).max(); sf.write(wav, np.stack([mix, mix], 1), sr, subtype='PCM_16')
def fecha(blocos):
    lst = SAIDA + '.txt'; open(lst, 'w').write(''.join(f"file '{b}'\n" for b in blocos)); wav = SAIDA + '.wav'
    total = DUR + 116 / 30; audio(total, wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', V.FECHO, '-i', wav, '-filter_complex', '[0:v]setsar=1,fps=30[a];[1:v]scale=1080:1920,setsar=1,fps=30[b];[a][b]concat=n=2:v=1:a=0[v]',
                    '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', SAIDA], check=True)
    for b in blocos + [lst, wav]: os.remove(b)
if __name__ == '__main__':
    json.dump(dict(inicio=S, fim=E_, dur=DUR), open(os.path.join(VOZ, 'tempos.json'), 'w'), indent=1)
    import time; print('preparação', round(time.process_time(), 1), 's'); print('corpo', DUR, 'peças', len(L))
    if '--quadros' in sys.argv:
        k = sys.argv.index('--quadros'); ts = [float(v) for v in sys.argv[k + 1].split(',')]; pasta = sys.argv[k + 2]; os.makedirs(pasta, exist_ok=True)
        def um(tt): quadros([int(tt * FPS)], lambda i, f: cv2.imwrite(f'{pasta}/{tt:06.2f}.jpg', cv2.resize(f, (432, 768), interpolation=cv2.INTER_AREA)))
        with mp.get_context('fork').Pool(4) as p: p.map(um, ts, 1)
    elif '--audio-so' in sys.argv: audio(DUR + 116 / 30, SAIDA)
    else:
        NF = int(round(DUR * FPS)); N = 12; c = [round(NF * i / N) for i in range(N + 1)]
        with mp.get_context('fork').Pool(4) as p: bl = p.map(bloco, [(i, c[i], c[i + 1]) for i in range(N)], 1)
        fecha(bl); print('pronto', SAIDA)
