# Meta em Curto · motor de edição padrão (desde 19/11/2026) — derivado do MC-ESP03 (v4 + capa v2).
# Padrão descrito em oraculo/CONTEXTO.md §7.4. O TUBO não é regenerado; a imagem-mestra não se altera.
#
# Uso:  python3 -I oraculo/motor/mc_render.py <raiz do repo> <pasta do episódio> <modo> [...]
#   stills 0.5 3 12 ...   -> still_XX.XX.png (rever em folha de contacto ANTES do render)
#   previa                -> ESP_PREVIA_SEM_VOZ.mp4 (trilha + SFX, sem voz)
#   final <voz_montada.wav> -> MC_FINAL.mp4 (voz montada por mc_voz.py, já com atempo)
#   capa                  -> CAPA.png + CAPA_grelha.png + CAPA_grelha_mini.png (§7.3)
# Tudo o que é do episódio vem de <pasta>/dados/episodio.json (modelo comentado: oraculo/motor/episodio_modelo.json).
import os, json, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
K = (sys.argv[1] if len(sys.argv) > 1 else '.').rstrip('/') + '/'
HERE = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else '.').rstrip('/') + '/'
MODO = sys.argv[3] if len(sys.argv) > 3 else 'previa'
ARGS = sys.argv[4:]
W, H, FPS = 1080, 1920, 30

# ---------- dados ----------
DJ = HERE + 'dados/episodio.json'
D = json.load(open(DJ, encoding='utf-8')) if os.path.exists(DJ) else {}
def v(k, fall=None):
    x = D.get(k)
    return x if x not in (None, '') else (fall if fall is not None else f'[{k}]')
SEM_DADOS = not D.get('confirmado', False)
UNID = D.get('unidade_pop', 'LISTAS')           # unidade de popularidade tal como o portal a escreve
IND = v('indicador', 'WIN RATE')           # «WIN RATE» ou «CONVERSÃO TOP 4», nunca os dois
DEN = v('denominador', 'partidas')         # «partidas» (win rate) ou «listas» (conversão)
VEREDITO = v('veredito', '[veredito]'); VER_OK = D.get('veredito_cor', 'verde') == 'verde'
FONTE = D.get('linha_fonte', f"Dados: {v('fonte')} · {v('per')}")
def frac(k):                               # valor numérico 0–1 só se existir
    x = D.get(k); return float(x) if isinstance(x, (int, float)) else None

# ---------- estilo (ESP01) ----------
_fc = {}
def F(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
DJV = '/usr/share/fonts/truetype/dejavu/'
MONO, MONOB, COND = DJV + 'DejaVuSansMono.ttf', DJV + 'DejaVuSansMono-Bold.ttf', DJV + 'DejaVuSansCondensed.ttf'
INTB = '/usr/share/fonts/opentype/inter/InterDisplay-Black.otf'
if not os.path.exists(INTB): INTB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
BG = (5, 10, 16); EM = (16, 185, 129); PH = (0, 255, 65); WHITE = (236, 241, 245); GREY = (120, 140, 150); AMBER = (255, 176, 32)
SCR = (492, 566, 740, 792); SCX, SCY = (SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2
EYES = [(518, 615, 596, 702), (634, 615, 709, 702)]; LED = (592, 828)
GLY = '0123456789ABCDEF#*+=<>/:'
rng = np.random.default_rng(503)
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eio(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def typed(s, t0, t, cps=40): return s[:int(max(0, t - t0) * cps)]
def fit(d, s, path, size, maxw):
    while size > 20:
        if d.textlength(s, font=F(path, size)) <= maxw: return F(path, size)
        size -= 2
    return F(path, size)
def mix_bg(col, a): return tuple(int(BG[i] + (col[i] - BG[i]) * a / 255) for i in range(3))

# ---------- tempos (storyboard.md v2; na versão final vêm das palavras da voz) ----------
BEAT = dict(SCAN=0.30, NUM=1.00, HLB=1.60, Q=2.00, RISE=3.00, DIVE=3.40,
            POP=4.00, POP_BAR=4.50, POP_A=5.60, POP_B=7.20,
            PERF=8.50, PERF_A=9.00, PERF_B=10.40, PERF_DEN=12.00,
            LEIT=13.50, LEIT2=15.00, DIF=16.50, DIF_PT=17.20, DIF_IC=18.00, DIF_VER=19.00, DIF_NOTA=20.20,
            ASK=21.50, CLOSE=24.50, CLOSE2=26.00, END=27.50)
def _tempo(x):
    """Tempo em segundos ou ancorado a uma frase da voz: "@3" = início da frase 3, "@3+0.2" / "@3-0.1" com desvio, "@3>" = fim."""
    if not isinstance(x, str) or not x.startswith('@'): return x
    import re
    m = re.match(r'@(\d+)(>?)([+-][\d.]+)?$', x); k, fim, off = int(m.group(1)), m.group(2), float(m.group(3) or 0)
    vt = D.get('voz_tempos') or []
    return (vt[k][1] if fim else vt[k][0]) + off
for _k, _v in list(D.get('beats', {}).items()): D['beats'][_k] = _tempo(_v)
for _p in D.get('seq', []):
    for _j, _x in enumerate(_p):
        if isinstance(_x, str) and _x.startswith('@'): _p[_j] = _tempo(_x)
        if isinstance(_x, list):
            for _jj, _xx in enumerate(_x):
                if isinstance(_xx, str) and _xx.startswith('@'): _x[_jj] = _tempo(_xx)
BEAT.update(D.get('beats', {}))                 # versão final: tempos vindos da voz (dados/episodio.json)
CEN = D.get('cenario', 'B_fora_margem')       # B_fora_margem · dentro_margem · A_melhor (dados/calcular.py)
LEITURA = {'B_fora_margem': 'MESMO COM A MARGEM DE ERRO, ELE FICA À FRENTE.',
           'dentro_margem': 'COM ESSA AMOSTRA, A DIFERENÇA CABE NA MARGEM DE ERRO.',
           'A_melhor': 'DESTA VEZ, A MULTIDÃO FEZ A CONTA.',
           'A_melhor_margem': 'MAS ESSA VANTAGEM CABE NA MARGEM DE ERRO.'}[CEN]
VO = [  # (início, fim, texto) — legenda terminal; na prévia = locução planeada (roteiro.md v2)
    (3.0, 4.0, f"{v('A')}: {v('nA')} LISTAS."), (4.0, 5.6, f"O MAIS JOGADO DO PORTAL, {v('qA')} DO META."),
    (5.6, 7.2, 'POPULARIDADE: QUEM ESCOLHE.'), (7.2, 8.5, f"{v('B')}: SÓ {v('nB')} LISTAS."),
    (8.5, 10.4, f"{IND}: {v('A')}, {v('iA')}."), (10.4, 12.0, f"{v('B')}, {v('iB')}."),
    (12.0, 13.5, f"EM {v('dA')} E {v('dB')} {DEN.upper()}."),
    (13.5, 15.0, 'POPULARIDADE MEDE QUEM ESCOLHE.'), (15.0, 16.5, f'{IND} MEDE QUEM GANHA.'),
    (17.2, 19.0, f"A DIFERENÇA: {v('dif')}."), (19.0, 21.5, LEITURA),
    (21.5, 24.5, str(v('pergunta', '[PERGUNTA LIGADA À DESCOBERTA]')).upper()),
    (24.5, 27.5, 'PROBABILIDADE CALCULADA. HUMANOS, IMPREVISÍVEIS.')]
if D.get('vo'): VO = [tuple(x) for x in D['vo']]   # texto final vem dos dados aprovados (roteiro.md)

# ---------- TUBO (imagem-mestra, sem alterações) ----------
MASTER = Image.open(K + 'oraculo/assets/tubo_mestra_916.png').convert('RGB')
if D.get('tubo') == 'v2':                      # design novo do TUBO (fundador, 10/12/2026 00:57; padrão daqui para frente): mesma chuva e expressões
    MASTER = Image.open(K + 'oraculo/assets/tubo_mestra_v2_916.png').convert('RGB')
    _g = json.load(open(K + 'oraculo/assets/tubo_mestra_v2.json'))
    SCR = tuple(_g['SCR']); SCX, SCY = (SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2; EYES = [tuple(e) for e in _g['EYES']]; LED = tuple(int(round(x)) for x in _g['LED'])
rain = [dict(x=x, y=rng.uniform(0, 300), v=rng.uniform(40, 90)) for x in range(500, 736, 14)]
def tubo_frame(t, expr='analitico', zoom=1.0, tela=None):
    im = MASTER.copy(); d = ImageDraw.Draw(im, 'RGBA'); fs = F(MONO, 13)
    if tela is None:
        for c in rain:
            y = SCR[1] + ((c['y'] + t * c['v']) % (SCR[3] - SCR[1] + 40)) - 20
            for k in range(5):
                yy = y - k * 15
                if SCR[1] + 8 < yy < SCR[3] - 14 and not any(e[0] - 6 < c['x'] < e[2] + 6 and e[1] - 8 < yy < e[3] + 4 for e in EYES):
                    d.text((c['x'], yy), GLY[int(t * 8 + k + c['x']) % len(GLY)], font=fs, fill=(0, 255, 65, int(150 * (1 - k / 5) * (0.6 if expr != 'desconfiado' else 0.2))))
    lid = 0.0; bt = t % 4.3
    if bt < 0.14: lid = math.sin(bt / 0.14 * math.pi)
    if expr == 'desconfiado': lid = max(lid, 0.45)
    if expr == 'confiante': lid = max(lid, 0.22)
    if lid > 0.01 and tela is None:
        for i, e in enumerate(EYES):
            h = (e[3] - e[1] + 4) * lid
            if expr == 'desconfiado' and i == 0: h *= 0.55
            if expr == 'confiante' and lid < 0.5 and i == 1: h *= 0.4
            d.rectangle((e[0] - 3, e[1] - 3, e[2] + 3, e[1] - 3 + h), fill=BG + (255,))
            d.line((e[0] - 3, e[1] - 3 + h, e[2] + 3, e[1] - 3 + h), fill=(16, 185, 129, 160), width=3)
    if tela:                                   # texto no ecrã do TUBO (substitui olhos e chuva)
        d.rounded_rectangle(SCR, 18, fill=(4, 14, 10, 240))
        for i, (s, sz, col) in enumerate(tela):
            d.text((SCX, SCY - 30 * (len(tela) - 1) + i * 60), s, font=fit(d, s, MONOB, sz, SCR[2] - SCR[0] - 30), fill=col, anchor='mm')
    d.ellipse((LED[0] - 6, LED[1] - 6, LED[0] + 6, LED[1] + 6), fill=(60, 200, 140, 200))
    z = zoom * (1 + 0.008 * (1 + math.sin(t * 1.3)) / 2)
    if abs(z - 1) > 1e-4:
        cw, ch = W / z, H / z; x0 = min(max(SCX - cw / 2, 0), W - cw); y0 = min(max(SCY - ch / 2, 0), H - ch)
        im = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return im

# ---------- terminal ----------
TERM_BG = Image.new('RGB', (W, H), BG)
SCANL = Image.new('RGBA', (W, H), (0, 0, 0, 0)); _d = ImageDraw.Draw(SCANL)
for y in range(0, H, 4): _d.line((0, y, W, y), fill=(0, 0, 0, 60))
VIG = Image.new('L', (W, H), 0); ImageDraw.Draw(VIG).ellipse((-300, -200, W + 300, H + 200), fill=255); VIG = VIG.filter(ImageFilter.GaussianBlur(220))
tcols = [dict(x=x, y=rng.uniform(0, H), v=rng.uniform(60, 160)) for x in range(30, W, 46)]
EGG = D.get('easter_egg')                    # ex.: {"txt": "...", "t0": 5.0, "t1": 11.0}; registar em comum/easter_eggs.md
def term_base(t, alpha=30):
    im = TERM_BG.copy(); d = ImageDraw.Draw(im, 'RGBA'); fs = F(MONO, 24)
    for c in tcols:
        y = (c['y'] + t * c['v']) % (H + 200) - 100
        for k in range(9): d.text((c['x'], y - k * 30), GLY[int(t * 6 + k * 3 + c['x']) % len(GLY)], font=fs, fill=mix_bg(PH, alpha * (1 - k / 9)))
    if EGG and EGG['t0'] <= t < EGG['t1']:
        for k, ch in enumerate(EGG['txt']): d.text((tcols[22]['x'], 1250 + k * 30), ch, font=fs, fill=mix_bg(PH, 90))
    return im, d
def term_finish(im):
    im = Image.composite(im, Image.new('RGB', (W, H), (0, 0, 0)), VIG); im.paste(SCANL, (0, 0), SCANL); return im
def hud(d):
    d.ellipse((80, 1676, 100, 1696), fill=EM + (220,)); d.text((114, 1686), 'BINDER', font=F(MONOB, 28), fill=EM + (220,), anchor='lm')
    d.text((W - 80, 1686), 'META EM CURTO · ESPECIAL', font=F(MONO, 26), fill=(150, 170, 175, 220), anchor='rm')
def fontes(d, linhas, y=1350):
    for i, s in enumerate(linhas): d.text((80, y + i * 46), s, font=fit(d, s, COND, 36, 860), fill=(160, 180, 185, 240))
def marca(d):
    if SEM_DADOS or D.get('previa'):
        s = 'PRÉVIA TÉCNICA · SEM DADOS · NÃO PUBLICAR' if SEM_DADOS else D.get('previa')
        d.rounded_rectangle((W / 2 - 330, 22, W / 2 + 330, 70), 10, fill=(40, 28, 4, 230), outline=AMBER, width=2)
        d.text((W / 2, 46), s, font=F(MONOB, 26), fill=AMBER, anchor='mm')
def subs(im, t, y=1560):
    d = ImageDraw.Draw(im, 'RGBA')
    for a, b, s in VO:
        if a <= t < b:
            f = fit(d, s, MONOB, 44, 860); wd = d.textlength(s, font=f)
            if wd > 860: break
            d.rounded_rectangle((W / 2 - wd / 2 - 24, y - 48, W / 2 + wd / 2 + 24, y + 26), 12, fill=(5, 10, 16, 210))
            d.text((W / 2, y), typed(s, a, t, 60), font=f, fill=PH, anchor='ms'); break
    return im

# ---------- cartas (Scryfall, inteiras; marcador se ainda não há comandante) ----------
def carta(lado):
    p = D.get(f'carta_{lado}')
    if p and os.path.exists(HERE + p): c = Image.open(HERE + p).convert('RGB')
    else:
        c = Image.new('RGB', (488, 680), (14, 22, 30)); d = ImageDraw.Draw(c)
        d.rounded_rectangle((8, 8, 480, 672), 22, outline=(60, 80, 90), width=4)
        d.text((244, 300), f'CARTA {lado}', font=F(MONOB, 48), fill=GREY, anchor='mm')
        d.text((244, 370), 'Scryfall · inteira', font=F(MONO, 28), fill=(80, 100, 110), anchor='mm')
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.size[0] - 1, c.size[1] - 1), 24, fill=255)
    c = c.convert('RGBA'); c.putalpha(m); return c
CARD = {'A': carta('A'), 'B': carta('B')}
_cc = {}
def card_img(lado, w, dim=0.0):
    key = (lado, int(w), round(dim, 2))
    if key not in _cc:
        c = CARD[lado]; r = c.resize((int(w), int(w * c.height / c.width)), Image.LANCZOS)
        if dim > 0:
            a = r.getchannel('A'); r = Image.blend(r, Image.new('RGBA', r.size, BG + (255,)), dim); r.putalpha(a)
        if len(_cc) > 300: _cc.clear()
        _cc[key] = r
    return _cc[key]
def _desfoque_local(im, g, caixa, raio, com_original=False):
    """Compõe em im a camada g desfocada, desfocando só a zona desenhada (caixa) com margem de 3,5×raio+12 px.
    Igual píxel a píxel ao desfoque do quadro inteiro (fora da margem a camada é transparente e o desfoque não chega lá),
    mas ~20× mais barato (26/11/2026, missão de engenharia; conferido em mc_render_regressao.py)."""
    m = int(raio * 3.5) + 12
    x0, y0 = max(0, int(caixa[0]) - m), max(0, int(caixa[1]) - m)
    x1, y1 = min(im.width, int(math.ceil(caixa[2])) + m), min(im.height, int(math.ceil(caixa[3])) + m)
    if x1 <= x0 or y1 <= y0: return
    reg = g.crop((x0, y0, x1, y1))
    im.alpha_composite(reg.filter(ImageFilter.GaussianBlur(raio)), (x0, y0))
    if com_original: im.alpha_composite(reg, (x0, y0))
def glow_box(im, box, col=PH, r=26):
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle(box, r, outline=col + (255,), width=16)
    _desfoque_local(im, g, box, 14); ImageDraw.Draw(im).rounded_rectangle(box, r, outline=col + (255,), width=6)

# ---------- gancho: grelha 2×2 (carta A · popularidade A / desempenho B · carta B) ----------
GW, GH = 400, 557
GRID = [(100, 375), (530, 375), (100, 940), (530, 940)]       # A, pop A, desempenho B, B
ROW = [(30, 92), (285, 92), (555, 92), (810, 92)]; RW = 240
def tile_num(w, h, big, unit, ctx, col, dim, rotulo):
    im = Image.new('RGBA', (int(w), int(h)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 24, fill=(8, 16, 20, 245), outline=col, width=4)
    d.text((w / 2, h * 0.13), rotulo, font=fit(d, rotulo, MONOB, int(w * 0.075), w - 40), fill=GREY, anchor='mm')
    d.text((w / 2, h * 0.42), big, font=fit(d, big, INTB, int(w * 0.30), w - 40), fill=col, anchor='mm')
    d.text((w / 2, h * 0.64), unit, font=fit(d, unit, MONOB, int(w * 0.10), w - 40), fill=WHITE, anchor='mm')
    d.text((w / 2, h * 0.78), ctx, font=fit(d, ctx, MONOB, int(w * 0.075), w - 40), fill=(170, 190, 195), anchor='mm')
    if dim:
        a = im.getchannel('A'); im = Image.blend(im, Image.new('RGBA', im.size, BG + (255,)), dim); im.putalpha(a)
    return im
def hook(t):
    km = eio((t - BEAT['RISE']) / 0.4) if t >= BEAT['RISE'] else 0.0
    tela = [(str(v('nA')), 70, PH), (UNID, 30, EM)] if t >= BEAT['RISE'] + .2 else None
    base = tubo_frame(t, 'desconfiado', tela=tela).convert('RGBA')
    shade = Image.new('RGBA', base.size, (3, 6, 10, int(225 * (1 - km)))); im = base.copy(); im.alpha_composite(shade)
    d = ImageDraw.Draw(im, 'RGBA'); a = int(255 * max(0, 1 - km * 2.5))
    if a and t < BEAT['Q']:
        s = f"DUEL COMMANDER 500 · {v('per')}"; d.text((W / 2, 300), s, font=fit(d, s, MONOB, 46, 860), fill=(200, 215, 220, a), anchor='mm')
    if a: d.text((515, 1522), FONTE, font=fit(d, FONTE, COND, 34, 820), fill=(160, 180, 185, a), anchor='mm')
    focoB = t >= BEAT['HLB']
    for i in range(4):                          # as quatro peças já estão no quadro 0; só assentam (escala 1,05 → 1)
        ks = eio((t + 0.12 - 0.04 * i) / 0.3)
        gx, gy = GRID[i]; rx, ry = ROW[i]; w = GW + (RW - GW) * km; x = gx + (rx - gx) * km; y = gy + (ry - gy) * km
        sc = 1.05 - 0.05 * ks; w2 = w * sc; x -= (w2 - w) / 2; y -= (w2 - w) * 0.7
        ladoA = i in (0, 1); dim = 0.55 if (focoB and ladoA and km < 1) else 0.0
        numon = t >= BEAT['NUM']
        if i in (0, 3): c = card_img('A' if i == 0 else 'B', w2, dim)
        elif i == 1: c = tile_num(w2, w2 * GH / GW, str(v('nA')) if numon else '', UNID, str(D.get('ctxA', f"{v('qA')} do meta")), WHITE, dim, D.get('rotulo_A', 'MAIS JOGADO'))
        else: c = tile_num(w2, w2 * GH / GW, str(v('iB')) if numon else '', IND, f"em {v('dB')} {DEN}", PH, 0, D.get('rotulo_B', 'MAIOR ' + IND))
        im.alpha_composite(c, (int(x), int(y)))
        if km < 0.3 and ((not focoB and ladoA and t >= BEAT['SCAN'] + .5) or (focoB and not ladoA)):
            glow_box(im, (int(x), int(y), int(x + c.width), int(y + c.height)))
        if i == 0 and BEAT['SCAN'] <= t < BEAT['SCAN'] + .5:
            sy = y + c.height * (t - BEAT['SCAN']) / .5; ImageDraw.Draw(im, 'RGBA').rectangle((x, sy - 4, x + c.width, sy + 4), fill=PH + (200,))
    d = ImageDraw.Draw(im, 'RGBA')
    if t >= BEAT['Q'] and km < 0.6:
        q1, q2 = 'O MAIS JOGADO É', 'O QUE MAIS VENCE?'; f = F(INTB, 68); a = int(255 * (1 - km / 0.6)); n = int((t - BEAT['Q']) * 60)
        d.text((W / 2, 262), q1[:n], font=f, fill=WHITE + (a,), anchor='mm'); d.text((W / 2, 337), q2[:max(0, n - len(q1))], font=f, fill=PH + (a,), anchor='mm')
    marca(d); out = im.convert('RGB')
    if t >= BEAT['DIVE']:
        z = 1 + 9 * ease((t - BEAT['DIVE']) / (BEAT['POP'] - BEAT['DIVE']))
        cw, ch = W / z, H / z; x0 = min(max(SCX - cw / 2, 0), W - cw); y0 = min(max(SCY - ch / 2, 0), H - ch)
        out = out.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return out

# ---------- dentro: três painéis, cada um com a sua grandeza e a sua unidade ----------
def titulo(d, t, t0, s1, s2):
    d.text((80, 250), typed(s1, t0, t, 50), font=F(MONOB, 56), fill=PH)
    d.text((80, 322), typed(s2, t0 + .2, t, 60), font=fit(d, s2, COND, 38, 860), fill=EM)
    d.line((80, 376, 940, 376), fill=(16, 185, 129, 110), width=2)
def tracejado(d, box, col=GREY):
    x0, y0, x1, y1 = box
    for x in range(int(x0), int(x1), 26): d.line((x, y0, min(x + 13, x1), y0), fill=col, width=3); d.line((x, y1, min(x + 13, x1), y1), fill=col, width=3)
    for y in range(int(y0), int(y1), 26): d.line((x0, y, x0, min(y + 13, y1)), fill=col, width=3); d.line((x1, y, x1, min(y + 13, y1)), fill=col, width=3)
def scene_pop(t):
    im, d = term_base(t); im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    titulo(d, t, BEAT['POP'] - .1, '> POPULARIDADE', f"{UNID.lower()} registados no portal · {v('per')}")
    top = D.get('pop_top') or [[f'[comandante {i + 1}]', None] for i in range(5)]
    nomes = [r[0] for r in top]
    if D.get('B') and D['B'] not in nomes: top = top + [['…', None], [D['B'], int(str(D.get('nB', '0')).replace('.', '') or 0)]]
    mx = max([r[1] for r in top if r[1]] or [1]); y = 640; passo = 110 if len(top) <= 5 else 96
    for j, (nome, n) in enumerate(top):
        rowA = (D.get('A') == nome) or (j == 0 and not D.get('A')); rowB = D.get('B') == nome; row2 = D.get('pop_hl2') == nome and t >= BEAT.get('POP_2', 99)
        col = PH if (rowA and t >= BEAT['POP_A']) else (AMBER if (rowB and t >= BEAT['POP_B']) else (WHITE if row2 else (90, 130, 140)))
        if nome == '…': d.text((80, y - 6), '…', font=F(MONOB, 40), fill=GREY); y += 40; continue
        d.text((80, y), nome, font=fit(d, nome, MONOB, 38, 600), fill=WHITE if (rowA or rowB) else (190, 205, 210))
        yb = y + 48; k = eio((t - BEAT['POP_BAR'] - 0.08 * j) / 0.6)
        if n is None: tracejado(d, (80, yb, 680, yb + 34)); d.text((935, yb + 17), '[n]', font=F(MONOB, 40), fill=GREY, anchor='rm')
        elif k > 0:
            d.rectangle((80, yb, 80 + 600 * n / mx * k, yb + 34), fill=col + (255,))
            d.text((935, yb + 17), f'{n:,}'.replace(',', '.'), font=F(MONOB, 42), fill=WHITE, anchor='rm')
        y += passo
    d.text((80, y + 6), f'escala: número de {UNID.lower()} (0 à esquerda)', font=F(COND, 34), fill=GREY)
    for lado, t0, x in (('A', BEAT['POP_A'], 760), ('B', BEAT['POP_B'], 760)):
        if t >= t0 and (lado == 'A') == (t < BEAT['POP_B']):
            k = eio((t - t0) / .3); c = card_img(lado, 170); im.alpha_composite(c, (int(x + 40 * (1 - k)), 392)); d = ImageDraw.Draw(im, 'RGBA')
    fontes(d, [FONTE, f"extraído em {v('extraido')} · {UNID.lower()} ≠ jogadores ≠ partidas"])
    hud(d); marca(d); return term_finish(im.convert('RGB'))
COLX = {'A': 300, 'B': 720}; BASE, ALT = 1150, 440
def scene_perf(t):
    im, d = term_base(t); im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    titulo(d, t, BEAT['PERF'] - .1, '> DESEMPENHO', f"{IND.lower()} · {v('universo', 'só os 20 com mais partidas')}")
    top = BASE - ALT
    for p in (0, 50, 100):                       # eixo 0–100 %, linha de 50 % tracejada
        y = BASE - ALT * p / 100
        if p == 50:
            for x in range(110, 920, 24): d.line((x, y, x + 12, y), fill=GREY, width=2)
        else: d.line((110, y, 920, y), fill=(60, 80, 90), width=2)
        d.text((100, y), f'{p}%', font=F(MONOB, 34), fill=GREY, anchor='rm')
    lider = 'A' if (frac('iA_v') or 0) >= (frac('iB_v') or 1) else 'B'    # o verde vai para quem tem o valor mais alto
    for lado, t0 in (('A', BEAT['PERF_A']), ('B', BEAT['PERF_B'])):
        col = PH if lado == lider else (110, 150, 160)
        if t < t0: continue
        cx = COLX[lado]; c = card_img(lado, 160); im.alpha_composite(c, (int(cx - 80), 400)); d = ImageDraw.Draw(im, 'RGBA')
        val = frac(f'i{lado}_v'); k = eio((t - t0) / .6)
        if val is None: tracejado(d, (cx - 110, top, cx + 110, BASE))
        else: d.rectangle((cx - 110, BASE - ALT * val * k, cx + 110, BASE), fill=col + (255,))
        yv = BASE - ALT * (val or 1) * k - 60 if val is not None else top - 60
        d.text((cx, max(yv, 668)), str(v(f'i{lado}')), font=F(INTB, 72), fill=col if val is not None else GREY, anchor='mm')
        nm = str(D.get('curto' + lado) or v(lado)); d.text((cx, BASE + 40), nm, font=fit(d, nm, MONOB, 42, 380), fill=WHITE, anchor='mm')
        if t >= BEAT['PERF_DEN']:
            s = f"em {v('d' + lado)} {DEN}"; kd = eio((t - BEAT['PERF_DEN']) / .25)
            d.rounded_rectangle((cx - 190, BASE + 75, cx + 190, BASE + 135), 12, outline=AMBER, width=3)
            d.text((cx, BASE + 105), s, font=fit(d, s, MONOB, int(40 + 8 * (1 - kd)), 380), fill=AMBER, anchor='mm')
    fontes(d, [FONTE, D.get('fonte_perf', f"{IND.lower()} tal como publicado no portal · extraído em {v('extraido')}")])
    hud(d); marca(d); return term_finish(im.convert('RGB'))
def scene_dif(t):
    im, d = term_base(t, 18); im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 540, 1020, 1250), 22, fill=(5, 10, 16, 228))     # painel legível por cima da chuva
    titulo(d, t, BEAT['DIF'], '> A DIFERENÇA É REAL?', D.get('dif_titulo', f"{v('B')} − {v('A')}, em pontos de {IND.lower()}"))
    lo, hi, dv = D.get('dif_lo'), D.get('dif_hi'), D.get('dif_v')
    R = 0.5 if dv is None else min(0.5, max(0.2, math.ceil(max(abs(lo), abs(hi)) * 10 + 0.5) / 10))   # escala simétrica, nunca < ±20 pp
    X0, X1, Y = 140, 920, 720; xz = (X0 + X1) / 2; sx = lambda val: xz + (X1 - xz) * val / R
    d.line((X0, Y, X1, Y), fill=(80, 100, 110), width=3)
    for p in (-R, -R / 2, 0, R / 2, R):
        d.line((sx(p), Y - 14, sx(p), Y + 14), fill=GREY, width=2); d.text((sx(p), Y + 50), f'{p * 100:+.0f}'.replace('+0', '0'), font=F(MONOB, 34), fill=GREY, anchor='mm')
    d.line((xz, Y - 120, xz, Y + 20), fill=WHITE, width=4); d.text((xz, Y - 150), 'SEM DIFERENÇA', font=F(MONOB, 32), fill=WHITE, anchor='mm')
    if dv is None:
        if t >= BEAT['DIF_PT']: tracejado(d, (xz - 200, Y - 40, xz + 200, Y + 40)); d.text((xz, Y + 120), '[diferença e margem]', font=F(MONOB, 40), fill=GREY, anchor='mm')
    else:
        if t >= BEAT['DIF_IC']:
            k = eio((t - BEAT['DIF_IC']) / .8); a0, a1 = sx(dv + (lo - dv) * k), sx(dv + (hi - dv) * k)
            d.rectangle((a0, Y - 30, a1, Y + 30), fill=(16, 185, 129, 120), outline=EM, width=3)
        if t >= BEAT['DIF_PT']:
            d.ellipse((sx(dv) - 20, Y - 20, sx(dv) + 20, Y + 20), fill=WHITE); d.text((sx(dv) + 70, Y - 70), str(v('dif')), font=F(INTB, 64), fill=WHITE, anchor='mm')
    d.text((80, 880), 'ponto = diferença · faixa = margem de 95 %', font=F(COND, 38), fill=(170, 190, 195))
    if t >= BEAT['DIF_VER']:
        k = eio((t - BEAT['DIF_VER']) / .2); col = PH if VER_OK else AMBER; f = fit(d, VEREDITO, INTB, int(66 * (1.2 - .2 * k)), 880)
        wd = d.textlength(VEREDITO, font=f) + 70
        d.rounded_rectangle((W / 2 - wd / 2, 960, W / 2 + wd / 2, 1090), 18, outline=col, width=5, fill=(8, 20, 16, 240)); d.text((W / 2, 1025), VEREDITO, font=f, fill=col, anchor='mm')
    if t >= BEAT['DIF_NOTA']:
        for i, s in enumerate(D.get('nota', ('aproximado: jogos entre os dois contam', 'nos dois lados da conta'))):
            d.text((W / 2, 1170 + i * 50), s, font=F(MONOB, 36), fill=AMBER, anchor='mm')
    fontes(d, [FONTE, 'margem: intervalo de Newcombe a 95 % · cálculo do BINDER'])
    hud(d); marca(d); return term_finish(im.convert('RGB'))
def scene_ask(t):
    im, d = term_base(t, 14); im = im.convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    k = eio((t - BEAT['ASK']) / .35)
    for lado, x in (('A', 90), ('B', 530)):
        c = card_img(lado, 400, 0.0); im.alpha_composite(c, (int(x + (1 - k) * (-60 if lado == 'A' else 60)), 560))
    d = ImageDraw.Draw(im, 'RGBA'); d.text((510, 840), '×', font=F(INTB, 100), fill=PH, anchor='mm')
    q = str(v('pergunta', '[pergunta ligada à descoberta]')).upper(); f = F(INTB, 60); linhas = wrapw(d, q, f, 860)[:3]
    for i, s in enumerate(linhas): d.text((W / 2, 280 + i * 76), s, font=f, fill=WHITE if i < len(linhas) - 1 else PH, anchor='mm')
    for lado, x in (('A', 290), ('B', 730)):
        s = f"{v('i' + lado)} · {v('n' + lado)} {UNID.lower()}"; d.text((x, 1215), s, font=fit(d, s, MONOB, 38, 390), fill=(190, 205, 210), anchor='mm')
    hud(d); marca(d); return term_finish(im.convert('RGB'))
def wrapw(d, s, font, maxw):
    out, cur = [], ''
    for w_ in s.split():
        tt = (cur + ' ' + w_).strip()
        if d.textlength(tt, font=font) <= maxw: cur = tt
        else: out.append(cur); cur = w_
    if cur: out.append(cur)
    return out

# ---------- fora: TUBO, só duas vezes e com funções diferentes ----------
INCERTO = CEN in ('dentro_margem', 'A_melhor_margem')
EXPR_LEIT = 'desconfiado' if INCERTO else 'confiante'
def fora(t):
    if t < BEAT['DIF']:                          # leitura: sai do terminal (zoom-out) e escreve a regra no ecrã
        z = 1 + 0.6 * (1 - eio((t - BEAT['LEIT']) / .6))
        tela = [('ESCOLHE', 48, WHITE), ('≠ GANHA', 48, PH)] if t >= BEAT['LEIT2'] else None
        im = tubo_frame(t, 'analitico' if t < BEAT['LEIT2'] else EXPR_LEIT, zoom=z, tela=tela)
    else:                                        # fecho: assinatura; muda de expressão no «Humanos»
        im = tubo_frame(t, 'analitico' if t < BEAT['CLOSE2'] else ('desconfiado' if INCERTO else 'confiante'),
                        zoom=1 + 0.06 * ease((t - BEAT['CLOSE']) / 3))
    d = ImageDraw.Draw(im, 'RGBA'); marca(d); return im

def frame(t):
    if t < BEAT['POP']: im = hook(t)
    elif t < BEAT['PERF']: im = scene_pop(t)
    elif t < BEAT['LEIT']: im = scene_perf(t)
    elif t < BEAT['DIF']: im = fora(t)
    elif t < BEAT['ASK']: im = scene_dif(t)
    elif t < BEAT['CLOSE']: im = scene_ask(t)
    else: im = fora(t)
    if t >= BEAT['RISE']: im = subs(im.convert('RGBA'), t, 1490).convert('RGB')
    return im


# ---------- v3 (19/11, 17h30): hierarquia da referência do fundador — legenda grande no topo, carta grande ao centro,
# número em caixa por baixo, troca de carta com rotação 3D, provas reais do portal, selo de fonte sempre visível ----------
CARD['L'] = None
if D.get('carta_L') and os.path.exists(HERE + D['carta_L']):
    _c = Image.open(HERE + D['carta_L']).convert('RGB'); _m = Image.new('L', _c.size, 0)
    ImageDraw.Draw(_m).rounded_rectangle((0, 0, _c.size[0] - 1, _c.size[1] - 1), 24, fill=255); _c = _c.convert('RGBA'); _c.putalpha(_m); CARD['L'] = _c
def _prova(n):
    p = HERE + 'capturas/' + n
    return Image.open(p).convert('RGB') if os.path.exists(p) else None
LOGO, MATRIZ, TOP5 = _prova('recorte_cabecalho_portal.png'), _prova('recorte_matriz.png'), _prova('recorte_galeria_top5.png')
TL = D.get('legendas') or D.get('voz_tempos') or []   # MC-EP12: legendas mais finas que as frases (âncoras continuam nas frases)
if D.get('legendas_partes'):                                 # MC-ESP05: cada frase em pedaços curtos, com o tempo repartido pelo que a voz diz: [[[texto, letras faladas], ...], ...]
    TL = []
    for (_a, _b, _s), _ps in zip(D.get('voz_tempos') or [], D['legendas_partes']):
        _tot = sum(q[1] for q in _ps); _x = _a
        for _q in _ps: _y = _x + (_b - _a) * _q[1] / _tot; TL.append([_x, _y, _q[0]]); _x = _y

def fundo(t):
    im, d = term_base(t, 22); return im.convert('RGBA')
def selo_fonte(im, a=255):
    d = ImageDraw.Draw(im, 'RGBA'); y = 1462
    d.rounded_rectangle((80, y, 940, y + 64), 14, fill=(8, 16, 20, int(235 * a / 255)), outline=(200, 40, 40, a), width=3)
    if LOGO:
        lg = LOGO.resize((int(LOGO.width * 54 / LOGO.height), 54), Image.LANCZOS); im.paste(lg, (90, y + 5)); x0 = 90 + lg.width + 14
    else: x0 = 100
    s = D.get('selo_fonte', 'FONTE: [fonte · @conta]'); ImageDraw.Draw(im, 'RGBA').text((x0, y + 32), s, font=fit(d, s, CONDB if os.path.exists(CONDB) else COND, 32, 930 - x0), fill=(235, 240, 242, a), anchor='lm')
CONDB = '/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'
def legenda_topo(im, txt, t0, t, verde=()):
    """Legenda da narração no topo (estilo da referência): Inter Black, caixa escura, números a verde."""
    if not txt: return 236
    d = ImageDraw.Draw(im, 'RGBA'); f = F(INTB, 62); linhas = wrapw(d, txt, f, 860)[:3]
    if len(linhas) == 3: f = F(INTB, 54); linhas = wrapw(d, txt, f, 860)[:3]
    k = eio((t - t0) / 0.18); lh = f.size * 1.12; h = lh * len(linhas) + 40; y0 = 236 + 10 * (1 - k)
    wmax = max(d.textlength(l, font=f) for l in linhas)
    d.rounded_rectangle((540 - wmax / 2 - 30, y0, 540 + wmax / 2 + 30, y0 + h), 18, fill=(5, 10, 16, int(225 * k)))
    for i, l in enumerate(linhas):
        x = 540 - d.textlength(l, font=f) / 2; y = y0 + 20 + i * lh
        for w_ in l.split(' '):
            col = PH if (any(ch.isdigit() for ch in w_) and not D.get('legenda_neutra')) or w_.strip('?:,.') in verde else WHITE   # legenda_neutra (MC-ESP05): verde só para acerto
            d.text((x + 3, y + 3), w_, font=f, fill=(0, 0, 0, int(160 * k))); d.text((x, y), w_, font=f, fill=col + (int(255 * k),))
            x += d.textlength(w_ + ' ', font=f)
    return y0 + h
def fala(t):
    if D.get('legendas_partes'):                             # pedaços contíguos: vale o último que já começou
        z = [r for r in TL if r[0] - 0.05 <= t < r[1] + 0.25]; return (z[-1][0], z[-1][2]) if z else None
    for a, b, s in TL:
        if a - 0.05 <= t < b + 0.25: return a, s
    return None
def carta_flip(im, lado_ant, lado, t0, t, w, cx, cy, dur=0.32):
    """Troca de carta com rotação 3D no eixo Y (referência): a antiga roda até 90°, a nova entra de −90° a 0°."""
    k = (t - t0) / dur
    if lado_ant is None or k >= 1: _carta_rot(im, lado, 0.0, w, cx, cy); return
    if k < 0.5: _carta_rot(im, lado_ant, ease(k * 2) * 90, w, cx, cy)
    else: _carta_rot(im, lado, -90 + ease((k - .5) * 2) * 90, w, cx, cy)
def _carta_rot(im, lado, ang, w, cx, cy):
    c = card_img(lado, w); h = c.height; a = math.radians(ang)
    ww = max(2, int(w * math.cos(a))); persp = 0.12 * math.sin(a)        # o lado que se afasta encolhe
    src = c.resize((ww, h), Image.LANCZOS)
    hl, hr = h * (1 - max(0, persp)), h * (1 + min(0, persp))
    out = Image.new('RGBA', (ww, h), (0, 0, 0, 0)); d = (h - hl) / 2, (h - hr) / 2
    coeffs = _persp([(0, d[0]), (ww, d[1]), (ww, h - d[1]), (0, h - d[0])], [(0, 0), (ww, 0), (ww, h), (0, h)])
    out = src.transform((ww, h), Image.PERSPECTIVE, coeffs, Image.BICUBIC)
    sh = Image.new('RGBA', (ww + 60, h + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 40, ww + 30, h + 40), 24, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(18)); im.alpha_composite(sh, (int(cx - ww / 2 - 30), int(cy - h / 2 - 30)))
    im.alpha_composite(out, (int(cx - ww / 2), int(cy - h / 2)))
def _persp(pa, pb):
    A = []
    for (x, y), (X, Y) in zip(pa, pb):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y])
    B = np.array(pb).reshape(8); r = np.linalg.solve(np.array(A, float), B); return tuple(r)
