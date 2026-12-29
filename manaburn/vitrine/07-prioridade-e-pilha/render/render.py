"""MB-VIT07 «Magic sem mistério: prioridade e pilha» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT06.
Novo: a pilha. Cada carta deita-se (rotação no eixo x) e assenta por cima da anterior; resolve de cima para baixo e o lugar vago vira linha da lista.
As auras da pilha desenham-se todas antes das cartas: nunca passam por cima da arte. O fim volta à composição do quadro 0 (loop).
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
AZ, CO = (120, 200, 255), (255, 140, 105)   # cor de cada jogador
CARTAS = {
 "opt":      dict(tipo="azul", n="OPT", dono=0, l="Opt · Dominaria (2018) · Arte: Tyler Jacobson", seed=7),
 "consider": dict(tipo="azul", n="CONSIDER", dono=1, l="Consider · Innistrad: Midnight Hunt (2021) · Arte: Zezhou Chen", seed=11),
 "impulse":  dict(tipo="azul", n="IMPULSE", dono=0, l="Impulse · Dominaria United (2022) · Arte: Sam Guay", seed=13),
 "think":    dict(tipo="azul", n="THINK TWICE", dono=1, l="Think Twice · Innistrad (2011) · Arte: Anthony Francisco", seed=17)}
ORD = ["opt", "consider", "impulse", "think"]; DONO = [("VOCÊ", AZ), ("OPONENTE", CO)]
FL = {"azul": (0x5C, 0xB4, 0xFF)}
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
    """carta com aura, centro (cx, cy), largura w, rotação em graus (90 = virada). marca = (x0, y0, x1, y1, u) relativo à carta: contorno amarelo no texto."""
    if al <= 0.01 or abs(flip) < 0.02 or w < 4: return
    base = 920 if w > 560 else 520; A = aura(k, base); s = w / base; c = A.camada(t, ka, sheen)
    if marca and marca[4] > 0.01:
        m = Image.new("RGBA", c.size, (0, 0, 0, 0)); x0, y0, x1, y1, u = marca
        ImageDraw.Draw(m).rounded_rectangle((A.M + x0 * A.cw, A.M + y0 * A.ch, A.M + (x0 + (x1 - x0) * u) * A.cw, A.M + y1 * A.ch), 14, outline=(255, 190, 0, 255), width=9); c = Image.alpha_composite(c, m)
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
def credito(img, ks, cy):
    if not ks: return
    d = ImageDraw.Draw(img)
    for i, l in enumerate([CARTAS[k]["l"] for k in ks] + ["© Wizards of the Coast"]):
        d.text((W / 2, cy + i * 33), l, font=F("Geist-Medium", 28), fill=(205, 205, 212, 225), anchor="mt", stroke_width=2, stroke_fill=(0, 0, 0, 170))
def caixa(img, y, partes, borda, u, fs=54, h=96, x0=110, x1=970):
    if u <= 0.01: return
    lay, d = nova(); yy = y + (1 - u) * 36
    d.rounded_rectangle((x0, yy, x1, yy + h), 20, fill=(14, 14, 16, 232), outline=borda + (255,), width=6); f = F("Bangers", fs)
    x = (x0 + x1 - sum(d.textlength(p, font=f) for p, _ in partes)) / 2
    for p, c in partes: d.text((x, yy + h / 2), p, font=f, fill=c, anchor="lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def selo(img, t, t0, x, y, s, cor, fs=110, fim=None):
    """número/efeito que salta (dano, vida, ficha)."""
    if t < t0 or (fim and t > fim + 0.2): return
    lay, d = nova(); u = min((t - t0) * FPS / 5, 1); f = F("Bangers", fs * (1.7 - 0.7 * ease(u))); tc(d, (x, y), s, f, cor, 10, "mm")
    img.alpha_composite(alfa(lay, ease(u) * (1 - (ramp(t, fim, 6) if fim else 0))))
# ---------- pilha ----------
PX, PW, PASSO, THETA = 684, 520, 190, 62.0        # centro x, largura, distância entre cartas, inclinação (graus)
Y4 = 578                                         # centro da carta do topo com quatro na pilha
def slot(i, oy=0): return dict(cx=PX, cy=Y4 + (3 - i) * PASSO + oy, w=PW, th=THETA)
def mist(a, b, u): return {k: lerp(a[k], b[k], u) for k in a}
HERO = dict(cx=W / 2, cy=1012.0, w=860, th=0.0)
def quad(A, base, p, t, sway):
    s = p["w"] / base; th = math.radians(p["th"]); ay = math.radians(3 * sway * math.sin(2 * math.pi * t / 4.2)); r = math.radians(p.get("rot", 0)); dst = []
    for px, py in [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]:
        x, y = (px - A.W / 2) * s, (py - A.H / 2) * s; X = x * math.cos(ay); z = x * math.sin(ay) - y * math.sin(th); Y = y * math.cos(th); q = 2600 / (2600 + z)
        X, Y = X * q, Y * q; dst.append((p["cx"] + X * math.cos(r) - Y * math.sin(r), p["cy"] + X * math.sin(r) + Y * math.cos(r)))
    return np.float32([(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]), np.float32(dst)
_C = {}
def so_carta(k, base):  # sombra + carta, sem aura
    if (k, base) not in _C:
        A = aura(k, base); o = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0)); o.alpha_composite(A.sombra); o.alpha_composite(A.carta, (A.M, A.M)); _C[(k, base)] = np.asarray(o)
    return _C[(k, base)]
def poe(img, arr, src, dst, al=1.0):  # deforma só a zona ocupada
    x0, y0 = np.maximum(np.floor(dst.min(0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(dst.max(0)), (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    lay = cv2.warpPerspective(arr, cv2.getPerspectiveTransform(src, dst - np.float32([x0, y0])), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA)
    if al < 0.99: lay = lay.copy(); lay[..., 3] = (lay[..., 3] * al).astype(np.uint8)
    img.alpha_composite(Image.fromarray(lay), (int(x0), int(y0)))
def cartas(img, t, ps, ka=0.6):
    """ps = [(carta, pose, alfa, força da aura)], de baixo para cima. Primeiro todas as auras, depois as cartas."""
    ps = [p for p in ps if p[2] > 0.01]; nev = {}
    for passe in (0, 1):
        for k, p, al, f in ps:
            base = 920 if p["w"] > 600 else 620; A = aura(k, base); src, dst = quad(A, base, p, t, 0.0 if p["th"] > 5 else 1.0)
            if passe: poe(img, so_carta(k, base), src, dst, al)
            elif ka * f > 0.02:   # na pilha as quatro são azuis e deitadas: uma só névoa por quadro serve a todas
                c = (p["th"] > 5 and al >= 0.99, round(ka * f, 3), base)
                if not c[0] or c not in nev: nev[c] = np.asarray(A.camada(t, ka * f))
                poe(img, nev[c], src, dst, al)
def etiqueta(img, k, i, u, oy=0):
    """nome e dono, à esquerda da carta na pilha."""
    if u <= 0.01: return
    lay, d = nova(); y = Y4 + (3 - i) * PASSO + oy + 62; nm, cor = DONO[CARTAS[k]["dono"]]; x = 40 - 50 * (1 - u)
    d.rounded_rectangle((x, y - 56, x + 340, y + 62), 18, fill=(14, 14, 16, 236), outline=cor + (255,), width=5)
    f = F("Bangers", 60); d.text((x + 22, y - 14), CARTAS[k]["n"], font=f, fill=BR, anchor="lm"); d.text((x + 22, y + 38), nm, font=F("Geist-Bold", 28), fill=cor, anchor="lm"); img.alpha_composite(alfa(lay, u))
def linha(img, t, k, i, n, u):
    """lugar vago da pilha → linha da lista: carta pequena inteira, ordem e nome."""
    y = Y4 + (3 - i) * PASSO - 60; cartas(img, t, [(k, dict(cx=110, cy=y, w=122, th=0.0), 1, 0.5)]); lay, d = nova(); z = 1 + 0.25 * (1 - u)
    tc(d, (225, y), f"{n}", F("Bangers", 130 * z), AM, 8, "mm"); tc(d, (278, y - 18), CARTAS[k]["n"], F("Bangers", 82 * z), BR, 7, "lm"); tc(d, (282, y + 46), "RESOLVEU", F("Geist-Bold", 34), VD, 4, "lm"); img.alpha_composite(alfa(lay, u))
def carimbo(img, t, t0, x, y, fs=120, fim=None):
    """selo RESOLVE."""
    if t < t0 or (fim and t > fim): return
    u = min((t - t0) * FPS / 5, 1); z = 1.7 - 0.7 * ease(u); f = F("Bangers", fs * z); lay, d = nova(); w = d.textlength("RESOLVE", font=f) / 2 + 34 * z; h = fs * 0.62 * z
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 22, fill=(12, 40, 22, 240), outline=VD + (255,), width=10); d.text((x, y + 3), "RESOLVE", font=f, fill=VD, anchor="mm")
    img.alpha_composite(alfa(lay.rotate(-7, center=(x, y), resample=Image.BICUBIC), ease(u)))
# ---------- prioridade ----------
PY = 1490; PC = [285, 795]
def placas(img, t, passos, u=1.0):
    """passos = [(t, quem tem a prioridade 0/1/None, {quem já passou})]: a ficha dourada anda de um jogador para o outro."""
    j = max([i for i, p in enumerate(passos) if t >= p[0]] or [0]); t0, q, ps = passos[j]; ant = passos[j - 1][1] if j else q; lay, d = nova(); m = ramp(t, t0, 7)
    for i, (nm, cor) in enumerate(DONO):
        on = q == i and (m > 0.6 or ant == q or ant is None); x0, x1 = PC[i] - 235, PC[i] + 235; z = 5 * math.sin(2 * math.pi * t * 1.6) if on else 0
        d.rounded_rectangle((x0 - z, PY - 54 - z, x1 + z, PY + 54 + z), 24, fill=(255, 216, 74, 255) if on else (24, 24, 28, 240), outline=(255, 255, 255, 255) if on else cor + (255,), width=5)
        if on: d.text((PC[i] + 30, PY - 17), nm, font=F("Bangers", 56), fill=(14, 14, 16), anchor="mm"); d.text((PC[i] + 30, PY + 32), "TEM A PRIORIDADE", font=F("Geist-Bold", 28), fill=(14, 14, 16), anchor="mm")
        elif i in ps: d.text((PC[i], PY - 17), nm, font=F("Bangers", 56), fill=(150, 150, 158), anchor="mm"); d.text((PC[i], PY + 32), "PASSOU", font=F("Geist-Bold", 30), fill=VD, anchor="mm")
        else: d.text((PC[i], PY), nm, font=F("Bangers", 62), fill=cor, anchor="mm")
    if q is not None:
        a = PC[ant if ant is not None else q] - 185; b = PC[q] - 185; x = lerp(a, b, m); y = PY - 70 * math.sin(math.pi * m) * (a != b)
        d.ellipse((x - 38, y - 38, x + 38, y + 38), fill=(255, 255, 255), outline=(200, 140, 0), width=7); d.text((x, y + 2), "P", font=F("Bangers", 54), fill=(150, 95, 0), anchor="mm")
    img.alpha_composite(alfa(lay, u))
def creditos(img, ks): credito(img, ks, 1690)
# ---------- cenas ----------
def titulo(img, partes, u=1.0, y=490, fs=112):
    lay, d = nova(); f = F("Bangers", fs); x = (W - sum(d.textlength(p, font=f) for p, _ in partes)) / 2
    for p, c in partes: tc(d, (x, y), p, f, c, 9, "lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def queda(t, t0, i, oy=0, n=8):
    """carta que cai no seu lugar; devolve (pose, alfa)."""
    u = min(max((t - t0) * FPS / n, 0), 1); p = slot(i, oy); p["cy"] -= 420 * (1 - u) ** 2; p["w"] *= 1 + 0.25 * (1 - u); return p, min(1, u * 3)
GOY, GZ = 0, 1.0
def reduz(p, z=GZ): return dict(p, cy=762 + (p["cy"] - Y4 - GOY) * z, w=p["w"] * z)
def s_gancho(img, t, t0):
    g = [EV["g1"], EV["g2"], EV["g3"], EV["g4"]]; sai = EV["g1"] - 0.30; ps = []
    for i, k in enumerate(ORD):
        if t < EV["g1"] - 0.02: u = ramp(t, sai, 7); p = slot(i, GOY); p["cy"] -= 700 * u * u; al = 1 - u
        else: p, al = queda(t, g[i], i, GOY)
        ps.append((k, dict(reduz(p), cx=W / 2), al, 1.0))
    q = ramp(t, EV["quem"], 5); cartas(img, t, ps, 0.6 + 0.4 * q); titulo(img, [("QUEM RESOLVE ", BR), ("PRIMEIRO?", AM)], fs=112 * bate(t, EV["quem"], 9, 0.10))
    creditos(img, ORD)
def s_prio(img, t, t0):
    p = dict(HERO, cy=850, w=600); cartas(img, t, [("opt", p, 1, 1.0)]); d = EV["direito"]
    caixa(img, 1296, [("PRIORIDADE", AM), (" = DIREITO DE AGIR", BR)], AM, ramp(t, t0 + 0.25, 6), 64, 106, 90, 990)
    placas(img, t, [(t0, 0, set()), (d + 0.1, 1, set()), (d + 0.95, 0, set())]); creditos(img, ["opt"])
def s_inst(img, t, t0):
    m = EV["inst"]; heroi(img, t, "opt", t0, marca=(0.05, 0.562, 0.30, 0.618, ramp(t, m, 8)))
    caixa(img, 1290, [("1 ", AM), ("MÁGICA INSTANTÂNEA", BR)], AM, ramp(t, m, 6), 72, 112, 150, 930); caixa(img, 1426, [("2 ", AM), ("HABILIDADE", BR)], AM, ramp(t, EV["habil"], 6), 72, 112, 150, 930); credito(img, ["opt"], 1712)
def s_passa(img, t, t0):
    cartas(img, t, [("opt", dict(HERO, cy=850, w=600), 1, 0.8)]); caixa(img, 1296, [("3 ", AM), ("PASSAR A PRIORIDADE", BR)], AM, ramp(t, t0, 5), 72, 112, 90, 990)
    placas(img, t, [(t0, 0, set()), (t0 + 0.55, 1, {0})]); creditos(img, ["opt"])
def vazio(img, i, u, txt=None):
    """lugar à espera da próxima carta: contorno tracejado, deitado como as cartas."""
    if u <= 0.01: return
    p = slot(i); a = np.zeros((1040, 745, 4), np.uint8); im = Image.fromarray(a); d = ImageDraw.Draw(im)
    for q in range(0, 1040, 90): d.line((8, q, 8, q + 52), fill=AM + (255,), width=14); d.line((737, q, 737, q + 52), fill=AM + (255,), width=14)
    for q in range(0, 745, 90): d.line((q, 8, q + 52, 8), fill=AM + (255,), width=20); d.line((q, 1030, q + 52, 1030), fill=AM + (255,), width=20)
    class A: W, H = 745, 1040
    src, dst = quad(A, 745, p, 0, 0); poe(img, np.asarray(im), src, dst, u)
    if txt: lay, d = nova(); tc(d, (PX, p["cy"]), txt, F("Bangers", 70), AM, 7, "mm"); img.alpha_composite(alfa(lay, u))
def entra(img, t, t0, i, mostra, cai, passos, extra=None):
    """carta i: aparece grande ao ser dita e deita-se no topo da pilha."""
    k = ORD[i]; ps = [(ORD[j], slot(j), 1, 1.0) for j in range(i)]; u = ramp(t, cai, 10); a = ramp(t, mostra, 6)
    q = mist(dict(HERO, w=HERO["w"] * bate(t, mostra, 9, 0.10), cy=HERO["cy"] + 300 * (1 - a)), slot(i), u); som = 14 * math.exp(-(t - cai - 0.33) * 9) if t > cai + 0.33 else 0
    ps = [(c, dict(p, cy=p["cy"] + som * (0.5 + 0.5 * j / max(1, i))), al, f) for j, (c, p, al, f) in enumerate(ps)]
    if u >= 1: cartas(img, t, ps + [(k, dict(slot(i), cy=slot(i)["cy"] + som), 1, 1.6)])
    else:
        cartas(img, t, ps)
    for j in range(i): etiqueta(img, ORD[j], j, 1)
    placas(img, t, passos)
    if u < 1 and a > 0:
        img.alpha_composite(Image.new("RGBA", (W, H), (14, 14, 16, int(205 * a * (1 - u))))); cartas(img, t, [(k, q, a, 1.6 * (1 - u))])
        nm, cor = DONO[CARTAS[k]["dono"]]; caixa(img, 1452, [(nm, cor), (" JOGA" if nm != "VOCÊ" else " JOGA", BR)], cor, a * (1 - ramp(t, cai, 4)), 74, 112, 230, 850)
    etiqueta(img, k, i, ramp(t, cai + 0.33, 6))
    if extra: extra(img, t)
    creditos(img, ORD[:i + 1])
def s_opt(img, t, t0):
    def ex(img, t):
        if t < EV["opt_cai"]: caixa(img, 420, [("SEU TURNO", AZ), (" · PILHA VAZIA", BR)], AZ, ramp(t, t0 + 0.1, 6) * (1 - ramp(t, EV["jogo"] - 0.15, 4)), 66, 104, 130, 950)
        caixa(img, 560, [("MÁGICA ", AM), ("ENTRA NA PILHA", BR)], AM, ramp(t, EV["terreno"] - 0.1, 6), 72, 112, 130, 950); caixa(img, 700, [("TERRENO ", VM), ("NÃO USA A PILHA", BR)], VM, ramp(t, EV["terreno"] + 0.35, 6), 72, 112, 130, 950)
    if t < EV["jogo"]: vazio(img, 0, ramp(t, t0, 5), "PILHA")
    entra(img, t, t0, 0, EV["jogo"], EV["opt_cai"], [(t0, 0, set())], ex)
def s_con(img, t, t0): entra(img, t, t0, 1, EV["con"], EV["con_cai"], [(t0, 0, set()), (t0 + 0.45, 1, {0}), (EV["con_cai"] + 0.3, 1, set())])
def s_imp(img, t, t0): entra(img, t, t0, 2, EV["imp"], EV["imp_cai"], [(t0, 1, set()), (t0 + 0.40, 0, {1}), (EV["imp_cai"] + 0.3, 0, set())])
def s_thi(img, t, t0):
    entra(img, t, t0, 3, EV["thi"], EV["thi_cai"], [(t0, 0, set()), (t0 + 0.40, 1, {0}), (EV["thi_cai"] + 0.3, 1, set())])
    if t >= EV["quatro"]:
        for i in range(4):  # conta de baixo para cima
            selo(img, t, EV["quatro"] + i * 0.14, 1000, Y4 + (3 - i) * PASSO + 50, str(i + 1), AM, 120)
def sai(img, t, t0, i, passos, r, sel, some, grande=False):
    """resolve a carta i (topo): sobe, leva o selo e vai para a lista; as de baixo ficam no lugar."""
    k = ORD[i]; n = 4 - i; u = ramp(t, r, 9); v = ramp(t, some, 9); base = [(ORD[j], slot(j), 1, 1.0) for j in range(i)]
    alto = dict(cx=W / 2, cy=930.0, w=820, th=0.0) if grande else dict(cx=822, cy=min(slot(i)["cy"] + 40, 1080), w=400, th=0.0)
    fim = dict(cx=110, cy=Y4 + (3 - i) * PASSO - 60, w=122, th=0.0); topo_ = [(k, mist(mist(slot(i), alto, u), fim, v), 1, 1 + 0.6 * u * (1 - v))] if v < 1 else []
    cartas(img, t, base + ([] if grande and u > 0 else topo_))
    for j in range(i): etiqueta(img, ORD[j], j, 1)
    for j in range(i + 1, 4): linha(img, t, ORD[j], j, 4 - j, 1)
    etiqueta(img, k, i, 1 - ramp(t, r, 4)); placas(img, t, passos)
    if u > 0 and grande: img.alpha_composite(Image.new("RGBA", (W, H), (14, 14, 16, int(190 * u * (1 - v)))))
    if v < 1:
        if grande and u > 0: cartas(img, t, topo_)
        carimbo(img, t, sel, alto["cx"], alto["cy"] + alto["w"] * 0.42, 150 if grande else 92, some)
    else: linha(img, t, k, i, n, ramp(t, some + 0.3, 4))
def s_r1(img, t, t0):
    a, b, c = EV["p7a"], EV["p7b"], EV["p7c"]; f = FIM["F7"] + 0.12
    sai(img, t, t0, 3, [(t0, 1, set()), (a + 0.25, 0, {1}), (c, None, {0, 1})], EV["r1"], EV["sel1"], f, True); creditos(img, ORD)
    if c <= t < EV["r1"]: caixa(img, 1326, [("OS DOIS PASSARAM", VD)], VD, ramp(t, c, 5), 76, 110, 200, 880)
def s_r2(img, t, t0): r = EV["r2"]; sai(img, t, t0, 2, [(t0, 0, set()), (r - 0.55, 1, {0}), (r - 0.18, None, {0, 1})], r, r + 0.28, FIM["F8"] + 0.12); creditos(img, ORD)
def s_r3(img, t, t0): r = EV["r3"]; sai(img, t, t0, 1, [(t0, 0, set()), (t0 + 0.38, 1, {0}), (r - 0.05, None, {0, 1})], r, r + 0.28, FIM["F8b"] + 0.12); creditos(img, ORD)
def s_r4(img, t, t0):
    r = EV["r4"]; l = EV["c_lista"]; w = ramp(t, l + 0.35, 7)
    sai(img, t, t0, 0, [(t0, 0, set()), (r - 0.75, 1, {0}), (r - 0.25, None, {0, 1})], r, r + 0.24, l)
    if w > 0:
        lay, d = nova(); y0, y1 = Y4 - 130, Y4 + 3 * PASSO - 20; ya = lerp(y0, y1, ramp(t, l + 0.35, 12)); d.line((800, y0, 800, ya), fill=AM + (255,), width=30); d.polygon([(740, ya - 10), (860, ya - 10), (800, ya + 75)], fill=AM + (255,)); img.alpha_composite(lay)
        b = FUNDOS[(round(t * FPS) // 2) % 4].crop((0, 1330, W, 1660)); b.putalpha(int(255 * w)); img.alpha_composite(b, (0, 1330)); lay, d = nova(); tc(d, (W / 2, 1460), "DE CIMA PARA BAIXO!", F("Bangers", 142 * bate(t, l + 0.35, 9, 0.05)), AM, 11, "mm"); img.alpha_composite(alfa(lay, w))
    creditos(img, ORD)
def s_volta(img, t, t0):
    r = EV["res9"]; p = EV["prio9"]; n = EV["nov9"]; e = EV["resp9"]; cartas(img, t, [(ORD[j], slot(j), 1, 1.0) for j in range(3)])
    for j in range(3): etiqueta(img, ORD[j], j, 1)
    u = ramp(t, r + 0.25, 10); vazio(img, 3, ramp(t, e, 6) * (1 - ramp(t, e + 1.1, 6)) * (0.75 + 0.25 * math.sin(2 * math.pi * t * 1.8)), "NOVA RESPOSTA?")
    placas(img, t, [(t0, None, {0, 1}), (p, 0, set()), (n + 0.1, 1, {0}), (e + 1.15, None, {0, 1})])
    if u < 1: q = slot(3); al = 1 - u; cartas(img, t, [("think", dict(q, cy=q["cy"] - 130 * u), al, 1 - u)]); etiqueta(img, "think", 3, 1 - u); carimbo(img, t, r - 0.1, PX, q["cy"] - 130 * u, 90, r + 0.5)
    caixa(img, 1326, [("DEPOIS DE CADA UMA, ", BR), ("PRIORIDADE DE NOVO", AM)], AM, ramp(t, p + 0.1, 6) * (1 - ramp(t, e, 5)), 58, 104, 60, 1020)
    caixa(img, 1326, [("OS DOIS PASSARAM? ", AM), ("RESOLVE A PRÓXIMA", BR)], AM, ramp(t, e + 1.15, 6), 58, 104, 60, 1020); creditos(img, ORD)
def s_pratos(img, t, t0):
    ps = []; g = [EV["q1"] - 0.25, EV["q2"], EV["q3"], EV["q4"]]; ti, vo = EV["tira"], EV["volta"]
    for i, k in enumerate(ORD):
        if t < g[0]: a = ramp(t, g[0] - 0.2, 6); p = slot(i, GOY); p["cy"] -= 900 * a * a; al = 1 - a
        else: p, al = queda(t, g[i], i, GOY)
        if i == 3 and t >= ti: u = ramp(t, ti + 0.1, 10) * (1 - ramp(t, vo, 9)); p = dict(p, cy=p["cy"] - 150 * u + 0 * u, w=p["w"] * (1 + 0.10 * u), rot=-5 * u)
        ps.append((k, dict(reduz(p), cx=W / 2), al, 1.0 + (0.6 if i == 3 and t >= ti else 0)))
    cartas(img, t, ps)
    if t < g[0]: titulo(img, [("IGUAL A ", BR), ("PRATOS", AM)], ramp(t, t0 + 0.1, 5) * (1 - ramp(t, g[0] - 0.25, 5)), y=480)
    if ti + 0.3 <= t < vo + 0.1: selo(img, t, ti + 0.3, 880, 1010, "SAI", VD, 110); selo(img, t, ti + 0.4, 905, 1100, "PRIMEIRO", VD, 72)
    if g[0] <= t < ti: selo(img, t, g[0] + 0.1, 150, 1290, "ENTRA", AM, 84); selo(img, t, g[0] + 0.2, 150, 1370, "PRIMEIRO", AM, 60)
    creditos(img, ORD)
def s_fim(img, t, t0):
    cartas(img, t - TOT, [(k, dict(reduz(slot(i, GOY)), cx=W / 2), 1, 1.0) for i, k in enumerate(ORD)]); c = EV["conta"]
    titulo(img, [("QUAL VOCÊ JOGA ", BR), ("PRIMEIRO?", AM)], ramp(t, t0, 5), fs=100 * bate(t, c, 9, 0.10)); creditos(img, ORD)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1540))
    else: caixa(img, 1540, [("CONTA AÍ!", AM)], (0x5C, 0xB4, 0xFF), ramp(t, c, 5), 70, 104, 350, 730)
FIM = {f["id"]: f["fim"] for f in FALAS}
CENAS = [(0.0, s_gancho), (EV["c_prio"], s_prio), (EV["c_inst"], s_inst), (EV["c_passa"], s_passa), (EV["c_opt"], s_opt), (EV["c4"], s_con), (EV["c5"], s_imp), (EV["c6"], s_thi),
         (EV["c7"], s_r1), (FALAS[7]["ini"] - 0.02, s_r2), (FIM["F8"] + 0.56, s_r3), (FIM["F8b"] + 0.56, s_r4), (EV["c9"], s_volta), (EV["c10"], s_pratos), (EV["c_fim"], s_fim)]
CORTES = [EV[k] for k in ("c_prio", "c_inst", "c_passa", "c_opt", "c9", "c10")]   # só aqui há corte (com flash); entre cartas a pilha é contínua
def topo(img, t):
    d = ImageDraw.Draw(img); r = "REVENDO: DEPOIS DA 1ª RESOLVER" if EV["c9"] <= t < EV["c10"] else "PRIORIDADE E PILHA"; f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), (r, AM)]
    if r[0] == "R": ps = [(r, AM)]
    x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2 + 20
    for p, c in ps: tc(d, (x, 150), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
def paginas(pal):
    pags, cur, lin, n = [], [], [], 0
    for j, p in enumerate(pal):
        txt = p[0]
        if n + len(txt) > 21 and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + [j]; n += len(txt) + 1
        if txt[-1] in ".?!" and len(txt) > 2: cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
    if lin: cur.append(lin)
    if cur: pags.append(cur)
    return pags
PAGS = {f["id"]: paginas(f["palavras"]) for f in FALAS}
def legenda(img, t):
    f = next((f for f in FALAS if f["ini"] - 0.05 <= t <= f["fim"] + 0.18), None)
    if not f or (EV["quem"] <= t < EV["c_prio"]): return   # o título já é a pergunta falada
    pal = f["palavras"]; at = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0])
    pg = next(g for g in PAGS[f["id"]] if at in sum(g, [])); d = ImageDraw.Draw(img); fn = F("Bangers", 84)
    y0 = 200 if len(pg) == 2 else 244
    for li, lin in enumerate(pg):
        ws = [pal[i][0].upper() for i in lin]; x = (W - d.textlength(" ".join(ws), font=fn)) / 2
        for i, w in zip(lin, ws):
            if pal[i][1] - 0.04 <= t: tc(d, (x, y0 + li * 92), w, fn, AM if pal[i][3] else BR, 7)
            x += d.textlength(w + " ", font=fn)
def quadro(i):
    t = i / FPS; img = FUNDOS[(i // 2) % 4].copy(); j = max(j for j, c in enumerate(CENAS) if t >= c[0] - 1e-6); t0, fn = CENAS[j]
    fn(img, t, t0)
    for t1 in CORTES:
        q = i - math.ceil(t1 * FPS - 1e-6)
        if q in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), FL["azul"] + (int(255 * (0.34 if q == 0 else 0.15)),)))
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
