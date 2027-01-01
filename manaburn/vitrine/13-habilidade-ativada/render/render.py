"""MB-VIT13 «Habilidade ativada» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT11.
Uma carta por vez. Cores com função fixa: amarelo = os dois pontos, vermelho = custo, verde = efeito. Nada por cima do texto da carta.
Uso: render.py <trabalho> quadros <ini> <fim> <saida.mp4>  |  render.py <trabalho> still <t> <saida.png> [<t> <saida.png>…]"""
import json, math, os, subprocess, sys
import cv2, numpy as np
cv2.setNumThreads(1)
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, "../../../kit/vitrine"))
from aura_carta import AuraCarta
WK = sys.argv[1]; W, H, FPS = 1080, 1920, 30
P = json.load(open(f"{WK}/plano.json")); FALAS = P["falas"]; EV = P["eventos"]; TOT = P["total"]
_f = {}
def F(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"{WK}/fonts/{n}.ttf", int(s))
    return _f[(n, s)]
AM, BR, VM, VD, CZ = (255, 216, 74), (255, 255, 255), (255, 92, 70), (98, 216, 126), (170, 170, 180)
CARTAS = {
 "seer":   dict(tipo="preto", l="Viscera Seer · Commander Legends (2020) · Arte: John Stanko", seed=7),
 "corpse": dict(tipo="preto", l="Walking Corpse · Core Set 2021 (2020) · Arte: Igor Kieryluk", seed=13),
 "verso":  dict(tipo="azul", l="Verso oficial das cartas de Magic", seed=31)}
CW, TOPO = 920, 392; CH = round(CW * 1040 / 745); CY = TOPO + CH / 2
_A = {}
def aura(k, base):
    if (k, base) not in _A: _A[(k, base)] = AuraCarta(f"{WK}/cards/{k}.png", CARTAS[k]["tipo"], base, margem=round(210 * base / 920), seed=CARTAS[k]["seed"])
    return _A[(k, base)]
def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(t, t0, n): return ease((t - t0) * FPS / n)
def bate(t, t0, n=9, amp=0.12):  # entra com excesso e assenta
    u = min(max((t - t0) * FPS / n, 0), 1); return 1 + amp * math.sin(math.pi * u) * (1 - u) * 1.6 if u > 0 else 1