def caixa_num(im, big, sub, t0, t, y, col=PH, rot=''):
    d = ImageDraw.Draw(im, 'RGBA'); k = eio((t - t0) / 0.22)
    fb = F(INTB, int(118 * (1.15 - .15 * k))); wb = d.textlength(big, font=fb); fs = F(MONOB, 40); ws_ = d.textlength(sub, font=fs)
    w = max(wb, ws_) + 80; x0 = 540 - w / 2
    d.rounded_rectangle((x0, y, x0 + w, y + 190), 22, fill=(5, 12, 14, 240), outline=col, width=5)
    d.text((540, y + 72), big, font=fb, fill=col, anchor='mm'); d.text((540, y + 152), sub, font=fs, fill=WHITE, anchor='mm')
    if rot:
        fr = F(INTB, 54); wr = d.textlength(rot, font=fr) + 40
        d.rounded_rectangle((x0 + w - wr / 2 - 10, y - 40, x0 + w + wr / 2 - 10, y + 30), 16, fill=col)
        d.text((x0 + w - 10, y - 5), rot, font=fr, fill=BG, anchor='mm')
def prova(im, img, t0, t, y, label, w=900):
    if img is None or t < t0: return
    k = eio((t - t0) / 0.35); s = img.resize((w, int(img.height * w / img.width)), Image.LANCZOS); s = s.crop((0, 0, w, min(s.height, 350)))
    yy = int(y + 120 * (1 - k)); x = (W - w) // 2; d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((x - 10, yy - 54, x + w + 10, yy + s.height + 10), 16, fill=(240, 240, 240, int(255 * k)))
    d.text((x + 6, yy - 28), label, font=F(MONOB, 30), fill=(30, 30, 30, int(255 * k)), anchor='lm')
    im.paste(s, (x, yy))

SEQ = D.get('seq', [])   # [[t, plano, args...]] — ver dados/episodio.json
def plano_em(t):
    cur = None
    for i, p in enumerate(SEQ):
        if t >= p[0]: cur = i
    return cur

def cena_gancho(t):
    im = fundo(t); d = ImageDraw.Draw(im, 'RGBA')
    k = [eio((t + 0.15 - 0.05 * i) / 0.25) for i in range(3)]
    for i, (lado, x) in enumerate((('A', 70), ('B', 540))):
        c = card_img(lado, 470 * (1.04 - .04 * k[i])); im.alpha_composite(c, (int(x + (470 - c.width) / 2), 452))
        if t >= (0.5 if lado == 'A' else 1.6):
            glow_box(im, (int(x), 452, int(x + 470), 452 + c.height))
    if MATRIZ is not None:
        s = MATRIZ.resize((900, int(MATRIZ.height * 900 / MATRIZ.width)), Image.LANCZOS); y = 1130
        d.rounded_rectangle((80, y - 10, 1000, y + 330), 16, fill=(240, 240, 240, 255)); im.paste(s.crop((0, 0, 900, 320)), (90, y))
        if t >= 1.8: glow_box(im, (80, y - 10, 1000, y + 330), col=(220, 50, 50), r=16)
    legenda_topo(im, D.get('pergunta_gancho', '[PERGUNTA DO GANCHO]'), 0.0, max(t, .3))
    selo_fonte(im); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')

def cena_carta(t, i):
    p = SEQ[i]; lado, big, sub, rot = p[2], p[3], p[4], p[5] if len(p) > 5 else ''
    prev = SEQ[i - 1][2] if i > 0 and SEQ[i - 1][1] == 'carta' else ('A' if i > 0 else None)
    extra = p[6] if len(p) > 6 else None                      # prova a meio do plano: [t, 'top5'|'matriz', rótulo]
    im = fundo(t); com_prova = extra and t >= extra[0]
    kp = eio((t - extra[0]) / .35) if com_prova else 0
    w = 560 - 150 * kp; cy = 448 + w * 1.396 / 2           # carta inteira, sempre acima da caixa ou da prova
    carta_flip(im, prev, lado, p[0], t, w, 540, cy)
    if not com_prova:
        if t >= p[0] + 0.3: caixa_num(im, big, f'{sub} · {rot}' if rot else sub, p[0] + .3, t, 1250)
    else: prova(im, {'top5': TOP5, 'matriz': MATRIZ}[extra[1]], extra[0], t, 1092, extra[2])
    f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    selo_fonte(im); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')

def cena_duas(t, i):
    p = SEQ[i]; im = fundo(t); k = eio((t - p[0]) / .35); d = ImageDraw.Draw(im, 'RGBA')
    for lado, x, s1, s2 in (('A', 80, D['iA'], D['dA'] + ' partidas'), ('B', 545, D['iB'], D['dB'] + ' partidas')):
        c = card_img(lado, 455); im.alpha_composite(c, (int(x + (1 - k) * (-80 if lado == 'A' else 80)), 470))
        d = ImageDraw.Draw(im, 'RGBA'); cx = x + 227
        d.rounded_rectangle((cx - 210, 1120, cx + 210, 1300), 18, fill=(5, 12, 14, 240), outline=PH if lado == 'A' else (110, 150, 160), width=4)
        d.text((cx, 1180), s1, font=F(INTB, 84), fill=PH if lado == 'A' else WHITE, anchor='mm')
        d.text((cx, 1260), s2, font=fit(d, s2, MONOB, 40, 390), fill=AMBER if t >= p[0] + 1.2 else WHITE, anchor='mm')
    if len(p) > 2 and t >= p[2]:
        s = D.get('definicao', ''); d.rounded_rectangle((110, 1330, 970, 1392), 12, fill=(5, 10, 16, 230)); d.text((540, 1360), s, font=fit(d, s, COND, 36, 860), fill=(190, 205, 210), anchor='mm')
    f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    selo_fonte(im); marca(d); return im.convert('RGB')

def cena_dif(t, i):
    im = scene_dif(t).convert('RGBA'); d = ImageDraw.Draw(im, 'RGBA')
    d.rectangle((0, 220, W, 400), fill=BG + (255,))                 # o título do painel dá lugar à legenda
    f = fala(t); legenda_topo(im, f[1] if f else 'A DIFERENÇA É REAL?', f[0] if f else SEQ[i][0], t)
    d = ImageDraw.Draw(im, 'RGBA'); d.rectangle((0, 1420, W, 1560), fill=BG + (255,)); selo_fonte(im)
    return im.convert('RGB')

def cena_pergunta(t, i):
    p = SEQ[i]; im = fundo(t); k = eio((t - p[0]) / .35)
    for lado, x in (('A', 80), ('B', 545)):
        c = card_img(lado, 455); ang = (1 - k) * (6 if lado == 'A' else -6)
        c2 = c.rotate(ang, expand=True, resample=Image.BICUBIC); im.alpha_composite(c2, (int(x + (1 - k) * (-100 if lado == 'A' else 100)), 520))
    d = ImageDraw.Draw(im, 'RGBA'); d.text((540, 840), '×', font=F(INTB, 120), fill=PH, anchor='mm')
    for lado, x in (('A', 307), ('B', 772)):
        s = (D.get('pergunta_rotulos') or {}).get(lado) or f"{D['i' + lado]} · {D['n' + lado]} decks"; d.text((x, 1235), s, font=fit(d, s, MONOB, 40, 420), fill=WHITE, anchor='mm')
    f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    selo_fonte(im); marca(d); return im.convert('RGB')

def cena_tubo(t, i):
    p = SEQ[i]; expr, tela_t = p[2], (p[3] if len(p) > 3 else None)
    z = 1 + 0.25 * (1 - eio((t - p[0]) / .5)) + 0.04 * ease((t - p[0]) / 3)
    tela = [('ESCOLHE', 48, WHITE), ('≠ GANHA', 48, PH)] if (tela_t and t >= tela_t) else None
    e2 = p[4] if (len(p) > 4 and tela_t and t >= tela_t) else expr
    im = tubo_frame(t, e2, zoom=z, tela=tela).convert('RGBA')
    f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')

CENAS = dict(gancho=lambda t, i: cena_gancho(t), carta=cena_carta, duas=cena_duas, dif=cena_dif, pergunta=cena_pergunta, tubo=cena_tubo)
def frame(t):
    i = plano_em(t); return CENAS[SEQ[i][1]](t, i)

# ---------- v4 (19/11, 17h30): chuva estilo Matrix visível no fundo, TUBO a falar depois das cartas,
# carta entra no ecrã do TUBO e o vídeo mergulha (como nos episódios antigos) ----------
mcols = [dict(x=x, y=rng.uniform(-H, H), v=rng.uniform(160, 360), n=int(rng.integers(14, 30))) for x in range(10, W, 26)]
def term_base(t, alpha=30):
    """Fundo do terminal com chuva de código verde a descer (estilo Matrix): cabeça clara, cauda a desvanecer."""
    im = TERM_BG.copy(); d = ImageDraw.Draw(im); fs = F(MONOB, 26)
    for c in mcols:
        yh = (c['y'] + t * c['v']) % (H + 600) - 300
        for k in range(c['n']):
            y = yh - k * 30
            if -30 < y < H:
                ch = GLY[int(t * 9 + k * 5 + c['x'] * 0.37) % len(GLY)] if k else GLY[int(t * 20 + c['x']) % len(GLY)]
                col = (170, 255, 190) if k == 0 else PH
                a = 235 if k == 0 else int(150 * (1 - k / c['n']) + 20)
                d.text((c['x'], y), ch, font=fs, fill=mix_bg(col, a))
    if EGG and EGG['t0'] <= t < EGG['t1']:
        for k, ch in enumerate(EGG['txt']): d.text((mcols[20]['x'], 1250 + k * 30), ch, font=fs, fill=mix_bg(PH, 160))
    return im, ImageDraw.Draw(im, 'RGBA')
