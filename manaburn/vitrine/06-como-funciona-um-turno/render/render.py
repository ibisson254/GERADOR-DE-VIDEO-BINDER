"""MB-VIT06 «Magic sem mistério: como funciona um turno?» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT04.
Cada fase do turno tem a sua ação: desvirar (rodar), comprar (sair do grimório e virar), terreno (assenta e dá mana), combate (avançar, virar, bloquear, dano),
segunda principal (defesa nova), fase final (gatilho, limpeza, passar a vez). O fim volta à composição do quadro 0 (loop).
Uso: render.py <trabalho> quadros <ini> <fim> <saida.mp4>  |  render.py <trabalho> still <t> <saida.png> [<t> <saida.png>…]"""
import json, math, os, subprocess, sys
import cv2, numpy as np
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
 "fire":     dict(tipo="vermelho", l="Fire Elemental · Foundations (2024) · Arte: Joe Slucher", seed=7),
 "ram":      dict(tipo="branco", l="Nyx-Fleece Ram · Foundations Jumpstart (2024) · Arte: Hasani Claxton", seed=11),
 "mountain": dict(tipo="vermelho", l="Mountain · Foundations (2024) · Arte: Rebecca Guay", seed=13),
 "swab":     dict(tipo="vermelho", l="Swab Goblin · Foundations (2024) · Arte: Josu Hernaiz", seed=17),
 "sears":    dict(tipo="vermelho", l="Searslicer Goblin · Foundations (2024) · Arte: Wayne Reynolds", seed=19),
 "token":    dict(tipo="vermelho", l="Goblin (ficha) · Foundations (2024) · Arte: Kev Walker", seed=23),
 "bear":     dict(tipo="verde", l="Bear Cub · Foundations (2024) · Arte: Ron Spencer", seed=29),
 "barrier":  dict(tipo="incolor", l="Gleaming Barrier · Foundations (2024) · Arte: Jason Felix", seed=31),
 "verso":    dict(tipo="incolor", l="Verso oficial de Magic: The Gathering", seed=37)}