def lerp(a, b, u): return a + (b - a) * u
def _fundos():
    r = np.random.default_rng(5); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1); out = []
    for i in range(4):
        g = cv2.resize(r.normal(0, 4.0, (H // 2, W // 2)).astype(np.float32), (W, H))
        out.append(Image.fromarray(np.clip((np.array([14, 14, 16], np.float32) + g[..., None] * 0.9) * vin[..., None], 0, 255).astype(np.uint8)).convert("RGBA"))
    return out
FUNDOS = _fundos()
SIMB = Image.open(f"{WK}/logo/binder_simbolo.png").convert("RGBA").resize((62, 62), Image.LANCZOS); SIMB.putalpha(SIMB.split()[3].point(lambda v: v // 2))
LOCK = Image.open(f"{WK}/logo/lockup.png").convert("RGBA"); LOCK = LOCK.resize((190, round(LOCK.height * 190 / LOCK.width)), Image.LANCZOS)
_g = np.zeros((H, W, 4), np.uint8); _g[..., :3] = (14, 14, 16); _g[:, :, 3] = (np.clip((470 - np.arange(H)) / 80, 0, 1)[:, None] * 255).astype(np.uint8); FAIXA = Image.fromarray(_g)
def tc(d, xy, s, f, cor, sw=6, a="la"): d.text(xy, s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=a)
def alfa(lay, u): lay.putalpha(lay.split()[3].point(lambda v: int(v * u))); return lay
def nova(): l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)
def carta(img, t, k, cx, cy, w, rot=0.0, ka=0.6, al=1.0, flip=1.0, marca=None, cinza=0.0, sheen=None, sway=1.0):
    """carta com aura, centro (cx, cy), largura w, rotação em graus (90 = virada). marca = função que desenha no espaço da carta (acompanha a flutuação e o zoom)."""
    if al <= 0.01 or abs(flip) < 0.02 or w < 4: return
    base = 920 if w > 560 else 520; A = aura(k, base); s = w / base; c = A.camada(t, ka, sheen)
    if marca:
        m = Image.new("RGBA", c.size, (0, 0, 0, 0)); marca(ImageDraw.Draw(m), A); c = Image.alpha_composite(c, m)
    arr = np.asarray(c)
    if cinza > 0.01 or al < 0.99:
        a = arr.astype(np.float32); g = a[..., :3].mean(2, keepdims=True) * 0.6; a[..., :3] = a[..., :3] * (1 - cinza) + g * cinza; a[..., 3] *= al; arr = a.astype(np.uint8)
    ay = math.radians(3 * sway * math.sin(2 * math.pi * t / 4.2)); ax = math.radians(2 * sway * math.sin(2 * math.pi * t / 5.3 + 1)); r = math.radians(rot)
    src = [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]; dst = []
    for px, py in src:
        x, y = (px - A.W / 2) * flip, py - A.H / 2; x3 = x * math.cos(ay); z3 = x * math.sin(ay) + y * math.sin(ax); y3 = y * math.cos(ax); p = 2600 / (2600 + z3); x3 *= p * s; y3 *= p * s
        dst.append((cx + x3 * math.cos(r) - y3 * math.sin(r), cy + x3 * math.sin(r) + y3 * math.cos(r)))
    lay = cv2.warpPerspective(arr, cv2.getPerspectiveTransform(np.float32(src), np.float32(dst)), (W, H), flags=cv2.INTER_AREA if s < 0.8 else cv2.INTER_LINEAR)
    img.alpha_composite(Image.fromarray(lay))
def heroi(img, t, k, t0, zoom=1.0, foco=(0.5, 0.5), u=0.0, w=CW, cy=CY, entra=True, **kw):
    """uma carta grande (85 % da largura); u = 0..1 do punch-in para foco."""
    z = 1 + (zoom - 1) * u; e = 1 + (0.07 * (1 - ramp(t, t0, 7)) if entra else 0); w2 = w * z * e; h2 = w2 * 1040 / 745
    alvo = min(max(cy + (foco[1] - 0.5) * w * 1040 / 745, 640), 1130)
    x = lerp(W / 2, W / 2 - (foco[0] - 0.5) * w2, u); y = lerp(cy, alvo - (foco[1] - 0.5) * h2, u) + 6 * math.sin(2 * math.pi * (t - t0) / 3.0)
    carta(img, t, k, x, y, w2, ka=0.6 + 0.4 * u, **kw)
    if u > 0.01: img.alpha_composite(alfa(FAIXA.copy(), u))
def credito(img, k, cy):
    d = ImageDraw.Draw(img)
    for i, l in enumerate([CARTAS[k]["l"], "© Wizards of the Coast"]):
        f = 28 if d.textlength(l, font=F("Geist-Medium", 28)) < 1030 else 25
        d.text((W / 2, cy + i * 33), l, font=F("Geist-Medium", f), fill=(205, 205, 212, 255), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0, 255))
def larg(d, s, fs): return d.textlength(s, font=F("Bangers", fs))
def esc(d, x, y, s, fs, cor, sw=0):
    """escreve em Bangers com a linha de base em y; devolve o x seguinte."""
    f = F("Bangers", fs); d.text((x, y), s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor="ls"); return x + d.textlength(s, font=f)
def linha(d, y, partes, fs, larg_max, sw=0):
    """partes centradas em x, a meio de y, encolhidas até caberem."""
    t = sum(larg(d, p, fs) for p, _ in partes); fs = fs * min(1, larg_max / t); x = W / 2 - sum(larg(d, p, fs) for p, _ in partes) / 2; yb = y + fs * 0.36
    for p, c in partes: x = esc(d, x, yb, p, fs, c, sw)
def caixa(img, y, partes, borda, u, fs=76, h=96, x0=90, x1=990):
    if u <= 0.01: return
    lay, d = nova(); yy = y + (1 - u) * 24
    d.rounded_rectangle((x0, yy, x1, yy + h), 20, fill=(14, 14, 16, 240), outline=borda + (255,), width=6); linha(d, yy + h / 2, partes, fs, x1 - x0 - 50)
    img.alpha_composite(alfa(lay, u))
# ---------- cenas ----------
LG, LCY, ETQ, CRD = 860, 1096, 390, 1712     # largura da carta (80 %, como na MB-VIT11, MB-VIT12 e MB-VIT14), centro, topo da etiqueta, crédito
CI = (110, 226, 255)
_g2 = np.zeros((H, W, 4), np.uint8); _g2[..., :3] = (14, 14, 16); _g2[:, :, 3] = (np.clip((np.arange(H) - 1610) / 90, 0, 1)[:, None] * 255).astype(np.uint8); BASE = Image.fromarray(_g2)
RX = (190, 140, 255)   # violeta = «ativada» (a MB-VIT14 usa o mesmo na comparação)
# medidas no PNG da CMR 658 (745 × 1040): dois pontos em (383,5; 832); custo de x 64 a 376; efeito de x 402 a 514; texto de y 812 a 846
def regra(t, seta=None, custo=None, efeito=None, tudo=None):
    """marcas na linha da habilidade; cada argumento é o instante em que aparece. Só ocupam a zona vazia da caixa de texto."""
    def f(d, A):
        q = A.cw / 745; X = lambda x: A.M + x * q; Y = lambda y: A.M + y * q; on = lambda t0, n=7: 0 if t0 is None or t < t0 else ramp(t, t0, n)
        def cx(x0, x1, u, cor, nome=None):
            if u <= 0.01: return
            al = int(255 * min(1, 2 * u)); d.rounded_rectangle((X(x0), Y(801), X(x0 + (x1 - x0) * u), Y(855)), 9 * q, outline=cor + (al,), width=round(3.4 * q))
            if nome:
                ft = F("Bangers", 50 * q); m = X((x0 + x1) / 2); d.line((m, Y(855), m, Y(872)), fill=cor + (al,), width=round(4.5 * q)); l = d.textlength(nome, font=ft) / 2 + 14 * q
                d.rounded_rectangle((m - l, Y(872), m + l, Y(930)), 9 * q, fill=(18, 16, 20, al), outline=cor + (al,), width=round(3 * q)); d.text((m, Y(919)), nome, font=ft, fill=(VM if nome == "CUSTO" else VD) + (al,), anchor="ms")
        cx(54, 528, on(tudo), (226, 150, 0)); cx(54, 381.5, on(custo), (214, 40, 30), "CUSTO"); cx(396, 526, on(efeito), (0, 140, 62), "EFEITO")
        u = on(seta, 5)
        if u > 0.01:
            y = 786 - 26 * (1 - u) - 5 * abs(math.sin(math.pi * (t - seta) * 1.6)); pt = [(386, y), (350, y - 40), (372, y - 40), (372, y - 88), (400, y - 88), (400, y - 40), (422, y - 40)]
            d.polygon([(X(a), Y(b)) for a, b in pt], fill=(255, 190, 0, 255), outline=(20, 16, 8, 255), width=round(4 * q))
            d.rounded_rectangle((X(378), Y(806), X(391), Y(850)), 5 * q, outline=(255, 170, 0, 255), width=round(3 * q)) if custo is None or t < custo else None
            for j in range(2):   # dois anéis que se abrem e desaparecem
                p = (t - seta - 0.16 * j) / 0.55
                if 0 < p < 1: R_ = (14 + 95 * p) * q; d.ellipse((X(384.5) - R_, Y(829) - R_, X(384.5) + R_, Y(829) + R_), outline=(255, 190, 0, int(255 * (1 - p))), width=round(6 * q))
    return f
def grande(img, t, k, t0, u=0.0, zoom=1.25, fy=0.5, marca=None, entra=True, **kw):
    """carta a 80 % da largura; o punch-in vai até 1075 px, por isso nunca corta dos lados."""
    if fy < 0.5 and u > 0:   # aproximação à arte: o topo da carta fica no lugar, o nome nunca é cortado
        w2 = LG * (1 + (zoom - 1) * u) * (1 + (0.07 * (1 - ramp(t, t0, 7)) if entra else 0)); carta(img, t, k, W / 2, LCY - LG * 520 / 745 + w2 * 520 / 745 + 6 * math.sin(2 * math.pi * (t - t0) / 3.0), w2, ka=0.6 + 0.4 * u, marca=marca, **kw)
    else: heroi(img, t, k, t0, zoom, (0.5, fy), u, w=LG, cy=LCY, marca=marca, entra=entra, **kw)
    if u > 0.01: img.alpha_composite(alfa(BASE.copy(), u))
    credito(img, k, CRD)
def brilho(t, t0, d=0.9): return (t - t0) / d if 0 <= t - t0 <= d else None
def media(img, t, k, t0, **kw):   # carta a 700 px com uma caixa por baixo, sem tapar a carta
    carta(img, t, k, W / 2, 1004 + 5 * math.sin(2 * math.pi * (t - t0) / 3.0), 700 * (1 + 0.07 * (1 - ramp(t, t0, 7))), ka=0.8, **kw); credito(img, k, 1640)
def s_gancho(img, t, t0):
    grande(img, t, "seer", 0, entra=False, marca=regra(t, seta=0.35)); caixa(img, ETQ, [("VOCÊ ATIVA. ", BR), ("VOCÊ PAGA.", AM)], AM, 1, 96 * bate(t, EV["ativ"], 8, 0.07), 104)
def s_nome(img, t, t0):
    grande(img, t, "seer", t0, ramp(t, EV["nome"] - 0.1, 12), 1.12, 0.3); caixa(img, ETQ, [("VISCERA SEER", AM)], RX, 1, 96 * bate(t, EV["nome"], 8, 0.10), 100)
def s_corpo(img, t, t0):   # sacrifício: a criatura perde a cor e cai (vai para o cemitério)
    a = EV["c_usar"] - 0.85; q = min(max((t - a) / 0.85, 0), 1); g = ramp(t, EV["sac"], 10)
    w = LG * (1 + 0.07 * (1 - ramp(t, t0, 7))); carta(img, t, "corpse", W / 2, LCY + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) + 1500 * q ** 2.4, w, rot=-16 * q * q, ka=0.6 * (1 - g), cinza=0.85 * g)
    if q < 0.05: credito(img, "corpse", CRD)
    caixa(img, ETQ, [("SACRIFIQUE ", VM), ("UMA CRIATURA", BR)], VM, 1, 92 * bate(t, EV["sac"], 8, 0.10), 100)
def s_usar(img, t, t0):
    grande(img, t, "seer", t0, ramp(t, t0, 8), 1.25, 0.80, marca=regra(t, tudo=t0 + 0.15)); caixa(img, ETQ, [("USA A ", BR), ("HABILIDADE", AM)], AM, 1, 92, 100)
def s_vid(img, t, t0):   # vidência: a carta do topo levanta uma ponta e volta (só você olha; o vídeo não mostra a frente)
    p = min(max((t - t0 - 0.1) / 0.9, 0), 1); media(img, t, "verso", t0, flip=1 - 0.55 * math.sin(math.pi * p) ** 2)
    caixa(img, ETQ, [("VIDÊNCIA 1: ", VD), ("OLHE O TOPO", BR)], VD, 1, 88 * bate(t, t0 + 0.05, 8, 0.10), 100); caixa(img, 1522, [("FICA NO TOPO", BR), (" OU ", CZ), ("VAI PARA O FUNDO", BR)], VD, ramp(t, t0 + 0.25, 7), 68, 96)
def s_escolhe(img, t, t0):
    a, p = EV["anun"], EV["paga"]
    if t < a: media(img, t, "seer", t0)
    else: grande(img, t, "seer", a, ramp(t, a, 8), 1.25, 0.80, marca=regra(t, tudo=a + 0.1 if t < p else None, custo=p))
    if t < a: caixa(img, ETQ, [("VOCÊ ", BR), ("ESCOLHE", AM), (" QUANDO", BR)], AM, 1, 96 * bate(t, EV["esc"], 8, 0.12), 100); caixa(img, 1522, [("SEMPRE QUE TIVER ", BR), ("PRIORIDADE", AM)], AM, ramp(t, EV["esc"] + 0.35, 7), 68, 96)
    elif t < p: caixa(img, ETQ, [("1  ", AM), ("ANUNCIA", BR)], AM, 1, 96 * bate(t, a, 8, 0.12), 100)
    else: caixa(img, ETQ, [("2  ", VM), ("PAGA O CUSTO", BR)], VM, 1, 96 * bate(t, p, 8, 0.12), 100)
def s_dica(img, t, t0):
    grande(img, t, "seer", t0, sheen=None); caixa(img, ETQ, [("DICA ", AM), ("VISUAL", BR)], AM, 1, 96 * bate(t, t0, 8, 0.10), 100)
def s_pontos(img, t, t0):   # o pagamento: corte para a linha da habilidade, seta nos dois pontos, depois custo e efeito
    c, f = EV["custo"], EV["efeito"]; grande(img, t, "seer", t0, 1.0, 1.25, 0.80, marca=regra(t, seta=t0 + 0.05, custo=c, efeito=f))
    if t < c: caixa(img, ETQ, [("PROCURE OS ", BR), ("DOIS PONTOS", AM)], AM, 1, 92 * bate(t, t0, 8, 0.12), 100)
    else: caixa(img, ETQ, [("CUSTO", VM), ("  :  ", AM), ("EFEITO" if t >= f else "?", VD if t >= f else CZ)], AM, 1, 104 * bate(t, f if t >= f else c, 8, 0.12), 108)
def s_mas(img, t, t0):
    grande(img, t, "verso", t0); caixa(img, ETQ, [("E QUANDO VOCÊ ", BR), ("NÃO", VM), (" ATIVA?", BR)], CI, 1, 92 * bate(t, EV["nao"], 8, 0.12), 100)
def s_partida(img, t, t0):   # a carta treme e começa a virar sozinha; não mostra a resposta
    p = min(max((t - EV["disp"]) / 1.0, 0), 1); k = 1 - p if t >= EV["disp"] else 0
    carta(img, t, "verso", W / 2 + 14 * k * math.sin(70 * t), LCY + 6 * math.sin(2 * math.pi * (t - t0) / 3.0), LG * (1 + 0.04 * k), rot=2.2 * k * math.sin(55 * t), ka=0.6 + 0.4 * k, flip=1 - 0.72 * math.sin(math.pi * p) ** 2)
    credito(img, "verso", CRD); caixa(img, ETQ, [("A PARTIDA ", BR), ("DISPARA?", AM)], CI, 1, 96 * bate(t, EV["disp"], 8, 0.14), 100)
def s_fim(img, t, t0):
    u = ramp(t, t0, 10); w = lerp(LG, 920 * 0.66, u); cy = lerp(LCY, 945, u); carta(img, t, "seer", W / 2, cy + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) * u, w, ka=0.8)
    caixa(img, ETQ, [("ATIVADA: ", RX), ("VOCÊ ESCOLHE E PAGA", BR)], RX, 1, 88 * bate(t, t0, 8, 0.08), 100)
    credito(img, "seer", round(lerp(CRD, 1392, u))); caixa(img, 1486, [("E A OUTRA? ", BR), ("PRÓXIMO EPISÓDIO", AM)], CI, ramp(t, EV["prox"], 6), 72, 92)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1604))