ENV = None
def _led(im, t):
    if ENV is None: return
    fi = int(t * FPS); a = min(1, float(ENV[fi])) if fi < len(ENV) else 0
    if D.get('tubo') == 'v2':                                         # TUBO v2 (10/12/2026): o LED acende e apaga com a fala (sílabas)
        dim, hi = (25, 70, 50), (190, 255, 220); c = tuple(int(dim[j] + (hi[j] - dim[j]) * a) for j in range(3))
        g = Image.new('RGBA', (160, 160), (0, 0, 0, 0)); rr = 12 + 26 * a
        ImageDraw.Draw(g).ellipse((80 - rr, 80 - rr, 80 + rr, 80 + rr), fill=(30, 230, 140, int(255 * a)))
        g = g.filter(ImageFilter.GaussianBlur(12)); im.paste(g, (LED[0] - 80, LED[1] - 80), g)
        ImageDraw.Draw(im).ellipse((LED[0] - 7, LED[1] - 7, LED[0] + 7, LED[1] + 7), fill=c); return
    if a < 0.04: return
    g = Image.new('RGBA', (120, 120), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((40, 40, 80, 80), fill=(16, 185, 129, int(220 * a)))
    g = g.filter(ImageFilter.GaussianBlur(14)); im.paste(g, (LED[0] - 60, LED[1] - 60), g)
    ImageDraw.Draw(im).ellipse((LED[0] - 7, LED[1] - 7, LED[0] + 7, LED[1] + 7), fill=(140, 255, 200))
def tubo_falando(t, expr, zoom=1.0, tela=None):
    im = tubo_frame(t, expr, tela=tela); _led(im, t)
    if abs(zoom - 1) > 1e-3:
        cw, ch = W / zoom, H / zoom; x0 = min(max(SCX - cw / 2, 0), W - cw); y0 = min(max(SCY - ch / 2, 0), H - ch)
        im = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return im.convert('RGBA')

def cena_tubo_abertura(t, i):
    """Depois das cartas, o TUBO aparece a falar; as cartas saem da posição do gancho (sem salto); a carta-herói voa
    para o ecrã do TUBO com rasto e acende ao entrar; mergulho."""
    p = SEQ[i]; t0 = p[0]; t_voo, t_mergulho, t_fim = p[2], p[3], SEQ[i + 1][0]
    im = tubo_falando(t, 'confiante')
    k = eio((t - t0) / .45)
    grade = SEQ[i - 1][1] == 'gancho_grade' if i > 0 else False
    if grade:
        pos = {'A': [GRADE_POS['A'], (80, 560, 220)], 'B': [GRADE_POS['B'], (800, 600, 180)], 'C': [GRADE_POS['C'], (860, 1500, 120)]}
        if t < t0 + .45:                                              # o número e a pergunta saem a desvanecer
            kf = 1 - k; tl = tile_num(370, 420, D['grade'].get('numero', ''), D['grade'].get('unidade', ''), D['grade'].get('contexto', ''), PH, 0, D['grade'].get('rotulo', ''))
            a = tl.getchannel('A').point(lambda v: int(v * kf)); tl.putalpha(a); im.alpha_composite(tl, (650, int(440 - 80 * k)))
    elif i > 0 and SEQ[i - 1][1] == 'heroi':                         # MC-PAU03 (10/12/2026): a carta gigante encolhe para o lado do TUBO e voa para o ecrã
        hx, hy, hw = D.get('aposta', {}).get('heroi', (150, 420, 780)); pos = {'A': [(hx, hy, hw), (800, 610, 250)]}
    elif i > 0 and SEQ[i - 1][1] == 'mosaico':                       # MC-EP09 v3: as duas cartas do campeão saem do mosaico
        pos = {'A': [(85, 560, 430), (80, 560, 220)], 'C': [(565, 560, 430), (820, 600, 180)]}
    else:
        pos = {'A': [(70, 452, 470), (80, 560, 200)], 'B': [(540, 452, 470), (800, 560, 200)]}
    for lado in [l for l in ('C', 'B', 'A') if l in pos]:
        (x0, y0, w0), (x1, y1, w1) = pos[lado]; x, y, w = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, w0 + (w1 - w0) * k
        esc = 0.0 if lado == 'A' else 0.45
        if lado != 'A' and t >= t_voo:                                # as de apoio saem quando o herói voa
            kk = 1 - ease((t - t_voo) / .3)
            if kk <= 0: continue
            c = card_img(lado, w, esc); a = c.getchannel('A').point(lambda v, kk=kk: int(v * kk)); c = c.copy(); c.putalpha(a); im.alpha_composite(c, (int(x), int(y))); continue
        if lado == 'A' and t >= t_voo:                                # voa para o ecrã do TUBO, com rasto
            kv = ease((t - t_voo) / (t_mergulho - t_voo)); sw = SCR[2] - SCR[0] - 40
            def at(q): ww = w1 + (sw * .55 - w1) * q; return x1 + (SCX - ww / 2 - x1) * q, y1 + (SCY - ww * 0.7 - y1) * q, ww
            for g_, a_ in ((0.18, 50), (0.09, 95)):                    # rasto: duas cópias fantasma atrás
                if kv - g_ > 0:
                    gx, gy, gw = at(max(0, kv - g_)); gc = card_img('A', gw); al = gc.getchannel('A').point(lambda v, a_=a_: int(v * a_ / 255)); gc = gc.copy(); gc.putalpha(al)
                    im.alpha_composite(gc, (int(gx), int(gy)))
            x, y, w = at(kv)
        c = card_img(lado, w, esc); im.alpha_composite(c, (int(x), int(y)))
        if lado == 'A': glow_box(im, (int(x), int(y), int(x + c.width), int(y + c.height)))
    if t_mergulho - .12 <= t < t_mergulho + .1:                       # flash verde no ecrã quando a carta entra
        kf = 1 - abs(t - (t_mergulho - .01)) / .11; fl = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(fl).rectangle(SCR, fill=PH + (int(85 * max(0, kf)),)); _desfoque_local(im, fl, SCR, 18)
    if t < t_voo + 0.05:
        f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    out = im.convert('RGB')
    if t >= t_mergulho:                                               # mergulho no ecrã
        z = 1 + 9 * ease((t - t_mergulho) / (t_fim - t_mergulho))
        cw, ch = W / z, H / z; x0 = min(max(SCX - cw / 2, 0), W - cw); y0 = min(max(SCY - ch / 2, 0), H - ch)
        out = out.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return out

_cena_tubo_v3 = cena_tubo
def cena_tubo(t, i):
    """TUBO: entra a sair do ecrã (zoom-out do terminal) e fala com o LED a pulsar."""
    p = SEQ[i]; expr, tela_t = p[2], (p[3] if len(p) > 3 else None)
    k = (t - p[0]) / .5; z = 1 + 7 * (1 - eio(k)) if k < 1 else 1 + 0.04 * ease((t - p[0] - .5) / 3)
    if i > 0 and SEQ[i - 1][1] == 'tubo': z = 1 + 0.04 * ease((t - p[0]) / 3)
    tela = [('ESCOLHE', 48, WHITE), ('≠ GANHA', 48, PH)] if (tela_t and t >= tela_t) else None
    e2 = p[4] if (len(p) > 4 and tela_t and t >= tela_t) else expr
    im = tubo_falando(t, e2, zoom=z, tela=tela)
    f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)
    marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
CENAS['tubo'] = cena_tubo; CENAS['tubo_abertura'] = cena_tubo_abertura

_cena_carta_v3 = cena_carta
def cena_carta(t, i):
    """Primeira carta depois do mergulho: sai do ecrã do TUBO (cresce a partir do centro) em vez de rodar."""
    p = SEQ[i]
    if i > 0 and SEQ[i - 1][1] == 'tubo_abertura' and t < p[0] + 0.4:
        k = eio((t - p[0]) / .4); im = fundo(t); w = 160 + 400 * k; cy = 448 + 560 * 1.396 / 2
        c = card_img(p[2], w); im.alpha_composite(c, (int(540 - w / 2), int(cy - c.height / 2)))
        f = fala(t); legenda_topo(im, f[1] if f else '', f[0] if f else 0, t); selo_fonte(im)
        marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
    return _cena_carta_v3(t, i)
CENAS['carta'] = cena_carta

def frame(t):
    i = plano_em(t); p = SEQ[i]
    if p[1] not in ('tubo', 'tubo_abertura') and i > 0 and SEQ[i - 1][1] == 'tubo' and t < p[0] + 0.45:
        k = ease((t - p[0]) / .45); prev = SEQ[i - 1]                 # mergulho no ecrã antes de voltar aos dados
        im = tubo_falando(t, prev[4] if len(prev) > 4 else prev[2], zoom=1 + 9 * k)
        return im.convert('RGB')
    return CENAS[p[1]](t, i)

# ---------- cenas genéricas novas (MC-PAU02, 23/11/2026): grelha 2×2 com número, créditos de terceiros, barras,
# linha do tempo, previsão registada, pergunta com uma carta, fecho com créditos. Todo o texto vem do episodio.json ----------
def selo_txt(im, s, a=255):
    d = ImageDraw.Draw(im, 'RGBA'); y = 1462
    d.rounded_rectangle((80, y, 940, y + 64), 14, fill=(8, 16, 20, int(235 * a / 255)), outline=(200, 40, 40, a), width=3)
    d.text((100, y + 32), s, font=fit(d, s, CONDB if os.path.exists(CONDB) else COND, 32, 830), fill=(235, 240, 242, a), anchor='lm')
for _l in ('C',):
    if D.get('carta_' + _l) and os.path.exists(HERE + D['carta_' + _l]):
        _c = Image.open(HERE + D['carta_' + _l]).convert('RGB'); _m = Image.new('L', _c.size, 0)
        ImageDraw.Draw(_m).rounded_rectangle((0, 0, _c.size[0] - 1, _c.size[1] - 1), 24, fill=255); _c = _c.convert('RGBA'); _c.putalpha(_m); CARD[_l] = _c
TERC = {}
for _k, _f in (D.get('terceiros') or {}).items():                 # imagens que dependem de autorização (recortes circulares)
    if _f and os.path.exists(HERE + _f): TERC[_k] = Image.open(HERE + _f).convert('RGBA')
def circulo(im, key, cx, cy, diam, k=1.0, contorno=PH):
    if key not in TERC or k <= 0: return False
    dd = max(2, int(diam * (0.85 + 0.15 * k))); c = TERC[key].resize((dd, dd), Image.LANCZOS)
    a = c.getchannel('A').point(lambda x: int(x * min(1, k))); c.putalpha(a)
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((cx - dd / 2 - 6, cy - dd / 2 - 6, cx + dd / 2 + 6, cy + dd / 2 + 6), outline=contorno + (int(255 * min(1, k)),), width=8)
    _desfoque_local(im, g, (cx - dd / 2 - 10, cy - dd / 2 - 10, cx + dd / 2 + 10, cy + dd / 2 + 10), 10, com_original=True); im.alpha_composite(c, (int(cx - dd / 2), int(cy - dd / 2))); return True
def topo_fala(im, t):
    f = fala(t); return legenda_topo(im, f[1] if f else '', f[0] if f else 0, t)

GRADE_POS = {'A': (60, 440, 560), 'N': (650, 440, 370), 'B': (650, 900, 175), 'C': (845, 900, 175)}   # herói · número · apoio
def cena_gancho_grade(t, i):
    """Quadro 0 (modelo do MC-EP08B): carta-herói grande a acender; número ao lado; duas cartas de apoio pequenas e escurecidas."""
    im = fundo(t); g = D.get('grade', {}); h = lambda w: int(w * 1.396)
    # herói: entra no quadro 0 com «tum» (escala 1,12 → 1 em 0,25 s) e fica aceso
    x, y, w = GRADE_POS['A']; k = eio(t / .25); w2 = w * (1.12 - .12 * k); xx, yy = x - (w2 - w) / 2, y - (h(w2) - h(w)) / 2
    c = card_img('A', w2); im.alpha_composite(c, (int(xx), int(yy))); glow_box(im, (int(xx), int(yy), int(xx + c.width), int(yy + c.height)))
    if t < .12 and not g.get('sem_flash'):                            # flash do impacto (MC-EP11 v3: grade.sem_flash tira-o; SHOWRUNNER §4.1.1.3)
        fl = Image.new('RGBA', im.size, (255, 255, 255, int(90 * (1 - t / .12)))); im.alpha_composite(fl)
    d = ImageDraw.Draw(im, 'RGBA'); r = g.get('heroi', '')
    if r:
        f = fit(d, r, MONOB, 40, 540); wd = d.textlength(r, font=f) + 40
        d.rounded_rectangle((x + w / 2 - wd / 2, y + h(w) + 22, x + w / 2 + wd / 2, y + h(w) + 86), 12, fill=(8, 20, 16, 245), outline=PH, width=4)
        d.text((x + w / 2, y + h(w) + 54), r, font=f, fill=PH, anchor='mm')
    # número: aparece em BEAT['NUM'] com «pop»
    if t >= BEAT['NUM']:
        x, y, w = GRADE_POS['N']; kn = eio((t - BEAT['NUM']) / .22); hh = 420
        tl = tile_num(w, hh, g.get('numero', ''), g.get('unidade', ''), g.get('contexto', ''), PH, 0, g.get('rotulo', ''))
        tl = tl.resize((max(2, int(w * (0.85 + .15 * kn))), max(2, int(hh * (0.85 + .15 * kn)))))
        im.alpha_composite(tl, (int(x + (w - tl.width) / 2), int(y + (hh - tl.height) / 2)))
    # apoio: entram em BEAT['HLB'], já escurecidas (contexto, não protagonistas)
    for j, lado in enumerate(('B', 'C')):
        ka = eio((t - BEAT['HLB'] - .08 * j) / .25)
        if ka <= 0: continue
        x, y, w = GRADE_POS[lado]; c = card_img(lado, w, g.get('apoio_dim', 0.45)); a = c.getchannel('A').point(lambda v, ka=ka: int(v * ka)); c = c.copy(); c.putalpha(a)
        im.alpha_composite(c, (int(x), int(y + 30 * (1 - ka))))
    legenda_topo(im, D.get('pergunta_gancho', ''), 0.0, max(t, .3))
    selo_txt(im, D.get('selo_fonte', '')); credito_carta(im, g.get('creditos', [])); return im.convert('RGB')

def cena_creditos(t, i):
    """Cartão «quem fez»: duas imagens de terceiros em círculo, nomes e ficha do evento (D['creditos'])."""
    p = SEQ[i]; im = fundo(t); cr = D.get('creditos', {}); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 470, 1020, 1400), 26, fill=(5, 10, 16, 225), outline=(16, 185, 129, 120), width=3)
    s = cr.get('titulo', ''); d.text((540, 530), s, font=fit(d, s, MONOB, 44, 860), fill=EM, anchor='mm')
    for j, (key, cx) in enumerate(cr.get('pessoas', [])):
        pass
    for j, item in enumerate(cr.get('itens', [])):
        cx = 300 if j == 0 else 780; k = eio((t - p[0] - 0.15 * j) / 0.35)
        ok = circulo(im, item['img'], cx, 790, 330, k); d = ImageDraw.Draw(im, 'RGBA')
        if not ok:                                                   # sem autorização: só texto
            d.ellipse((cx - 165, 625, cx + 165, 955), outline=(60, 80, 90), width=4)
        d.text((cx, 1010), item['nome'], font=fit(d, item['nome'], INTB, 50, 420), fill=WHITE + (int(255 * k),), anchor='mm')
        if item.get('sub'): d.text((cx, 1062), item['sub'], font=fit(d, item['sub'], MONO, 32, 420), fill=(170, 190, 195, int(255 * k)), anchor='mm')
    d.text((540, 790), '×', font=F(INTB, 90), fill=PH, anchor='mm')
    ke = eio((t - (p[2] if len(p) > 2 else p[0] + 0.5)) / 0.3)
    if ke > 0:                                                       # camada própria: em RGBA o ImageDraw não mistura alfa
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for j, s in enumerate(cr.get('evento', [])):
            dl.text((540, 1180 + j * 64), s, font=fit(dl, s, MONOB if j == 0 else COND, 46 if j == 0 else 38, 880), fill=tuple((PH if j == 0 else WHITE)[:3]) + (int(255 * ke),), anchor='mm')
        im.alpha_composite(lay)
    topo_fala(im, t); selo_txt(im, cr.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def cena_barras(t, i):
    """Barras de representação de um evento (D['barras']): linhas destacadas a verde; carimbo opcional (p[2] = tempo)."""
    p = SEQ[i]; im = fundo(t); b = D.get('barras', {}); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 440, 1020, 1430), 26, fill=(5, 10, 16, 228))
    d.text((90, 490), b.get('titulo', ''), font=fit(d, b.get('titulo', ''), MONOB, 40, 700), fill=EM, anchor='lm')
    for j, key in enumerate(b.get('cantos', [])): circulo(im, key, 870 + j * 92, 490, 80, 1.0, contorno=EM)
    d = ImageDraw.Draw(im, 'RGBA'); rows = b.get('linhas', []); mx = max(r[1] for r in rows); y = 580
    for j, (nome, n) in enumerate(rows):
        k = eio((t - p[0] - 0.08 * j) / 0.5); hl = any(x in nome for x in b.get('destaque', []))
        col = PH if hl else (90, 130, 140)
        d.text((90, y), nome, font=fit(d, nome, MONOB, 38, 560), fill=WHITE if hl else (190, 205, 210))
        d.rectangle((90, y + 50, 90 + 640 * n / mx * k, y + 86), fill=col + (255,))
        d.text((990, y + 68), str(n), font=F(MONOB, 46), fill=WHITE, anchor='rm'); y += 118
    d.text((90, y + 4), b.get('rodape', ''), font=fit(d, b.get('rodape', ''), COND, 34, 860), fill=GREY)
    if len(p) > 2 and t >= p[2]:                                     # carimbo do campeão com a carta
        k = eio((t - p[2]) / 0.25); c = card_img('C', 200); im.alpha_composite(c, (int(800 + 60 * (1 - k)), 1110))
        d = ImageDraw.Draw(im, 'RGBA'); s1, s2 = b.get('carimbo', ['', ''])
        f = F(INTB, int(64 * (1.25 - .25 * k))); wd = max(d.textlength(s1, font=f), d.textlength(s2, font=F(MONOB, 38))) + 60
        d.rounded_rectangle((90, 1150, 90 + wd, 1330), 18, fill=(8, 20, 16, 245), outline=PH, width=5)
        d.text((120, 1205), s1, font=f, fill=PH, anchor='lm'); d.text((120, 1285), s2, font=F(MONOB, 38), fill=WHITE, anchor='lm')
    topo_fala(im, t); selo_txt(im, b.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def cena_linha_tempo(t, i):
    """Linha do tempo vertical (D['linha_tempo']['marcos'] = [[data, texto, cor]]); p[2] = tempo da frase-tese no fim."""
    p = SEQ[i]; im = fundo(t); lt = D.get('linha_tempo', {}); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 440, 1020, 1430), 26, fill=(5, 10, 16, 228))
    d.text((90, 490), lt.get('titulo', ''), font=fit(d, lt.get('titulo', ''), MONOB, 40, 860), fill=EM, anchor='lm')
    ms = lt.get('marcos', []); y0, step = 600, 170; x = 160
    d.line((x, y0, x, y0 + step * (len(ms) - 1)), fill=(60, 90, 100), width=6)
    for j, m in enumerate(ms):
        dt, txt, cor = m[:3]                                       # MC-EP10: 4.º campo opcional = tempo do marco («@frase»)
        k = eio((t - (_tempo(m[3]) if len(m) > 3 else p[0] + 0.35 * j)) / 0.3)
        if k <= 0: continue
        col = {'verde': PH, 'ambar': AMBER, 'cinza': (150, 170, 175)}.get(cor, WHITE); y = y0 + step * j
        r = 22 + (6 * math.sin(t * 6) if cor == 'ambar' else 0)
        d.ellipse((x - r, y - r, x + r, y + r), fill=col + (int(255 * k),))
        d.text((x + 60, y - 26), dt, font=F(INTB, 52), fill=col + (int(255 * k),), anchor='lm')
        d.text((x + 60, y + 34), txt, font=fit(d, txt, MONO, 34, 760), fill=(210, 222, 226, int(255 * k)), anchor='lm')
    if len(p) > 2 and t >= p[2]:
        k = eio((t - p[2]) / 0.22); s = lt.get('tese', ''); f = fit(d, s, INTB, int(76 * (1.2 - .2 * k)), 820); wd = d.textlength(s, font=f) + 70
        d.rounded_rectangle((540 - wd / 2, 1250, 540 + wd / 2, 1380), 18, fill=(30, 22, 4, 245), outline=AMBER, width=5)
        d.text((540, 1315), s, font=f, fill=AMBER, anchor='mm')
    fo = lt.get('foto')                                             # MC-EP10 v2: foto do jogador (camada terceiros.foto) quando a voz o nomeia
    if fo and 'foto' in TERC and t >= _tempo(fo['t']):
        kf = eio((t - _tempo(fo['t'])) / .35); cx, cy, dm = fo.get('cx', 540), fo.get('cy', 1090), fo.get('d', 280)
        circulo(im, 'foto', cx, cy, dm, kf, contorno=PH); d = ImageDraw.Draw(im, 'RGBA')
        if fo.get('nome'):
            s = fo['nome']; f = fit(d, s, MONOB, 34, 520); wd = d.textlength(s, font=f) + 36; yy = cy + dm / 2 - 6
            d.rounded_rectangle((cx - wd / 2, yy - 26, cx + wd / 2, yy + 26), 12, fill=(8, 20, 16, int(245 * kf)), outline=PH + (int(255 * kf),), width=3)
            d.text((cx, yy), s, font=f, fill=PH + (int(255 * kf),), anchor='mm')
    topo_fala(im, t); selo_txt(im, lt.get('selo', '')); return im.convert('RGB')

def cena_previsao(t, i):
    """TUBO confiante com o cartão da previsão registada (D['previsao'])."""
    p = SEQ[i]; pv = D.get('previsao', {})
    k = (t - p[0]) / .5; z = 1 + 7 * (1 - eio(k)) if k < 1 else 1 + 0.04 * ease((t - p[0] - .5) / 3)
    im = tubo_falando(t, 'confiante', zoom=z, tela=[(pv.get('tela1', 'PREVISÃO'), 46, WHITE), (pv.get('tela2', 'REGISTRADA'), 46, PH)] if t >= p[0] + .5 else None)
    if t >= p[0] + .6:
        kc = eio((t - p[0] - .6) / .3); d = ImageDraw.Draw(im, 'RGBA'); y = 1250 + 60 * (1 - kc)
        d.rounded_rectangle((90, y, 990, y + 40 + 80 * max(2, len(pv.get('linhas', [])))), 22, fill=(5, 12, 14, int(245 * kc)), outline=PH + (int(255 * kc),), width=5)   # MC-EP12: altura pelas linhas
        for j, s in enumerate(pv.get('linhas', [])):
            d.text((540, y + 60 + j * 80), s, font=fit(d, s, INTB if j == 0 else MONOB, 58 if j == 0 else 36, 840), fill=(PH if j == 0 else WHITE) + (int(255 * kc),), anchor='mm')
    topo_fala(im, t); return im.convert('RGB')

def cena_pergunta1(t, i):
    """Uma carta grande e a pergunta binária (D['pergunta1'] = {'sim': ..., 'nao': ...})."""
    p = SEQ[i]; im = fundo(t); k = eio((t - p[0]) / .35); pq = D.get('pergunta1', {})
    if pq.get('opcoes'): return _pergunta_comparar(t, i, p, k, pq)   # MC-EP11 v3: dois decks + 3 chips (CONTEXTO §11)
    c = card_img('A', 470); c2 = c.rotate((1 - k) * 5, expand=True, resample=Image.BICUBIC); im.alpha_composite(c2, (int(540 - c2.width / 2), int(470 + 60 * (1 - k))))
    d = ImageDraw.Draw(im, 'RGBA')
    for j, (s, col, x) in enumerate(((pq.get('sim', 'SIM'), AMBER, 300), (pq.get('nao', 'NÃO'), PH, 780))):
        kk = eio((t - p[0] - .3 - .12 * j) / .25)
        d.rounded_rectangle((x - 200, 1170, x + 200, 1300), 22, fill=(8, 16, 20, int(245 * kk)), outline=col + (int(255 * kk),), width=5)
        d.text((x, 1235), s, font=fit(d, s, INTB, 60, 360), fill=col + (int(255 * kk),), anchor='mm')
    topo_fala(im, t); return im.convert('RGB')

def cena_tubo_fecho(t, i):
    """Fecho com o TUBO e uma faixa de créditos por baixo (D['creditos_fecho'])."""
    p = SEQ[i]; expr = p[2] if len(p) > 2 else 'analitico'
    im = tubo_falando(t, expr, zoom=1 + 0.04 * ease((t - p[0]) / 3)); d = ImageDraw.Draw(im, 'RGBA')
    ls = D.get('creditos_fecho', []); k = eio((t - p[0] - .3) / .4)
    if ls:
        d.rounded_rectangle((60, 1300, 1020, 1330 + 54 * len(ls)), 18, fill=(5, 10, 16, int(225 * k)))
        for j, s in enumerate(ls): d.text((540, 1340 + j * 54), s, font=fit(d, s, COND, 36, 900), fill=(220, 232, 236, int(255 * k)), anchor='mm')
    topo_fala(im, t); return im.convert('RGB')
_GAL = {}
def _gal(f, w):
    k = (f, int(w))
    if k not in _GAL:
        c = Image.open(HERE + f).convert('RGB'); h = int(w * c.size[1] / c.size[0]); c = c.resize((int(w), h), Image.LANCZOS)
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.size[0] - 1, c.size[1] - 1), 14, fill=255)
        c = c.convert('RGBA'); c.putalpha(m); _GAL[k] = c
    return _GAL[k]

