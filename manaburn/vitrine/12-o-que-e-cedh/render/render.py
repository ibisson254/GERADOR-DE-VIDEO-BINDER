"""MB-VIT12 «Afinal, o que é cEDH?» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT11, com as mesmas medidas (segundo capítulo).
Novo: o verso que a MB-VIT11 deixa a meio vira no quadro de abertura; escada dos cinco Brackets no lugar da etiqueta.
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
 "najeela": dict(tipo="vermelho", l="Najeela, the Blade-Blossom · Battlebond (2018) · Arte: Matt Stewart", seed=7),
 "bolas":   dict(tipo="azul+preto+vermelho", l="Nicol Bolas · Legends (1994) · Arte: Edward P. Beard, Jr.", seed=11),
 "mox":     dict(tipo="incolor", l="Mox Diamond · Stronghold (1998) · Arte: Dan Frazier", seed=13),
 "oracle":  dict(tipo="azul", l="Thassa’s Oracle · Theros Beyond Death (2020) · Arte: Jesper Ejsing", seed=17),
 "swan":    dict(tipo="azul", l="Swan Song · Theros (2013) · Arte: Peter Mohrbacher", seed=19),
 "tutor":   dict(tipo="preto", l="Vampiric Tutor · Dominaria Remastered (2023) · Arte: Raymond Swanland", seed=23),
 "verso":   dict(tipo="azul", l="Verso oficial das cartas de Magic", seed=31)}
AZ, LA, RX, PR = (0x5C, 0xB4, 0xFF), (0xFF, 0x6A, 0x3C), (0x8E, 0x5C, 0xD0), (0xC9, 0xCE, 0xD6)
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
def grande(img, t, k, t0, u=0.0, zoom=1.25, fy=0.5, marca=None, entra=True, **kw):
    """carta a 80 % da largura; o punch-in vai até 1075 px, por isso nunca corta dos lados."""
    if fy < 0.5 and u > 0:   # aproximação à arte: o topo da carta fica no lugar, o nome nunca é cortado
        w2 = LG * (1 + (zoom - 1) * u) * (1 + (0.07 * (1 - ramp(t, t0, 7)) if entra else 0)); carta(img, t, k, W / 2, LCY - LG * 520 / 745 + w2 * 520 / 745 + 6 * math.sin(2 * math.pi * (t - t0) / 3.0), w2, ka=0.6 + 0.4 * u, marca=marca, **kw)
    else: heroi(img, t, k, t0, zoom, (0.5, fy), u, w=LG, cy=LCY, marca=marca, entra=entra, **kw)
    if u > 0.01: img.alpha_composite(alfa(BASE.copy(), u))
    credito(img, k, CRD)
def brilho(t, t0, d=0.9): return (t - t0) / d if 0 <= t - t0 <= d else None
def carimbo(img, t, t0, y, partes, cor, fs=104, rot=-6):
    if t < t0: return
    u = min((t - t0) * FPS / 5, 1); z = 1.6 - 0.6 * ease(u); lay, d = nova(); w = sum(larg(d, p, fs) for p, _ in partes) / 2 * z + 34 * z; h = 92 * z; x = W / 2
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 22, fill=(20, 18, 14, 238), outline=cor + (255,), width=10); linha(d, y, partes, fs * z, 2 * w)
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
def escada(img, t, u, acesa=None, abre=0.0, y=ETQ, h=100):
    """cinco casas, uma por Bracket, no lugar da etiqueta; acesa = número aceso; abre = 0..1 alarga a casa 5 e mostra o nome."""
    lay, d = nova(); g = 14; x0, x1 = 90, 990; n = (x1 - x0 - 4 * g) / 5; w4 = lerp(n, 104, abre); ws = [w4] * 4 + [x1 - x0 - 4 * g - 4 * w4]; x = x0
    for i, w in enumerate(ws):
        on = acesa == i + 1; q = min(max(u * 5 - i, 0), 1); yy = y + (1 - q) * 40; cor = VM if i == 4 else AM; yb = yy + h / 2 + 32
        if q > 0:
            d.rounded_rectangle((x, yy, x + w, yy + h), 20, fill=((70, 20, 14, 245) if i == 4 else (64, 52, 14, 245)) if on else (14, 14, 16, 240), outline=(cor if on else (96, 96, 106)) + (255,), width=6)
            if i == 4 and abre > 0.5: esc(d, x + 28, yb, "5", 92, BR); esc(d, x + w - 28 - larg(d, "UNLIMITED", 84), yb - 2, "UNLIMITED", 84, cor + (int(255 * (abre - 0.5) * 2),))
            else: esc(d, x + w / 2 - larg(d, str(i + 1), 92) / 2, yb, str(i + 1), 92, BR if on else (160, 160, 170))
        x += w + g
    img.alpha_composite(lay)
LA, PR, RX, AZ = (0xFF, 0x6A, 0x3C), (0xE6, 0xEA, 0xF0), (0x8E, 0x5C, 0xD0), (0x5C, 0xB4, 0xFF)
VIRA = 0.45      # a MB-VIT11 acaba com o verso a meio da viragem; aqui vira até ao fim
def s_gancho(img, t, t0):
    p = min(max((t - VIRA) / 0.40, 0), 1); k = "verso" if p < 0.5 else "najeela"; grande(img, t, k, 0, entra=False, flip=max(abs(math.cos(math.pi * p)), 0.03)); caixa(img, ETQ, [("O QUE É ", BR), ("cEDH?", AM)], AM, 1, 92 * bate(t, VIRA + 0.2, 8, 0.10), 100)
def s_comp(img, t, t0):
    grande(img, t, "najeela", t0, 0, marca=(0.062, 0.560, 0.872, 0.620, ramp(t, t0 + 0.14, 8)), entra=False); caixa(img, ETQ, [("MESMAS REGRAS", AM), (" DO COMMANDER", BR)], LA, 1, 80 * bate(t, t0, 7, 0.08), 100)
def s_edh(img, t, t0): grande(img, t, "bolas", t0); caixa(img, ETQ, [("EDH", AM), (" = ", BR), ("?", AM)], AZ, 1, 92, 100)
def s_elder(img, t, t0):
    grande(img, t, "bolas", t0, entra=False, marca=(0.090, 0.547, 0.772, 0.604, ramp(t, t0 + 0.08, 9))); caixa(img, ETQ, [("E", AM), ("LDER ", BR), ("D", AM), ("RAGON ", BR), ("H", AM), ("IGHLANDER", BR)], AZ, 1, 80 * bate(t, t0, 7, 0.08), 100)
def s_letra(img, t, t0):
    a = EV["competitive"]; grande(img, t, "bolas", t0, ramp(t, t0, 9), 1.18, 0.33, entra=False)
    caixa(img, ETQ, [("C", AM), (" + EDH", BR)] if t < a else [("C", AM), (" = ", BR), ("COMPETITIVE", AM)], AZ, 1, 92 * bate(t, a if t >= a else t0, 7, 0.10), 100)
def s_quer(img, t, t0):
    i = EV["cinco"]; k = int((t - i) / 0.16) + 1 if t >= i else None; grande(img, t, "najeela", t0); escada(img, t, ramp(t, t0 - 0.05, 16), k if k and k <= 5 else None)
    carimbo(img, t, i + 0.80, 880, [("ONDE ELE ENTRA?", AM)], AM)
def s_ant(img, t, t0):
    grande(img, t, "najeela", t0 - 1); caixa(img, ETQ, [("    BRACKETS: ", AM), ("EPISÓDIO ANTERIOR", BR)], AM, 1, 84 * bate(t, EV["anterior"], 8, 0.08), 100)
    lay, d = nova(); x = 126 - 10 * abs(math.sin((t - t0) * 5)); y = ETQ + 50; d.polygon([(x, y), (x + 44, y - 28), (x + 44, y + 28)], fill=AM + (255,)); img.alpha_composite(lay)
def s_aqui(img, t, t0): grande(img, t, "najeela", t0); caixa(img, ETQ, [("FEITO PARA ", BR), ("COMPETIR", AM)], LA, ramp(t, t0, 4), 92 * bate(t, EV["competir"], 8, 0.10), 100)
def s_nivel(img, t, t0): grande(img, t, "najeela", t0, ramp(t, t0, 10), 1.25, 0.33, entra=False); caixa(img, ETQ, [("NÃO É ", BR), ("QUANTO CUSTA.", VM), (" É ", BR), ("COMO JOGA.", AM)], LA, 1, 76, 100)
def item(img, t, t0, k, a, b, cor, marca, **kw):
    """uma carta por característica: etiqueta por cima e a linha do texto contornada."""
    grande(img, t, k, t0, marca=marca + (ramp(t, t0 + 0.16, 7),), **kw); caixa(img, ETQ, [(a + ": ", AM), (b, BR)], cor, 1, 80 * bate(t, t0, 7, 0.08), 100)
def s_efic(img, t, t0): item(img, t, t0, "mox", "EFICIÊNCIA", "CUSTA ZERO MANA", PR, (0.855, 0.040, 0.935, 0.095), sheen=brilho(t, t0 + 0.1))
def s_combo(img, t, t0): item(img, t, t0, "oracle", "COMBOS", "COMUNS, NÃO OBRIGATÓRIOS", AZ, (0.070, 0.811, 0.775, 0.850))
def s_inter(img, t, t0): item(img, t, t0, "swan", "INTERAÇÃO", "ANULA POR 1 MANA", AZ, (0.085, 0.630, 0.905, 0.710))
def s_decis(img, t, t0): item(img, t, t0, "tutor", "DECISÃO", "QUAL CARTA BUSCAR?", RX, (0.072, 0.663, 0.900, 0.713))
def s_cinco(img, t, t0): a = EV["b5"]; grande(img, t, "najeela", t0); escada(img, t, 1.0, 5 if t >= a else None, ramp(t, EV["unlimited"] - 0.15, 7))
def s_mas(img, t, t0):
    grande(img, t, "bolas", t0); caixa(img, ETQ, [("DECK ", BR), ("UNLIMITED", VM)], VM, 1, 92 * bate(t, t0, 8, 0.12), 100); carimbo(img, t, EV["nem"], 880, [("cEDH? ", AM), ("NEM SEMPRE", BR)], AM)
def s_fim(img, t, t0):
    u = ramp(t, t0, 10); w = lerp(LG, 920 * 0.66, u); cy = lerp(LCY, 950, u); carta(img, t, "najeela", W / 2, cy + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) * u, w, ka=0.8)
    caixa(img, ETQ, [("UNLIMITED: ", VM), ("CATEGORIA AMPLA", BR)], VM, 1, 84 * bate(t, t0, 8, 0.08), 100)
    credito(img, "najeela", round(lerp(CRD, 1396, u))); q = t0 + 0.55; caixa(img, 1486, [("cEDH: ", AM), ("FORMA COMPETITIVA DE JOGAR", BR)], AM, ramp(t, q, 6), 66, 90)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1604))
CENAS = [(0.0, s_gancho), (EV["competitivo"], s_comp), (EV["c_edh"], s_edh), (EV["elder"], s_elder), (EV["c_letra"], s_letra), (EV["c_quer"], s_quer), (EV["c_ant"], s_ant), (EV["c_aqui"], s_aqui), (EV["nivel"], s_nivel),
         (EV["c_efic"], s_efic), (EV["c_combo"], s_combo), (EV["c_inter"], s_inter), (EV["c_decis"], s_decis), (EV["c_cinco"], s_cinco), (EV["c_mas"], s_mas), (EV["c_fim"], s_fim)]
CORTES = [(t0, cor) for (t0, _), cor in zip(CENAS[1:], [None, AZ, None, None, LA, None, LA, None, PR, AZ, AZ, RX, LA, VM, None]) if cor]
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("cEDH", AM)]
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
