"""MB-VIT11 «O que são Brackets?» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT09 (pipeline da MB-VIT06).
Uma carta por Bracket, a mesma nas duas passagens; etiqueta numerada por cima da carta; nada por cima do texto citado.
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
 "sphere":   dict(tipo="incolor", l="Commander’s Sphere · Commander Masters (2023) · Arte: Ryan Alexander Lee", seed=7),
 "compass":  dict(tipo="incolor", l="Navigator’s Compass · Dominaria (2018) · Arte: Sung Choi", seed=11),
 "exhib":    dict(tipo="vermelho", l="Exhibition Magician · Streets of New Capenna (2022) · Arte: Greg Staples", seed=13),
 "inspirit": dict(tipo="azul+vermelho+branco", l="Inspirit, Flagship Vessel · Edge of Eternities Commander (2025) · Arte: Titus Lunter", seed=17),
 "clash":    dict(tipo="azul", l="Clash of Wills · Magic Origins (2015) · Arte: Yan Li", seed=19),
 "tomb":     dict(tipo="incolor", l="Ancient Tomb · Ultimate Masters (2018) · Arte: Yeong-Hao Han", seed=23),
 "arma":     dict(tipo="branco", l="Armageddon · Masters 25 (2018) · Arte: Chris Rahn", seed=29),
 "verso":    dict(tipo="azul", l="Verso oficial das cartas de Magic", seed=31)}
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
    if k == "arma": arr = arr.copy(); m = A.M * 3 // 4; arr[:m, :, 3] = arr[:m, :, 3] * np.linspace(0, 1, m)[:, None]   # os raios apagam-se antes do limite da camada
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
def partes_c(s):   # «cEDH» com o c minúsculo: a Bangers só tem maiúsculas, por isso o c vai mais pequeno
    i = s.find("cEDH"); return [(s, 1.0)] if i < 0 else [x for x in ((s[:i], 1.0), ("C", 0.72), (s[i + 1:], 1.0)) if x[0]]
def larg(d, s, fs): return sum(d.textlength(p, font=F("Bangers", fs * z)) for p, z in partes_c(s))
def esc(d, x, y, s, fs, cor, sw=0):
    """escreve em Bangers com a linha de base em y; devolve o x seguinte."""
    for p, z in partes_c(s):
        f = F("Bangers", fs * z); d.text((x, y), p, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor="ls"); x += d.textlength(p, font=f)
    return x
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
LG, LCY, ETQ, CRD = 860, 1096, 390, 1712     # largura da carta (80 %), centro, topo da etiqueta, crédito
CI = (110, 226, 255)
_g2 = np.zeros((H, W, 4), np.uint8); _g2[..., :3] = (14, 14, 16); _g2[:, :, 3] = (np.clip((np.arange(H) - 1610) / 90, 0, 1)[:, None] * 255).astype(np.uint8); BASE = Image.fromarray(_g2)
COR = {"exhib": (0xFF, 0x6A, 0x3C), "inspirit": (0x5C, 0xB4, 0xFF), "clash": (0x5C, 0xB4, 0xFF), "tomb": (0xE6, 0xEA, 0xF0), "arma": (0xE8, 0xC3, 0x6A)}
BRK = [("exhib", "1", "EXHIBITION", "EXPERIMENTAL", 0.33, None), ("inspirit", "2", "BATTLECRUISER", "MAIS TRANQUILO", 0.33, None),
       ("clash", "3", "CLASH", "MAIS INTERAÇÃO", 0.64, (0.075, 0.645, 0.77, 0.762)), ("tomb", "4", "HIGH-POWER", "MAIS EXPLOSIVO", 0.64, (0.075, 0.655, 0.90, 0.765)),
       ("arma", "5", "UNLIMITED", "SEM RESTRIÇÕES ADICIONAIS", 0.64, None)]
def grande(img, t, k, t0, u=0.0, zoom=1.25, fy=0.5, marca=None, entra=True, **kw):
    """carta a 80 % da largura; o punch-in vai até 1075 px, por isso nunca corta dos lados."""
    if fy < 0.5 and u > 0:   # aproximação à arte: o topo da carta fica no lugar, o nome nunca é cortado
        w2 = LG * (1 + (zoom - 1) * u) * (1 + (0.07 * (1 - ramp(t, t0, 7)) if entra else 0)); carta(img, t, k, W / 2, LCY - LG * 520 / 745 + w2 * 520 / 745 + 6 * math.sin(2 * math.pi * (t - t0) / 3.0), w2, ka=0.6 + 0.4 * u, marca=marca, **kw)
    else: heroi(img, t, k, t0, zoom, (0.5, fy), u, w=LG, cy=LCY, marca=marca, entra=entra, **kw)
    if u > 0.01: img.alpha_composite(alfa(BASE.copy(), u))
    credito(img, k, CRD)
def brilho(t, t0, d=0.9): return (t - t0) / d if 0 <= t - t0 <= d else None
def nota7(img, t):
    """carimbo «NOTA 7?» no quadro 0; é riscado quando a fala diz «não são uma nota»."""
    lay, d = nova(); x, y = W / 2, 880; cor = (255, 246, 214, 255); d.rounded_rectangle((x - 285, y - 96, x + 285, y + 96), 22, fill=(20, 18, 14, 238), outline=AM + (255,), width=10); linha(d, y, [("MEU DECK É 7?", cor)], 112, 510)
    u = ramp(t, EV["nota"], 6)
    if u > 0.01:
        for w, c in ((40, (0, 0, 0, 255)), (24, VM + (255,))): d.line((x - 320, y + 105, x - 320 + 640 * u, y + 105 - 210 * u), fill=c, width=w)
    q = ramp(t, EV["nota"] + 0.28, 9); img.alpha_composite(alfa(lay.rotate(-7 - 10 * q, center=(x, y), resample=Image.BICUBIC, translate=(0, round(260 * q * q))), 1 - q))
def s_gancho(img, t, t0):
    grande(img, t, "sphere", 0, entra=False, sheen=brilho(t, 0.25)); nota7(img, t); caixa(img, ETQ, [("BRACKETS ", BR), ("NÃO SÃO NOTA!", AM)], AM, 1, 92, 100)
def s_guia(img, t, t0):
    grande(img, t, "compass", t0, ramp(t, EV["combinar"], 10), 1.18, 0.34, sheen=brilho(t, t0 + 0.15)); caixa(img, ETQ, [("UM ", BR), ("GUIA", AM), (" PARA COMBINAR A PARTIDA", BR)], CI, 1, 76, 96)
def s_cinco(img, t, t0):
    grande(img, t, "compass", t0, 1.0, 1.18, 0.34, entra=False); caixa(img, ETQ, [("SÃO ", BR), ("5 BRACKETS", AM)], CI, 1, 88 * bate(t, t0, 8, 0.10), 96)
def s_nome(i):
    k, n, nome, _, _, _ = BRK[i]
    def f(img, t, t0): grande(img, t, k, t0); caixa(img, ETQ, [(n + "  ", AM), (nome, BR)], COR[k], 1, 92 * bate(t, t0, 7, 0.10), 100)
    return f
def s_desc(i):
    k, n, nome, desc, fy, mk = BRK[i]
    def f(img, t, t0):
        a = EV[f"a{i + 1}"]; u = ramp(t, a, 9); grande(img, t, k, t0, u, 1.25, fy, marca=mk + (ramp(t, a + 0.12, 8),) if mk else None, sheen=brilho(t, t0 + 0.1) if k == "tomb" else None)
        if t < a: caixa(img, ETQ, [(n + "  ", AM), (nome, BR)], COR[k], 1, 92, 100)
        else: caixa(img, ETQ, [(nome + ": ", BR), (desc, AM)], COR[k], 1, 80 * bate(t, a, 7, 0.08), 100)
    return f
def s_cedh(img, t, t0):
    grande(img, t, "verso", t0); caixa(img, ETQ, [("E O ", BR), ("cEDH?", AM)], CI, 1, 92 * bate(t, EV["cedh"], 8, 0.12), 100)
def s_ult(img, t, t0):
    grande(img, t, "arma", t0); caixa(img, ETQ, [("5  ", AM), ("UNLIMITED", BR)], COR["arma"], 1, 92, 100)
def s_prox(img, t, t0):
    p = min(max((t - EV["prox"]) / 1.0, 0), 1); grande(img, t, "verso", t0, flip=1 - 0.72 * math.sin(math.pi * p) ** 2)   # começa a virar e volta: não mostra a resposta
    caixa(img, ETQ, [("cEDH: ", AM), ("PRÓXIMO EPISÓDIO", BR)], CI, 1, 84 * bate(t, EV["prox"], 8, 0.10), 100)
def s_mas(img, t, t0):
    grande(img, t, "arma", t0); caixa(img, ETQ, [("MAS ", BR), ("ATENÇÃO!", VM)], VM, 1, 92 * bate(t, t0, 8, 0.12), 100)
def s_fim(img, t, t0):
    u = ramp(t, t0, 10); w = lerp(LG, 920 * 0.66, u); cy = lerp(LCY, 950, u); carta(img, t, "arma", W / 2, cy + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) * u, w, ka=0.8)
    caixa(img, ETQ, [("NEM TODO ", BR), ("BRACKET 5", AM), (" É ", BR), ("cEDH!", AM)], COR["arma"], 1, 84 * bate(t, EV["cedh2"], 8, 0.08), 100)
    credito(img, "arma", round(lerp(CRD, 1396, u))); caixa(img, 1486, [("INCLUI cEDH", BR), ("  ·  ", CZ), ("MAS NÃO SÓ cEDH", AM)], COR["arma"], ramp(t, EV["logo"], 6), 66, 90)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1604))
CENAS = [(0.0, s_gancho), (EV["c_guia"], s_guia), (EV["c_cinco"], s_cinco)] + [(EV[f"n{i + 1}"], s_nome(i)) for i in range(5)] + [(EV["c_cedh"], s_cedh), (EV["c_ult"], s_ult), (EV["c_prox"], s_prox)] \
    + [(EV[f"d{i + 1}"], s_desc(i)) for i in range(5)] + [(EV["c_mas"], s_mas), (EV["c_fim"], s_fim)]
_c = [CI, None] + [COR[b[0]] for b in BRK] + [CI, COR["arma"], CI] + [COR[b[0]] for b in BRK] + [VM, None]
CORTES = [(t0, cor) for (t0, _), cor in zip(CENAS[1:], _c) if cor]
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("BRACKETS", AM)]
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
    pal = f["palavras"]; at = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0]); M = lambda w: "cEDH".join(x.upper() for x in w.split("cEDH"))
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