def cena_lista(t, i):
    """Lista numerada que entra linha a linha (D['lista'] = {'titulo','linhas':[[n, texto, sub]], 'destaque': n, 'selo'})."""
    p = SEQ[i]; im = fundo(t); L = D.get(p[2] if len(p) > 2 else 'lista', {}); d = ImageDraw.Draw(im, 'RGBA')   # MC-EP13 v2: p[2] = chave de outra lista
    d.rounded_rectangle((60, 440, 1020, 1430), 26, fill=(5, 10, 16, 228))
    d.text((90, 490), L.get('titulo', ''), font=fit(d, L.get('titulo', ''), MONOB, 40, 860), fill=EM, anchor='lm')
    rows = L.get('linhas', []); y = 560; dur = max(.12, (L.get('janela', 2.4)) / max(1, len(rows)))
    for j, (n, txt, sub) in enumerate(rows):
        k = eio((t - p[0] - dur * j) / .2)
        if k <= 0: break
        de = L.get('destaque', ''); hl = str(n) in [str(x) for x in de] if isinstance(de, list) else str(n) == str(de); col = PH if hl else WHITE   # MC-EP11: lista de destaques
        if 'destaque_idx' in L: hl = j in L['destaque_idx']; col = PH if hl else WHITE   # MC-EP12: destaque por linha (posições repetidas, «3-4»)
        d.text((90 + 30 * (1 - k), y), str(n), font=F(MONOB, 46), fill=(PH if hl else GREY) + (int(255 * k),))
        xn = L.get('x_nome', 170); d.text((xn + 30 * (1 - k), y - 2), txt, font=fit(d, txt, INTB, 44, 690 - xn), fill=col + (int(255 * k),))   # MC-EP12: x_nome para posições «3-4»
        d.text((990, y + 26), sub, font=fit(d, sub, MONO, L.get('corpo_sub', 30), 300), fill=(170, 190, 195, int(255 * k)), anchor='rm'); y += L.get('passo', 104)   # MC-EP13 v2: corpo_sub, passo
    topo_fala(im, t); selo_txt(im, L.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def cena_galeria(t, i):
    """Grelha 3×2 de cartas reais (D['galeria'] = {'titulo','cartas':[ficheiros],'carimbo':[l1,l2],'selo'}); p[2] = tempo do carimbo."""
    p = SEQ[i]; im = fundo(t); G = D.get('galeria', {}); d = ImageDraw.Draw(im, 'RGBA')
    d.text((540, 470), G.get('titulo', ''), font=fit(d, G.get('titulo', ''), MONOB, 40, 900), fill=EM, anchor='mm')
    w = 290
    for j, f in enumerate(G.get('cartas', [])[:6]):
        k = eio((t - p[0] - .1 * j) / .3)
        if k <= 0: continue
        c = _gal(f, w); x = 75 + (j % 3) * (w + 20); y = 520 + (j // 3) * (int(w * 1.396) + 20) + 40 * (1 - k)
        a = c.getchannel('A').point(lambda v, k=k: int(v * k)); c2 = c.copy(); c2.putalpha(a); im.alpha_composite(c2, (int(x), int(y)))
    if len(p) > 2 and t >= p[2]:
        k = eio((t - p[2]) / .25); d = ImageDraw.Draw(im, 'RGBA'); s1, s2 = G.get('carimbo', ['', ''])
        f = F(INTB, int(96 * (1.3 - .3 * k))); wd = max(d.textlength(s1, font=f), d.textlength(s2, font=F(MONOB, 40))) + 80
        d.rounded_rectangle((540 - wd / 2, 1020, 540 + wd / 2, 1240), 22, fill=(8, 20, 16, 245), outline=PH, width=6)
        d.text((540, 1095), s1, font=f, fill=PH, anchor='mm'); d.text((540, 1190), s2, font=F(MONOB, 40), fill=WHITE, anchor='mm')
    topo_fala(im, t); selo_txt(im, G.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')
CENAS.update(lista=cena_lista, galeria=cena_galeria)
CENAS.update(gancho_grade=cena_gancho_grade, creditos=cena_creditos, barras=cena_barras, linha_tempo=cena_linha_tempo,
             previsao=cena_previsao, pergunta1=cena_pergunta1, tubo_fecho=cena_tubo_fecho)

# ---------- cenas de deck (MC-EP09, 27/11/2026): impressão da lista completa de 100 cartas (CONTEXTO §6.4) e combo com
# cartas reais + passos verificados no Oracle. Todo o texto vem do episodio.json ----------
def cena_decklist(t, i):
    """Impressão da lista inteira em 2 colunas (D['decklist'] = {'titulo','sub','colunas':[[[grupo,[cartas]],...],...],
    'chave':[cartas a verde],'carimbo':[l1,l2],'selo'}); a lista desce como papel de impressora; p[2] = tempo do carimbo."""
    p = SEQ[i]; L = D.get(p[3], {}) if len(p) > 3 else D.get('decklist', {})   # MC-EP11: p[3] = chave de outra lista
    if L.get('paginas'): return _decklist_paginas(t, i, p, L)         # MC-EP11 v3: páginas paradas (CONTEXTO §6.4)
    im = fundo(t); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 440, 1020, 1440), 26, fill=(5, 10, 16, 232))
    if L.get('nome'):                                                 # MC-EP09 v4: cabeçalho com o nome do campeão em grande
        kh = eio((t - p[0]) / .3)
        d.text((90, 478), L.get('titulo', ''), font=fit(d, L.get('titulo', ''), MONOB, 32, 900), fill=EM, anchor='lm')
        d.text((90 + 20 * (1 - kh), 540), L['nome'], font=fit(d, L['nome'], INTB, 72, 900), fill=WHITE + (int(255 * kh),), anchor='lm')
        d.text((90, 602), L.get('sub', ''), font=fit(d, L.get('sub', ''), MONOB, 28, 900), fill=(170, 195, 190), anchor='lm')
        d.line((90, 630, 990, 630), fill=(16, 185, 129, 90), width=2); win0 = 640
    else:
        d.text((90, 486), L.get('titulo', ''), font=fit(d, L.get('titulo', ''), MONOB, 38, 900), fill=EM, anchor='lm')
        d.text((90, 532), L.get('sub', ''), font=fit(d, L.get('sub', ''), MONO, 28, 900), fill=GREY, anchor='lm')
        d.line((90, 562, 990, 562), fill=(16, 185, 129, 90), width=2); win0 = 578
    t_fim = SEQ[i + 1][0] if i + 1 < len(SEQ) else p[0] + 5; win1, ls = 1424, L.get('entrelinha', 37)
    baixo = L.get('carimbo_pos') == 'baixo'
    if baixo: win1 = 1270                                             # o carimbo fica por baixo da lista, sem a tapar
    chave = set(L.get('chave', []))
    alt = []
    for col in L.get('colunas', []): alt.append(sum(ls + 8 + ls * len(c) for _, c in col))
    desl = max(0, max(alt or [0]) - (win1 - win0)) * ease((t - p[0] - 0.5) / max(0.5, t_fim - p[0] - 1.0))
    if baixo and (len(p) <= 2 or t < p[2]): win1 = 1424               # antes do carimbo, a lista usa a altura toda
    lay = Image.new('RGBA', (W, win1 - win0), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for ci, col in enumerate(L.get('colunas', [])):
        x = 104 if ci == 0 else 566; y = 4 - desl; n = 0
        for g, cartas in col:
            if t >= p[0] + n * .006: dl.text((x - 14, y), g, font=F(MONOB, 26), fill=GREY)
            y += ls; n += 1
            for nome in cartas:
                if -ls < y < win1 - win0 and t >= p[0] + n * .006:
                    on = nome in chave
                    dl.text((x, y), nome, font=fit(dl, nome, CONDB, L.get('corpo', 30), 430), fill=(PH if on else (150, 190, 170)))
                    if on: dl.text((x - 26, y + 4), '▶', font=F(MONOB, 22), fill=PH)
                y += ls; n += 1
            y += 8
    fade = Image.new('L', lay.size, 255); fd = ImageDraw.Draw(fade)
    for k in range(40): fd.line((0, k, W, k), fill=int(255 * k / 40)); fd.line((0, lay.height - 1 - k, W, lay.height - 1 - k), fill=int(255 * k / 40))
    a = Image.composite(lay.getchannel('A'), Image.new('L', lay.size, 0), fade); lay.putalpha(a); im.alpha_composite(lay, (0, win0))
    if len(p) > 2 and t >= p[2]:
        k = eio((t - p[2]) / .25); d = ImageDraw.Draw(im, 'RGBA'); s1, s2 = L.get('carimbo', ['', ''])
        f = F(INTB, int(92 * (1.3 - .3 * k))); f2 = F(MONOB, 38); wd = max(d.textlength(s1, font=f), d.textlength(s2, font=f2)) + 80
        if baixo:
            f = F(INTB, int(72 * (1.25 - .25 * k))); f2 = F(MONOB, 34); w1 = d.textlength(s1, font=f)
            d.rounded_rectangle((60, 1282, 1020, 1440), 22, fill=(8, 20, 16, 250), outline=PH, width=5)
            d.text((96, 1361), s1, font=f, fill=PH, anchor='lm'); d.text((96 + w1 + 30, 1361), s2, font=fit(d, s2, MONOB, 34, 1000 - 126 - w1), fill=WHITE, anchor='lm')
        else:
            d.rounded_rectangle((540 - wd / 2, 900, 540 + wd / 2, 1110), 22, fill=(8, 20, 16, 248), outline=PH, width=6)
            d.text((540, 970), s1, font=f, fill=PH, anchor='mm'); d.text((540, 1060), s2, font=f2, fill=WHITE, anchor='mm')
    topo_fala(im, t); selo_txt(im, L.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

_CB = {}
def _carta_f(f, w):
    k = (f, int(w))
    if k not in _CB:
        c = Image.open(HERE + f).convert('RGB'); c = c.resize((int(w), int(w * c.size[1] / c.size[0])), Image.LANCZOS)
        m = Image.new('L', c.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, c.size[0] - 1, c.size[1] - 1), int(w * .05), fill=255)
        c = c.convert('RGBA'); c.putalpha(m); _CB[k] = c
    return _CB[k]
def cena_combo(t, i):
    """Uma ou duas cartas reais grandes + passos que entram com a voz (D['combo'][p[2]] = {'titulo','cartas':[ficheiros],
    'passos':[[t, texto, 'verde'|'branco']], 'selo'}); tempos dos passos absolutos ou âncoras à voz."""
    p = SEQ[i]; im = fundo(t); C = D.get('combo', {}).get(p[2], {}); d = ImageDraw.Draw(im, 'RGBA')
    d.text((540, 468), C.get('titulo', ''), font=fit(d, C.get('titulo', ''), MONOB, 40, 920), fill=EM, anchor='mm')
    cs = C.get('cartas', []); w = 430 if len(cs) > 1 else 500
    xs = [70, 580] if len(cs) > 1 else [290]
    for j, f in enumerate(cs):
        k = eio((t - p[0] - .12 * j) / .3)
        if k <= 0: continue
        c = _carta_f(f, w); a = c.getchannel('A').point(lambda v, k=k: int(v * k)); c2 = c.copy(); c2.putalpha(a)
        im.alpha_composite(c2, (xs[j], int(510 + 50 * (1 - k))))
    if len(cs) > 1 and t >= p[0] + .3: ImageDraw.Draw(im, 'RGBA').text((540, 510 + int(w * 1.396) // 2), '+', font=F(INTB, 120), fill=PH, anchor='mm')
    passos = [(_tempo(a), s, c) for a, s, c in C.get('passos', [])]; vis = [x for x in passos if t >= x[0]]
    if vis:
        d = ImageDraw.Draw(im, 'RGBA'); y0 = 510 + int(w * 1.396) + 24; h = 62 * len(passos) + 30
        d.rounded_rectangle((70, y0, 1010, y0 + h), 20, fill=(5, 12, 14, 240), outline=(16, 185, 129, 160), width=3)
        for j, (a, s, cor) in enumerate(vis):
            k = eio((t - a) / .2); col = PH if cor == 'verde' else ((150, 170, 175) if cor == 'cinza' else WHITE)
            d.text((100 + 20 * (1 - k), y0 + 46 + 62 * j), s, font=fit(d, s, CONDB, 40, 880), fill=col + (int(255 * k),), anchor='lm')
    topo_fala(im, t); selo_txt(im, C.get('selo', D.get('selo_fonte', ''))); credito_carta(im, C.get('creditos', [])); return im.convert('RGB')
CENAS.update(decklist=cena_decklist, combo=cena_combo)

# ---------- MC-EP11 v3 (29/11/2026, auditoria nucleo/auditorias/2026-11-29_auditoria_mc_ep11.md): lista em páginas
# paradas, comparador de duas listas, ficha de campeão sem foto, pergunta com dois decks e 3 chips, crédito de carta
# no ecrã. Tudo só com chaves novas no episodio.json: os episódios antigos não mudam ----------
_CRED = None
def credito_carta(im, chaves, y=1556):
    """Linha de crédito (CONTEXTO §6.4): carta · coleção nº · artista, lida de cartas/creditos.json."""
    global _CRED
    if not chaves: return
    if _CRED is None:
        f = HERE + 'cartas/creditos.json'; _CRED = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    partes = []
    for k in chaves:
        c = _CRED.get(k)
        if c: partes.append(f"{(c.get('nome') or c.get('name', '')).split(' // ')[0]} · {c.get('set', '').upper()} {c.get('numero') or c.get('num', '')} · {c.get('artista') or c.get('artist', '')}")   # formato do TUBO ou do cartas.py
    if not partes: return
    d = ImageDraw.Draw(im, 'RGBA'); ls = partes + ['Cartas © Wizards of the Coast · imagens via Scryfall']   # uma carta por linha, ≥ 26 px
    d.rounded_rectangle((80, y - 6, 1000, y + 34 * len(ls) + 4), 10, fill=(5, 10, 16, 215))
    for j, s1 in enumerate(ls): d.text((540, y + 16 + 34 * j), s1, font=F(COND, 26), fill=(200, 212, 216) if j < len(partes) else (150, 165, 170), anchor='mm')

def _decklist_paginas(t, i, p, L):
    """Lista em páginas paradas: L['paginas'] = [[grupo, ...], ...]; cada página fica parada (≥ 2,5 s com a janela
    da cena), corpo ≥ 28 px, quantidade + nome, cartas-chave a verde; L['rodape'] = o que não coube («+ 24 terrenos…»)."""
    im = fundo(t); d = ImageDraw.Draw(im, 'RGBA'); corpo = max(28, L.get('corpo', 28)); ls = L.get('entrelinha', 32)
    grupos = {}
    for col in L.get('colunas', []):
        for g, cartas in col: grupos.setdefault(g, []).extend(cartas)
    pags = L['paginas']; t_fim = SEQ[i + 1][0] if i + 1 < len(SEQ) else p[0] + 5
    dur = (t_fim - p[0]) / len(pags); n = min(len(pags) - 1, int(max(0, t - p[0]) / dur)); tp = p[0] + n * dur
    d.rounded_rectangle((60, 440, 1020, 1440), 26, fill=(5, 10, 16, 232))
    d.text((90, 474), L.get('titulo', ''), font=fit(d, L.get('titulo', ''), MONOB, 30, 760), fill=EM, anchor='lm')
    pg = f'{n + 1}/{len(pags)}'; d.text((990, 474), pg, font=F(MONOB, 30), fill=PH, anchor='rm')
    d.text((90, 528), L.get('nome', ''), font=fit(d, L.get('nome', ''), INTB, 60, 900), fill=WHITE, anchor='lm')
    d.text((90, 582), L.get('sub', ''), font=fit(d, L.get('sub', ''), MONOB, 28, 900), fill=(170, 195, 190), anchor='lm')
    d.line((90, 608, 990, 608), fill=(16, 185, 129, 90), width=2)
    linhas = []
    for g in pags[n]:
        cs = grupos.get(g, []); linhas.append(('g', f'{g} ({len(cs)})' if L.get('contagem_grupo', True) else g))   # MC-EP12: grupos com a contagem de cartas no nome (decks de 60)
        linhas += [('c', c) for c in cs]
    metade = L.get('metade', (len(linhas) + 1) // 2); chave = set(L.get('chave', []))
    k = eio((t - tp) / .22); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for j, (tipo, s) in enumerate(linhas):
        ci, r = (0, j) if j < metade else (1, j - metade)
        x = 100 if ci == 0 else 562; y = 626 + r * ls
        if tipo == 'g': dl.text((x - 6, y + 2), s, font=F(MONOB, 26), fill=GREY + (255,)); continue
        nome = s.split(' // ')[0] if L.get('so_face', True) else s; on = s in chave
        pre = '1  ' if L.get('qtd', True) else ''; txt = pre + nome; fo = fit(dl, txt, CONDB, corpo, 430) if L.get('ajusta') else F(CONDB, corpo)   # MC-EP13 v2: ajusta = nome inteiro em corpo menor, sem reticências
        while dl.textlength(txt, font=fo) > 440 and len(nome) > 4: nome = nome[:-1]; txt = pre + nome.rstrip(' ,') + '…'
        dl.text((x, y), txt, font=fo, fill=(PH if on else (196, 224, 210)) + (255,))
    lay.putalpha(lay.getchannel('A').point(lambda v: int(v * k))); im.alpha_composite(lay, (int(30 * (1 - k)), 0))
    rd = L.get('rodape', '')
    if rd and n == len(pags) - 1:
        d = ImageDraw.Draw(im, 'RGBA'); d.text((540, 1412), rd, font=fit(d, rd, MONOB, 28, 900), fill=EM, anchor='mm')
    topo_fala(im, t); selo_txt(im, L.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def cena_comparador(t, i):
    """Duas listas lado a lado (D[p[2]] = {'titulo','numero','sub','iguais_titulo','iguais':[...],'lados':[[titulo,[cartas]],
    [titulo,[cartas]]],'selo'}): número de cartas iguais, as iguais citadas e exemplos do que muda. Contagens vêm dos dados."""
    p = SEQ[i]; C = D.get(p[2], {}); im = fundo(t); d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle((60, 440, 1020, 1440), 26, fill=(5, 10, 16, 235), outline=(16, 185, 129, 120), width=3)
    d.text((540, 482), C.get('titulo', ''), font=fit(d, C.get('titulo', ''), MONOB, 32, 900), fill=EM, anchor='mm')
    k = eio((t - p[0]) / .3); s = C.get('numero', '')
    d.text((540, 580), s, font=F(INTB, int(120 * (1.15 - .15 * k))), fill=PH + (int(255 * k),), anchor='mm')
    d.text((540, 668), C.get('sub', ''), font=fit(d, C.get('sub', ''), MONOB, 32, 900), fill=WHITE + (int(255 * k),), anchor='mm')
    k2 = eio((t - p[0] - .45) / .3)
    if k2 > 0:
        d.text((100, 728), C.get('iguais_titulo', ''), font=fit(d, C.get('iguais_titulo', ''), MONOB, 28, 880), fill=PH + (int(255 * k2),), anchor='lm')
        ig = C.get('iguais', []); h = (len(ig) + 1) // 2
        for j, c in enumerate(ig):
            x = 100 if j < h else 562; y = 766 + (j % h) * 46
            d.text((x, y), c, font=fit(d, c, CONDB, 34, 440), fill=(196, 224, 210, int(255 * k2)))
    yb = 766 + ((len(C.get('iguais', [])) + 1) // 2) * 46 + 40
    for j, (tit, cs) in enumerate(C.get('lados', [])):
        kk = eio((t - p[0] - 1.1 - .25 * j) / .3)
        if kk <= 0: continue
        x = 100 if j == 0 else 562; d.line((x, yb, x + 420, yb), fill=(16, 185, 129, int(120 * kk)), width=2)
        d.text((x, yb + 30), tit, font=fit(d, tit, MONOB, 28, 430), fill=AMBER + (int(255 * kk),), anchor='lm')
        for r, c in enumerate(cs): d.text((x, yb + 64 + r * 46), c, font=fit(d, c, CONDB, 34, 430), fill=(230, 236, 238, int(255 * kk)))
    topo_fala(im, t); selo_txt(im, C.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def _silhueta(w, h):
    """Silhueta neutra (CONTEXTO §6.4: sem foto autorizada do campeão)."""
    s = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(s); c = (16, 185, 129, 150)
    g.ellipse((w * .32, h * .14, w * .68, h * .50), fill=c); g.rounded_rectangle((w * .14, h * .55, w * .86, h * 1.05), int(w * .3), fill=c)
    return s

def cena_campeao(t, i):
    """FICHA DE CAMPEÃO (CONTEXTO §6.4): foto autorizada (terceiros[p[3]]) ou, sem ela, silhueta; dados à direita
    (D[p[2]] = {'titulo','nome','linhas':[[rótulo, valor]],'selo'})."""
    p = SEQ[i]; C = D.get(p[2], {}); im = fundo(t); d = ImageDraw.Draw(im, 'RGBA'); k = eio((t - p[0]) / .3)
    d.rounded_rectangle((60, 440, 1020, 1440), 26, fill=(5, 12, 14, 238), outline=(16, 185, 129, 140), width=3)
    d.text((540, 500), C.get('titulo', 'FICHA DE CAMPEÃO'), font=fit(d, C.get('titulo', 'FICHA DE CAMPEÃO'), MONOB, 40, 880), fill=PH, anchor='mm')
    x0, y0, w, h = 100, 560, 380, 480
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), 18, fill=(8, 20, 18, 255))
    fk = p[3] if len(p) > 3 else None
    if fk and fk in TERC: im.alpha_composite(TERC[fk].convert('RGBA').resize((w, h), Image.LANCZOS), (x0, y0))
    else: im.alpha_composite(_silhueta(w, h), (x0, y0))
    ys = y0 + int(h * min(1, (t - p[0]) / .5)); d = ImageDraw.Draw(im, 'RGBA')
    if t - p[0] < .55: d.line((x0, ys, x0 + w, ys), fill=PH + (220,), width=4)          # entrada «scan»
    for (a, b) in (((x0, y0), (1, 1)), ((x0 + w, y0), (-1, 1)), ((x0, y0 + h), (1, -1)), ((x0 + w, y0 + h), (-1, -1))):
        d.line((a[0], a[1], a[0] + 50 * b[0], a[1]), fill=PH, width=6); d.line((a[0], a[1], a[0], a[1] + 50 * b[1]), fill=PH, width=6)
    nome = C.get('nome', ''); xr = 520
    for j, s in enumerate(nome.split('\n')):
        d.text((xr + 20 * (1 - k), 600 + j * 74), s, font=fit(d, s, INTB, 68, 470), fill=WHITE + (int(255 * k),), anchor='lm')
    y = 600 + 74 * len(nome.split('\n')) + 30
    for j, (rot, val) in enumerate(C.get('linhas', [])):
        kk = eio((t - p[0] - .2 - .15 * j) / .25)
        d.text((xr, y), rot, font=F(MONOB, 28), fill=GREY + (int(255 * kk),), anchor='lm')
        d.text((xr, y + 44), val, font=fit(d, val, INTB, 48, 470), fill=(PH if j == 0 else WHITE) + (int(255 * kk),), anchor='lm'); y += 112
    nt = C.get('nota', '')
    if nt: d.text((540, 1400), nt, font=fit(d, nt, MONO, 26, 880), fill=(140, 160, 165), anchor='mm')
    topo_fala(im, t); selo_txt(im, C.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

def _pergunta_comparar(t, i, p, k, pq):
    """Pergunta de comparação: carta A à esquerda, B (+C) à direita, «VS» e 3 chips em coluna (CONTEXTO §11)."""
    im = fundo(t); w = 330
    ca = card_img('A', w); im.alpha_composite(ca, (int(80 - 40 * (1 - k)), 470))
    cb = card_img('B', 250); cc = card_img('C', 250) if 'C' in CARD and not pq.get('sem_C') else None   # MC-EP12: sem_C = só A contra B
    im.alpha_composite(cb, (int(560 + 40 * (1 - k)), 470))
    if cc is not None: im.alpha_composite(cc, (int(770 + 40 * (1 - k)), 520))
    d = ImageDraw.Draw(im, 'RGBA'); d.text((505, 700), 'VS', font=F(INTB, 64), fill=AMBER + (int(255 * k),), anchor='mm')
    for j, (s, col) in enumerate(zip(pq['opcoes'], (AMBER, PH, EM))):
        kk = eio((t - p[0] - .3 - .12 * j) / .25); y = 960 + j * 118
        d.rounded_rectangle((140, y, 940, y + 96), 22, fill=(8, 16, 20, int(245 * kk)), outline=col + (int(255 * kk),), width=5)
        d.text((540, y + 48), s, font=fit(d, s, INTB, 50, 760), fill=col + (int(255 * kk),), anchor='mm')
    topo_fala(im, t); credito_carta(im, pq.get('creditos', [])); return im.convert('RGB')
CENAS.update(comparador=cena_comparador, campeao=cena_campeao)

def cena_referencia(t, i):
    """MC-EP12 v2: cartão de referência editorial a uma equipa/organização (D[p[2]] = {'frases':[[t, texto], ...],
    'rotulo','img' (chave de terceiros),'nome','handle','linhas':[...],'selo'}). Sem «×» nem selo de parceria:
    é uma menção, não um patrocínio. A imagem de terceiros entra intacta, em círculo, com contorno da cor da marca."""
    p = SEQ[i]; R = D.get(p[2], {}); im = fundo(t); d = ImageDraw.Draw(im, 'RGBA'); k = eio((t - p[0]) / .35)
    d.rounded_rectangle((60, 470, 1020, 1430), 26, fill=(5, 10, 16, 232), outline=(16, 185, 129, 110), width=3)
    s = R.get('rotulo', ''); d.text((540, 515), s, font=fit(d, s, MONOB, 32, 860), fill=EM + (int(255 * k),), anchor='mm')
    cor = tuple(R.get('cor', (214, 170, 60)))
    if not circulo(im, R.get('img', ''), 540, 790, 440, k, contorno=cor):
        d.ellipse((320, 570, 760, 1010), outline=(60, 80, 90), width=4)
    d = ImageDraw.Draw(im, 'RGBA'); kn = eio((t - p[0] - .25) / .3)
    s = R.get('nome', ''); d.text((540 + 20 * (1 - kn), 1085), s, font=fit(d, s, INTB, 78, 880), fill=WHITE + (int(255 * kn),), anchor='mm')
    kh = eio((t - p[0] - .45) / .3); s = R.get('handle', '')
    if s:
        f = fit(d, s, MONOB, 54, 760); wd = d.textlength(s, font=f) + 60
        d.rounded_rectangle((540 - wd / 2, 1135, 540 + wd / 2, 1215), 20, fill=(20, 16, 6, int(245 * kh)), outline=cor + (int(255 * kh),), width=4)
        d.text((540, 1175), s, font=f, fill=cor + (int(255 * kh),), anchor='mm')
    for j, s in enumerate(R.get('linhas', [])):
        kl = eio((t - p[0] - .65 - .15 * j) / .3)
        d.text((540, 1268 + 52 * j), s, font=fit(d, s, CONDB, 36, 880), fill=(210, 224, 228, int(255 * kl)), anchor='mm')
    fr = [(_tempo(a_), s_) for a_, s_ in R.get('frases', [])]; atual = [x for x in fr if t >= x[0] - .02]
    if atual: legenda_topo(im, atual[-1][1], atual[-1][0], t)
    selo_txt(im, R.get('selo', '')); return im.convert('RGB')
CENAS['referencia'] = cena_referencia

# ---------- gancho em mosaico + ficha do evento com mapa (MC-EP09 v2, 27/11/2026). Todo o texto e imagens vêm do
# episodio.json; cenas usadas só por episódios que as pedem (regressão dos outros intacta) ----------
_ART = {}
def _arte(f, w, h):
    k = (f, w, h)
    if k not in _ART:
        a = Image.open(HERE + f).convert('RGB'); r = max(w / a.width, h / a.height)
        a = a.resize((max(w, int(a.width * r + .5)), max(h, int(a.height * r + .5))), Image.LANCZOS)
        x0, y0 = (a.width - w) // 2, (a.height - h) // 2; _ART[k] = a.crop((x0, y0, x0 + w, y0 + h))
    return _ART[k]
_TILE = {}
def _tile(j, w, h, dim):
    """Mosaico: arte do(s) comandante(s) do jogador j (dupla = diagonal), cantos arredondados; dim 0–1 = apagado."""
    k = (j, w, h, round(dim, 1))
    if k not in _TILE:
        artes = D['mosaico']['jogadores'][j][1]; t_ = _arte(artes[0], w, h).copy()
        if len(artes) > 1:
            b = _arte(artes[1], w, h); m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).polygon([(w * .62, 0), (w, 0), (w, h), (w * .38, h)], fill=255)
            t_.paste(b, (0, 0), m); ImageDraw.Draw(t_).line((w * .62, 0, w * .38, h), fill=(5, 10, 16), width=4)
        if dim > 0:
            g = t_.convert('L').convert('RGB'); t_ = Image.blend(t_, g, min(1, dim * 1.2)); t_ = Image.blend(t_, Image.new('RGB', (w, h), BG), .78 * dim)
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 12, fill=255)
        t_ = t_.convert('RGBA'); t_.putalpha(m)
        if len(_TILE) > 400: _TILE.clear()
        _TILE[k] = t_
    return _TILE[k]
def cena_mosaico(t, i):
    """Gancho: os comandantes reais de todos os jogadores num mosaico; um scanner apaga-os um a um e só fica o campeão,
    que salta para ecrã cheio (cartas inteiras) e leva o carimbo. p = [t0, 'mosaico', scan0, scan1, zoom, carimbo]."""
    p = SEQ[i]; M = D['mosaico']; js = M['jogadores']; n = len(js); cam = M['campeao']
    s0, s1, tz, tc = p[2], p[3], p[4], p[5]
    im = fundo(t); cols = M.get('colunas', 6); tw, th, gp = 150, 118, 12; gx, gy = 60, 452
    rows = (n + cols - 1) // cols
    pos = []
    for j in range(n):
        r_, c_ = divmod(j, cols); nr = min(cols, n - r_ * cols); off = (cols - nr) * (tw + gp) / 2
        pos.append((gx + off + c_ * (tw + gp), gy + r_ * (th + gp)))
    yl = gy - 20 + (rows * (th + gp) + 40) * ease((t - s0) / max(.1, s1 - s0))   # linha do scanner
    kz = eio((t - tz) / .45)
    vivos = 0
    for j, (x, y) in enumerate(pos):
        ke = eio(t / .35 - j * .004) if t < .5 else 1.0                       # quadro 0 já mostra o mosaico inteiro
        ccy = y + th / 2; dim = 0.0
        if j != cam and t >= s0: dim = min(1, max(0, (yl - ccy) / 40))
        if dim < .5: vivos += 1
        if j == cam and kz > 0: continue
        tl = _tile(j, tw, th, dim)
        if kz > 0: a = tl.getchannel('A').point(lambda v: int(v * (1 - .7 * kz))); tl = tl.copy(); tl.putalpha(a)
        sc = 1.12 - .12 * ke
        if sc != 1: tl = tl.resize((int(tw * sc), int(th * sc)), Image.BILINEAR)
        im.alpha_composite(tl, (int(x + (tw - tl.width) / 2), int(y + (th - tl.height) / 2)))
        if 0 < dim < 1 and j != cam:                                          # corte vermelho quando o scanner passa
            dd = ImageDraw.Draw(im, 'RGBA'); dd.rounded_rectangle((x, y, x + tw, y + th), 12, outline=(230, 60, 60, int(220 * (1 - dim))), width=4)
    d = ImageDraw.Draw(im, 'RGBA')
    if s0 <= t < s1 + .15 and kz <= 0:                                        # feixe do scanner
        for k_ in range(18): d.line((50, yl - k_ * 3, 1030, yl - k_ * 3), fill=PH + (int(120 * (1 - k_ / 18) ** 2),), width=3)
        d.line((50, yl, 1030, yl), fill=(200, 255, 220, 255), width=4)
    x, y = pos[cam]
    if kz <= 0:                                                                # campeão: brilho a pulsar no mosaico
        pul = .5 + .5 * math.sin(t * 9) if t >= s0 else 0
        tl = _tile(cam, tw, th, 0); im.alpha_composite(tl, (int(x), int(y)))
        if t >= s0: glow_box(im, (int(x) - 4, int(y) - 4, int(x + tw) + 4, int(y + th) + 4), r=14); d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((x - 4, y - 4, x + tw + 4, y + th + 4), 14, outline=PH + (int(150 + 105 * pul),), width=6)
    else:                                                                      # salta para ecrã cheio: as duas cartas inteiras
        im.alpha_composite(Image.new('RGBA', im.size, (5, 10, 16, int(150 * kz))))
        cw = 430; ch = int(cw * 1.396); cyc = 560 + ch / 2
        for q, (lado, cx) in enumerate((('A', 300), ('C', 780))):
            kq = eio((t - tz - .06 * q) / .45)
            w_ = tw + (cw - tw) * kq; h_ = w_ * 1.396
            xx = (x + tw / 2) + (cx - (x + tw / 2)) * kq - w_ / 2; yy = (y + th / 2) + (cyc - (y + th / 2)) * kq - h_ / 2
            c = card_img(lado, w_); im.alpha_composite(c, (int(xx), int(yy)))
            if kq >= 1: glow_box(im, (int(xx), int(yy), int(xx + c.width), int(yy + c.height)))
        if tz <= t < tz + .1: im.alpha_composite(Image.new('RGBA', im.size, (255, 255, 255, int(110 * (1 - (t - tz) / .1)))))
    if kz <= 0 or t < tc:                                                      # contador 39 → 1
        d = ImageDraw.Draw(im, 'RGBA'); vv = vivos if t >= s0 else n; a_ = int(255 * (1 - kz))
        s_ = f"{vv}"; f = F(INTB, 96); r_ = M.get('contador', 'DE {n} AINDA NA DISPUTA').format(n=n)
        d.rounded_rectangle((60, 1378, 1020, 1452), 18, fill=(5, 12, 14, int(235 * a_ / 255)), outline=(PH if vv == 1 else EM) + (a_,), width=4)
        d.text((100, 1416), s_, font=F(INTB, 64), fill=(PH if vv == 1 else WHITE) + (a_,), anchor='lm')
        d.text((100 + d.textlength(s_ + ' ', font=F(INTB, 64)), 1418), r_, font=fit(d, r_, MONOB, 38, 760), fill=(200, 215, 220, a_), anchor='lm')
    if t >= tc:                                                                # carimbo «CAMPEÃO»
        k = eio((t - tc) / .22); s1_, s2_ = M.get('carimbo', ['CAMPEÃO', ''])
        f = F(INTB, 120); f2 = F(MONOB, 40); dd = ImageDraw.Draw(im)
        wd = int(max(dd.textlength(s1_, font=f), dd.textlength(s2_, font=f2)) + 90)
        lay = Image.new('RGBA', (wd + 40, 270), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((20, 20, wd + 20, 250), 26, fill=(8, 20, 16, 250), outline=PH + (255,), width=8)
        dl.text((wd / 2 + 20, 98), s1_, font=f, fill=PH + (255,), anchor='mm'); dl.text((wd / 2 + 20, 202), s2_, font=f2, fill=WHITE + (255,), anchor='mm')
        sc = 1.45 - .45 * k; lay = lay.rotate(-4 * (1 - k) - 2, expand=True, resample=Image.BICUBIC)
        lay = lay.resize((int(lay.width * sc), int(lay.height * sc)), Image.BILINEAR)
        a = lay.getchannel('A').point(lambda v: int(v * min(1, k * 1.5))); lay.putalpha(a); im.alpha_composite(lay, (int(540 - lay.width / 2), int(1300 - lay.height / 2)))
    topo_fala(im, t); selo_txt(im, M.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')

_MAPA = {}
def cena_evento(t, i):
    """Ficha do evento: mapa (Natural Earth) com o país em destaque e o alfinete na cidade, cidade em grande e o cartão
    da loja com as linhas do evento. p = [t0, 'evento', t_alfinete, t_cartao]; D['evento'] = {...}."""
    p = SEQ[i]; E = D['evento']; t0, tp, tcart = p[0], p[2], p[3]
    im = fundo(t); d = ImageDraw.Draw(im, 'RGBA')
    if 'g' not in _MAPA: _MAPA['g'] = json.load(open(HERE + E['mapa'], encoding='utf-8'))['paises']
    G = _MAPA['g']; lo0, lo1, la0, la1 = E.get('caixa', [-10.2, -5.6, 36.6, 42.4]); cl = math.cos(math.radians((la0 + la1) / 2))
    bx0, by0, bw, bh = 70, 450, 470, 600; sc = min(bw / ((lo1 - lo0) * cl), bh / (la1 - la0))
    zoom = 1 + .06 * ease((t - t0) / 6)
    cxm, cym = bx0 + bw / 2, by0 + bh / 2
    def P(lo, la):
        x = bx0 + (lo - lo0) * cl * sc; y = by0 + (la1 - la) * sc
        return (cxm + (x - cxm) * zoom, cym + (y - cym) * zoom)
    km = eio((t - t0) / .6)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((bx0 - 10, by0 - 10, bx0 + bw + 10, by0 + bh + 10), 22, fill=(5, 12, 16, 235), outline=(16, 185, 129, 110), width=3)
    for nome, rings in G.items():
        foco = nome == E.get('pais_mapa', 'Portugal')
        for r in rings:
            pts = [P(lo, la) for lo, la in r]
            if foco: dl.polygon(pts, fill=(16, 185, 129, int(95 * km)), outline=PH + (int(255 * km),))
            else: dl.polygon(pts, fill=(22, 34, 40, int(255 * km)), outline=(70, 100, 105, int(200 * km)))
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((bx0 - 8, by0 - 8, bx0 + bw + 8, by0 + bh + 8), 20, fill=255)
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', im.size, 0), m)); im.alpha_composite(lay)
    d = ImageDraw.Draw(im, 'RGBA'); d.text((bx0 + 14, by0 + bh - 16), E.get('credito_mapa', 'Mapa: Natural Earth'), font=F(COND, 22), fill=(120, 140, 150, int(220 * km)), anchor='ls')
    if t >= tp:                                                                # alfinete com ressalto e ondas
        px, py = P(*E['alfinete']); kp = (t - tp) / .35
        drop = 0 if kp >= 1 else (1 - eio(kp)) * 120; bounce = 0 if kp < 1 else -10 * math.exp(-(t - tp - .35) * 10) * math.sin((t - tp - .35) * 30)
        for q in range(3):
            rr = ((t - tp) * 1.2 - q * .33) % 1.0
            if t - tp > q * .33: d.ellipse((px - 90 * rr, py - 36 * rr, px + 90 * rr, py + 36 * rr), outline=PH + (int(220 * (1 - rr)),), width=4)
        yy = py - drop + bounce; d.ellipse((px - 30, yy - 92, px + 30, yy - 32), fill=(230, 60, 60, 255), outline=WHITE + (255,), width=5)
        d.polygon([(px - 22, yy - 50), (px + 22, yy - 50), (px, yy)], fill=(230, 60, 60, 255)); d.ellipse((px - 11, yy - 73, px + 11, yy - 51), fill=WHITE + (255,))
    # cidade em grande à direita do mapa
    kc = eio((t - tp - .05) / .35)
    if kc > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); xr = 590
        dl.text((xr + 30 * (1 - kc), 600), E.get('cidade', ''), font=fit(dl, E.get('cidade', ''), INTB, 116, 440), fill=WHITE + (255,), anchor='lm')
        dl.text((xr + 30 * (1 - kc), 700), E.get('pais', ''), font=fit(dl, E.get('pais', ''), MONOB, 54, 420), fill=PH + (255,), anchor='lm')
        for j, s in enumerate(E.get('lado', [])):
            kj = eio((t - tp - .3 - .15 * j) / .3)
            dl.text((xr, 800 + j * 62), s, font=fit(dl, s, CONDB, 40, 420), fill=(200, 215, 220, int(255 * kj)), anchor='lm')
        a = lay.getchannel('A').point(lambda v: int(v * kc)); lay.putalpha(a); im.alpha_composite(lay)
    # cartão da loja e do evento
    kk = eio((t - tcart) / .4)
    if kk > 0:
        y0 = 1080 + 60 * (1 - kk); lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((60, y0, 1020, y0 + 360), 26, fill=(8, 18, 16, 248), outline=PH + (255,), width=5)
        tem_logo = 'loja' in TERC
        xl = 260 if tem_logo else 100
        dl.text((xl, y0 + 78), E.get('loja', ''), font=fit(dl, E.get('loja', ''), INTB, 86, 1000 - xl), fill=WHITE + (255,), anchor='lm')
        for j, (s, cor) in enumerate(E.get('linhas', [])):
            kj = eio((t - tcart - .35 - .3 * j) / .25)
            col = PH if cor == 'verde' else (AMBER if cor == 'ambar' else (215, 226, 230))
            dl.text((100 if j else xl, y0 + 160 + j * 64), typed(s, tcart + .35 + .3 * j, t, 70), font=fit(dl, s, CONDB if j == 0 else COND, 42 if j == 0 else 38, 880 if j else 1000 - xl), fill=col + (int(255 * kj),), anchor='lm')
        a = lay.getchannel('A').point(lambda v: int(v * kk)); lay.putalpha(a); im.alpha_composite(lay)
        if tem_logo: circulo(im, 'loja', 160, y0 + 80, 150, kk, contorno=PH)
    topo_fala(im, t); selo_txt(im, E.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')
CENAS.update(mosaico=cena_mosaico, evento=cena_evento)

def _logo_circ(key, d, k, anel=(176, 138, 58)):
    """Logótipo (recorte circular do fundador) com revelação em máscara circular e anel fino na cor da marca; sem rodar,
    sem brilho, proporção intacta. k 0–1."""
    if key not in TERC: return None
    src = TERC[key]; c = src.resize((d, d), Image.LANCZOS); kk = eio(k)
    m = Image.new('L', (d * 2, d * 2), 0); rr = d * (.15 + .85 * kk)
    ImageDraw.Draw(m).ellipse((d - rr, d - rr, d + rr, d + rr), fill=255); m = m.resize((d, d), Image.LANCZOS)
    a = Image.composite(c.getchannel('A'), Image.new('L', (d, d), 0), m); c = c.copy(); c.putalpha(a)
    out = Image.new('RGBA', (d + 16, d + 16), (0, 0, 0, 0)); out.alpha_composite(c, (8, 8))
    if kk > .05: ImageDraw.Draw(out).ellipse((5, 5, d + 10, d + 10), outline=anel + (int(230 * kk),), width=4)
    return out
def cena_evento_v3(t, i):
    """Ficha do evento numa só composição (MC-EP09 v3): loja (logótipo + nome) → evento → cidade/país com mapa → data →
    números do torneio. p = [t0, 'evento_v3', t_logo, t_mapa, t_alfinete, t_num1, t_num2, t_realce]; D['evento'] (chaves *_v3)."""
    p = SEQ[i]; E = D[p[8]] if len(p) > 8 else D['evento']; t0, tl, tm, tp, tn1, tn2, tr = p[0], p[2], p[3], p[4], p[5], p[6], p[7]   # MC-EP11: p[8] = chave de outro evento
    lk = E.get('logo', 'loja')
    im = fundo(t); kp = eio((t - t0) / .3)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((60, 440, 1020, 1440), 28, fill=(5, 12, 14, int(238 * kp)), outline=(16, 185, 129, int(140 * kp)), width=3)
    dl.line((100, 790, 980, 790), fill=(16, 185, 129, int(70 * kp)), width=2); im.alpha_composite(lay)
    # 1 · loja: logótipo (máscara circular) + nome
    lg = _logo_circ(lk, 270, (t - tl) / .45, tuple(E.get('anel', (176, 138, 58)))) if t >= tl else None
    if lg is not None:
        im.alpha_composite(lg, (92, 472))
        if tr <= t < tr + .6:                                             # realce quando a voz diz o nome da loja
            kr = (t - tr) / .6; g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((92 + 4 - 14 * kr, 472 + 4 - 14 * kr, 92 + 282 + 14 * kr, 472 + 282 + 14 * kr), outline=(176, 138, 58, int(200 * (1 - kr))), width=4)
            im.alpha_composite(g)
    xl = 400 if lk in TERC else 100; d = ImageDraw.Draw(im, 'RGBA')
    kn = eio((t - tl - .2) / .3)
    if kn > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        for j, w_ in enumerate(E.get('loja_linhas', [E.get('loja', '')])):
            dl.text((xl + 24 * (1 - kn), 548 + j * 100), w_, font=fit(dl, w_, INTB, 104, 1000 - xl), fill=WHITE + (255,), anchor='lm')
        ev = E.get('evento_v3', ''); ke = eio((t - tl - .55) / .3)
        if ke > 0: dl.text((xl, 728), typed(ev, tl + .55, t, 60), font=fit(dl, ev, MONOB, 38, 1000 - xl), fill=PH + (int(255 * ke),), anchor='lm')
        a = lay.getchannel('A').point(lambda v: int(v * kn)); lay.putalpha(a); im.alpha_composite(lay)
    # 2 · onde: mapa pequeno + cidade/país + data
    if 'g' not in _MAPA: _MAPA['g'] = json.load(open(HERE + E['mapa'], encoding='utf-8'))['paises']
    G = _MAPA['g']; lo0, lo1, la0, la1 = E.get('caixa', [-10.2, -5.6, 36.6, 42.4]); cl = math.cos(math.radians((la0 + la1) / 2))
    bx0, by0, bw, bh = 100, 822, 300, 380; sc = min(bw / ((lo1 - lo0) * cl), bh / (la1 - la0))
    ox = bx0 + (bw - (lo1 - lo0) * cl * sc) / 2
    def P(lo, la): return (ox + (lo - lo0) * cl * sc, by0 + (la1 - la) * sc)
    km = eio((t - tm) / .5)
    if km > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((bx0 - 8, by0 - 8, bx0 + bw + 8, by0 + bh + 8), 18, fill=(8, 18, 20, 255), outline=(16, 185, 129, 90), width=2)
        for nome, rings in G.items():
            foco = nome == E.get('pais_mapa', 'Portugal')
            for r in rings:
                pts = [P(lo, la) for lo, la in r]
                dl.polygon(pts, fill=(16, 185, 129, 110) if foco else (24, 36, 42, 255), outline=PH + (255,) if foco else (70, 100, 105, 200))
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((bx0 - 6, by0 - 6, bx0 + bw + 6, by0 + bh + 6), 16, fill=255)
        lay.putalpha(Image.composite(lay.getchannel('A').point(lambda v: int(v * km)), Image.new('L', im.size, 0), m)); im.alpha_composite(lay)
        d = ImageDraw.Draw(im, 'RGBA'); d.text((bx0 + 10, by0 + bh - 8), E.get('credito_mapa', ''), font=F(COND, 20), fill=(120, 140, 150, int(220 * km)), anchor='ls')
    if t >= tp:
        px, py = P(*E['alfinete']); kq = (t - tp) / .3; d = ImageDraw.Draw(im, 'RGBA')
        drop = 0 if kq >= 1 else (1 - eio(kq)) * 90; bounce = 0 if kq < 1 else -8 * math.exp(-(t - tp - .3) * 10) * math.sin((t - tp - .3) * 30)
        for q in range(2):
            rr = ((t - tp) * 1.1 - q * .45) % 1.0
            if t - tp > q * .45: d.ellipse((px - 60 * rr, py - 24 * rr, px + 60 * rr, py + 24 * rr), outline=PH + (int(200 * (1 - rr)),), width=3)
        yy = py - drop + bounce; d.ellipse((px - 22, yy - 68, px + 22, yy - 24), fill=(230, 60, 60, 255), outline=WHITE + (255,), width=4)
        d.polygon([(px - 16, yy - 38), (px + 16, yy - 38), (px, yy)], fill=(230, 60, 60, 255)); d.ellipse((px - 8, yy - 54, px + 8, yy - 38), fill=WHITE + (255,))
    kc = eio((t - tp - .05) / .35)
    if kc > 0:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); xr = 450
        dl.text((xr + 24 * (1 - kc), 880), E.get('cidade', ''), font=fit(dl, E.get('cidade', ''), INTB, 112, 540), fill=WHITE + (255,), anchor='lm')
        dl.text((xr + 24 * (1 - kc), 975), E.get('pais', ''), font=fit(dl, E.get('pais', ''), MONOB, 52, 520), fill=PH + (255,), anchor='lm')
        kd = eio((t - tp - .4) / .3)
        dl.text((xr, 1090), E.get('data_v3', ''), font=fit(dl, E.get('data_v3', ''), INTB, 76, 520), fill=(236, 241, 245, int(255 * kd)), anchor='lm')
        a = lay.getchannel('A').point(lambda v: int(v * kc)); lay.putalpha(a); im.alpha_composite(lay)
    # 3 · números do torneio (dois blocos)
    d = ImageDraw.Draw(im, 'RGBA')
    for j, (tt_, (big, sub)) in enumerate(zip((tn1, tn2), E.get('numeros_v3', []))):
        k = eio((t - tt_) / .25)
        if k <= 0: continue
        x0 = 100 if j == 0 else 545; w = 435 if j == 0 else 435; y0 = 1236 + 20 * (1 - k)
        d.rounded_rectangle((x0, y0, x0 + w, y0 + 170), 20, fill=(8, 20, 16, int(250 * k)), outline=(PH if j == 0 else EM) + (int(255 * k),), width=4)
        fb = fit(d, big, INTB, int(84 * (1.12 - .12 * k)), w - 40); d.text((x0 + w / 2, y0 + 66), big, font=fb, fill=(PH if j == 0 else WHITE) + (int(255 * k),), anchor='mm')
        d.text((x0 + w / 2, y0 + 136), sub, font=fit(d, sub, MONOB, 34, w - 30), fill=(200, 215, 220, int(255 * k)), anchor='mm')
    topo_fala(im, t); selo_txt(im, E.get('selo', D.get('selo_fonte', ''))); return im.convert('RGB')
CENAS.update(evento_v3=cena_evento_v3)

# ---------- acabamento (MC-EP09 v2): abalo de câmara nos impactos e transição rápida entre cenas; só com
# D['abalos'] / D['transicoes'] (os outros episódios não mudam) ----------
_frame_base = frame
def frame(t):
    im = _frame_base(t)
    tr = D.get('transicoes')
    if tr:
        i = plano_em(t); p = SEQ[i]; dur = tr.get('dur', .16)
        if i > 0 and p[0] <= t < p[0] + dur and p[1] not in tr.get('sem', []) and SEQ[i - 1][1] not in tr.get('sem', []):
            k = (t - p[0]) / dur; prev = _frame_base(p[0] - 1 / FPS)
            sh = int(W * .18 * (1 - eio(k))); nv = Image.new('RGB', (W, H), BG)
            nv.paste(im.crop((0, 0, W - sh, H)), (sh, 0)) if sh else nv.paste(im)
            a = prev.crop((0, 0, W, H)).filter(ImageFilter.BoxBlur(6)); im = Image.blend(a, nv, eio(k) * .85 + .15)
    for ta, amp in D.get('abalos', []):
        ta = _tempo(ta) if isinstance(ta, str) else ta
        if ta <= t < ta + .35:
            e = math.exp(-(t - ta) * 12) * amp; dx, dy = int(e * math.sin((t - ta) * 90)), int(e * math.cos((t - ta) * 77))
            if dx or dy:
                z = 1.0 + .02 * e / max(1, amp); bw, bh = int(W * z), int(H * z); big = im.resize((bw, bh), Image.BILINEAR)
                im = big.crop(((bw - W) // 2 - dx, (bh - H) // 2 - dy, (bw - W) // 2 - dx + W, (bh - H) // 2 - dy + H))
    return im

# ---------- formato «aposta» (PROMPT_MESTRE_MONTAGEM.md, 08/12/2026; 1.º episódio: MC-PAU03, 09/12/2026) ----------
# Só com "formato": "aposta" no episodio.json e/ou com as cenas abaixo na seq; os episódios antigos não mudam.
# Sem legenda da narração no topo: o texto principal de cada cena já é a fala (o prompt proíbe duplicar o título).
# Cor = estado: verde acerto, vermelho erro, âmbar pendente, branco/cinza neutro. Um texto principal por vez.
RED = (232, 64, 52)
ESTADO_COR = {'acerto': PH, 'erro': RED, 'pendente': AMBER, 'neutro': WHITE}
AP = D.get('aposta', {})
CLASSICO = AP.get('estilo') == 'classico'                          # fundador 09/12/2026 23:44: «mudar esse estilo para o que tínhamos antes»: chuva, legenda no topo, fecho; sem glitch nem loop
def _cor(x): return ESTADO_COR.get(x, x if isinstance(x, tuple) else WHITE)
def glitch(im, k, seed=0, forca=False):
    """Glitch/CRT curto (só veredito, erro e cobrança): separação RGB e faixas deslocadas, intensidade k 0–1."""
    im = im.convert('RGB')
    if k <= 0.01 or (CLASSICO and not forca): return im
    r, g, b = im.split(); o = int(16 * k)
    im = Image.merge('RGB', (r.transform(im.size, Image.AFFINE, (1, 0, -o, 0, 1, 0)), g, b.transform(im.size, Image.AFFINE, (1, 0, o, 0, 1, 0))))
    rg = np.random.default_rng(seed); a = np.asarray(im).copy()
    for _ in range(int(7 * k)):
        y0 = int(rg.integers(0, H - 60)); hh = int(rg.integers(8, 60)); dx = int(rg.integers(-60, 60) * k)
        a[y0:y0 + hh] = np.roll(a[y0:y0 + hh], dx, axis=1)
    return Image.fromarray(a)
def rodape(im, txt=None):
    """Rodapé fixo da série (zona segura): META EM CURTO + ID da aposta."""
    if 'rodape' in AP and not AP['rodape'] and not txt: return             # rodapé desligado (MC-PAU03, 10/12: texto redundante)
    d = ImageDraw.Draw(im, 'RGBA'); s = txt or AP.get('rodape', 'META EM CURTO')
    d.rounded_rectangle((80, 1500, 1000, 1556), 12, fill=(5, 10, 16, 225))
    d.text((540, 1528), s, font=fit(d, s, INTB, 34, 880), fill=(180, 196, 202), anchor='mm')
def caixa_cinza(im, linhas, y, cores=None, size=60, k=1.0):
    """Texto principal: caixa cinza com texto branco (ou cor do estado), centrada; devolve o fundo da caixa."""
    d = ImageDraw.Draw(im, 'RGBA'); fs = [fit(d, l, INTB, size if j == 0 else int(size * .72), 900) for j, l in enumerate(linhas)]
    hs = [f.size * 1.18 for f in fs]; w = max(d.textlength(l, font=f) for l, f in zip(linhas, fs)) + 70; h = sum(hs) + 36
    yy = y + 14 * (1 - k); d.rounded_rectangle((540 - w / 2, yy, 540 + w / 2, yy + h), 20, fill=(58, 62, 66, int(235 * k)))
    cy = yy + 18
    for j, (l, f) in enumerate(zip(linhas, fs)):
        col = _cor((cores or [])[j]) if cores and j < len(cores) else WHITE
        d.text((540, cy + hs[j] / 2), l, font=f, fill=col + (int(255 * k),), anchor='mm'); cy += hs[j]
    return yy + h
_FA = None; _CM = None
def fundo_aposta(t=0.0):
    """Fundo liso do terminal (sem chuva de código constante: CONTEXTO §0), com vinheta e linhas de CRT."""
    global _FA, _CM
    if CLASSICO and AP.get('chuva') is not None:                       # MC-PAU03 (10/12 01:38): chuva baixa e só nas bordas; a carta é o mais limpo do frame
        if _FA is None: _FA = term_finish(Image.new('RGB', (W, H), (8, 14, 20))).convert('RGBA')
        if _CM is None:
            x = np.abs(np.arange(W) - W / 2) / (W / 2); col = np.clip((x - .35) / .5, 0, 1) ** 1.2
            _CM = Image.fromarray((np.tile(col, (H, 1)) * 255 * AP['chuva']).astype(np.uint8))
        return Image.composite(fundo(t).convert('RGBA'), _FA, _CM)
    if CLASSICO: return fundo(t)
    if _FA is None: _FA = term_finish(Image.new('RGB', (W, H), (8, 14, 20))).convert('RGBA')
    return _FA.copy()
def _tubo_perto(t, t0, expr, tela, z0=1.3, z1=1.24):
    """TUBO em plano próximo (zoom ≤ 1,3: o monitor fica inteiro, sem cortar o chassi)."""
    return tubo_falando(t, expr, zoom=z0 + (z1 - z0) * ease((t - t0) / 2.5), tela=tela)
def cena_veredito(t, i):
    """Quadro 0: TUBO a reagir em plano próximo + veredito dominante (AP['veredito'] = [linha grande, linha 2], AP['estado'])."""
    p = SEQ[i]; est = p[2] if len(p) > 2 else AP.get('estado', 'acerto'); col = _cor(est); tl = AP.get('tela', ['ACERTEI'])
    tela = [(tl[0], 56, col)] + [(x, 32, WHITE) for x in tl[1:]]
    if AP.get('carta_q0'):                                             # MC-PAU03 (10/12/2026): a carta real já no quadro 0, ao lado do TUBO inteiro
        tb = tubo_falando(t, 'confiante' if est != 'erro' else 'desconfiado', tela=tela).crop((200, 130, 860, 1450))
        sc = AP.get('carta_q0_tubo', .86); tb = tb.resize((int(tb.width * sc), int(tb.height * sc)), Image.LANCZOS)
        a = np.asarray(tb.convert('RGB')).astype(np.int16); bg = a[8:40, 8:40].reshape(-1, 3).mean(0)   # fundo da imagem-mestra → transparente
        dist = np.abs(a - bg).sum(2); al = np.clip((dist - 18) * 9, 0, 255).astype(np.uint8)
        m = Image.new('L', tb.size, 0); ImageDraw.Draw(m).rounded_rectangle((10, 10, tb.width - 10, tb.height - 10), 50, fill=255)
        m = Image.fromarray(np.minimum(al, np.asarray(m.filter(ImageFilter.GaussianBlur(10)))))
        im = fundo(t) if CLASSICO else fundo_aposta(t); im.paste(tb.convert('RGB'), (10, 210), m)
        k = 1.0; cw = AP.get('carta_q0_w', 430); c = card_img('A', cw)   # parada desde o quadro 0 (sem salto)
        c = c.rotate(-4, resample=Image.BICUBIC, expand=True); im.alpha_composite(c, (int(1080 - c.width - 22), int(400 + 20 * (1 - k))))
    else: im = _tubo_perto(t, p[0], 'confiante' if est != 'erro' else 'desconfiado', tela)
    caixa_cinza(im, AP.get('veredito', ['ACERTEI']), AP.get('veredito_y', 1130), [est, 'neutro'], AP.get('veredito_size', 118))
    d = ImageDraw.Draw(im, 'RGBA'); s = AP.get('selo', '')
    if s:
        f = fit(d, s, INTB, 34, 700); wd = d.textlength(s, font=f) + 44
        d.rounded_rectangle((540 - wd / 2, 1405, 540 + wd / 2, 1461), 14, fill=(8, 16, 20, 235), outline=col + (255,), width=3)
        d.text((540, 1433), s, font=f, fill=col + (255,), anchor='mm')
    rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA'))
    k = 0.0 if t < 0.06 else max(0, 1 - (t - 0.06) / 0.3)            # glitch curto logo depois do quadro 0 (o quadro 0 fica limpo)
    return glitch(im, k, int(t * 30))
_COR_CARTA = {}
COR_IDENTIDADE = {'W': (255, 232, 196), 'U': (70, 145, 255), 'B': (140, 90, 190), 'R': (240, 72, 52), 'G': (60, 205, 110),
                  'M': (226, 186, 92), 'C': (205, 210, 220)}                  # regra permanente (fundador, 10/12/2026 01:38)
def cor_carta(lado='A'):
    """Cor do brilho: pela identidade de cor (AP['cores'], ex. "UB"; várias = dourado contido; "" ou "C" = prateado), ou, sem ela,
    a cor dominante da moldura da carta (anel entre 3 % e 9 % da borda, sem pretos), com mais saturação."""
    if lado in _COR_CARTA: return _COR_CARTA[lado]
    if 'cores' in AP:
        c = AP['cores'].upper().replace('C', ''); k = 'C' if not c else (c if len(c) == 1 else 'M')
        _COR_CARTA[lado] = COR_IDENTIDADE[k]; return _COR_CARTA[lado]
    a = np.asarray(card_img(lado, 300).convert('RGB')).astype(float); h, w = a.shape[:2]
    m = np.zeros((h, w), bool); i0, i1 = int(w * .03), int(w * .09)
    m[i0:h - i0, i0:i1] = m[i0:h - i0, w - i1:w - i0] = True
    px = a[m]; px = px[px.sum(1) > 120]; c = np.median(px, 0) if len(px) else np.array([200, 200, 200])
    g = c.mean(); c = np.clip(g + (c - g) * 1.6, 0, 255); c = c * (235 / max(1, c.max()))
    _COR_CARTA[lado] = tuple(int(x) for x in c); return _COR_CARTA[lado]
def luz_borda(im, box, t, col, t0=None):
    """Brilho da referência do fundador (10/12/2026): halo justo à borda da carta, na cor da carta, sem raios; na entrada (t0)
    acende forte e assenta em 0,45 s (feedback visual)."""
    x0, y0, x1, y1 = box; w = x1 - x0; kp = max(0.0, 1 - (t - t0) / .45) if t0 is not None and t >= t0 else 0.0
    fi = AP.get('luz_int', 1.0) * (.72 if col in (COR_IDENTIDADE['W'], COR_IDENTIDADE['M'], COR_IDENTIDADE['C']) else 1.0)
    pz = AP.get('luz_pulso', 1.4); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); r = w * .05
    for e, a, b in ((w * .07 + 40 * kp, 120, 34), (w * .025 + 14 * kp, 200, 10)):
        d.rounded_rectangle((x0 - e, y0 - e, x1 + e, y1 + e), r + e, fill=col + (int(min(255, a * fi * (1 + pz * kp))),))
    L = L.filter(ImageFilter.GaussianBlur(max(10, w * .045))); im.alpha_composite(L)
def luz_atras(im, box, t, col=None, t0=None):
    """Contraluz: halo e raios suaves que saem de trás da carta (desenhar ANTES da carta). AP['luz'] = cor; pulsa devagar.
    Com AP['luz_estilo'] = 'borda': brilho justo à borda, na cor da carta (AP['luz'] = 'auto'), com impulso na entrada."""
    if not AP.get('luz'): return
    if AP.get('luz_estilo') == 'borda':
        return luz_borda(im, box, t, col or (cor_carta() if AP['luz'] == 'auto' else tuple(AP['luz'])), t0)
    col = col or tuple(AP['luz']); x0, y0, x1, y1 = box; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, h = x1 - x0, y1 - y0
    fi, fr, ex = AP.get('luz_int', 1.0), AP.get('luz_raios', 1.0), AP.get('luz_alcance', 1.0)   # 10/12: versão discreta por parâmetros
    pu = .85 + .15 * math.sin(t * 2.4) if fi >= 1 else .93 + .07 * math.sin(t * 1.6); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k, a in ((1.55, 50), (1.28, 90), (1.1, 140)):
        k = 1 + (k - 1) * ex; d.ellipse((cx - w * k / 2, cy - h * k / 2, cx + w * k / 2, cy + h * k / 2), fill=col + (int(a * pu * fi),))
    L = L.filter(ImageFilter.GaussianBlur(max(30, w / 7)))
    R = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(R); n = 14; rr = max(w, h) * 1.05; ang0 = t * 0.25
    for j in range(n):
        a1 = ang0 + j * 2 * math.pi / n; a2 = a1 + math.pi / n * .45
        if fr > 0: dr.polygon([(cx, cy), (cx + rr * math.cos(a1), cy + rr * math.sin(a1)), (cx + rr * math.cos(a2), cy + rr * math.sin(a2))], fill=col + (int(38 * pu * fr),))
    R = R.filter(ImageFilter.GaussianBlur(10 if fr >= 1 else 22)); im.alpha_composite(R); im.alpha_composite(L)
def card_luz(im, w, x, y, t, t0=None):
    """Carta grande com contraluz; com t0, a entrada tem impulso de luz e de escala (+6 % → 0 em 0,3 s). Devolve a caixa ocupada."""
    if t0 is not None and AP.get('luz_estilo') == 'borda' and t >= t0:
        z = 1 + .06 * max(0.0, 1 - (t - t0) / .3); w2 = w * z; x, y = x - (w2 - w) / 2, y - (w2 - w) * 1040 / 745 / 2; w = w2
    c = card_img('A', w); luz_atras(im, (x, y, x + c.width, y + c.height), t, t0=t0); im.alpha_composite(c, (int(x), int(y))); return (x, y, x + c.width, y + c.height)
def cena_heroi(t, i):
    """Quadro 0 (MC-PAU03, 10/12/2026): a carta real gigante tem a hierarquia toda enquanto o TUBO fala (só voz);
    carimbo do veredito por cima (AP['carimbo']) e selo por baixo. A seguir, `tubo_abertura` leva a carta para o ecrã do TUBO."""
    p = SEQ[i]; im = fundo(t) if CLASSICO else fundo_aposta(t); est = AP.get('estado', 'acerto'); col = _cor(est)
    hx, hy, hw = AP.get('heroi', (150, 420, 780)); z = 1 + 0.03 * ease((t - p[0]) / 2.5); w = hw * z
    if AP.get('luz_estilo') == 'borda': w *= 1 + .05 * max(0.0, 1 - (t - p[0]) / .3)    # impulso de entrada (o quadro 0 já lê bem)
    c = card_img('A', w); cx0, cy0 = int(hx + hw / 2 - c.width / 2), int(hy + (hw * 1040 / 745) / 2 - c.height / 2)
    if AP.get('luz'): luz_atras(im, (cx0, cy0, cx0 + c.width, cy0 + c.height), t, t0=p[0])
    im.alpha_composite(c, (cx0, cy0))
    if not AP.get('luz'): glow_box(im, (int(hx), int(hy), int(hx + hw), int(hy + hw * 1040 / 745)))
    cb = AP.get('carimbo')
    if cb:                                                             # carimbo: já no quadro 0, assenta em 0,18 s
        ks = 1 + 0.18 * max(0, 1 - (t - p[0]) / .18); f = F(INTB, int(AP.get('carimbo_size', 150) * ks))
        tmp = Image.new('RGBA', (1000, 360), (0, 0, 0, 0)); dt = ImageDraw.Draw(tmp); tw = dt.textlength(cb, font=f)
        dt.rounded_rectangle((500 - tw / 2 - 40, 180 - f.size * .62, 500 + tw / 2 + 40, 180 + f.size * .62), 26, fill=(5, 12, 8, 215), outline=col + (255,), width=10)
        dt.text((500, 180), cb, font=f, fill=col + (255,), anchor='mm'); tmp = tmp.rotate(AP.get('carimbo_rot', 8), resample=Image.BICUBIC)
        im.alpha_composite(tmp, (40, int(hy + hw * 1040 / 745 * AP.get('carimbo_y', .33) - 180)))
    d = ImageDraw.Draw(im, 'RGBA'); sl = AP.get('selo', '')
    if sl:
        f = fit(d, sl, INTB, 38, 900); wd = d.textlength(sl, font=f) + 50; y = hy + hw * 1040 / 745 + 22
        d.rounded_rectangle((540 - wd / 2, y, 540 + wd / 2, y + 62), 14, fill=(8, 16, 20, 235), outline=col + (255,), width=3)
        d.text((540, y + 31), sl, font=f, fill=col + (255,), anchor='mm')
    topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
def cena_confronto(t, i):
    """Prova: a carta da aposta e dois blocos em confronto (AP['confronto'] = {'a': [rótulo, grande, sub, estado], 'b': [...]}); p[2] = entrada do B."""
    p = SEQ[i]; im = fundo_aposta(t); cf = AP.get('confronto', {}); tb = p[2] if len(p) > 2 else p[0] + 1.0
    k = eio((t - p[0]) / .35); cw0 = AP.get('confronto_carta_w', 330); w = cw0 + 30 * k; cy = AP.get('confronto_carta_y', 440)
    if AP.get('luz'): card_luz(im, w, 540 - w / 2, cy, t, p[0])
    else: c = card_img('A', w); im.alpha_composite(c, (int(540 - c.width / 2), cy))
    bh = AP.get('confronto_box_h', 330)
    by = AP.get('confronto_y', 960)
    d = ImageDraw.Draw(im, 'RGBA')
    if AP.get('confronto_linha'):                                      # MC-PAU03 (10/12 01:38): «FICA = FICOU» numa linha curta + selo pequeno
        y = by; ka = eio((t - p[0] - .2) / .25); kb = eio((t - tb) / .25); ca = _cor(cf['a'][3] if t < tb else cf.get('a_depois', cf['a'][3])); cb_ = _cor(cf['b'][3])
        f = F(INTB, 150)
        if ka > 0: d.text((300, y), cf['a'][1], font=f, fill=ca + (int(255 * ka),), anchor='mm')
        if kb > 0:
            d.text((540, y), '=', font=f, fill=WHITE + (int(255 * kb),), anchor='mm')
            d.text((790, y), cf['b'][1], font=fit(d, cf['b'][1], INTB, 150, 420), fill=cb_ + (int(255 * kb),), anchor='mm')
        sl = AP.get('confronto_selo')
        if sl and ka > 0:
            fs_ = fit(d, sl, INTB, 34, 860); wd = d.textlength(sl, font=fs_) + 44
            d.rounded_rectangle((540 - wd / 2, y + 110, 540 + wd / 2, y + 166), 14, fill=(8, 16, 20, int(235 * ka)))
            d.text((540, y + 138), sl, font=fs_, fill=(190, 205, 210, int(255 * ka)), anchor='mm')
        rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
    for j, key in enumerate(('a', 'b')):
        if key not in cf: continue
        rot, big, sub, est = cf[key]; t0 = p[0] + .25 if j == 0 else tb; kk = eio((t - t0) / .28)
        if kk <= 0: continue
        if j == 0 and t >= tb and cf.get('a_depois'): est = cf['a_depois']           # a previsão muda de cor quando chega o resultado
        col = _cor(est); x0 = 80 if j == 0 else 556; y0 = by + 30 * (1 - kk)
        d.rounded_rectangle((x0, y0, x0 + 444, y0 + bh), 22, fill=(8, 14, 18, int(245 * kk)), outline=col + (int(255 * kk),), width=5)
        d.text((x0 + 222, y0 + 52 * bh / 330), rot, font=fit(d, rot, INTB, 34, 400), fill=(190, 205, 210, int(255 * kk)), anchor='mm')
        d.text((x0 + 222, y0 + (165 if sub else bh * .62)), big, font=fit(d, big, INTB, int(120 * (1.15 - .15 * kk)), 400), fill=col + (int(255 * kk),), anchor='mm')
        if sub: d.text((x0 + 222, y0 + 272), sub, font=fit(d, sub, INTB, 30, 400), fill=WHITE + (int(255 * kk),), anchor='mm')
    if t >= tb + .2 and cf.get('meio'):
        km = eio((t - tb - .2) / .2); s = cf['meio']; d.ellipse((540 - 44, by + bh * .55 - 44, 540 + 44, by + bh * .55 + 44), fill=(5, 10, 16, int(255 * km)), outline=PH + (int(255 * km),), width=4)
        d.text((540, by + bh * .55), s, font=F(INTB, 52), fill=PH + (int(255 * km),), anchor='mm')
    fc = AP.get('fonte_curta')                                         # fonte curta só no plano da prova; metodologia no comentário
    if fc: d.text((540, 330), fc, font=fit(d, fc, INTB, 34, 900), fill=(170, 186, 192), anchor='mm')
    rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
def cena_consequencia(t, i):
    """Consequência na mesa: a carta grande e uma frase em caixa cinza (AP['consequencia'] = linhas, AP['consequencia_cor'])."""
    p = SEQ[i]; im = fundo_aposta(t); k = eio((t - p[0]) / .35); w = AP.get('consequencia_carta_w', 470) + 40 * ease((t - p[0]) / 3)
    if AP.get('luz'): bx = card_luz(im, w, 540 - w / 2, AP.get('consequencia_carta_y', 430), t, p[0])
    else: c = card_img('A', w); im.alpha_composite(c, (int(540 - c.width / 2), 430))
    linhas = AP.get('consequencia_classico' if CLASSICO else 'consequencia', AP.get('consequencia', []))
    if not linhas: yb = AP.get('consequencia_box_y', 1140) - 26                 # sem caixa: só o dado extra (a legenda já diz a frase)
    else: yb = caixa_cinza(im, linhas, AP.get('consequencia_box_y', 1140), AP.get('consequencia_cor'), 58, eio((t - p[0] - .3) / .3))
    ex = AP.get('consequencia_extra')                                  # segundo dado a meio do bloco (o bloco não fica parado)
    if ex and t >= p[0] + ex[0]:
        ke = eio((t - p[0] - ex[0]) / .3); de = ImageDraw.Draw(im, 'RGBA'); fe = fit(de, ex[1], INTB, 40, 860); we = de.textlength(ex[1], font=fe) + 50
        de.rounded_rectangle((540 - we / 2, yb + 26, 540 + we / 2, yb + 92), 16, fill=(30, 22, 4, int(240 * ke)), outline=AMBER + (int(255 * ke),), width=3)
        de.text((540, yb + 59), ex[1], font=fe, fill=AMBER + (int(255 * ke),), anchor='mm')
    rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
def cena_placar(t, i):
    """Placar acumulado (AP['placar'] = {'antes': [a, e, p], 'meio': [...], 'depois': [...]}, tirado de ciclo.py placar) e a nova aposta.
    p[2] = quando o placar passa de antes a meio (conferência); p[3] = nova aposta (meio → depois + cartão âmbar)."""
    p = SEQ[i]; im = fundo_aposta(t); pl = AP.get('placar', {}); ta = p[2] if len(p) > 2 else p[0] + .6; tn = p[3] if len(p) > 3 else 99
    est = pl['antes'] if t < ta else (pl.get('meio', pl['depois']) if t < tn else pl['depois'])
    dy = 110 if CLASSICO else 0                                        # estilo clássico: espaço para a legenda no topo
    d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((70, 440 + dy, 1010, 900 + dy), 26, fill=(5, 10, 16, 232))
    if AP.get('placar_titulo', 'PLACAR DO TUBO'): d.text((540, 500 + dy), AP.get('placar_titulo', 'PLACAR DO TUBO'), font=F(INTB, 44), fill=(190, 205, 210), anchor='mm')
    ant = pl['antes'] if t < tn else pl.get('meio', pl['antes'])
    for j, (rot, col) in enumerate((('ACERTOS', PH), ('ERROS', RED), ('PENDENTES', AMBER))):
        x = 230 + 310 * j; mud = est[j] != (pl['antes'][j] if t < tn else pl.get('meio', pl['antes'])[j]); t_m = ta if t < tn else tn
        z = 1 + (0.22 * max(0, 1 - (t - t_m) / .35) if mud and t >= t_m else 0)
        d.text((x, 690 + dy), str(est[j]), font=F(INTB, int(190 * z)), fill=col, anchor='mm')
        d.text((x, 830 + dy), rot, font=fit(d, rot, INTB, 40, 290), fill=col, anchor='mm')
    if t >= tn and AP.get('nova_carta'):                              # a nova aposta é sobre a carta: a carta entra grande com contraluz âmbar
        kc = eio((t - tn) / .3); nw, ny = AP['nova_carta']; nv = AP.get('nova', [])
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); x = 540 - nw / 2; yy = ny + 40 * (1 - kc)
        c = card_img('A', nw); luz_atras(L, (x, yy, x + c.width, yy + c.height), t, AMBER, t0=tn); L.alpha_composite(c, (int(x), int(yy)))
        dl = ImageDraw.Draw(L, 'RGBA')
        if nv:
            f = fit(dl, nv[0], INTB, 44, 860); wv = dl.textlength(nv[0], font=f) + 50; yv = yy - 78
            dl.rounded_rectangle((540 - wv / 2, yv, 540 + wv / 2, yv + 64), 16, fill=(30, 22, 4, 245), outline=AMBER + (255,), width=4)
            dl.text((540, yv + 32), nv[0], font=f, fill=AMBER, anchor='mm')
        a_ = L.getchannel('A').point(lambda v: int(v * kc)); L.putalpha(a_); im.alpha_composite(L)
    elif t >= tn:
        kc = eio((t - tn) / .3); nv = AP.get('nova', [])
        y = 980 + dy + 30 * (1 - kc); d.rounded_rectangle((90, y, 990, y + 80 + 78 * max(1, len(nv) - 1)), 22, fill=(30, 22, 4, int(245 * kc)), outline=AMBER + (int(255 * kc),), width=5)
        for j, s in enumerate(nv):
            d.text((540, y + 46 + j * 78), s, font=fit(d, s, INTB, 46 if j == 0 else 56, 840), fill=(AMBER if j == 0 else WHITE) + (int(255 * kc),), anchor='mm')
    rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA'))
    out = im.convert('RGB')
    return glitch(out, max(0, 1 - (t - tn) / .25) * .6, int(t * 30)) if 0 <= t - tn < .25 else out
def cena_rota(t, i):
    """Consequência em mapa (MC-EP13, 22/12/2026): de onde sai a vaga para onde ela leva. AP['rota'] = {'mapa', 'caixa': [lo0, lo1, la0, la1],
    'de': [nome, lon, lat, país], 'para': [...], 'credito'}; p[2] = início do arco, p[3] = chegada; AP['rota_extra'] = selo que entra na chegada."""
    p = SEQ[i]; R = AP['rota']; ta, tb = p[2], p[3]; im = fundo_aposta(t); km = eio((t - p[0]) / .4)
    if 'rota' not in _MAPA: _MAPA['rota'] = json.load(open(HERE + R['mapa'], encoding='utf-8'))['paises']
    lo0, lo1, la0, la1 = R['caixa']; cl = math.cos(math.radians((la0 + la1) / 2)); bx0, by0, bw, bh = 70, 440, 940, 800
    sc = max(bw / ((lo1 - lo0) * cl), bh / (la1 - la0)) * (1 + .04 * ease((t - p[0]) / 4)); cx, cy = (lo0 + lo1) / 2, (la0 + la1) / 2
    def P(lo, la): return (540 + (lo - cx) * cl * sc, by0 + bh / 2 - (la - cy) * sc)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay); dl.rectangle((bx0, by0, bx0 + bw, by0 + bh), fill=(5, 12, 16, 255))
    for nome, rings in _MAPA['rota'].items():
        foco = nome == R['de'][3] or (nome == R['para'][3] and t >= tb)
        for r in rings: dl.polygon([P(lo, la) for lo, la in r], fill=(92, 104, 110, 255) if foco else (24, 36, 42, 255), outline=(150, 165, 172, 255) if foco else (62, 84, 92, 255))
    (x0, y0), (x1, y1) = P(*R['de'][1:3]), P(*R['para'][1:3]); q = ease((t - ta) / max(.01, tb - ta)); mx, my = (x0 + x1) / 2, min(y0, y1) - 170
    def B(u): return ((1 - u) ** 2 * x0 + 2 * u * (1 - u) * mx + u * u * x1, (1 - u) ** 2 * y0 + 2 * u * (1 - u) * my + u * u * y1)
    if t >= ta:
        pts = [B(q * j / 40) for j in range(41)]; dl.line(pts, fill=WHITE + (255,), width=9, joint='curve'); xx, yy = pts[-1]; dl.ellipse((xx - 15, yy - 15, xx + 15, yy + 15), fill=WHITE + (255,))
    for (nome, *_), x, y, t0, anc in ((R['de'], x0, y0, p[0] + .1, 'lm'), (R['para'], x1, y1, tb - .05, 'mm')):
        k = eio((t - t0) / .25)
        if k <= 0: continue
        rr = ((t - t0) * 1.1) % 1.0; dl.ellipse((x - 55 * rr, y - 55 * rr, x + 55 * rr, y + 55 * rr), outline=WHITE + (int(200 * (1 - rr)),), width=4)
        dl.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(230, 60, 60, 255), outline=WHITE + (255,), width=4)
        f = F(INTB, 58); w = dl.textlength(nome, font=f); tx = x - 40 if anc == 'lm' else min(x - w / 2, bx0 + bw - w - 34); ty = y + 74
        dl.rounded_rectangle((tx - 18, ty - 40, tx + w + 18, ty + 40), 14, fill=(5, 10, 16, 235)); dl.text((tx, ty), nome, font=f, fill=WHITE + (255,), anchor='lm')
    dl.text((bx0 + bw - 18, by0 + bh - 14), R.get('credito', 'Mapa: Natural Earth'), font=F(COND, 24), fill=(150, 165, 172, 255), anchor='rs')
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((bx0, by0, bx0 + bw, by0 + bh), 26, fill=int(255 * km))
    im.paste(lay.convert('RGB'), (0, 0), m); ImageDraw.Draw(im, 'RGBA').rounded_rectangle((bx0, by0, bx0 + bw, by0 + bh), 26, outline=(150, 165, 172, int(170 * km)), width=3)
    if AP.get('rota_extra') and t >= tb: caixa_cinza(im, AP['rota_extra'], 1282, None, 62, eio((t - tb) / .25))
    rodape(im); topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
def _barras_ab(im, t, t0, t1=None):
    """A aposta em duas barras (AP['ab_barras'] = [[data, número, valor, estado], [data, número, valor, estado]]): a segunda é a aposta, a tracejado e em âmbar."""
    d = ImageDraw.Draw(im, 'RGBA'); base = 1010; mx = max(b[2] for b in AP['ab_barras'])
    for j, (rot, num, val, est) in enumerate(AP['ab_barras']):
        k = eio((t - (t1 if j and t1 is not None else t0 + .3 * j)) / .4)
        if k <= 0: continue
        col = _cor(est); x0 = 150 + 430 * j; h = 330 * val / mx * k; y0 = base - h
        if est == 'pendente':
            d.rectangle((x0, y0, x0 + 350, base), fill=(58, 43, 14, 255)); s = 26
            for a in range(0, 350, s * 2): d.line((x0 + a, y0, min(x0 + a + s, x0 + 350), y0), fill=col, width=7)
            for a in range(0, int(h), s * 2): [d.line((x, y0 + a, x, min(y0 + a + s, base)), fill=col, width=7) for x in (x0, x0 + 350)]
        else: d.rectangle((x0, y0, x0 + 350, base), fill=(150, 162, 168, 255))
        d.text((x0 + 175, y0 - 78), num, font=F(INTB, 140), fill=col, anchor='mm'); d.text((x0 + 175, base + 40), rot, font=fit(d, rot, INTB, 44, 380), fill=(200, 212, 218), anchor='mm')
    d.line((110, base, 970, base), fill=(150, 162, 168, 255), width=4)
def cena_ab(t, i):
    """Participação: TUBO + A/B do mesmo peso (AP['ab'] = [[letra, texto], [letra, texto]]) e, em p[2], «VOLTO DIA …» (AP['volto']).
    Últimos AP['loop'] s: volta ao quadro 0 com glitch (loop, sem fecho)."""
    p = SEQ[i]; tv = p[2] if len(p) > 2 else p[0] + 1.5; tl = AP.get('tela_ab', ['A OU B?'])      # tela_ab vazio: só as expressões do TUBO
    if AP.get('ab_barras'): im = fundo_aposta(t); _barras_ab(im, t, p[0], p[4] if len(p) > 4 else None)   # MC-EP13: a aposta é um número; p[3] = entrada do A/B, p[4] = 2.ª barra
    elif AP.get('ab_carta'):                                           # MC-PAU03 (10/12 01:38): nova aposta = a carta + data + A/B (sem o TUBO)
        im = fundo_aposta(t); cw, cy = AP['ab_carta']; card_luz(im, cw, 540 - cw / 2, cy, t, p[0])
    else: im = tubo_falando(t, AP.get('ab_expr', 'confiante'), zoom=1.0 + 0.04 * ease((t - p[0]) / 3), tela=[(tl[0], 56, AMBER)] if tl else None)
    d = ImageDraw.Draw(im, 'RGBA')
    for j, (l, s) in enumerate(AP.get('ab', [])):
        kk = eio((t - (p[3] if len(p) > 3 else p[0]) - .15 - .1 * j) / .25); x0 = 80 + 476 * j; y0 = AP.get('ab_y', 1000) + 20 * (1 - kk)
        d.rounded_rectangle((x0, y0, x0 + 444, y0 + 200), 22, fill=(8, 14, 18, int(245 * kk)), outline=WHITE + (int(255 * kk),), width=5)
        d.text((x0 + 60, y0 + 100), l, font=F(INTB, 110), fill=AMBER + (int(255 * kk),), anchor='mm')
        d.text((x0 + 270, y0 + 100), s, font=fit(d, s, INTB, 62, 300), fill=WHITE + (int(255 * kk),), anchor='mm')
    if t >= tv:
        kv = eio((t - tv) / .3); vt = AP.get('volto', ['VOLTO DIA [DATA]', 'PARA PRESTAR CONTAS'])
        caixa_cinza(im, vt, AP.get('volto_y', 1250), ['pendente', 'neutro'], AP.get('volto_size', 64), kv)
    rodape(im); CLASSICO and topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); out = im.convert('RGB')
    lp = AP.get('loop', .35); te = BEAT['END']
    if D.get('sem_fecho') and t >= te - lp:                                                   # loop: funde com o quadro 0 e o glitch do veredito
        k = (t - (te - lp)) / lp; out = Image.blend(out, frame(0.0), eio(k)); out = glitch(out, math.sin(math.pi * k) * .8, int(t * 30))
    return out
CENAS.update(heroi=cena_heroi, veredito=cena_veredito, confronto=cena_confronto, consequencia=cena_consequencia, placar=cena_placar, ab=cena_ab, rota=cena_rota)

# ---------- previsão do ano (MC-ESP05, 31/12/2026): cenas com o TUBO recortado e inteiro; dados em D['ano'] ----------
ANO = D.get('ano', {})
def _tubo_recorte(t, expr='confiante', tela=None, w=430, erro=False):
    """TUBO inteiro sem o fundo da imagem-mestra (não redesenha nada). erro = «erro de sistema»: o mesmo rosto, só com luz vermelha no ecrã e no LED."""
    tb = tubo_falando(t, expr, tela=tela).convert('RGB'); bg = np.asarray(tb.crop((208, 138, 240, 170))).reshape(-1, 3).mean(0)
    tb = tb.crop((200, 465, 860, 1535)); a = np.asarray(tb).astype(np.int16)
    al = np.clip((np.abs(a - bg).sum(2) - 18) * 9, 0, 255); al = np.where(a[..., 2] - a[..., 0] > 9, al * .16, al).astype(np.uint8)   # o halo azul da imagem-mestra não se recorta: quase some
    m = Image.fromarray(al).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)); fl = Image.new('L', (tb.width + 2, tb.height + 2), 0); fl.paste(m.point(lambda x: 255 if x > 60 else 0), (1, 1))
    ImageDraw.floodfill(fl, (0, 0), 128); den = fl.crop((1, 1, tb.width + 1, tb.height + 1)).point(lambda x: 0 if x == 128 else 255)   # buracos interiores ficam opacos
    m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(den.filter(ImageFilter.MinFilter(3))))).filter(ImageFilter.GaussianBlur(.8))
    if erro:
        ex = (int(SCR[0] - 200), int(SCR[1] - 465), int(SCR[2] - 200), int(SCR[3] - 465)); lx, ly = int(LED[0] - 200), int(LED[1] - 465)
        for bx in (ex, (lx - 40, ly - 40, lx + 40, ly + 40)):
            q = np.asarray(tb.crop(bx)).astype(np.float32); verde = np.clip((q[..., 1] - q[..., 0] - 6) / 14, 0, 1)[..., None]       # só os píxeis verdes (luz); o chassi não muda
            verm = np.stack([q[..., 1], q[..., 0] * .3, q[..., 0] * .3], 2); tb.paste(Image.fromarray(np.clip(q * (1 - verde) + verm * verde, 0, 255).astype(np.uint8)), bx[:2])
    tb = tb.convert('RGBA'); tb.putalpha(m); return tb.resize((int(w), int(tb.height * w / tb.width)), Image.LANCZOS)
