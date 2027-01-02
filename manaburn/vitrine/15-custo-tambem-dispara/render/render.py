"""MB-VIT15 «O custo também dispara habilidades?» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT14, com as mesmas medidas.
Novo: print real do comentário, pilha em pé (gatilho por cima da mágica), grimório a embaralhar, ficha de Mapa.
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
 "lembas":   dict(tipo="incolor", l="Lembas · O Senhor dos Anéis (LTR, 2023) · Arte: Viko Menezes", c="© Wizards of the Coast · © MEE", seed=7),
 "offering": dict(tipo="preto", l="Fanatical Offering · Ixalan (LCI, 2023) · Arte: Raluca Marinescu", c="© Wizards of the Coast", seed=11),
 "mapa":     dict(tipo="incolor", l="Ficha de Mapa · Ixalan (LCI, 2023) · Arte: Francesca Baerald", c="© Wizards of the Coast", seed=13),
 "korvold":  dict(tipo="vermelho+verde+preto", l="Korvold, Fae-Cursed King · Trono de Eldraine (ELD, 2019) · Arte: Wisnu Tan", c="© Wizards of the Coast", seed=19),
 "harrow":   dict(tipo="verde", l="Harrow · Edge of Eternities Commander (EOC, 2025) · Arte: Rob Alexander", c="© Wizards of the Coast", seed=23),
 "devil":    dict(tipo="vermelho", l="Mayhem Devil · Guerra da Centelha (WAR, 2019) · Arte: Dmitry Burmak", c="© Wizards of the Coast", seed=29),
 "forest":   dict(tipo="verde", l="Forest · Unhinged (UNH, 2004) · Arte: John Avon", c="© Wizards of the Coast", seed=31),
 "mountain": dict(tipo="vermelho", l="Mountain e Swamp · Unhinged (UNH, 2004) · Arte: John Avon", c="© Wizards of the Coast", seed=37),
 "swamp":    dict(tipo="preto", l="", c="", seed=41),
 "back":     dict(tipo="incolor", l="", c="", seed=17)}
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
    """carta com aura, centro (cx, cy), largura w, rotação em graus (90 = virada). marca = lista de (x0, y0, x1, y1, u[, cor]) relativo à carta: marca-texto translúcido (amarelo por defeito), para não riscar as letras."""
    if al <= 0.01 or abs(flip) < 0.02 or w < 4: return
    base = 920 if w > 560 else 520; A = aura(k, base); s = w / base; c = A.camada(t, ka, sheen)
    for x0, y0, x1, y1, u, *cm in (marca or []):
        if u <= 0.01: continue
        m = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(m).rectangle((A.M + x0 * A.cw, A.M + y0 * A.ch, A.M + (x0 + (x1 - x0) * u) * A.cw, A.M + y1 * A.ch), fill=(cm[0] if cm else (255, 200, 0)) + (105,)); c = Image.alpha_composite(c, m)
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
    for i, l in enumerate([CARTAS[k]["l"], CARTAS[k]["c"]]):
        f = 28 if d.textlength(l, font=F("Geist-Medium", 28)) < 1030 else 25
        d.text((W / 2, cy + i * 33), l, font=F("Geist-Medium", f), fill=(205, 205, 212, 255), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0, 255))
def larg(d, s, fs): return d.textlength(s, font=F("Bangers", fs))
def esc(d, x, y, s, fs, cor, sw=0):
    """escreve em Bangers com a linha de base em y; devolve o x seguinte."""
    f = F("Bangers", fs); d.text((x, y), s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor="ls"); return x + d.textlength(s, font=f)
def linha(d, y, partes, fs, larg_max, sw=0, cx=W / 2):
    """partes centradas em x, a meio de y, encolhidas até caberem."""
    t = sum(larg(d, p, fs) for p, _ in partes); fs = fs * min(1, larg_max / t); x = cx - sum(larg(d, p, fs) for p, _ in partes) / 2; yb = y + fs * 0.36
    for p, c in partes: x = esc(d, x, yb, p, fs, c, sw)
def caixa(img, y, partes, borda, u, fs=76, h=96, x0=90, x1=990):
    if u <= 0.01: return
    lay, d = nova(); yy = y + (1 - u) * 24
    d.rounded_rectangle((x0, yy, x1, yy + h), 20, fill=(14, 14, 16, 240), outline=borda + (255,), width=6); linha(d, yy + h / 2, partes, fs, x1 - x0 - 50, 0, (x0 + x1) / 2)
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
def carimbo(img, t, t0, y, partes, cor, fs=104, rot=-6, x=W / 2):
    if t < t0: return
    u = min((t - t0) * FPS / 5, 1); z = 1.6 - 0.6 * ease(u); lay, d = nova(); w = sum(larg(d, p, fs) for p, _ in partes) / 2 * z + 34 * z; h = 92 * z
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 22, fill=(20, 18, 14, 238), outline=cor + (255,), width=10); linha(d, y, partes, fs * z, 2 * w, 0, x)
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
GOLD, PRT, VI = (0xE8, 0xC3, 0x6A), (0xC9, 0xCE, 0xD6), (190, 140, 255)     # gatilho, Lembas (incolor), mágica (preto)
CUSTO = lambda u: [(0.076, 0.628, 0.835, 0.660, u, VM), (0.076, 0.660, 0.690, 0.692, u, VM)]      # LCI 105: «As an additional cost to cast this spell, / sacrifice an artifact or creature.»
EFEITO = lambda u: [(0.070, 0.700, 0.880, 0.733, u)]                                            # «Draw two cards and create a Map token.»
QUANDO = lambda u: [(0.070, 0.738, 0.868, 0.770, u), (0.070, 0.770, 0.352, 0.800, u)]             # LTR 243: «When Lembas is put into a graveyard from / the battlefield,»
EMBAR = lambda u, v: [(0.356, 0.768, 0.890, 0.799, u), (0.070, 0.799, 0.225, 0.828, v)]           # «its owner shuffles it into their / library.»
COM = Image.open(f"{WK}/comentario.png").convert("RGBA"); COM = COM.resize((1000, round(COM.height * 1000 / COM.width)), Image.LANCZOS)   # recorte do print real, sem edição; só cantos redondos
_m = Image.new("L", COM.size, 0); ImageDraw.Draw(_m).rounded_rectangle((0, 0, COM.width - 1, COM.height - 1), 26, fill=255); COM.putalpha(_m)
def pulso(img, t, t0, cx, cy, w, cor=(255, 226, 130)):
    """o disparo: dois contornos que abrem a partir da carta."""
    for q in (0.0, 0.16):
        u = (t - t0 - q) / 0.55
        if 0 <= u <= 1:
            lay, d = nova(); z = 1 + 0.17 * ease(u); a, h = w * z / 2, w * 1040 / 745 * z / 2; d.rounded_rectangle((cx - a, cy - h, cx + a, cy + h), 26, outline=cor + (int(255 * (1 - u)),), width=int(4 + 12 * (1 - u))); img.alpha_composite(lay)
def treme(t, t0, amp=9): q = t - t0; return amp * math.exp(-q * 9) * math.sin(q * 60) if 0 <= q < 0.5 else 0
def etq(img, t, partes, cor, t0, fs=92): caixa(img, ETQ, partes, cor, 1, fs * bate(t, t0, 8, 0.08), 100)
def s_gancho(img, t, t0):   # quadro 0 = Lembas inteiro; é sacrificado aos 0,4 s e dispara
    carta(img, t, "lembas", W / 2 + treme(t, 0.40, 14), LCY, LG, ka=0.6 + 0.4 * ramp(t, 0.40, 4)); pulso(img, t, 0.62, W / 2, LCY, LG)
    etq(img, t, [("O CUSTO TAMBÉM ", BR), ("DISPARA?", AM)], GOLD, 0.62, 96); credito(img, "lembas", CRD); carimbo(img, t, 0.40, 850, [("SACRIFICADO!", VM)], VM, 130)
def s_com(img, t, t0):   # comentário da comunidade: print real
    carta(img, t, "lembas", W / 2, 1230, 640, cinza=0.45, ka=0.6); u = ramp(t, t0, 7); y = 430 + (1 - u) * 70; lay, d = nova()
    d.rounded_rectangle((32, y - 8, 1048, y + COM.height + 8), 32, fill=AM + (255,)); lay.alpha_composite(COM, (40, round(y))); img.alpha_composite(alfa(lay, u))
    v = (t - t0 - 0.10) / 0.45   # «scan» de entrada
    if 0 <= v <= 1: lay, d = nova(); ys = 430 + v * COM.height; d.rectangle((40, ys - 5, 1040, ys + 5), fill=(98, 216, 126, 210)); img.alpha_composite(lay)
    carimbo(img, t, EV["disparar"], 1180, [("VALEU PELA IDEIA!", AM)], AM, 118); credito(img, "lembas", CRD)
def s_off(img, t, t0):
    grande(img, t, "offering", t0, marca=[(0.070, 0.566, 0.250, 0.612, ramp(t, t0 + 0.35, 7))]); etq(img, t, [("MÁGICA ", BR), ("INSTANTÂNEA", VI)], VI, EV["fanatical"])
def s_custo(img, t, t0):
    u = ramp(t, t0, 9); grande(img, t, "offering", t0, u, 1.22, 0.68, entra=False, marca=CUSTO(ramp(t, t0 + 0.05, 7))); etq(img, t, [("CUSTO ADICIONAL: ", VM), ("SACRIFICAR", BR)], VM, t0 + 0.05, 88)
def s_sac(img, t, t0):
    w = 760; carta(img, t, "lembas", W / 2 + treme(t, t0, 14), 1034, w * (1 + 0.07 * (1 - ramp(t, t0, 7))), ka=0.9); etq(img, t, [("CUSTO ADICIONAL ", VM), ("DE CONJURAÇÃO", BR)], VM, EV["adicional"], 84)
    carimbo(img, t, t0 + 0.05, 860, [("SACRIFICADO!", VM)], VM, 124); caixa(img, 1590, [("NÃO É ", BR), ("CUSTO DE ATIVAÇÃO", AM)], AM, ramp(t, EV["adicional"], 6), 74, 96); credito(img, "lembas", CRD)
def s_cem(img, t, t0):
    u = ramp(t, t0 + 0.05, 16); carta(img, t, "lembas", W / 2, LCY + 26 * u, LG * (1 - 0.10 * u), rot=-5 * u, cinza=0.75 * u, ka=0.6 * (1 - 0.6 * u))
    etq(img, t, [("CAMPO DE BATALHA » ", BR), ("CEMITÉRIO", AM)], PRT, EV["cemiterio"], 80); carimbo(img, t, EV["cemiterio"], 880, [("CEMITÉRIO", PRT)], PRT, 136, 5); credito(img, "lembas", CRD)
def s_disp(img, t, t0):
    d = EV["dispara"]; carta(img, t, "lembas", W / 2, LCY + treme(t, d), LG, ka=0.6 + 0.4 * ramp(t, d, 5), cinza=0.6 * (1 - ramp(t, d, 6)), marca=QUANDO(ramp(t, d, 7)) + EMBAR(ramp(t, d, 7), ramp(t, d, 7))); pulso(img, t, d, W / 2, LCY, LG)
    etq(img, t, [("DISPAROU!", AM)] if t >= d else [("HABILIDADE ", BR), ("DESENCADEADA", AM)], GOLD, d if t >= d else t0); credito(img, "lembas", CRD)
def s_cond(img, t, t0):
    grande(img, t, "lembas", t0, ramp(t, t0, 8), 1.22, 0.76, entra=False, marca=QUANDO(ramp(t, t0 + 0.12, 8))); etq(img, t, [("QUANDO ", AM), ("VAI PARA O CEMITÉRIO…", BR)], GOLD, t0, 84)
def s_efe(img, t, t0):
    grande(img, t, "lembas", t0, 0 if EV["c_cond"] else ramp(t, t0, 8), 1.22, 0.76, marca=EMBAR(ramp(t, EV["embaralha"] - 0.1, 7), ramp(t, EV["embaralha"] + 0.15, 5))); etq(img, t, [("EMBARALHA ", AM), ("NO GRIMÓRIO", BR)], GOLD, EV["embaralha"])
# ---------- pilha em pé: a mágica em baixo, o gatilho por cima ----------
PY0, PY1, OW, OCY, TCY, ECY = 500, 1484, 490, 1122, 666, 1590      # moldura da pilha; largura e centro da mágica; centro do gatilho no topo e à espera
def ficha_gatilho(img, cy, on, z=1.0, al=1.0):
    """a habilidade na pilha é um objeto que não é carta: por isso é uma etiqueta, não o Lembas."""
    lay, d = nova(); w, h = 430 * z, 78 * z; cor = AM if on else (140, 140, 150); d.rounded_rectangle((W / 2 - w, cy - h, W / 2 + w, cy + h), 22, fill=(64, 52, 14, 255) if on else (34, 34, 38, 255), outline=cor + (255,), width=7)
    linha(d, cy - 32 * z, [("GATILHO DO LEMBAS", cor)], 78 * z, 800 * z); linha(d, cy + 38 * z, [("EMBARALHA NO GRIMÓRIO", BR if on else (190, 190, 198))], 58 * z, 800 * z); img.alpha_composite(alfa(lay, al))
def moldura(img, cheia):
    lay, d = nova(); d.rounded_rectangle((60, PY0, 1020, PY1), 30, fill=(24, 24, 30, 190), outline=(VI if cheia else (110, 110, 122)) + (255,), width=6); img.alpha_composite(lay)
    lay, d = nova(); d.text((166, OCY), "PILHA", font=F("Bangers", 96), fill=(150, 150, 162), anchor="mm"); img.alpha_composite(lay.rotate(90, center=(166, OCY), resample=Image.BICUBIC))
def s_nao(img, t, t0):
    """pagamento em curso: a mágica em grande e o gatilho à espera, fora da pilha."""
    w = 700; carta(img, t, "offering", W / 2, 1000, w * (1 + 0.05 * (1 - ramp(t, t0, 7))), ka=0.8, marca=CUSTO(1)); ficha_gatilho(img, ECY, False, al=ramp(t, t0 + 0.1, 6)); etq(img, t, [("O GATILHO ", BR), ("ESPERA", AM)], GOLD, t0)
    carimbo(img, t, EV["nao"], 800, [("NÃO INTERROMPE!", VM)], VM, 116); credito(img, "offering", CRD)
def s_pilha(img, t, t0):
    """dois passos: mágica conjurada (o gatilho ainda espera), gatilho no topo."""
    c, p = EV["conjurar"], EV["pilha"]; u = ramp(t, p, 9); pr = t >= c
    moldura(img, pr); carta(img, t, "offering", W / 2, OCY, OW * bate(t, c, 9, 0.05), ka=0.6 + 0.4 * ramp(t, c, 5), sway=0.4)
    if u < 1 and t < p: lay, d = nova(); [d.line((W / 2 - 430 + k * 44, yy, W / 2 - 430 + k * 44 + 24, yy), fill=(120, 120, 132, 255), width=5) for k in range(20) for yy in (TCY - 78, TCY + 78)]; linha(d, TCY, [("TOPO DA PILHA", (120, 120, 132))], 64, 700); img.alpha_composite(lay)
    ficha_gatilho(img, lerp(ECY - 48 * (t >= EV["c_pilha"]), TCY, u), t >= p, bate(t, p + 0.27, 8, 0.07))
    if t >= EV["c_pilha"]:   # plano mais próximo no segundo passo; a moldura fica a 29 px da borda
        z = 1.065; img.paste(img.transform((W, H), Image.AFFINE, (1 / z, 0, W / 2 * (1 - 1 / z), 0, 1 / z, PY0 * (1 - 1 / z)), Image.BICUBIC))
    if t >= EV["c_pilha"]: e_ = ([("2. ", AM), ("O GATILHO ENTRA ", BR), ("NO TOPO", AM)], GOLD, p if t >= p else EV["c_pilha"])
    else: e_ = ([("1. ", AM), ("TERMINA DE ", BR), ("CONJURAR", VI)], VI, c if pr else EV["c_term"])
    etq(img, t, *e_)
    if c <= t < EV["c_pilha"]: carimbo(img, t, c, OCY, [("CONJURADA!", VD)], VD, 130)
    if u > 0.5: lay, d = nova(); linha(d, ECY + 42, [("O TOPO ", AM), ("RESOLVE PRIMEIRO", BR)], 84, 900, 6); img.alpha_composite(alfa(lay, ramp(t, p + 0.35, 6)))
    credito(img, "offering", CRD)
def s_res(img, t, t0):
    r = EV["resolve"]; grande(img, t, "lembas", t0); pulso(img, t, r, W / 2, LCY, LG, VD); etq(img, t, [("1. ", AM), ("GATILHO DO LEMBAS", BR)], GOLD, t0, 88); carimbo(img, t, r, 880, [("RESOLVE PRIMEIRO", VD)], VD, 116)
def s_grim(img, t, t0):
    """o Lembas vira, entra no grimório e o grimório embaralha."""
    p = min(max((t - t0) / 0.34, 0), 1); w = 540; cy = 1060; q = max(0, t - t0 - 0.34)
    def monte(o): return [(W / 2 + (i - 2) * 7 + (190 if i % 2 else -190) * math.sin(math.pi * min(1, (q / 0.56) % 1)) * (i in o) * (q > 0), cy + (2 - i) * 9) for i in range(5)]
    for i, (x, y) in enumerate(monte((1, 2, 3, 4))):
        if i < 4 or p >= 1: carta(img, t, "back", x, y, w, ka=0.5 if i == 0 else 0.0, sway=0)
    if p < 1: carta(img, t, "lembas" if p < 0.5 else "back", W / 2, cy - 30 * (1 - p), lerp(LG, w, p), flip=max(abs(math.cos(math.pi * p)), 0.03), ka=0.6)
    etq(img, t, [("LEMBAS ", BR), ("NO GRIMÓRIO", AM)], GOLD, t0); g = EV["grimorio"]; carimbo(img, t, g, cy, [("EMBARALHOU!", AM)], AM, 130); d = ImageDraw.Draw(img); d.text((W / 2, CRD), "Verso oficial de Magic · © Wizards of the Coast", font=F("Geist-Medium", 28), fill=(205, 205, 212), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0))
def s_dep(img, t, t0):
    r = EV["depois"]; grande(img, t, "offering", t0, marca=EFEITO(ramp(t, r, 8))); pulso(img, t, r, W / 2, LCY, LG, VI); etq(img, t, [("2. ", AM), ("FANATICAL OFFERING", BR)], VI, t0, 88); carimbo(img, t, r, 880, [("RESOLVE DEPOIS", VD)], VD, 120)
def s_mapa(img, t, t0):
    a, b = t0 - 0.06, EV["mapa"] - 0.10; u, v = ramp(t, a, 8), ramp(t, b, 8); x = lerp(W / 2, 240, v); w = lerp(540, 262, v)
    if v < 1 or True:
        for k, r in ((-1, -7), (1, 7)): carta(img, t, "back", x + k * w * 0.16, 1000 + 500 * (1 - u), w, rot=r, ka=0.5, al=u, sway=0.3)
    if v > 0: carta(img, t, "mapa", lerp(1400, 745, v), 1000, 570, rot=lerp(12, 0, v), ka=0.9, sway=0.5); credito(img, "mapa", CRD)
    else: credito(img, "offering", CRD)
    etq(img, t, [("COMPRA ", BR), ("DUAS", AM), (" E CRIA UM ", BR), ("MAPA", AM)], VI, t0, 84); xa = lerp(W / 2, 240, v)
    if u > 0.3: caixa(img, 1480, [("+2 CARTAS", VD)], VD, ramp(t, EV["duas"], 5), 78, 110, xa - 180, xa + 180)
    if v > 0.3: caixa(img, 1480, [("+1 MAPA", VD)], VD, ramp(t, b + 0.15, 5), 86, 110, 545, 945)
def s_porque(img, t, t0):
    """só na versão integral (F6): a cadeia inteira, com a carta grande."""
    k = sum(t >= t0 + 0.5 + 0.8 * i for i in range(3)); grande(img, t, "lembas", t0, marca=QUANDO(ramp(t, t0 + 1.3, 8))); ps = []
    for i, x in enumerate(("PAGOU", "ACONTECEU", "DISPAROU")): ps += [(x, AM if i < k else CZ)] + ([(" » ", BR)] if i < 2 else [])
    etq(img, t, ps, GOLD, t0, 84); pulso(img, t, t0 + 2.1, W / 2, LCY, LG)
def s_fim(img, t, t0):
    u = ramp(t, t0, 10); w = lerp(LG, 920 * 0.56, u); cy = lerp(LCY, 880, u); carta(img, t, "lembas", W / 2, cy + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) * u, w, ka=0.8)
    credito(img, "lembas", round(lerp(CRD, 1262, u))); etq(img, t, [("O CUSTO TAMBÉM ", BR), ("DISPARA!", AM)], GOLD, t0, 96)
    k = sum(t >= t0 + 0.35 + 0.28 * i for i in range(4)); ps = []
    for i, s in enumerate(("CUSTO", "EVENTO", "GATILHO", "PILHA")): ps += [(s, AM if i < k else CZ)] + ([(" » ", BR)] if i < 3 else [])
    caixa(img, 1346, ps, GOLD, ramp(t, t0 + 0.25, 6), 74, 88, 60, 1020); caixa(img, 1446, [("O TOPO DA PILHA ", AM), ("RESOLVE PRIMEIRO", BR)], VI, ramp(t, EV["historia"], 6), 68, 84, 60, 1020)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1552))
if P["versao"] == "integral":
    CENAS = [(0.0, s_gancho), (EV["c_com"], s_com), (EV["c_off"], s_off), (EV["c_custo"], s_custo), (EV["c_sac"], s_sac), (EV["c_cem"], s_cem), (EV["c_disp"], s_disp)] + ([(EV["c_cond"], s_cond)] if EV["c_cond"] else []) + [(EV["c_efe"], s_efe), (EV["c_nao"], s_nao), (EV["c_term"], s_pilha), (EV["c_pilha"], s_pilha), (EV["c_res"], s_res), (EV["c_grim"], s_grim), (EV["c_dep"], s_dep), (EV["c_mapa"], s_mapa)] + ([(EV["c_porque"], s_porque)] if EV["c_porque"] else []) + [(EV["c_fim"], s_fim)]
    CORTES = [(EV[k], cor) for k, cor in (("c_com", GOLD), ("c_off", VI), ("c_sac", VM), ("c_disp", GOLD), ("c_efe", GOLD), ("c_nao", VM), ("c_term", VI), ("c_pilha", GOLD), ("c_res", GOLD), ("c_dep", VI), ("c_mapa", VD), ("c_fim", GOLD))]
elif P["versao"] == "reel": exec(compile(open(os.path.join(AQ, "cenas_reel.py")).read(), "cenas_reel.py", "exec"))
else: exec(compile(open(os.path.join(AQ, "cenas_reel.py")).read().split("def s_gancho(")[0] + open(os.path.join(AQ, "cenas_korvold.py")).read(), "cenas_korvold.py", "exec"))   # funções da pilha + cenas do Korvold
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("CUSTO E GATILHO", AM)]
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
