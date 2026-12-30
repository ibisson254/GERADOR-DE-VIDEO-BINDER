"""MB-VIT08 «First Strike: bate primeiro!» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT07.
Novo: duelo de duas cartas com investida, corte da lâmina e as duas etapas de dano sempre à vista. O fim volta à composição do quadro 0 (loop).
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
 "knight": dict(tipo="vermelho", l="Blood Knight · Planar Chaos (2007) · Arte: Matt Cavotta", seed=7),
 "bear":   dict(tipo="verde", l="Runeclaw Bear · Magic 2012 (2011) · Arte: Jesper Ejsing", seed=11)}
FL = {"vermelho": (0xFF, 0x6A, 0x3C), "verde": (0x62, 0xD8, 0x7E)}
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
# ---------- cenas ----------
GW, GCY = 690, 1044                      # carta do quadro 0 e do fim
VMB = (0xFF, 0x6A, 0x3C)
def nota(img, x, y, s, f, cor, u=1.0, sw=7):
    if u <= 0.01: return
    lay, d = nova(); tc(d, (x, y), s, f, cor, sw, "mm"); img.alpha_composite(alfa(lay, u))
def carimbo(img, t, t0, x, y, s, cor, fundo, fs=96, rot=-8):
    if t < t0: return
    u = min((t - t0) * FPS / 5, 1); z = 1.7 - 0.7 * ease(u); f = F("Bangers", fs * z); lay, d = nova(); w = d.textlength(s, font=f) / 2 + 30 * z; h = fs * 0.62 * z
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 20, fill=fundo + (240,), outline=cor + (255,), width=9); d.text((x, y + 3), s, font=f, fill=cor, anchor="mm")
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
def corte(img, t, t0, cx, cy, comp=620):
    """rasto da lâmina: risco claro que atravessa a carta atingida em 5 quadros e apaga-se."""
    q = (t - t0) * FPS
    if q < 0 or q > 12: return
    u = min((q + 1) / 5, 1); a = 1 - max(0, (q - 4) / 8); lay, d = nova(); dx, dy = comp * 0.42, comp * 0.62; x0, y0 = cx - dx, cy + dy * 0.75; x1, y1 = lerp(x0, cx + dx, u), lerp(y0, cy - dy * 0.75, u)
    n = np.array([-(y1 - y0), x1 - x0], float); n /= max(np.hypot(*n), 1)
    for g, col in ((26, (255, 90, 40, 150)), (13, (255, 190, 110, 230)), (6, (255, 255, 255, 255))):
        m = ((x0 + x1) / 2, (y0 + y1) / 2); d.polygon([(x0, y0), (m[0] + n[0] * g, m[1] + n[1] * g), (x1, y1), (m[0] - n[0] * g, m[1] - n[1] * g)], fill=col)
    img.alpha_composite(alfa(lay, a))
def etapas(img, t, ativa, t0, u=1.0, y=1372):
    """as duas etapas de dano, uma por baixo da outra; a que está a acontecer acende."""
    if u <= 0.01: return
    lay, d = nova(); m = ramp(t, t0, 6)
    for i, (n, s) in enumerate((("1", "DANO DE INICIATIVA"), ("2", "DANO NORMAL"))):
        on = ativa == i + 1; k = m if on else 0; y0 = y + i * 128; z = 6 * math.sin(math.pi * min(m * 1.0, 1)) if on else 0
        f0 = (255, 216, 74) if on and k > 0.5 else (24, 24, 28); tx = (14, 14, 16) if on and k > 0.5 else (165, 165, 174)
        d.rounded_rectangle((90 - z, y0 - z, 990 + z, y0 + 108 + z), 24, fill=f0 + (245,), outline=(BR if on and k > 0.5 else (90, 90, 100)) + (255,), width=5)
        d.text((165, y0 + 56), n, font=F("Bangers", 84), fill=tx, anchor="mm"); d.text((225, y0 + 56), s, font=F("Bangers", 76), fill=tx, anchor="lm")
    img.alpha_composite(alfa(lay, u))
def golpe(t, t0): return math.sin(math.pi * min(max((t - t0 + 0.13) / 0.40, 0), 1))     # investida: avança, bate em t0 e volta
def treme(t, t0): return 18 * math.exp(-(t - t0) * 9) * math.sin((t - t0) * 90) if t >= t0 else 0
def titulo(img, partes, u=1.0, y=490, fs=112):
    lay, d = nova(); f = F("Bangers", fs); x = (W - sum(d.textlength(p, font=f) for p, _ in partes)) / 2
    for p, c in partes: tc(d, (x, y), p, f, c, 9, "lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def s_gancho(img, t, t0):
    o = EV["outra"]; h = EV["antes"]; u = ramp(t, o - 0.12, 9); v = ramp(t, o, 9); m = ramp(t, h + 0.30, 14); g = golpe(t, h)
    e = 1 + 0.03 * (1 - ramp(t, 0, 5))
    if v > 0: carta(img, t, "bear", lerp(1500, 800, v) + treme(t, h) + 30 * m, GCY + 190 * m, 470, rot=16 * m, ka=0.7, cinza=ramp(t, h, 6), al=1 - 0.75 * m)
    carta(img, t, "knight", lerp(W / 2, 312, u) + 170 * g, GCY, lerp(GW, 540, u) * e, ka=0.75 + 0.25 * g, sway=1 - u)
    corte(img, t, h, 800, GCY)
    if h <= t: img.alpha_composite(Image.new("RGBA", (W, H), (255, 120, 60, int(95 * math.exp(-(t - h) * 14)))))
    carimbo(img, t, EV["dano0"], 312, 1500, "DANO SOFRIDO: 0", VD, (12, 40, 22), 72, -4)
    titulo(img, [("BATE ", BR), ("PRIMEIRO!", AM)], y=460, fs=172 * bate(t, h, 8, 0.05)); credito(img, ["knight"] + (["bear"] if v > 0.3 else []), 1690)
def s_exp(img, t, t0):
    n = EV["inic"]; heroi(img, t, "knight", t0, 1.22, (0.42, 0.62), ramp(t, n - 0.22, 8), marca=(0.085, 0.655, 0.315, 0.712, ramp(t, n - 0.02, 7)))
    q = ramp(t, n + 0.10, 6)
    caixa(img, 1330, [("FIRST STRIKE", AM)], VMB, ramp(t, EV["first"], 5), 120, 150, 150, 930)
    caixa(img, 1496, [("= ", BR), ("INICIATIVA", AM)], VMB, q, 120, 150, 150, 930); credito(img, ["knight"], 1712)
def s_etapa(img, t, t0):
    p = EV["prim"]; g = golpe(t, p); carta(img, t, "knight", W / 2, 885 - 60 * g, 600 * (1 + 0.07 * (1 - ramp(t, t0, 7)) + 0.05 * g), ka=0.7 + 0.3 * g)
    x = EV["espec"]; etapas(img, t, 1 if t >= x else 0, x, ramp(t, t0 + 0.05, 6)); credito(img, ["knight"], 1690)
KX, BX, DY, DW = 284, 796, 830, 480
def rot2(img, x, s, cor, u): nota(img, x, 1232, s, F("Bangers", 58), cor, u, 6)
def s_duelo(img, t, t0):
    h = EV["dois"]; g = golpe(t, h); v = ramp(t, EV["outra3"] - 0.05, 8); a = ramp(t, t0, 10); m = ramp(t, EV["destr"] + 0.05, 16); tr = treme(t, h)
    if v > 0: carta(img, t, "bear", lerp(1420, BX, v) + tr, DY + 20 * m, DW * (1 - 0.16 * m), rot=9 * m, ka=0.75 * (1 - m), cinza=ramp(t, EV["destr"], 7), al=1 - 0.45 * m, sway=0.4)
    carta(img, t, "knight", lerp(W / 2, KX, a) + 190 * g, lerp(885, DY, a), lerp(600, DW, a) * (1 + 0.05 * g), ka=0.7 + 0.3 * max(g, ramp(t, EV["ini3"], 5)), rot=5 * g, sway=0.4)
    corte(img, t, h, BX, DY)
    if t >= h: img.alpha_composite(Image.new("RGBA", (W, H), (255, 120, 60, int(105 * math.exp(-(t - h) * 14)))))
    rot2(img, KX, "2/2 COM INICIATIVA", AM, ramp(t, EV["ini3"], 5)); fora = t >= EV["destr"]
    if v > 0 and not fora: rot2(img, BX, "2/2 SEM INICIATIVA", BR, v)
    if v > 0.9 and t < h - 0.13: nota(img, W / 2, DY, "VS", F("Bangers", 130 * bate(t, EV["outra3"] + 0.22, 9, 0.3)), BR, ramp(t, EV["outra3"] + 0.22, 4), 10)
    selo(img, t, h, BX, 720, "2 DE DANO", VM, 118, EV["destr"] + 0.05); carimbo(img, t, EV["destr"], BX, 830, "DESTRUÍDA", VM, (46, 12, 10), 92)
    if t >= EV["revide"]: rot2(img, BX, "NÃO REVIDA", VM, ramp(t, EV["revide"], 5))
    etapas(img, t, 1 if t >= EV["causa"] or t < EV["uma"] else 0, EV["causa"] if t >= EV["causa"] else 0, 1.0); credito(img, ["knight"] + (["bear"] if v > 0.3 else []), 1655)
def vazio(img, x, y, w, u):
    """lugar da criatura que saiu: contorno tracejado do tamanho da carta."""
    if u <= 0.01: return
    lay, d = nova(); h = w * 1040 / 745; x0, y0, x1, y1 = x - w / 2, y - h / 2, x + w / 2, y + h / 2; c = (150, 150, 160, 255)
    for q in np.arange(y0, y1 - 30, 56): d.line((x0, q, x0, q + 32), fill=c, width=7); d.line((x1, q, x1, q + 32), fill=c, width=7)
    for q in np.arange(x0, x1 - 30, 56): d.line((q, y0, q + 32, y0), fill=c, width=7); d.line((q, y1, q + 32, y1), fill=c, width=7)
    img.alpha_composite(alfa(lay, u))
def s_normal(img, t, t0):
    s = EV["saiu"]; b = EV["destruida"]; m = ramp(t, s - 0.05, 12)
    vazio(img, BX, DY, DW, ramp(t, t0, 5) * (0.55 + 0.45 * m))
    if m < 1: carta(img, t, "bear", BX + 560 * m, DY + 20 + 260 * m * m, DW * 0.84, rot=9 + 30 * m, ka=0, cinza=1, al=(0.55 if t < b else 0.8) * (1 - m), sway=0)
    carta(img, t, "knight", KX, DY + 5 * math.sin(2 * math.pi * t / 3), DW, ka=0.7 + 0.3 * ramp(t, s, 6), sway=0.4)
    rot2(img, KX, "SOBREVIVE", VD, ramp(t, s + 0.10, 5)); rot2(img, BX, "CAUSA 0 DE DANO", VM, ramp(t, EV["normal"] + 0.15, 5))
    selo(img, t, s, BX, 770, "FORA DO", BR, 110); selo(img, t, s + 0.08, BX, 885, "COMBATE", BR, 110)
    etapas(img, t, 2 if t >= EV["normal"] else 1, EV["normal"] if t >= EV["normal"] else 0, 1.0); credito(img, ["knight", "bear"], 1655)
def s_fim(img, t, t0):
    e = 1 + 0.03 * (1 - ramp(t, t0, 7)); b = EV["bate"]; g = golpe(t, b) if t < EV["usa"] else 0; q = EV["usa"]
    carta(img, t - TOT, "knight", W / 2, GCY + 10 * g, GW * e * (1 + 0.03 * g), ka=0.75 + 0.25 * g)
    if t < q: titulo(img, [("BATE ", BR), ("PRIMEIRO!", AM)], ramp(t, t0 + 0.05, 4), y=460, fs=172 * bate(t, b, 9, 0.10))
    else: titulo(img, [("USA NO SEU ", BR), ("DECK?", AM)], ramp(t, q, 4), y=460, fs=164 * bate(t, EV["deck"], 9, 0.08))
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1540))
    credito(img, ["knight"], 1690)
CENAS = [(0.0, s_gancho), (EV["c_exp"], s_exp), (EV["c_etapa"], s_etapa), (EV["c_duelo"], s_duelo), (EV["c_normal"], s_normal), (EV["c_fim"], s_fim)]
CORTES = [EV[k] for k in ("c_exp", "c_etapa", "c_fim")]   # do duelo em diante o plano é contínuo
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("FIRST STRIKE  ", BR), ("INICIATIVA", AM)]
    x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2 + 20
    for p, c in ps: tc(d, (x, 150), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
def paginas(pal):
    pags, cur, lin, n = [], [], [], 0
    for j, p in enumerate(pal):
        txt = p[0]
        if lin and (txt == "enfrenta" or (txt == "e" and pal[j + 1][0] == "destrói")): cur.append(lin); pags.append(cur); cur, lin, n = [], [], 0   # quebra na frase, não na contagem
        if n + len(txt) > 25 and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + [j]; n += len(txt) + 1
        if (txt[-1] in ".?!" and len(txt) > 2) or (txt[-1] == "," and j >= 4 and txt != "Strike,"): cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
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
    for t1 in CORTES:
        q = i - math.ceil(t1 * FPS - 1e-6)
        if q in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), FL["vermelho"] + (int(255 * (0.34 if q == 0 else 0.15)),)))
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