def _tubo_em(im, t, x, y, **k):
    c = _tubo_recorte(t, **k); im.alpha_composite(c, (int(x), int(y + 5 * math.sin(t * 1.7)))); return c
def _txt(d, x, y, s, size, col=WHITE, a=255, maxw=900, anc='mm'):
    f = fit(d, s, INTB, size, maxw); d.text((x + 3, y + 4), s, font=f, fill=(0, 0, 0, int(a * .6)), anchor=anc); d.text((x, y), s, font=f, fill=tuple(col) + (int(a),), anchor=anc)
def _selo(d, cx, y, s, col, size=36, a=255, maxw=860):
    f = fit(d, s, INTB, size, maxw); w = d.textlength(s, font=f) + 48; h = f.size * 1.7
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), 14, fill=(8, 16, 20, int(238 * a / 255)), outline=tuple(col) + (int(a),), width=4); d.text((cx, y + h / 2), s, font=f, fill=tuple(col) + (int(a),), anchor='mm'); return y + h
def _carta_ano(im, t, c, x, y, w, t0=None, apag=0.0):
    """Carta real com o brilho da sua cor; apag 0–1 = apagada (cinzenta e escura)."""
    img = _carta_f(c['img'], w); h = img.height
    if apag < .98 and w > 90: luz_borda(im, (x, y, x + w, y + h), t, COR_IDENTIDADE[c['cor']], t0)
    if apag > 0:
        al = img.getchannel('A'); g = Image.blend(img.convert('RGB'), Image.blend(img.convert('L').convert('RGB'), Image.new('RGB', img.size, BG), .62), apag); img = g.convert('RGBA'); img.putalpha(al)
    im.alpha_composite(img, (int(x), int(y))); return h
