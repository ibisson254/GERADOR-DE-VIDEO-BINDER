"""MB-VIT09 «Hexproof não é imortal!» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT08.
Novo: escudo hexagonal à volta da carta, mira que ricocheteia e quatro mortes diferentes (dano, −X/−X, sacrifício, destruição). Uma carta de cada vez; o fim volta à composição do quadro 0 (loop).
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
 "bogle":  dict(tipo="verde+azul", l="Slippery Bogle · Ultimate Masters (2018) · Arte: Jesper Ejsing", seed=7),
 "pyro":   dict(tipo="vermelho", l="Pyroclasm · Masters 25 (2018) · Arte: John Avon", seed=11),
 "deluge": dict(tipo="preto", l="Toxic Deluge · Commander Masters (2023) · Arte: Svetlin Velinov", seed=13),
 "blood":  dict(tipo="preto", l="Innocent Blood · Eternal Masters (2016) · Arte: Carl Critchlow", seed=17),
 "wrath":  dict(tipo="branco", l="Wrath of God (Cólera de Deus) · Double Masters (2020) · Arte: Kev Walker", seed=19)}
FL = {"vermelho": (0xFF, 0x6A, 0x3C)}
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
    if k == "wrath": arr = arr.copy(); m = A.M * 3 // 4; arr[:m, :, 3] = arr[:m, :, 3] * np.linspace(0, 1, m)[:, None]   # os raios apagam-se antes do limite da camada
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
# ---------- cenas ----------
GW, GCY = 690, 1060                      # carta da criatura: quadro 0, mortes e fim
SW, SCY = 830, 1072                      # mágicas: 77 % da largura, com a etiqueta por cima sem tapar a carta
CI = (110, 226, 255)
def nota(img, x, y, s, f, cor, u=1.0, sw=7):
    if u <= 0.01: return
    lay, d = nova(); tc(d, (x, y), s, f, cor, sw, "mm"); img.alpha_composite(alfa(lay, u))
def carimbo(img, t, t0, x, y, s, cor, fundo, fs=96, rot=-8):
    if t < t0: return
    u = min((t - t0) * FPS / 5, 1); z = 1.7 - 0.7 * ease(u); f = F("Bangers", fs * z); lay, d = nova(); w = d.textlength(s, font=f) / 2 + 30 * z; h = fs * 0.62 * z
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 20, fill=fundo + (240,), outline=cor + (255,), width=9); d.text((x, y + 3), s, font=f, fill=cor, anchor="mm")
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
def treme(t, t0): return 18 * math.exp(-(t - t0) * 9) * math.sin((t - t0) * 90) if t >= t0 else 0
def titulo(img, partes, u=1.0, y=482, fs=146, larg=1000):
    """linha de título; encolhe até caber em «larg». «≠» é desenhado (a Bangers não o tem)."""
    lay, d = nova(); f = F("Bangers", fs); lar = lambda p: 0.62 * f.size if p == "≠" else d.textlength(p, font=f); tam = lambda: sum(lar(p) for p, _ in partes)
    if tam() > larg: f = F("Bangers", fs * larg / tam())
    x = (W - tam()) / 2; q = f.size
    for p, c in partes:
        w = lar(p)
        if p == "≠":
            s = ((x + q * 0.04, y - q * 0.11, x + w - q * 0.04, y - q * 0.11), (x + q * 0.04, y + q * 0.15, x + w - q * 0.04, y + q * 0.15), (x + q * 0.16, y + q * 0.38, x + w - q * 0.16, y - q * 0.34))
            for e, cor in ((0.125 * q + 18, (0, 0, 0)), (0.125 * q, c)):
                for l in s: d.line(l, fill=cor, width=round(e))
        else: tc(d, (x, y), p, f, c, 9, "lm")
        x += w
    img.alpha_composite(alfa(lay, u))
def hexa(cx, cy, r): return [(cx + r * math.sin(math.pi / 3 * k), cy - r * math.cos(math.pi / 3 * k)) for k in range(7)]
def escudo(img, t, u, hit=None, racha=0.0, cy=GCY, r=600):
    """escudo hexagonal, atrás da carta; brilha quando a mira bate; racha = 0..1 abre-o em seis lados que se afastam."""
    if u <= 0.01: return
    b = math.exp(-(t - hit) * 5) if hit is not None and t >= hit else 0; lay, d = nova(); p = hexa(W / 2, cy, r * (0.9 + 0.1 * u) * (1 + 0.025 * b))
    segs = []
    for k in range(6):
        a, q = p[k], p[k + 1]; mx, my = (a[0] + q[0]) / 2 - W / 2, (a[1] + q[1]) / 2 - cy; o = 0.55 * racha; dx, dy = mx * o, my * o + 90 * racha ** 2
        segs.append((a[0] + dx, a[1] + dy, q[0] + dx, q[1] + dy))
    for cor, w in ((CI + (int(70 + 120 * b),), 34), (CI + (255,), 12), ((235, 252, 255, 255), 4)):  # por camada, com pontas redondas: os cantos fecham
        for x0, y0, x1, y1 in segs:
            d.line((x0, y0, x1, y1), fill=cor, width=w)
            for x, y in ((x0, y0), (x1, y1)): d.ellipse((x - w / 2, y - w / 2, x + w / 2, y + w / 2), fill=cor)
    img.alpha_composite(alfa(lay, u * (1 - racha)))
def mira(img, x, y, r, rot, u, cor=VM):
    if u <= 0.01: return
    lay, d = nova()
    for w, c in ((22, (0, 0, 0, 210)), (12, cor + (255,))):
        d.ellipse((x - r, y - r, x + r, y + r), outline=c, width=w)
        for k in range(4):
            a = rot + k * math.pi / 2; d.line((x + math.cos(a) * r * 0.55, y + math.sin(a) * r * 0.55, x + math.cos(a) * r * 1.4, y + math.sin(a) * r * 1.4), fill=c, width=w)
    d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=cor + (255,)); img.alpha_composite(alfa(lay, u))
def ricochete(img, t, ini, hit):
    """a mira vem da direita, bate no escudo em «hit» e é atirada para fora."""
    if t < ini or t > hit + 0.7: return
    x1, y1 = 958, 850
    if t < hit: u = min(max((t - ini) / (hit - ini), 0), 1) ** 2; mira(img, lerp(1190, x1, u), lerp(560, y1, u), 105, t * 2, min(1, (t - ini) * 8))
    else: q = t - hit; mira(img, x1 + 420 * q, y1 + 500 * q + 900 * q * q, 105, hit * 2 + q * 14, max(0, 1 - q / 0.6), (190, 190, 200))
    if hit <= t < hit + 0.3:
        lay, d = nova(); q = (t - hit) / 0.3
        for k in range(12): a = k * math.pi / 6 + 0.2; d.line((x1 + math.cos(a) * (30 + 110 * q), y1 + math.sin(a) * (30 + 110 * q), x1 + math.cos(a) * (60 + 170 * q), y1 + math.sin(a) * (60 + 170 * q)), fill=(235, 252, 255, int(255 * (1 - q))), width=9)
        img.alpha_composite(lay)
def clarao(img, t, t0, cor, a=110, k=12):
    if t >= t0: img.alpha_composite(Image.new("RGBA", (W, H), cor + (int(a * math.exp(-(t - t0) * k)),)))
def bogle(img, t, t0, w=GW, cy=GCY, ka=0.7, **kw):
    e = 1 + 0.05 * (1 - ramp(t, t0, 6)); carta(img, t, "bogle", W / 2, cy, w * e, ka=ka, **kw)
def s_gancho(img, t, t0):
    carta(img, t, "bogle", W / 2, GCY, GW * (1 + 0.03 * (1 - ramp(t, 0, 5))), ka=0.8)
    titulo(img, [("HEXPROOF ", BR), ("NÃO É IMORTAL!", AM)]); credito(img, ["bogle"], 1690)
def s_palavra(img, t, t0):
    u = ramp(t, t0, 8); heroi(img, t, "bogle", t0, 1.30, (0.36, 0.70), u, w=CW, entra=False, marca=(0.068, 0.672, 0.318, 0.742, ramp(t, t0 + 0.15, 7)))
    credito(img, ["bogle"], 1712)
def s_alvo(img, t, t0):
    h = EV["alvo"]; escudo(img, t, ramp(t, t0 + 0.05, 8), h); bogle(img, t, t0, ka=0.7 + 0.3 * (t >= h)); ricochete(img, t, h - 0.75, h); clarao(img, t, h, CI, 70)
    titulo(img, [("NÃO PODE SER ", BR), ("ALVO", AM)], ramp(t, h - 0.05, 4), fs=150 * bate(t, h, 8, 0.06))
    caixa(img, 1555, [("DE NADA QUE O ", BR), ("OPONENTE", AM), (" CONTROLA", BR)], CI, ramp(t, EV["magicas"], 5), 62, 96, 100, 980); credito(img, ["bogle"], 1690)
def s_mas(img, t, t0):
    h = EV["imortal"]; escudo(img, t, 1.0, None, ramp(t, h, 14)); bogle(img, t, t0 - 1, cy=GCY + treme(t, h))
    clarao(img, t, h, (255, 80, 50), 80); titulo(img, [("MAS NÃO É ", BR), ("IMORTAL!", VM)], ramp(t, EV["nao2"], 4), fs=150 * bate(t, h, 8, 0.08)); credito(img, ["bogle"], 1690)
def s_formas(img, t, t0):
    bogle(img, t, t0); titulo(img, [("4 FORMAS DE ", BR), ("MORRER", VM)], ramp(t, t0 + 0.05, 4)); credito(img, ["bogle"], 1690)
def feitico(img, t, t0, k, n, nome, cor, marca, tm):
    """mágica em grande: etiqueta numerada por cima, linha do texto contornada."""
    heroi(img, t, k, t0, 1.0, (0.5, 0.5), 0, w=SW, cy=SCY, marca=marca + (ramp(t, tm, 7),))
    caixa(img, 384, [(n + "  ", BR), (nome, AM)], cor, ramp(t, t0, 4), 72, 90, 150, 930); credito(img, [k], 1664)
def s_dano(img, t, t0): feitico(img, t, t0, "pyro", "1", "DANO GLOBAL", FL["vermelho"], (0.19, 0.725, 0.81, 0.818), t0 + 0.25)
def s_dano2(img, t, t0):
    h = t0 + 0.22; k = EV["sufic"] + 0.18; m = ramp(t, k + 0.05, 14); bogle(img, t, t0, cy=GCY + treme(t, h) + 40 * m, rot=7 * m, cinza=ramp(t, k, 6), al=1 - 0.45 * m, ka=0.7 * (1 - m))
    clarao(img, t, h, (255, 110, 30), 150, 7); brasas(img, t, h)
    titulo(img, [("2 DE DANO", VM), ("  ×  ", BR), ("RESISTÊNCIA 1", AM)], ramp(t, h, 4), fs=120); carimbo(img, t, k, W / 2, 860, "DESTRUÍDA", VM, (46, 12, 10), 124); credito(img, ["bogle"], 1690)
def brasas(img, t, h):
    if t < h: return
    r = np.random.default_rng(21); lay, d = nova()
    for _ in range(90):
        x, v, s, f = r.random() * W, 500 + r.random() * 900, 4 + r.random() * 9, r.random(); y = 1750 - (t - h) * v - f * 500 + 200
        d.ellipse((x - s, y - s, x + s, y + s), fill=(255, int(120 + 110 * f), 40, int(230 * math.exp(-(t - h) * 1.3))))
    img.alpha_composite(lay)
def s_menos(img, t, t0): feitico(img, t, t0, "deluge", "2", "−X/−X GLOBAL", (0x8E, 0x5C, 0xD0), (0.072, 0.722, 0.93, 0.775), t0 + 0.30)
def s_menos2(img, t, t0):
    z = EV["zero"]; u = ramp(t, t0 + 0.10, 12); m = ramp(t, z + 0.12, 14); bogle(img, t, t0, GW * (1 - 0.30 * u - 0.10 * m), cinza=0.4 * u + 0.6 * m, al=1 - 0.5 * m, ka=0.7 * (1 - u), sway=1 - u)
    img.alpha_composite(Image.new("RGBA", (W, H), (70, 20, 110, int(60 * u))))
    titulo(img, [("X = 1:   ", AM), ("1/1", BR) if t < z else ("0/0", VM)], 1, fs=150 * bate(t, z, 8, 0.12)); carimbo(img, t, z + 0.10, W / 2, 860, "RESISTÊNCIA 0", (200, 150, 255), (30, 14, 46), 112); credito(img, ["bogle"], 1690)
def s_sac(img, t, t0): feitico(img, t, t0, "blood", "3", "SACRIFÍCIO", (0x8E, 0x5C, 0xD0), (0.072, 0.685, 0.82, 0.742), t0 + 0.20)
def s_sac2(img, t, t0):
    h = EV["sac"]; u = ramp(t, h, 15); bogle(img, t, t0, GW * (1 - 0.18 * u), GCY + 420 * u * u, rot=-10 * u, cinza=u, al=1 - 0.75 * u, ka=0.7 * (1 - u)); titulo(img, [("VOCÊ ", BR), ("SACRIFICA", VM)], ramp(t, t0, 3)); 
    carimbo(img, t, h, W / 2, 800, "NÃO ESCOLHE ALVO", AM, (40, 32, 8), 104, -5); credito(img, ["bogle"], 1690)
def s_colera(img, t, t0):
    feitico(img, t, t0, "wrath", "4", "CÓLERA DE DEUS", (0xE8, 0xC3, 0x6A), (0.21, 0.736, 0.79, 0.777), EV["destroi"]); clarao(img, t, t0, (255, 250, 230), 120, 8)
def estilhaca(img, t, u):
    """a carta parte-se em ladrilhos que voam para fora."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); carta(lay, t, "bogle", W / 2, GCY, GW, ka=0.7 * (1 - u), sway=0); r = np.random.default_rng(33); x0, y0, nx, ny = 195, 578, 6, 8; tw, th = 115, 121
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for j in range(ny):
        for i in range(nx):
            c = lay.crop((x0 + i * tw, y0 + j * th, x0 + (i + 1) * tw, y0 + (j + 1) * th)); dx, dy = (i - 2.5) * 130 * u + r.normal(0, 60) * u, (j - 3.5) * 110 * u + r.normal(0, 60) * u + 260 * u * u
            c = c.rotate(r.normal(0, 55) * u, expand=True, resample=Image.BICUBIC); out.paste(Image.alpha_composite(out.crop((bx := round(x0 + i * tw + dx - (c.width - tw) / 2), by := round(y0 + j * th + dy - (c.height - th) / 2), bx + c.width, by + c.height)), c), (bx, by))
    img.alpha_composite(alfa(out, 1 - u ** 2))