FL = {"vermelho": (0xFF, 0x6A, 0x3C), "branco": (0xFF, 0xF0, 0xC0), "verde": (0x62, 0xD8, 0x7E), "incolor": (0xE6, 0xEA, 0xF0)}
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
def _mana():  # símbolo de mana vermelha recortado da caixa de texto da própria Mountain
    c = np.asarray(Image.open(f"{WK}/cards/mountain.png").convert("RGB"), np.float32)[680:920, 265:485]
    a = np.clip((150 - c[..., 1]) / 60, 0, 1) * np.clip((c[..., 0] - 120) / 60, 0, 1)
    s = Image.fromarray(np.dstack([np.full_like(a, 40), np.full_like(a, 14), np.full_like(a, 10), a * 255]).astype(np.uint8)); s = s.crop(s.getbbox())
    o = Image.new("RGBA", (220, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(o); d.ellipse((4, 10, 212, 218), fill=(0, 0, 0, 170)); d.ellipse((6, 4, 214, 212), fill=(249, 133, 106, 255))
    s = s.resize((round(s.width * 150 / s.height), 150), Image.LANCZOS); o.alpha_composite(s, (110 - s.width // 2, 33)); return o
MANA = _mana()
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
def mana(img, x, y, s, al=1.0):
    if al <= 0.01: return
    s = int(s); m = MANA.resize((s, s), Image.LANCZOS); img.alpha_composite(alfa(m, al) if al < 1 else m, (int(x - s / 2), int(y - s / 2)))
# cenas: (início, função, cor do flash, fase, passo)
FASES = ["FASE INICIAL", "PRIMEIRA PRINCIPAL", "COMBATE", "SEGUNDA PRINCIPAL", "FASE FINAL"]
LCY, LW = 1010, 680   # carta virada (deitada): centro e largura; lado maior 949 px
def deitada(img, t, t0, k="fire", treme=0.0, **kw): carta(img, t, k, W / 2 + treme * 14 * math.sin(t * 46), LCY + 5 * math.sin(2 * math.pi * t / 3), LW * kw.pop("e", 1.0), rot=90 + treme * 2.5 * math.sin(t * 38), **kw)
def s_gancho(img, t, t0):
    tr = ramp(t, EV["perdido"], 4) * (1 - ramp(t, EV["atencao"], 4)); at = EV["atencao"]
    deitada(img, t, t0, treme=tr, e=(1 + 0.05 * (1 - t / 0.2) if t < 0.2 else 1) * bate(t, at, 9, 0.10), ka=0.6 + 0.4 * ramp(t, at, 5)); d = ImageDraw.Draw(img)
    lay, d = nova(); tc(d, (W / 2, 470), "MAGIC SEM MISTÉRIO", F("Bangers", 72), AM, 7, "mm"); tc(d, (W / 2, 566), "COMO FUNCIONA UM TURNO?", F("Bangers", 104), BR, 8, "mm"); img.alpha_composite(lay)
    for i, (s, x, y, r) in enumerate((("COMPRA?", 270, 1475, -7), ("COMBATE?", 790, 1455, 6), ("DESCARTE?", 560, 1575, -3))):
        a = ramp(t, EV["perdido"] + i * 0.16, 4) * (1 - ramp(t, at, 4))
        if a > 0.01:
            lay, d = nova(); tc(d, (x, y), s, F("Bangers", 84), CZ, 7, "mm"); img.alpha_composite(alfa(lay.rotate(r, center=(x, y), resample=Image.BICUBIC), a))
    credito(img, ["fire"], 1690)
def s_untap(img, t, t0):
    d0 = EV["desvira"]; r = lambda i: 90 * (1 - ramp(t, d0 + i * 0.12, 9)); u = ramp(t, d0 + 0.24, 10)
    carta(img, t, "mountain", 277, lerp(790, 720, u), lerp(372, 440, u), rot=r(0), ka=0.5); carta(img, t, "sears", 803, lerp(790, 720, u), lerp(372, 440, u), rot=r(1), ka=0.5)
    carta(img, t, "fire", W / 2, lerp(1230, 1160, u), lerp(560, 640, u), rot=r(2), ka=0.6 + 0.4 * u); credito(img, ["fire", "mountain", "sears"], 1655)
def s_upkeep(img, t, t0):
    m = EV["manut"]; heroi(img, t, "ram", t0, 1.22, (0.5, 0.70), ramp(t, m - 0.25, 7), marca=(0.065, 0.655, 0.935, 0.755, ramp(t, m - 0.1, 9)))
    selo(img, t, m + 0.08, W / 2, 860, "+1 VIDA", VD, 130); credito(img, ["ram"], TOPO + CH + 20)
def s_draw(img, t, t0):
    c = EV["compra"]; u = ramp(t, c, 13); q = ramp(t, c + 0.10, 11); pw = 560
    for i in range(5, 0, -1): carta(img, t, "verso", lerp(W / 2, 330, u) + i * 7, lerp(900, 1010, u) + i * 9, lerp(pw, 400, u), ka=0.25 if i > 1 else 0.4, sway=0, al=1 - 0.35 * u)
    f = math.cos(math.pi * q); w = lerp(pw, 700, u)
    carta(img, t, "mountain" if f < 0 else "verso", lerp(W / 2, 640, u), lerp(900, 900, u) - 90 * math.sin(math.pi * u), w * bate(t, c + 0.45, 8, 0.06), flip=abs(f), rot=5 * (1 - abs(1 - 2 * u)), ka=0.5 + 0.5 * u)
    caixa(img, 1440, [("QUEM COMEÇA NÃO COMPRA NO ", BR), ("PRIMEIRO TURNO", AM)], AM, ramp(t, c + 0.55, 6), 46, 92, 60, 1020); credito(img, ["mountain"], 1560)
def s_terreno(img, t, t0):
    q = min((t - t0) * FPS / 7, 1); y = CY + 900 * (1 - q) ** 2; tt = EV["terreno"]
    carta(img, t, "mountain", W / 2, y, CW * (1 + 0.18 * (1 - q)), rot=-6 * (1 - q), ka=0.6 + 0.4 * ramp(t, tt, 6))
    caixa(img, 1010, [("1 TERRENO ", AM), ("POR TURNO", BR)], AM, ramp(t, tt - 0.25, 6), 64, 108, 210, 870)
    u = ramp(t, tt + 0.12, 10); mana(img, W / 2, lerp(1400, 820, u), lerp(120, 230, u) * bate(t, tt + 0.40, 8, 0.15), min(1, u * 3)); credito(img, ["mountain"] if q >= 1 else [], TOPO + CH + 20)
def s_swab(img, t, t0):
    e = EV["estrategia"]; q = ramp(t, t0 + 0.10, 9)
    heroi(img, t, "swab", t0, 1.25, (0.62, 0.86), ramp(t, e - 0.1, 8), marca=(0.77, 0.885, 0.955, 0.955, ramp(t, e + 0.1, 7)))
    for i in (0, 1): mana(img, lerp(330 + i * 420, 826 + i * 50, q), lerp(1500, 462, q), lerp(200, 50, q), 1 - ramp(t, t0 + 0.36, 5))
    credito(img, ["swab"], TOPO + CH + 20)
def s_combate(img, t, t0):
    d0, esc, dn = EV["declara"], EV["escolhe"], EV["dano"] + 0.12; u = ramp(t, d0 + 0.05, 11); e = min((t - t0) * FPS / 8, 1); sub = 700 * (1 - e) ** 2
    imp = 1 if t >= dn else 0; tr = 16 * math.exp(-(t - dn) * 9) * math.sin((t - dn) * 90) if imp else 0
    inv = math.sin(math.pi * min(max((t - dn + 0.17) / 0.42, 0), 1))   # investida
    fx, sx = 285, 795; ya = lerp(1010, 1370, u); wa = lerp(500, 372, u); b = ramp(t, esc, 9); morre = ramp(t, dn + 0.30, 14)
    if b > 0: carta(img, t, "bear", fx + tr, lerp(300, 830, b) + 60 * inv * imp + 260 * morre, 400, ka=0.7 * b, al=b * (1 - morre), cinza=ramp(t, dn, 8), rot=-14 * morre)
    # vida do oponente
    lay, d = nova(); v = "18" if imp else "20"; tc(d, (sx, 640), "OPONENTE", F("Geist-Bold", 38), CZ, 5, "mm"); tc(d, (sx + tr, 760), v, F("Bangers", 200 * (bate(t, dn, 9, 0.3) if imp else 1)), VM if imp else BR, 10, "mm"); tc(d, (sx, 885), "DE VIDA", F("Geist-Bold", 38), CZ, 5, "mm"); img.alpha_composite(alfa(lay, ramp(t, d0 + 0.15, 8)))
    carta(img, t, "sears", sx, ya + sub - 210 * inv, wa, rot=90 * u, ka=0.7 + 0.3 * u); carta(img, t, "fire", fx, ya + sub - 150 * inv, wa, rot=90 * u, ka=0.7 + 0.3 * u)
    if u > 0.5:
        a = ramp(t, d0 + 0.3, 6); lay, d = nova(); tc(d, (fx, 1590), "ATACA COM 5/4", F("Bangers", 60), AM, 6, "mm"); tc(d, (sx, 1590), "ATACA COM 2/1", F("Bangers", 60), AM, 6, "mm"); img.alpha_composite(alfa(lay, a))
    if b > 0.5 and not imp: lay, d = nova(); tc(d, (fx, 520), "BLOQUEIA COM 2/2", F("Bangers", 60), VD, 6, "mm"); img.alpha_composite(alfa(lay, ramp(t, esc + 0.25, 5)))
    selo(img, t, dn, fx, 830, "5 DE DANO", VM, 116); selo(img, t, dn + 0.05, sx, 1010, "−2", VM, 130)
    if imp: img.alpha_composite(Image.new("RGBA", (W, H), (255, 120, 60, int(130 * math.exp(-(t - dn) * 14)))))
    if t >= dn + 0.55: lay, d = nova(); tc(d, (fx, 990), "URSO MORREU", F("Bangers", 76), BR, 7, "mm"); img.alpha_composite(alfa(lay, ramp(t, dn + 0.55, 6)))
    credito(img, ["fire", "sears", "bear"], 1655)
def s_sobrev(img, t, t0): deitada(img, t, t0, e=1.06 - 0.06 * ramp(t, t0, 7), ka=1.0); selo(img, t, t0 + 0.12, W / 2, 1420, "TOMOU 2, AGUENTA 4", VD, 100); credito(img, ["fire"], 1690)
def s_barreira(img, t, t0):
    d = EV["defesa"]; q = min((t - t0) * FPS / 7, 1); u = ramp(t, d, 8)
    if q < 1: carta(img, t, "barrier", W / 2, CY + 900 * (1 - q) ** 2, CW * (1 + 0.18 * (1 - q)), rot=5 * (1 - q))
    else: heroi(img, t, "barrier", t0, 1.25, (0.42, 0.68), u, entra=False, marca=(0.055, 0.655, 0.29, 0.695, ramp(t, d + 0.15, 8)), sheen=(t - t0 - 0.3) / 0.7)
    selo(img, t, d + 0.35, W / 2, 850, "DEFENSORA 0/4", BR, 120); credito(img, ["barrier"] if q >= 1 else [], TOPO + CH + 20)
def s_final(img, t, t0):
    f = EV["finais"]; heroi(img, t, "sears", t0, 1.0, (0.5, 0.5), 0, marca=(0.06, 0.645, 0.94, 0.765, ramp(t, f - 0.55, 9))); q = ramp(t, f + 0.12, 9)
    if q > 0: carta(img, t, "token", lerp(1400, 760, q), 780, 470, rot=lerp(30, 6, q), ka=0.9); selo(img, t, f + 0.30, 330, 800, "+1 GOBLIN", AM, 100)
    credito(img, ["sears", "token"] if q > 0 else ["sears"], TOPO + CH + 14)
def leque(img, t, n, cx, cy, w, giro=0.0, ut=1.0):
    """mão de cartas em leque; com n = 8, a última sai (ut = 0..1) e as outras sete voltam a centrar."""
    m = 8 if n == 8 else 7; k = ut if n == 8 else 1.0; R0 = 1100
    for i in range(m):
        a = (i - lerp(3.5, 3, k)) * lerp(6.2, 7.0, k); r = math.radians(a + giro); x = cx + R0 * math.sin(r); y = cy + R0 * math.cos(math.radians(giro)) - R0 * math.cos(r)
        if i == 7: carta(img, t, "verso", x - 120 * ut, y - 700 * ut, w, rot=a + giro + 25 * ut, ka=0.35 + 0.5 * ut, al=1 - ease((ut - 0.55) / 0.45), sway=0)
        else: carta(img, t, "verso", x, y, w, rot=a + giro, ka=0.35, sway=0)
def s_limpeza(img, t, t0):
    ds, ps = EV["descarta"], EV["passa"]; ut = min(max((t - ds - 0.1) * FPS / 14, 0), 1); p = ramp(t, ps, 11); e = ramp(t, t0, 9); fora = t >= ds + 0.35
    if p < 0.99: leque(img, t, 8 if ut < 1 else 7, W / 2, 1150 + 500 * (1 - e) + 1300 * p, 330, ut=ease(ut))
    if p > 0.01: leque(img, t, 7, W / 2, lerp(-700, 740, p), 330, giro=180)
    lay, d = nova(); n = "7" if fora else "8"; k = bate(t, ds + 0.35, 9, 0.35) if fora else 1
    tc(d, (W / 2, 570), n, F("Bangers", 210 * k), VD if fora else VM, 10, "mm"); tc(d, (W / 2, 715), "CARTAS NA MÃO", F("Bangers", 64), BR, 6, "mm"); img.alpha_composite(alfa(lay, e * (1 - p)))
    caixa(img, 1500, [("LIMITE NORMAL: ", BR), ("7 CARTAS", AM)], AM, ramp(t, t0 + 0.30, 6) * (1 - p), 58, 100, 170, 910)
    if p > 0.3: lay, d = nova(); tc(d, (W / 2, 1290), "VEZ DO OPONENTE", F("Bangers", 128 * bate(t, ps + 0.3, 9, 0.2)), AM, 9, "mm"); img.alpha_composite(alfa(lay, ramp(t, ps + 0.22, 6)))
    credito(img, ["verso"], 1690)
PASSOS = ["DESVIRAR · MANUTENÇÃO · COMPRA", "TERRENO · CRIATURAS · MÁGICAS", "ATACAR · BLOQUEAR · DANO", "MÁGICAS · DEFESA", "ETAPA FINAL · LIMPEZA"]
def s_recap(img, t, t0):
    carta(img, t, "fire", W / 2, CY, CW, ka=1.0); u0 = 0.80 * ramp(t, t0, 5) + 0.02; img.alpha_composite(Image.new("RGBA", (W, H), (14, 14, 16, int(255 * u0))))
    dt = min(0.30, (EV["c_fim"] - EV["recap"] - 0.6) / 5)
    for i, (f, p) in enumerate(zip(FASES, PASSOS)):
        u = ramp(t, t0 + 0.12 + i * dt, 6)
        if u <= 0.01: continue
        lay, d = nova(); y = 520 + i * 208; x = 90 - 60 * (1 - u); tc(d, (x + 50, y + 44), str(i + 1), F("Bangers", 150), AM, 8, "mm"); tc(d, (x + 125, y - 8), f, F("Bangers", 88), BR, 7, "la"); d.text((x + 128, y + 96), p, font=F("Geist-Bold", 38), fill=(215, 215, 222), stroke_width=4, stroke_fill=(0, 0, 0)); img.alpha_composite(alfa(lay, u))
    credito(img, ["fire"], TOPO + CH + 20)
def s_fim(img, t, t0):
    deitada(img, t - TOT, t0, e=1.06 - 0.06 * ramp(t, t0, 7)); m = EV["manda"]
    caixa(img, 1402, [("SALVA", AM), (" E ", BR), ("MANDA", AM), (" PRO AMIGO", BR)], (0xFF, 0x6A, 0x3C), ramp(t, m - 0.45, 6), 66, 108, 130, 950)
    credito(img, ["fire"], 1690)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1534))
CENAS = [(0.0, s_gancho, "vermelho", 0, ""), (EV["c_untap"], s_untap, "vermelho", 1, "DESVIRAR"), (EV["c_upkeep"], s_upkeep, "branco", 1, "MANUTENÇÃO"), (EV["c_draw"], s_draw, "incolor", 1, "COMPRA"),
         (EV["c_main1"], s_terreno, "vermelho", 2, ""), (EV["c_swab"], s_swab, "vermelho", 2, ""), (EV["c_combate"], s_combate, "vermelho", 3, None),
         (EV["c_main2"], s_sobrev, "vermelho", 4, ""), (EV["c_barreira"], s_barreira, "incolor", 4, ""), (EV["c_final"], s_final, "vermelho", 5, "ETAPA FINAL"),
         (EV["c_limpeza"], s_limpeza, "incolor", 5, "LIMPEZA"), (EV["c_recap"], s_recap, "vermelho", 0, ""), (EV["c_fim"], s_fim, "vermelho", 0, "")]
def fase(img, t, n, passo):
    if not n: return
    if passo is None: passo = "DANO" if t >= EV["dano"] else "BLOQUEADORES" if t >= EV["escolhe"] - 0.05 else "ATACANTES" if t >= EV["declara"] else "INÍCIO"
    if passo == "LIMPEZA" and t >= EV["passa"]: passo = "PASSA A VEZ"
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 42)
    for i in range(5):  # progresso do turno
        x = 330 + i * 86; d.rounded_rectangle((x, 104, x + 74, 116), 6, fill=AM if i + 1 == n else (150, 122, 40) if i + 1 < n else (62, 62, 70))
    ps = [(f"{n} · {FASES[n - 1]}", BR)] + ([(f"  {passo}", AM)] if passo else []); x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2
    for p, c in ps: tc(d, (x, 160), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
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
    t = i / FPS; img = FUNDOS[(i // 2) % 4].copy(); j = max(j for j, c in enumerate(CENAS) if t >= c[0] - 1e-6); t0, fn, fl, n, passo = CENAS[j]
    fn(img, t, t0)
    for t1, _, c, *_r in CENAS[1:]:
        q = i - math.ceil(t1 * FPS - 1e-6)
        if q in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), FL[c] + (int(255 * (0.40 if q == 0 else 0.18)),)))
    if not (fn is s_fim and t >= EV["logo"]): img.alpha_composite(SIMB, (40, 70))
    fase(img, t, n, passo); legenda(img, t); return img.convert("RGB")
if __name__ == "__main__":
    if sys.argv[2] == "still":
        for j in range(3, len(sys.argv), 2): quadro(round(float(sys.argv[j]) * FPS)).save(sys.argv[j + 1])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4])
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", sys.argv[5]], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(quadro(i).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