def _fim_ano(im, t):
    topo_fala(im, t); marca(ImageDraw.Draw(im, 'RGBA')); return im.convert('RGB')
def cena_ano_gancho(t, i):
    """Quadro 0: as cartas dos quatro decks mais jogados + TUBO + a previsão. As cartas apagam uma a uma (ANO['apaga'] = tempos)."""
    im = fundo_aposta(t); C = ANO['mais_jogados']; w = 212; gap = 20; x0 = (W - 4 * w - 3 * gap) / 2; y = 480
    for j, c in enumerate(C):
        q = ease((t - _tempo(ANO['apaga'][j])) / .16); _carta_ano(im, t, c, x0 + j * (w + gap), y, w, apag=q)
        if 0 < q < 1: d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((x0 + j * (w + gap), y, x0 + j * (w + gap) + w, y + w * 1.396), 12, fill=(255, 255, 255, int(150 * (1 - q))))
    d = ImageDraw.Draw(im, 'RGBA'); _txt(d, 540, 818, ANO['rotulo_q0'], 38, (190, 205, 210))
    _tubo_em(im, t, 60, 930, expr='confiante', w=370)
    d = ImageDraw.Draw(im, 'RGBA'); z = 1 + .05 * max(0, math.sin((t - .2) * 3)) * math.exp(-t)
    _txt(d, 712, 1040, ANO['numero'], int(290 * z), AMBER, maxw=560); _txt(d, 700, 1215, ANO['numero_sub'], 46, WHITE, maxw=560); _selo(d, 700, 1290, ANO['selo'], AMBER, 38, maxw=540)
    return _fim_ano(im, t)