def s_colera2(img, t, t0):
    h = EV["explode"]
    if t < h: bogle(img, t, t0)
    else: estilhaca(img, t, min((t - h) / 0.75, 1))
    clarao(img, t, h, (255, 250, 230), 235, 5); titulo(img, [("DESTRÓI ", BR), ("TODAS", AM)], ramp(t, t0, 3), fs=170 * bate(t, h, 8, 0.08)); carimbo(img, t, h + 0.22, W / 2, 1000, "HEXPROOF NÃO SALVA", (0xFF, 0xE0, 0x90), (46, 34, 10), 100, -5); credito(img, ["bogle"], 1690)
def s_nenhum(img, t, t0):
    a, b = EV["alvo4"], EV["afeta"]; bogle(img, t, t0, 600, 1130, ka=0.7); lay, d = nova()
    for y, q, r, c, t1 in ((444, "FOI ALVO?", "NÃO", VD, a), (570, "FOI AFETADA?", "SIM", VM, b)):
        u = ramp(t, t0 + 0.05, 5); d.rounded_rectangle((90, y - 54, 990, y + 54), 22, fill=(20, 20, 24, int(240 * u)), outline=(c if t >= t1 else (100, 100, 110)) + (int(255 * u),), width=6); d.text((130, y + 3), q, font=F("Bangers", 82), fill=BR + (int(255 * u),), anchor="lm")
        if t >= t1: d.text((950, y + 3), r, font=F("Bangers", 92 * bate(t, t1, 8, 0.2)), fill=c, anchor="rm")
    img.alpha_composite(lay); credito(img, ["bogle"], 1690)