CENAS = [(0.0, s_gancho), (EV["c_nome"], s_nome), (EV["c_corpo"], s_corpo), (EV["c_usar"], s_usar), (EV["vid"], s_vid), (EV["c_esc"], s_escolhe), (EV["c_dica"], s_dica), (EV["dois"], s_pontos), (EV["c_mas"], s_mas), (EV["c_part"], s_partida), (EV["c_fim"], s_fim)]
CORTES = [(t0, cor) for (t0, _), cor in zip(CENAS[1:], [RX, VM, AM, VD, RX, AM, AM, CI, CI, None]) if cor]
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("HABILIDADE ATIVADA", AM)]
    x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2 + 20
    for p, c in ps: tc(d, (x, 150), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
def paginas(pal):
    """páginas da legenda: quebram na pontuação; até 2 linhas, equilibradas, sem palavra sozinha."""
    def parte(ix, n):   # reparte ix em n blocos seguidos de comprimento parecido
        if n == 1: return [ix]
        q = lambda b: sum(len(pal[i][0]) + 1 for i in b); k = min(range(1, len(ix)), key=lambda k: abs(q(ix[:k]) - q(ix) / n)); return [ix[:k]] + parte(ix[k:], n - 1)
    pags, cur = [], []
    for j, p in enumerate(pal):
        cur.append(j)
        if p[0][-1] in ".?!:;," or j == len(pal) - 1:
            q = sum(len(pal[i][0]) + 1 for i in cur)
            for b in parte(cur, math.ceil(q / 44)): pags.append(parte(b, 2 if sum(len(pal[i][0]) + 1 for i in b) > 23 else 1))
            cur = []
    return pags
PAGS = {f["id"]: paginas(f["palavras"]) for f in FALAS}
def legenda(img, t):
    f = next((f for f in FALAS if f["ini"] - 0.05 <= t <= f["fim"] + 0.18), None)
    if not f: return
    pal = f["palavras"]; at = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0]); M = str.upper
    pg = next(g for g in PAGS[f["id"]] if at in sum(g, [])); d = ImageDraw.Draw(img); y0 = 272 if len(pg) == 2 else 318
    for li, lin in enumerate(pg):
        ws = [M(pal[i][0]) for i in lin]; x = (W - larg(d, " ".join(ws), 84)) / 2
        for i, w in zip(lin, ws):
            if pal[i][1] - 0.04 <= t: esc(d, x, y0 + li * 90, w, 84, AM if pal[i][3] else BR, 7)
            x += larg(d, w + " ", 84)
def quadro(i):
    t = i / FPS; img = FUNDOS[(i // 2) % 4].copy(); j = max(j for j, c in enumerate(CENAS) if t >= c[0] - 1e-6); t0, fn = CENAS[j]
    fn(img, t, t0)
    for t1, cor in CORTES:
        q = i - math.ceil(t1 * FPS - 1e-6)
        if q in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), tuple(cor) + (int(255 * (0.30 if q == 0 else 0.13)),)))
    if t < EV["logo"]: img.alpha_composite(SIMB, (40, 60))
    topo(img, t); legenda(img, t); return img.convert("RGB")
if __name__ == "__main__":
    if sys.argv[2] == "still":
        for j in range(3, len(sys.argv), 2): quadro(round(float(sys.argv[j]) * FPS)).save(sys.argv[j + 1])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4])
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", sys.argv[5]], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(quadro(i).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