def cena_ano_torneios(t, i):
    """Os quatro torneios do ano novo (2 × 2): cada um entra e recebe o zero da previsão, em âmbar (por acontecer). p[2:] = entradas."""
    p = SEQ[i]; im = fundo_aposta(t); _tubo_em(im, t, 375, 1015, expr='desconfiado' if t < p[2] else 'confiante', w=330); d = ImageDraw.Draw(im, 'RGBA')
    for j, ev in enumerate(ANO['eventos']):
        k = eio((t - p[0] - .06 * j) / .25); x = 80 + 470 * (j % 2); y = 480 + 262 * (j // 2); kz = eio((t - p[2 + j]) / .16)
        d.rounded_rectangle((x, y, x + 450, y + 240), 22, fill=(8, 14, 18, int(245 * k)), outline=(AMBER if kz > 0 else GREY) + (int(255 * k),), width=5)
        _txt(d, x + 225, y + 48, ev['nome'], 42, WHITE, 255 * k, 420)
        if kz > 0: _txt(d, x + 225, y + 148, '0', int(150 * (1.5 - .5 * kz)), AMBER, 255 * kz)
    return _fim_ano(im, t)
def cena_ano_quadro(t, i):
    """Prova: quatro linhas (carta, evento, deck, número de jogadores) e o total. p[2:6] = entradas, p[6] = total."""
    p = SEQ[i]; im = fundo_aposta(t); y0 = 480; lh = 172
    for j, c in enumerate(ANO['mais_jogados']):
        k = eio((t - p[2 + j]) / .22)
        if k <= 0: continue
        y = y0 + j * lh; dx = int(60 * (1 - k)); d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((70 + dx, y, 1010 + dx, y + 158), 18, fill=(12, 20, 25, int(240 * k)))
        _carta_ano(im, t, c, 90 + dx, y + 8, 101, p[2 + j]); d = ImageDraw.Draw(im, 'RGBA')
        _txt(d, 220 + dx, y + 48, c['deck'], 46, WHITE, 255 * k, 440, 'lm'); _txt(d, 220 + dx, y + 108, c['evento'], 32, (170, 186, 192), 255 * k, 440, 'lm')
        _txt(d, 980 + dx, y + 48, c['n'], 38, WHITE, 255 * k, 300, 'rm'); kn = eio((t - p[2 + j] - .3) / .15); _txt(d, 980 + dx, y + 108, 'NÃO VENCEU', 34, (170, 186, 192), 255 * kn, 280, 'rm')
    k = eio((t - p[6]) / .2)
    _tubo_em(im, t, 80, 1180, expr='confiante', w=228)
    if k > 0: d = ImageDraw.Draw(im, 'RGBA'); _txt(d, 640, 1290, '0 DE 4', int(220 * (1.25 - .25 * k)), WHITE, 255 * k, 640); _txt(d, 640, 1420, ANO['total_sub'], 38, (190, 205, 210), 255 * k, 640)
    d = ImageDraw.Draw(im, 'RGBA'); _txt(d, 640, 1500, ANO['fonte'], 28, (150, 168, 174), 255, 640); return _fim_ano(im, t)
def cena_ano_duelo(t, i):
    """24 × 2: o mais jogado e o campeão do Mundial. p[2] = entrada do campeão."""
    p = SEQ[i]; im = fundo_aposta(t); A, B = ANO['duelo']; q = eio((t - p[2]) / .25)
    for j, (c, t0) in enumerate(((A, p[0]), (B, p[2]))):
        if t < t0: continue
        k = eio((t - t0) / .25); w = 400 * (1 + .07 * (1 - k)); x = 100 + 480 * j + (400 - w) / 2 + (240 * (1 - q) if j == 0 else 0); y = 490
        _carta_ano(im, t, c, x, y, w, t0, apag=.75 * q if j == 0 else 0); d = ImageDraw.Draw(im, 'RGBA'); cx = x + w / 2
        cor = WHITE if j or q < 1 else (150, 165, 172); _txt(d, cx, 1165, str(max(1, round(c['n'] * min(1, (t - t0) / 1.6))) if j == 0 else c['n']), 190, cor, 255 * k); _txt(d, cx, 1280, c['sub'], 38, cor, 255 * k, 420); _txt(d, cx, 1335, c['deck'], 38, (170, 186, 192), 255 * k, 420)
        if j: _selo(d, cx, 1375, 'CAMPEÃO', WHITE, 44, 255 * k)
    _txt(ImageDraw.Draw(im, 'RGBA'), 540, 1500, ANO['duelo_fonte'], 28, (150, 168, 174)); return _fim_ano(im, t)
def cena_ano_excecao(t, i):
    """A única vitória do ano anterior; o TUBO não gostou."""
    p = SEQ[i]; im = fundo_aposta(t); c = ANO['excecao']; tx = p[2]; _carta_ano(im, t, c, 90, 500, 440 + 14 * ease((t - p[0]) / 3), p[0]); d = ImageDraw.Draw(im, 'RGBA')
    k = eio((t - p[0] - .15) / .2); _txt(d, 775, 650, c['num'], int(230 * (1.25 - .25 * k)), WHITE, 255 * k, 430); _txt(d, 775, 800, c['l1'], 40, WHITE, 255 * k, 430); _txt(d, 775, 855, c['l2'], 32, (170, 186, 192), 255 * k, 430); _txt(d, 775, 902, c['l3'], 32, (170, 186, 192), 255 * k, 430)
    _tubo_em(im, t, 620, 1000, expr='desconfiado', w=310)
    if t >= tx: _selo(ImageDraw.Draw(im, 'RGBA'), 320, 1220, 'ERRO HUMANO', WHITE, int(62 * (1.3 - .3 * eio((t - tx) / .18))))
    _txt(ImageDraw.Draw(im, 'RGBA'), 320, 1500, 'FONTE: MAGIC.GG', 28, (150, 168, 174), 255, 480)
    return glitch(_fim_ano(im, t), max(0, 1 - (t - tx) / .3) * .7 if t >= tx else 0, int(t * 30), True)
def cena_ano_multidao(t, i):
    """As 24 cópias do deck mais jogado enchem o quadro à volta do TUBO. p[2] = as cópias apagam e o TUBO agradece."""
    p = SEQ[i]; im = fundo_aposta(t); c = ANO['duelo'][0]; n = c['n']; w = 150; h = w * 1.396; q = ease((t - p[2]) / .35)
    for j in range(n):
        t0 = p[0] + .055 * j
        if t < t0: break
        x = 60 + (j % 6) * 162; y = 490 + (j // 6) * 262; img = _carta_f(c['img'], w); k = eio((t - t0) / .14); cop = img.copy()
        cop = Image.blend(cop, Image.composite(Image.new('RGBA', cop.size, BG + (255,)), Image.new('RGBA', cop.size, (0, 0, 0, 0)), cop.getchannel('A')), .72 * q); cop.putalpha(img.getchannel('A').point(lambda v_: int(v_ * k)))
        im.alpha_composite(cop, (int(x), int(y + 24 * (1 - k))))
    if q > 0:
        tb = _tubo_recorte(t, 'confiante', w=540); tb.putalpha(tb.getchannel('A').point(lambda v_: int(v_ * q))); im.alpha_composite(tb, (270, int(560 + 60 * (1 - q))))
    return _fim_ano(im, t)
def cena_ano_registo(t, i):
    """A previsão registada: número, os quatro torneios com data e o ID. p[2:6] = datas."""
    p = SEQ[i]; im = fundo_aposta(t); d = ImageDraw.Draw(im, 'RGBA'); k = eio((t - p[0]) / .25)
    d.rounded_rectangle((70, 480, 1010, 1440), 26, fill=(20, 17, 8, 238), outline=AMBER + (255,), width=6)
    _tubo_em(im, t, 100, 555, expr='confiante', w=205); d = ImageDraw.Draw(im, 'RGBA')
    _txt(d, 640, 640, ANO['numero'], int(230 * (1.2 - .2 * k)), AMBER, 255, 640); _txt(d, 640, 780, ANO['numero_sub'], 42, WHITE, 255, 640); _selo(d, 640, 820, ANO['selo'], AMBER, 32, maxw=600)
    for j, ev in enumerate(ANO['eventos']):
        kk = eio((t - p[2 + j]) / .2); y = 940 + j * 104
        if kk <= 0: continue
        d.rounded_rectangle((110, y, 970, y + 90), 14, fill=(8, 14, 18, int(240 * kk))); _txt(d, 140, y + 45, ev['nome2'], 40, WHITE, 255 * kk, 520, 'lm'); _txt(d, 940, y + 45, ev['data'], 38, AMBER, 255 * kk, 300, 'rm')
    _txt(d, 540, 1390, ANO['id_txt'], 32, (190, 205, 210), 255, 820); return _fim_ano(im, t)
def cena_ano_erro(t, i):
    """«Erro de sistema»: o que acontece ao TUBO se falhar. Condicional, por isso com «SE EU ERRAR»; o placar é o de hoje."""
    p = SEQ[i]; te = p[2]; on = t >= te; im = fundo_aposta(t); w = 430 + 14 * ease((t - p[0]) / 3); _tubo_em(im, t, 540 - w / 2, 590, expr='desconfiado' if on else 'confiante', w=w, erro=on); d = ImageDraw.Draw(im, 'RGBA')
    for j, (n, r, col) in enumerate(zip(ANO['placar'], ('ACERTOS', 'ERRO' if ANO['placar'][1] == 1 else 'ERROS', 'PENDENTES'), (PH, RED, AMBER))): _txt(d, 220 + 320 * j, 1405, str(n), 130, col); _txt(d, 220 + 320 * j, 1505, r, 40, col)
    if on: _selo(d, 540, 468, 'SE EU ERRAR', RED, 46)
    out = _fim_ano(im, t); g = max(.0, 1 - (t - te) / .45) if on else 0
    return glitch(out, max(g, .35 if on and int((t - te) * 30) % 23 < 2 else 0), int(t * 30), True)
def cena_ano_ab(t, i):
    """A ou B, com o mesmo peso, e o TUBO à espera."""
    p = SEQ[i]; im = fundo_aposta(t); _tubo_em(im, t, 360, 490, expr='desconfiado', w=360); d = ImageDraw.Draw(im, 'RGBA')
    for j, (l, s1, s2) in enumerate(ANO['ab']):
        k = eio((t - p[2 + j]) / .2)
        if k <= 0: continue
        x = 80 + 470 * j; y = 1120 + 24 * (1 - k); d.rounded_rectangle((x, y, x + 450, y + 330), 24, fill=(12, 20, 25, int(250 * k)), outline=WHITE + (int(255 * k),), width=6 + (8 if t > p[2] + 1.6 and int((t - p[2] - 1.6) / .8) % 2 == j else 0)); _txt(d, x + 225, y + 100, l, 150, WHITE, 255 * k); _txt(d, x + 225, y + 215, s1, 62, WHITE, 255 * k, 410); _txt(d, x + 225, y + 280, s2, 34, (180, 196, 202), 255 * k, 410)
    return _fim_ano(im, t)
_FOGO = [(230, 640, .0), (850, 600, .35), (170, 960, .8), (910, 930, 1.15), (300, 560, 1.7), (800, 700, 2.1), (200, 760, 2.6), (880, 800, 3.0), (300, 600, 3.5)]
def cena_ano_fecho(t, i):
    """Regresso marcado e Ano Novo: fogo de artifício feito dos caracteres do terminal, atrás do TUBO; no fim funde com o quadro 0 (loop)."""
    p = SEQ[i]; im = fundo_aposta(t); d = ImageDraw.Draw(im, 'RGBA'); f = F(MONOB, 30)
    for n, (x, y, dt) in enumerate(_FOGO):
        u = (t - p[0] - dt) / 1.25
        if not 0 < u < 1: continue
        col = (AMBER, WHITE, (120, 190, 200))[n % 3]
        for a in range(18):
            for r_ in range(3):
                rr = (300 - 62 * r_) * eio(u); an = a * math.pi / 9 + n; d.text((x + rr * math.cos(an), y + rr * math.sin(an) + 70 * u * u), GLY[(a * 3 + r_ + n + int(t * 9)) % len(GLY)], font=f, fill=col + (int(235 * (1 - u) * (1 - .25 * r_)),), anchor='mm')
    _tubo_em(im, t, 325, 490, expr='confiante', w=430); d = ImageDraw.Draw(im, 'RGBA'); k = eio((t - p[2]) / .2)
    d.rounded_rectangle((90, 1225, 990, 1450), 26, fill=(30, 22, 4, 248), outline=AMBER + (255,), width=6); _txt(d, 540, 1285, 'VOLTO DIA', 48, WHITE); _txt(d, 540, 1378, ANO['volto'], 104, AMBER, 255, 840)
    out = _fim_ano(im, t); te = BEAT['END']; lp = ANO.get('loop', .4)
    if t >= te - lp: out = Image.blend(out, frame(0.0), ease((t - (te - lp)) / lp))
    return out
CENAS.update(ano_gancho=cena_ano_gancho, ano_torneios=cena_ano_torneios, ano_quadro=cena_ano_quadro, ano_duelo=cena_ano_duelo, ano_excecao=cena_ano_excecao,
             ano_multidao=cena_ano_multidao, ano_registo=cena_ano_registo, ano_erro=cena_ano_erro, ano_ab=cena_ano_ab, ano_fecho=cena_ano_fecho)

# ---------- áudio da prévia: trilha do TUBO + SFX do ESP01 (sem voz) ----------
OUTRO = None
def _dur_outro():
    if D.get('sem_fecho'): return 0.0                                  # formato aposta (08/12/2026): sem fecho, loop
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', K + 'comum/outro/outro_binder_916.mp4'], capture_output=True, text=True).stdout)
def _sfx_cues(put, tt, SR, base):
    """Deixas de efeitos do episódio: D['sfx'] = [[tempo|@âncora, nome, ganho], ...]. O nome procura primeiro um ficheiro
    em D['sfx_banco'] (efeitos gravados, p. ex. ElevenLabs, com autorização) e, se não houver, o efeito sintetizado."""
    rng_ = np.random.default_rng(11)
    def ir(d=.6, dec=7.0):
        x = tt(d); return (rng_.normal(0, 1, len(x)) * np.exp(-x * dec)).astype(np.float32)
    def verb(x, mix=.25, d=.6, dec=7.0):
        r = np.convolve(x, ir(d, dec))[:len(x) + int(d * SR)] * (mix / 30); y = np.zeros(len(r), np.float32); y[:len(x)] += x; return (y + r).astype(np.float32)
    def lp(x, n): return np.convolve(x, np.ones(n) / n, 'same').astype(np.float32)
    def impacto(d=1.2):
        x = tt(d); sub = np.sin(2 * np.pi * (48 + 60 * np.exp(-x * 18)) * x) * np.exp(-x * 3.2)
        crack = rng_.normal(0, 1, len(x)) * np.exp(-x * 45); body = lp(rng_.normal(0, 1, len(x)), 8) * np.exp(-x * 9)
        return verb((sub * .95 + crack * .45 + body * .5).astype(np.float32), .35, .9, 5)
    def riser(d=1.0):
        x = tt(d); n = rng_.normal(0, 1, len(x)); e = (x / d) ** 2.2
        hp = n - lp(n, int(40 - 34 * 1)); tone = np.sin(2 * np.pi * np.cumsum(220 + 900 * (x / d) ** 2) / SR) * .18
        return ((hp * .35 + tone) * e).astype(np.float32)
    def scan(d=2.0):
        x = tt(d); fr = 600 + 2400 * x / d; s_ = np.sin(2 * np.pi * np.cumsum(fr) / SR) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 14 * x)))
        return (s_ * .16 * np.minimum(1, x / .05) * np.minimum(1, (d - x) / .1) + lp(rng_.normal(0, 1, len(x)), 3) * .05).astype(np.float32)
    def tique(d=.05):
        x = tt(d); return (np.sin(2 * np.pi * 2600 * x) * np.exp(-x * 140) * .5 + rng_.normal(0, 1, len(x)) * np.exp(-x * 300) * .2).astype(np.float32)
    def carimbo(d=.5):
        x = tt(d); return verb((np.sin(2 * np.pi * 95 * x) * np.exp(-x * 22) * .9 + lp(rng_.normal(0, 1, len(x)), 4) * np.exp(-x * 60) * .7).astype(np.float32), .3, .5, 8)
    def woosh(d=.35):
        x = tt(d); n = rng_.normal(0, 1, len(x)); e = np.sin(np.pi * x / d) ** 2; k = (1 + 20 * (1 - x / d)).astype(int)
        y = np.array([0.0] * len(x), np.float32); acc = 0.0
        for j in range(len(x)): acc += (n[j] - acc) / (k[j] if k[j] > 0 else 1); y[j] = acc
        return (y * e * 1.6).astype(np.float32)
    def alfinete(d=.6):
        x = tt(d); return verb((np.sin(2 * np.pi * 1320 * x) * np.exp(-x * 9) * .35 + np.sin(2 * np.pi * 1980 * x) * np.exp(-x * 12) * .2 + np.sin(2 * np.pi * 70 * x) * np.exp(-x * 25) * .6).astype(np.float32), .4, .8, 5)
    def papel(d=2.0):
        x = tt(d); n = rng_.normal(0, 1, len(x)); step = (np.sin(2 * np.pi * 22 * x) > .6).astype(np.float32)
        motor = np.sin(2 * np.pi * 180 * x + 2 * np.sin(2 * np.pi * 22 * x)) * .08
        return ((lp(n, 3) - lp(n, 30)) * step * .3 + motor) * np.minimum(1, x / .08) * np.minimum(1, (d - x) / .15)
    def carta(d=.22):
        x = tt(d); n = rng_.normal(0, 1, len(x)); return ((n - lp(n, 6)) * np.exp(-x * 28) * .6 + np.sin(2 * np.pi * 160 * x) * np.exp(-x * 40) * .3).astype(np.float32)
    def brilho(d=1.4):
        x = tt(d); y = np.zeros(len(x), np.float32)
        for q, f0 in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
            xx = np.clip(x - q * .07, 0, None); y += (np.sin(2 * np.pi * f0 * xx + 1.5 * np.sin(2 * np.pi * f0 * 1.41 * xx) * np.exp(-xx * 4)) * np.exp(-xx * 3.5) * (x >= q * .07)).astype(np.float32) * .18
        return verb(y, .45, 1.0, 3.5)
    def ui(d=.12):
        x = tt(d); return (np.sin(2 * np.pi * np.cumsum(900 + 700 * x / d) / SR) * np.exp(-x * 25) * .4 + np.sin(2 * np.pi * 1800 * x) * np.exp(-x * 60) * .15).astype(np.float32)
    def fecho(d=1.5):
        x = tt(d); return verb((np.sin(2 * np.pi * 55 * x) * np.exp(-x * 2.5) * .8 + np.sin(2 * np.pi * 110 * x) * np.exp(-x * 4) * .3).astype(np.float32), .4, 1.2, 3)
    sint = dict(base, impacto=impacto, riser=riser, scan=scan, tique=tique, carimbo=carimbo, woosh=woosh, alfinete=alfinete,
                papel=papel, carta=carta, brilho=brilho, ui=ui, fecho=fecho)
    banco = {}
    for nome, f in (D.get('sfx_banco') or {}).items():
        if os.path.exists(HERE + f):
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', HERE + f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
            x = np.frombuffer(raw, np.float32).copy(); banco[nome] = (x / max(1e-6, np.abs(x).max())).astype(np.float32)
    for c in D['sfx']:
        at, nome, g = _tempo(c[0]), c[1], c[2]; dur = c[3] if len(c) > 3 else None
        if nome in banco: x = banco[nome][:int(dur * SR)] if dur else banco[nome]
        else: x = sint[nome](dur) if dur else sint[nome]()
        if dur and nome in banco:
            fade = min(len(x), int(.08 * SR)); x = x.copy(); x[-fade:] *= np.linspace(1, 0, fade)
        put(np.asarray(x, np.float32), at, g)