def s_res(img, t, t0):
    h = EV["alvo5"]; escudo(img, t, ramp(t, t0 + 0.05, 8), h); bogle(img, t, t0, ka=0.7 + 0.3 * (t >= h)); ricochete(img, t, h - 0.6, h); clarao(img, t, h, CI, 60)
    titulo(img, [("IMPEDE SER ", BR), ("ALVO", AM)], ramp(t, h - 0.05, 4), fs=150 * bate(t, h, 8, 0.06)); credito(img, ["bogle"], 1690)
def s_fim(img, t, t0):
    carta(img, t - TOT, "bogle", W / 2, GCY, GW * (1 + 0.03 * (1 - ramp(t, t0, 7))), ka=0.8)
    titulo(img, [("HEXPROOF ", BR), ("≠", VM), (" IMORTAL", AM)], ramp(t, t0 + 0.03, 4), fs=150 * bate(t, EV["todos"], 9, 0.05))
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1552))
    credito(img, ["bogle"], 1690 + round(26 * ramp(t, EV["logo"], 8)))
CENAS = [(0.0, s_gancho), (EV["signif"], s_palavra), (EV["escolher"], s_alvo), (EV["c_mas"], s_mas), (EV["c_formas"], s_formas), (EV["c_dano"], s_dano), (EV["c_dano2"], s_dano2), (EV["c_menos"], s_menos), (EV["c_menos2"], s_menos2),
         (EV["c_sac"], s_sac), (EV["c_sac2"], s_sac2), (EV["c_col"], s_colera), (EV["c_col2"], s_colera2), (EV["c_nenhum"], s_nenhum), (EV["c_res"], s_res), (EV["c_fim"], s_fim)]
CORTES = [(t0, cor) for (t0, _), cor in zip(CENAS[1:], [None, CI, None, VM, FL["vermelho"], FL["vermelho"], (0x8E, 0x5C, 0xD0), (0x8E, 0x5C, 0xD0), (0x8E, 0x5C, 0xD0), (0x8E, 0x5C, 0xD0), (255, 240, 200), (255, 240, 200), CI, CI, CI]) if cor]
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("HEXPROOF  ", BR), ("RESISTÊNCIA A MAGIA", AM)]
    x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2 + 20
    for p, c in ps: tc(d, (x, 150), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
def paginas(pal):
    pags, cur, lin, n = [], [], [], 0
    for j, p in enumerate(pal):
        txt = p[0]
        if lin and (txt == "mágicas" or txt in ("se", "não") and len(pal) > 10 and j > 3 or txt == "que" and pal[j + 1][0] == "destrói" or txt == "por" and pal[j - 1][0][-1] == ","): cur.append(lin); pags.append(cur); cur, lin, n = [], [], 0   # quebra na frase, não na contagem
        if n + len(txt) > 25 and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + [j]; n += len(txt) + 1
        if (txt[-1] in ".?!" and len(txt) > 2) or (txt[-1] == "," and j >= 4): cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
    if lin: cur.append(lin)
    if cur: pags.append(cur)
    return pags
PAGS = {f["id"]: paginas(f["palavras"]) for f in FALAS}
def legenda(img, t):
    f = next((f for f in FALAS if f["ini"] - 0.05 <= t <= f["fim"] + 0.18), None)
    if not f: return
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