def _trilha_montada(TOT, SR):
    """Trilha editada (D['trilha'] = {'arquivo', 'segmentos': [[ini, fim], ...] em segundos do ficheiro, cortados em
    tempos de compasso, 'xfade': s, 'fim_natural': s no ficheiro onde a música acaba}). Junta os segmentos com
    crossfade curto e muda o andamento (atempo, sem mudar o tom) só o necessário para o fim natural cair no fim do
    fecho: a música nunca acaba antes do vídeo (CONTEXTO §7, ponto 9). Limite: ±6 % de andamento."""
    T = D['trilha']; raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', K + T['arquivo'], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                                          capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32); xf = int(T.get('xfade', .03) * SR); out = np.zeros(0, np.float32); fim_orig = T['fim_natural']; fim = None
    for a, b in T['segmentos']:
        seg = x[int(a * SR):int(min(b, len(x) / SR) * SR)].copy()
        if a <= fim_orig <= b: fim = len(out) / SR - (xf / SR if len(out) else 0) + fim_orig - a
        if len(out) and xf:
            r = np.linspace(0, 1, xf, dtype=np.float32); out[-xf:] = out[-xf:] * (1 - r) + seg[:xf] * r; seg = seg[xf:]
        out = np.concatenate([out, seg])
    fator = (fim / (TOT - T.get('folga', .1))) if fim else 1.0
    if abs(fator - 1) > .06: raise SystemExit(f'trilha: andamento {fator:.3f} fora de ±6 %; mudar os segmentos')
    if abs(fator - 1) > .001:
        out = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', f'atempo={fator:.5f}',
                                            '-f', 'f32le', '-'], input=out.tobytes(), capture_output=True, check=True).stdout, np.float32)
    print(f'trilha: {len(T["segmentos"])} segmentos, andamento ×{fator:.4f}, fim natural em {fim / fator:.2f} s (vídeo {TOT:.2f} s)')
    return out

def audio_previa(out='mix_previa.wav', sem_sfx=False):
    SR = 48000; TOT = BEAT['END'] + _dur_outro(); N = int(TOT * SR)
    if D.get('trilha'): m = _trilha_montada(TOT, SR)               # MC-EP11 v4: trilha editada a compasso, final no fim do fecho
    else: m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', K + 'oraculo/musica/tubo_tema.mp3', '-t', str(TOT), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    M = np.zeros(N, np.float32); m = m[:N]; M[:len(m)] = m
    t = np.arange(N) / SR; c = np.ones(N); j0, j1 = int(BEAT['DIF'] * SR), int((BEAT['DIF'] + .6) * SR); c[j0:j1] = 0 if D.get('formato') != 'aposta' else 1   # corte seco = pagamento (formato aposta: sem)
    M *= c * np.clip((TOT - t) / (.3 if D.get('trilha') else 1.5), 0, 1)       # a trilha acompanha o fecho e só termina com ele (com trilha editada, o fim já é o natural)
    def tt(d): return np.arange(int(d * SR)) / SR
    def thump(d=0.7, f0=58): x = tt(d); return (np.sin(2 * np.pi * f0 * x * (1 - .25 * x)) * np.exp(-x * 6) * .9).astype(np.float32)
    def modem(d=0.55):
        x = tt(d); fr = 900 + 1400 * ((x * 9) % 1); r = np.random.default_rng(2)
        return ((np.sin(2 * np.pi * np.cumsum(fr) / SR) * .18 + r.normal(0, 1, len(x)) * .08) * np.minimum(1, x / .03) * np.minimum(1, (d - x) / .12)).astype(np.float32)
    def click(d=0.18): x = tt(d); return (np.sin(2 * np.pi * 120 * x) * np.exp(-x * 30) * .7).astype(np.float32)
    def pop(d=0.13, f0=650, f1=1300): x = tt(d); return (np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * x / d) / SR) * np.exp(-x * 18) * .45).astype(np.float32)
    def stamp(d=0.18): x = tt(d); return (np.sin(2 * np.pi * 120 * x) * np.exp(-x * 30) * .7 + np.random.default_rng(4).normal(0, 1, len(x)) * np.exp(-x * 80) * .25).astype(np.float32)
    def whoosh(d=0.45):
        x = tt(d); r = np.random.default_rng(7).normal(0, 1, len(x)); e = np.sin(np.pi * x / d) ** 2
        lp = np.convolve(r, np.ones(24) / 24, 'same'); return (lp * e * .9).astype(np.float32)
    S = np.zeros(N, np.float32)
    def put(x, at, g):
        if at < 0: return                                            # formato aposta: efeitos padrão desligados (BEAT = -9)
        i = int(at * SR); n = min(len(x), N - i); S[i:i + n] += x[:n] * g
    if D.get('sfx'):                                            # MC-EP09 v2: lista de deixas nos dados (efeito ligado a cada movimento)
        _sfx_cues(put, tt, SR, dict(thump=thump, modem=modem, click=click, pop=pop, stamp=stamp, whoosh=whoosh))
    elif D.get('grade', {}).get('heroi'):                         # abertura do MC-EP08B: «tum» + carimbo na carta-herói no quadro 0
        put(thump(), 0, .9); put(stamp(), 0, .6); put(pop(), BEAT['NUM'], .55); put(click(), BEAT['HLB'], .4); put(click(), BEAT['HLB'] + .08, .3)
        if 'VOO' in BEAT: put(whoosh(), BEAT['VOO'], .6)
        put(stamp(), BEAT['DIVE'] - .05, .5)
    else:
        put(thump(), 0, .8); [put(click(), .04 * k, .45) for k in range(4)]
        put(modem(), BEAT['SCAN'], .5); put(pop(), BEAT['NUM'], .5); put(pop(f0=800, f1=1600), BEAT['HLB'], .5); put(click(), BEAT['Q'], .35)
    if D.get('formato') == 'aposta': BEAT.update(DIVE=-9, POP_BAR=-9, POP_A=-9, POP_B=-9, PERF_A=-9, PERF_B=-9, PERF_DEN=-9, LEIT=-9, LEIT2=-9, DIF_PT=-9, DIF_VER=-9, DIF_NOTA=-9, ASK=-9, CLOSE=-9)
    put(modem(), BEAT['DIVE'], .55); put(click(), BEAT['POP_BAR'], .35); put(pop(), BEAT['POP_A'], .45); put(pop(.09, 900, 1400), BEAT['POP_B'], .4)
    put(click(), BEAT['PERF_A'], .4); put(pop(f0=800, f1=1600), BEAT['PERF_B'], .5); put(click(), BEAT['PERF_DEN'], .4)
    put(thump(.4, 70), BEAT['LEIT'], .35); put(click(), BEAT['LEIT2'], .4)
    put(pop(), BEAT['DIF_PT'], .45); put(pop(f0=800, f1=1600), BEAT['DIF_VER'], .5); put(click(), BEAT['DIF_NOTA'], .3)
    put(click(), BEAT['ASK'], .4); put(thump(.4, 70), BEAT['CLOSE'], .3)
    import wave
    global _SFX; _SFX = S.copy()                                  # o audio_final junta os SFX sem ducking
    x = M * .9 + (0 if sem_sfx else S); x = (x / max(1e-6, np.abs(x).max()) * .9 * 32767).astype(np.int16)
    with wave.open('mix_raw.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
    mm = subprocess.run(['ffmpeg', '-v', 'info', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(mm[mm.rfind('{'):mm.rfind('}') + 1])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'mix_raw.wav', '-af', f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true",
                    '-ar', str(SR), '-ac', '2', out], check=True)
    return out

def audio_final(voz, out='mix_final.wav'):
    """Voz (já com atempo da série) + trilha com ducking −12 dB sob a voz + os mesmos SFX. Pausas da ficha inseridas."""
    import wave
    SR = 48000; N = int((BEAT['END'] + _dur_outro()) * SR); cfg = D['voz']
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', voz, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    vz = np.frombuffer(raw, np.float32).copy(); V = np.zeros(N, np.float32)
    cortes = [0.0] + [a for a, _ in cfg['pausas']] + [len(vz) / SR]; desloc = cfg['lead']
    for k in range(len(cortes) - 1):
        a, b = int(cortes[k] * SR), int(cortes[k + 1] * SR); i = int((cortes[k] + desloc) * SR); n = min(b - a, N - i)
        if n > 0: V[i:i + n] = vz[a:a + n]
        if k < len(cfg['pausas']): desloc += cfg['pausas'][k][1]
    V *= 10 ** (cfg.get('ganho_db', 0) / 20)
    mix_trilha = audio_previa('so_trilha.wav', sem_sfx=True); Sfx = np.zeros(N, np.float32); Sfx[:min(N, len(_SFX))] = _SFX[:N]
    Sfx *= 0.6 * np.abs(V).max() / max(1e-6, np.abs(Sfx).max())        # SFX à parte, sem ducking (como no MC-EP08B): pico a 60 % do pico da voz
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mix_trilha, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    M = np.zeros(N, np.float32); m = np.frombuffer(raw, np.float32)[:N]; M[:len(m)] = m
    env = np.convolve((np.abs(V) > 0.01).astype(np.float32), np.ones(int(.25 * SR)) / int(.25 * SR), 'same')
    duck = 10 ** (-D.get('ducking_db', 12) * np.clip(env * 3, 0, 1) / 20)   # 28/11/2026: episódios novos 20 dB (tradução automática do Instagram); sem a chave, 12 dB como antes
    x = V * 1.0 + M * 0.55 * duck + Sfx; x = (x / max(1e-6, np.abs(x).max()) * .9 * 32767).astype(np.int16)
    with wave.open('mix_raw.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
    mm = subprocess.run(['ffmpeg', '-v', 'info', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-2.2:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    js = json.loads(mm[mm.rfind('{'):mm.rfind('}') + 1])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'mix_raw.wav', '-af', f"loudnorm=I=-14:TP=-2.2:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true",
                    '-ar', str(SR), '-ac', '2', 'mix_ln.wav'], check=True)
    mm = subprocess.run(['ffmpeg', '-v', 'info', '-i', 'mix_ln.wav', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    import re
    i_lufs = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', mm)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', mm)[-1])
    g = min(-14.0 - i_lufs, -1.5 - tp)              # acerta −14 LUFS sem passar −1,5 dBTP
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'mix_ln.wav', '-af', f'volume={g:.2f}dB', out], check=True)
    return out

def render(out='MC_PREVIA_SEM_VOZ.mp4', audio=None):
    # Uma só codificação (26/11/2026, missão de engenharia): os quadros entram em bruto no mesmo grafo de filtros que junta
    # o fecho (antes: corpo.mp4 a CRF 18 e depois tudo recodificado outra vez). Mesmos filtros e parâmetros; menos uma
    # geração de compressão e ~13 s a menos por episódio. O fecho não tem faixa de áudio: silêncio com a duração dele.
    nf = int(round(BEAT['END'] * FPS)); outro = K + 'comum/outro/outro_binder_916.mp4'
    if D.get('sem_fecho'):                                         # formato aposta (08/12/2026): só o corpo, em loop, sem fecho
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-vf', 'fps=30,format=yuv420p,setsar=1', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', 'video_so.mp4'], stdin=subprocess.PIPE)
    else: p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', outro,
                          '-filter_complex', '[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]scale=1080:1920,fps=30,format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v]',
                          '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', 'video_so.mp4'], stdin=subprocess.PIPE)
    for i in range(nf): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit('ffmpeg falhou ao codificar o vídeo')
    a = audio or audio_previa()
    pad = ['-af', 'apad'] if D.get('sem_fecho') else []           # sem fecho: o áudio não pode cortar os últimos quadros do loop
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'video_so.mp4', '-i', a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k'] + pad +
                   ['-shortest', '-movflags', '+faststart', out], check=True)
    print(out)

if __name__ == '__main__':
    if MODO == 'final':
        _r = subprocess.run(['ffmpeg', '-v', 'error', '-i', ARGS[0], '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout
        _v = np.frombuffer(_r, np.float32); _h = 48000 // FPS
        _e = np.array([np.sqrt((_v[j * _h:(j + 1) * _h] ** 2).mean()) for j in range(len(_v) // _h)])
        ENV = _e / (np.percentile(_e[_e > 0.005], 95) if (_e > 0.005).any() else 1)
        render(D.get('saida', 'MC_FINAL.mp4'), audio_final(ARGS[0]))
    elif MODO in ('stills', 'previa') and D.get('led_previa') and ENV is None:   # prévia sem voz: o LED pisca nas falas (sílabas ≈ 6,5 Hz)
        _n = int((BEAT['END'] + 1) * FPS); _t = np.arange(_n) / FPS; ENV = np.zeros(_n)
        for _a, _b, _s in TL:
            _m = (_t >= _a) & (_t < _b); ENV[_m] = np.abs(np.sin(np.pi * 6.5 * (_t[_m] - _a))) ** 1.5 * (0.7 + 0.3 * np.sin(_t[_m] * 2.3))
    if MODO == 'final': pass
    elif MODO == 'stills':
        for x in map(float, ARGS): frame(x).save(f'still_{x:05.2f}.png')
    elif MODO == 'previa': render(D.get('saida_previa', 'MC_PREVIA_SEM_VOZ.mp4'))

# ---------- capa v2 (19/11, 17h30): mesmo modelo §7.3, mais contraste e hierarquia ----------
def _capa_base():
    """Fundo (arte das cartas + chuva), frase em duas cores, foco e unidade: comum à capa v2 e à v3."""
    im = Image.new('RGB', (W, H), BG)
    for lado, y0, y1 in (('A', 0, 980), ('B', 900, 1920)):                               # arte das cartas reais ao fundo
        c = CARD[lado].convert('RGB'); cw, ch = c.size; art = c.crop((int(cw * .08), int(ch * .11), int(cw * .92), int(ch * .55)))
        hh = y1 - y0; ww = int(art.width * hh / art.height); art = art.resize((ww, hh), Image.LANCZOS); im.paste(art, ((W - ww) // 2, y0))
    im = im.filter(ImageFilter.GaussianBlur(6)); im = Image.blend(im, Image.new('RGB', (W, H), BG), 0.55)
    rain, _ = term_base(3.7); im = Image.blend(im, rain, 0.28).convert('RGBA')               # chuva de código por cima
    vg = Image.new('L', (W, H), 0); ImageDraw.Draw(vg).ellipse((-200, 200, W + 200, H - 100), fill=255)
    im = Image.composite(im, Image.new('RGBA', (W, H), BG + (255,)), vg.filter(ImageFilter.GaussianBlur(160)))
    d = ImageDraw.Draw(im, 'RGBA')
    l1, l2 = D.get('capa_l1', '[FRASE]'), D.get('capa_l2', '')                      # frase: 2 linhas, 3 palavras
    f1 = fit(d, l1, INTB, 150, 900); f2 = fit(d, l2, INTB, 118, 900)
    cf = _cor(D['capa_estado']) if D.get('capa_estado') else PH                       # MC-EP13: cor = estado também na capa; sem a chave, verde como antes
    for txt, f, y, col in ((l1, f1, 330, WHITE), (l2, f2, 470, cf)):
        d.text((W / 2 + 5, y + 6), txt, font=f, fill=(0, 0, 0, 200), anchor='mm'); d.text((W / 2, y), txt, font=f, fill=col, anchor='mm')
    foco = str(D.get('capa_foco') or v('iA'))
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); ff = fit(gd, foco, INTB, 330, 960)
    gd.text((W / 2, 790), foco, font=ff, fill=cf + (255,), anchor='mm')
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(34))); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(10))); im.alpha_composite(g)
    d = ImageDraw.Draw(im, 'RGBA'); s = D.get('capa_unidade', '')
    d.text((W / 2, 975), s, font=F(MONOB, 46), fill=(220, 235, 230, 255), anchor='mm')
    return im
def _capa_tubo(im, x):
    x = D.get('capa_tubo_x', x)                                     # formato aposta: TUBO a reagir (tela) e sem encostar à borda; sem as chaves, igual
    tl = D.get('capa_tela'); tela = [(tl[0], 56, _cor(D.get('aposta', {}).get('estado', 'acerto')))] + [(z, 32, WHITE) for z in tl[1:]] if tl else None
    tubo = tubo_frame(0.5, 'desconfiado', tela=tela).crop((230, 380, 1010, 1080)).resize((640, 574), Image.LANCZOS).convert('RGBA')
    m = Image.new('L', tubo.size, 0); ImageDraw.Draw(m).ellipse((110, 50, tubo.width - 110, tubo.height + 220), fill=255); tubo.putalpha(m.filter(ImageFilter.GaussianBlur(55)))
    im.alpha_composite(tubo, (x, 1010))
def _capa_faixa(im, collab=True):
    d = ImageDraw.Draw(im, 'RGBA'); d.rectangle((0, 1572, W, 1662), fill=(5, 10, 16, 240)); d.line((0, 1572, W, 1572), fill=EM + (255,), width=4)
    d.text((60, 1617), D.get('faixa', 'META EM CURTO · EP. NN'), font=F(MONOB, 50), fill=EM, anchor='lm')
    if collab and D.get('faixa_collab'): d.text((W - 60, 1617), D['faixa_collab'], font=F(MONOB, 50), fill=AMBER, anchor='rm')
def _capa_gravar(im):
    im = im.convert('RGB'); im.save('CAPA.png')
    gr = im.crop((0, 240, W, 1680)); gr.save('CAPA_grelha.png'); gr.resize((270, 360), Image.LANCZOS).save('CAPA_grelha_mini.png')
    print('CAPA.png, CAPA_grelha.png, CAPA_grelha_mini.png')
def capa_v2():
    im = _capa_base(); _capa_tubo(im, 220); _capa_faixa(im); _capa_gravar(im)

# ---------- capa v3 (03/12/2026): sistema de capas com a marca Magic e a identificação de quem o episódio trata ----------
# Regras: oraculo/CONTEXTO.md §7.3.1. Ativa-se com "capa_sistema": 3 no episodio.json; sem a chave, a capa continua a v2.
# Topo e centro iguais à v2 (frase, foco, unidade). Em baixo: TUBO à esquerda; coluna da direita (x 640–1030) com
#   1) logótipo Magic: The Gathering, sempre no mesmo sítio (caixa 380×118, centro y 1105), ficheiro original sem alterações;
#   2) quando o episódio trata de uma equipa, loja, organização ou criador: imagem oficial em círculo + nome + @ (y 1190–1545).
# "capa_magic": false (outro universo) e sem parceiro -> composição v2 (TUBO ao centro), para não criar associação falsa.
MAGIC_LOGOS = ('comum/marcas/magic_logo_oficial.png', 'comum/marcas/magic_logo_recortado.png')   # o oficial do fundador tem prioridade
def _capa_logo_magic():
    f = D.get('capa_logo_magic')
    for c in ([f] if f else []) + list(MAGIC_LOGOS):
        if c and os.path.exists(K + c): return Image.open(K + c).convert('RGBA'), c
    return None, None
def _caber(img, bw, bh):
    """Redimensiona mantendo a proporção do ficheiro (nunca deforma) para caber em bw×bh."""
    a = img.getchannel('A').getbbox() or (0, 0) + img.size; img = img.crop(a)
    k = min(bw / img.width, bh / img.height); return img.resize((max(1, round(img.width * k)), max(1, round(img.height * k))), Image.LANCZOS)
def _sombra_zona(im, caixa, a=170, r=60):
    """Escurece o fundo atrás de um bloco (não toca na marca): legibilidade sobre a arte e a chuva."""
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle(caixa, 40, fill=a)
    sh = Image.new('RGBA', im.size, BG + (0,)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(r))); im.alpha_composite(sh)
def _capa_parceiros():
    P = D.get('capa_parceiro') or []
    return [P] if isinstance(P, dict) else list(P)[:2]
def _img_parceiro(p):
    k = p.get('img', '')
    if k in TERC: return TERC[k]
    for base in (HERE, K):
        if k and os.path.exists(base + k): return Image.open(base + k).convert('RGBA')
    return None
def _circulo_marca(src, d, cor):
    c = src.convert('RGBA'); s = min(c.size); c = c.crop(((c.width - s) // 2, (c.height - s) // 2, (c.width + s) // 2, (c.height + s) // 2)).resize((d, d), Image.LANCZOS)
    m = Image.new('L', (d * 4, d * 4), 0); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
    c.putalpha(Image.composite(c.getchannel('A'), Image.new('L', (d, d), 0), m))
    out = Image.new('RGBA', (d + 20, d + 20), (0, 0, 0, 0)); out.alpha_composite(c, (10, 10))
    ImageDraw.Draw(out).ellipse((4, 4, d + 15, d + 15), outline=tuple(cor) + (255,), width=6); return out
def capa_v3():
    im = _capa_base(); magic = D.get('capa_magic', True); P = _capa_parceiros()
    if not magic and not P:                                                              # outro universo, sem parceiro: v2
        _capa_tubo(im, 220); _capa_faixa(im); _capa_gravar(im); return
    _sombra_zona(im, (650, 1030, 1050, 1560 if P else 1180))
    _capa_tubo(im, -10)
    CX = 845
    if magic:
        lg, origem = _capa_logo_magic()
        if lg is None:                                                                   # sem ficheiro: marca o sítio, não inventa a marca
            d = ImageDraw.Draw(im, 'RGBA'); d.rounded_rectangle((CX - 190, 1046, CX + 190, 1164), 12, outline=AMBER + (255,), width=4)
            d.text((CX, 1105), 'LOGO MAGIC (FICHEIRO)', font=F(MONOB, 30), fill=AMBER, anchor='mm')
        else:
            lg = _caber(lg, 380, 118); im.alpha_composite(lg, (CX - lg.width // 2, 1105 - lg.height // 2))
    d = ImageDraw.Draw(im, 'RGBA')
    if len(P) == 1:
        p = P[0]; cor = p.get('cor', [214, 170, 60]); src = _img_parceiro(p)
        if src is not None: im.alpha_composite(_circulo_marca(src, 230, cor), (CX - 125, 1185))
        d = ImageDraw.Draw(im, 'RGBA')
        if src is None: CY = 1310                                                         # sem imagem autorizada: o nome sobe para o lugar do círculo
        else: CY = 1462
        d.text((CX, CY), p.get('nome', ''), font=fit(d, p.get('nome', ''), INTB, 50, 390), fill=WHITE + (255,), anchor='mm')
        if p.get('handle'): d.text((CX, CY + 56), p['handle'], font=fit(d, p['handle'], MONOB, 40, 390), fill=tuple(cor) + (255,), anchor='mm')
    elif len(P) == 2:                                                                    # colaboração entre dois criadores
        for j, p in enumerate(P):
            x = CX - 100 + 200 * j; cor = p.get('cor', [214, 170, 60]); src = _img_parceiro(p)
            if src is not None: im.alpha_composite(_circulo_marca(src, 170, cor), (x - 95, 1205))
            d = ImageDraw.Draw(im, 'RGBA'); h = p.get('handle') or p.get('nome', '')
            d.text((x, 1430), p.get('nome', ''), font=fit(d, p.get('nome', ''), INTB, 36, 190), fill=WHITE + (255,), anchor='mm')
            d.text((x, 1480), h, font=fit(d, h, MONOB, 30, 190), fill=tuple(cor) + (255,), anchor='mm')
    _capa_faixa(im, collab=bool(D.get('faixa_collab')) and D.get('parceria_confirmada', False)); _capa_gravar(im)
if __name__ == '__main__' and MODO == 'capa': capa_v3() if D.get('capa_sistema') == 3 else capa_v2()
