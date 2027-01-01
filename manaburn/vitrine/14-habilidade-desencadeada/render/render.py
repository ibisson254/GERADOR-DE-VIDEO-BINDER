"""MB-VIT14 «Habilidade desencadeada» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT12, com as mesmas medidas.
Novo: duas cartas lado a lado (o evento e quem dispara; ativada e desencadeada), pilha e contador de vida.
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
 "warden":  dict(tipo="branco", l="Soul Warden · Modern Masters 2017 (2017) · Arte: Randy Gallegos", c=("Soul Warden · MM3, 2017", "Arte: Randy Gallegos"), seed=7),
 "giganto": dict(tipo="verde", l="Gigantosaurus · Core Set 2019 (2018) · Arte: Jonathan Kuo", c=("Gigantosaurus · M19, 2018", "Arte: Jonathan Kuo"), seed=11),
 "seer":    dict(tipo="preto", l="Viscera Seer · Commander Legends (2020) · Arte: John Stanko", c=("Viscera Seer · CMR, 2020", "Arte: John Stanko"), seed=7)}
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
    """carta com aura, centro (cx, cy), largura w, rotação em graus (90 = virada). marca = lista de (x0, y0, x1, y1, u[, cor]) relativo à carta: contorno no texto (amarelo por defeito)."""
    if al <= 0.01 or abs(flip) < 0.02 or w < 4: return
    base = 920 if w > 560 else 520; A = aura(k, base); s = w / base; c = A.camada(t, ka, sheen)
    for x0, y0, x1, y1, u, *cm in (marca or []):
        if u <= 0.01: continue
        m = Image.new("RGBA", c.size, (0, 0, 0, 0)); ImageDraw.Draw(m).rounded_rectangle((A.M + x0 * A.cw, A.M + y0 * A.ch, A.M + (x0 + (x1 - x0) * u) * A.cw, A.M + y1 * A.ch), 14, outline=(cm[0] if cm else (255, 190, 0)) + (255,), width=max(5, round(9 * base / 920))); c = Image.alpha_composite(c, m)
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
def carimbo(img, t, t0, y, partes, cor, fs=104, rot=-6):
    if t < t0: return
    u = min((t - t0) * FPS / 5, 1); z = 1.6 - 0.6 * ease(u); lay, d = nova(); w = sum(larg(d, p, fs) for p, _ in partes) / 2 * z + 34 * z; h = 92 * z; x = W / 2
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 22, fill=(20, 18, 14, 238), outline=cor + (255,), width=10); linha(d, y, partes, fs * z, 2 * w)
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
GOLD = (0xE8, 0xC3, 0x6A); VI = (190, 140, 255)     # contorno da etiqueta: desencadeada (ouro, como a aura) e ativada (violeta)
PW, PCY, XE, XD = 480, 858, 285, 795                    # duas cartas lado a lado: largura, centro vertical, centros da esquerda e da direita
PH = PW * 1040 / 745; PC = round(PCY + PH / 2 + 26)     # altura e topo dos créditos do par
def cred_par(img, a, b, ub=1.0):
    lay, d = nova()
    for x, k, u in ((XE, a, 1.0), (XD, b, ub)):
        for i, l in enumerate(CARTAS[k]["c"]): d.text((x, PC + i * 33), l, font=F("Geist-Medium", 28), fill=(205, 205, 212, int(255 * u)), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0, int(255 * u)))
    d.text((W / 2, PC + 70), "© Wizards of the Coast", font=F("Geist-Medium", 24), fill=(170, 170, 180, 255), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0, 255)); img.alpha_composite(lay)
def custo(u): return [(0.068, 0.766, 0.533, 0.824, u, VM)]                                    # Viscera Seer CMR 658: «Sacrifice a creature:», a vermelho como na MB-VIT13
def condicao(u, v): return [(0.070, 0.655, 0.848, 0.694, u), (0.070, 0.694, 0.417, 0.735, v)]   # Soul Warden MM3: «Whenever another creature enters / the battlefield,»
def pulso(img, t, t0, cx, cy, w, cor=(255, 226, 130)):
    """o disparo: dois contornos que abrem a partir da carta."""
    for q in (0.0, 0.16):
        u = (t - t0 - q) / 0.55
        if 0 <= u <= 1:
            lay, d = nova(); z = 1 + 0.17 * ease(u); a, h = w * z / 2, w * 1040 / 745 * z / 2; d.rounded_rectangle((cx - a, cy - h, cx + a, cy + h), 26, outline=cor + (int(255 * (1 - u)),), width=int(4 + 12 * (1 - u))); img.alpha_composite(lay)
def chega(img, t, t0, k="giganto"):
    """a outra criatura entra pela direita e assenta em 0,27 s."""
    u = ease((t - t0) * FPS / 8)
    if u > 0: carta(img, t, k, lerp(XD + 760, XD, u), PCY - 60 * math.sin(math.pi * u), PW * lerp(1.18, 1, u), rot=lerp(16, 0, u), ka=0.8, sway=0.5)
def treme(t, t0, amp=9): q = t - t0; return amp * math.exp(-q * 9) * math.sin(q * 60) if 0 <= q < 0.5 else 0
def rotulo(img, x, y, s, cor, u, fs=62, w=440, h=84):
    if u > 0.01: caixa(img, y, [(s, cor)], cor, u, fs, h, x - w / 2, x + w / 2)
def painel(img, t, chip, sai, vida, pop):
    """pilha (esquerda) e a sua vida (direita); chip = 0..1 a habilidade desce para a pilha; sai = 0..1 resolve."""
    lay, d = nova(); y0, y1 = 1352, 1542
    for x0, x1, c in ((60, 740, GOLD if chip > 0.9 and sai < 0.1 else (96, 96, 106)), (764, 1020, VD if pop else (96, 96, 106))): d.rounded_rectangle((x0, y0, x1, y1), 22, fill=(14, 14, 16, 240), outline=c + (255,), width=6)
    linha(d, y0 + 36, [("PILHA", CZ)], 48, 600, 0, 400); linha(d, y0 + 36, [("SUA VIDA", CZ)], 48, 230, 0, 892)
    linha(d, y0 + 122, [(str(vida), VD if pop else BR)], 118 * (bate(t, pop, 9, 0.25) if pop else 1), 220, 0, 892); img.alpha_composite(lay)
    if chip > 0.01 and sai < 0.99:
        lay, d = nova(); cx, cy = lerp(lerp(XE, 400, chip), 892, sai), lerp(lerp(1120, y0 + 122, chip), y0 + 122, sai); z = 1 - 0.65 * sai
        d.rounded_rectangle((cx - 310 * z, cy - 50 * z, cx + 310 * z, cy + 50 * z), 18, fill=(64, 52, 14, 250), outline=AM + (255,), width=6); linha(d, cy, [("VOCÊ GANHA ", BR), ("1 DE VIDA", AM)], 64 * z, 560 * z, 0, cx)
        img.alpha_composite(alfa(lay, min(1, chip * 3) * (1 - sai)))
def s_gancho(img, t, t0):   # quadro 0 = Soul Warden inteira; a outra criatura entra, ela dispara
    u = ramp(t, 0.24, 8); dy = treme(t, 0.52); carta(img, t, "warden", lerp(W / 2, XE, u), lerp(LCY, PCY, u) + dy, lerp(LG, PW, u), ka=0.6 + 0.4 * ramp(t, 0.78, 5)); chega(img, t, 0.28); pulso(img, t, 0.78, XE, PCY, PW)
    caixa(img, ETQ, [("ACONTECEU. ", BR), ("DISPAROU!", AM)], GOLD, 1, 96 * bate(t, 0.78, 8, 0.10), 100)
    if u < 0.5: credito(img, "warden", CRD)
    else: cred_par(img, "warden", "giganto", ramp(t, 0.45, 5))
    rotulo(img, XD, 1352, "O EVENTO", VD, ramp(t, 0.58, 5)); rotulo(img, XE, 1352, "O DISPARO", AM, ramp(t, 0.84, 5))
def s_ativ(img, t, t0):
    grande(img, t, "seer", t0, marca=custo(ramp(t, EV["escolhia"], 8))); caixa(img, ETQ, [("ATIVADA: ", VI), ("VOCÊ ESCOLHE", BR)], VI, 1, 88 * bate(t, EV["escolhia"], 7, 0.08), 100)
def s_dif(img, t, t0):
    p = min(max((t - t0) / 0.36, 0), 1); grande(img, t, "seer" if p < 0.5 else "warden", t0, entra=False, flip=max(abs(math.cos(math.pi * p)), 0.03)); caixa(img, ETQ, [("DESENCADEADA: ", AM), ("DISPARA SOZINHA", BR)], GOLD, 1, 92 * bate(t, EV["diferente"], 8, 0.10), 100)
def s_sw(img, t, t0): grande(img, t, "warden", t0, ramp(t, t0, 10), 1.22, 0.33, entra=False); caixa(img, ETQ, [("OLHE O ", BR), ("TEXTO", AM), (" DELA", BR)], GOLD, 1, 92 * bate(t, EV["soul"], 8, 0.08), 100)
def s_cond(img, t, t0):
    u = ramp(t, t0, 9); grande(img, t, "warden", t0, u, 1.22, 0.70, entra=False, marca=condicao(ramp(t, t0 + 0.14, 8), ramp(t, t0 + 0.40, 6)))
    caixa(img, ETQ, [("SEMPRE QUE", AM), ("… = A CONDIÇÃO", BR)], GOLD, 1, 88 * bate(t, t0, 7, 0.08), 100)
def s_entra(img, t, t0):
    a, b = EV["entra"], EV["dispara"]; on = t >= b; carta(img, t, "warden", XE, PCY + treme(t, a), PW, ka=0.6 + 0.4 * ramp(t, b, 5)); chega(img, t, a - 0.27); pulso(img, t, b, XE, PCY, PW); cred_par(img, "warden", "giganto", ramp(t, a, 5))
    caixa(img, ETQ, [("DISPAROU!", AM)] if on else [("OUTRA", AM), (" CRIATURA ENTROU", BR)], GOLD, ramp(t, a - 0.1, 4), 92 * bate(t, b if on else a, 8, 0.10), 100)
    rotulo(img, XD, 1352, "O EVENTO", VD, ramp(t, a + 0.1, 5)); rotulo(img, XE, 1352, "O DISPARO", AM, ramp(t, b + 0.05, 5))
def s_custo(img, t, t0):
    grande(img, t, "warden", t0); caixa(img, ETQ, [("NINGUÉM", AM), (" ATIVOU", BR)], GOLD, 1, 92 * bate(t, t0, 7, 0.08), 100); carimbo(img, t, EV["paga"], 880, [("SEM CUSTO ", AM), ("DE ATIVAÇÃO", BR)], AM, 96)
def s_fluxo(img, t, t0):
    a, b, c = EV["evento"], EV["disparou"], EV["pilha"]; carta(img, t, "warden", XE, PCY, PW, ka=0.6 + 0.4 * ramp(t, b, 5)); carta(img, t, "giganto", XD, PCY, PW, ka=0.6 + 0.4 * ramp(t, a, 5) * (1 - ramp(t, b, 5)))
    pulso(img, t, a, XD, PCY, PW, VD); pulso(img, t, b, XE, PCY, PW); cred_par(img, "warden", "giganto"); painel(img, t, ramp(t, c, 9), 0, 40, None)
    ps = [("1. EVENTO", AM if t >= a else CZ), ("  2. DISPARO", AM if t >= b else CZ), ("  3. PILHA", AM if t >= c else CZ)]; caixa(img, ETQ, ps, GOLD, 1, 84, 100)
def s_res(img, t, t0):
    r, g = EV["resolve"], EV["ganha"]; carta(img, t, "warden", XE, PCY, PW, ka=1.0); carta(img, t, "giganto", XD, PCY, PW, ka=0.6); cred_par(img, "warden", "giganto"); on = t >= g; painel(img, t, 1, ramp(t, g - 0.30, 9), 41 if on else 40, g if on else None)
    caixa(img, ETQ, [("SÓ QUANDO ", BR), ("RESOLVE", AM)] if t >= r else [("ESPERA NA ", BR), ("PILHA", AM)], GOLD, 1, 92 * bate(t, r if t >= r else t0, 7, 0.08), 100)
    if on: carimbo(img, t, g, 722, [("+1 DE VIDA", VD)], VD, 130)
def quadro_lado(img, t, t0, x, nome, l1, l2, cor, acesa):
    u = ramp(t, t0, 6)
    if u <= 0.01: return
    lay, d = nova(); y0 = 1352 + (1 - u) * 24; d.rounded_rectangle((x - 245, y0, x + 245, y0 + 196), 22, fill=(14, 14, 16, 240), outline=(cor if acesa else (96, 96, 106)) + (255,), width=6)
    linha(d, y0 + 44, [(nome, cor)], 70, 450, 0, x); linha(d, y0 + 106, [(l1, BR)], 50, 450, 0, x); linha(d, y0 + 156, [(l2, BR)], 50, 450, 0, x); img.alpha_composite(alfa(lay, u))
def s_perg(img, t, t0): grande(img, t, "warden", t0); caixa(img, ETQ, [("QUAL É A ", BR), ("DIFERENÇA?", AM)], GOLD, 1, 92 * bate(t, t0, 7, 0.08), 100)
def s_comp(img, t, t0):
    a, b = EV["ativa"], EV["desenc"]; ua, ub = ramp(t, a, 6), ramp(t, b, 6); ka, kb = (1, 0) if a <= t < b else (0, 1) if t >= b else (0, 0)
    carta(img, t, "seer", XE, PCY, PW * (1 + 0.03 * ka * ua), ka=0.6 + 0.4 * ka, cinza=0.55 * ub * kb, marca=custo(ua)); carta(img, t, "warden", XD, PCY, PW * (1 + 0.03 * kb * ub), ka=0.6 + 0.4 * kb, cinza=0.55 * ua * ka, marca=condicao(ub, ub))
    if kb: pulso(img, t, b + 0.1, XD, PCY, PW)
    cred_par(img, "seer", "warden"); caixa(img, ETQ, [("ACONTECEU?", AM), (" DISPARA.", BR)] if kb else [("VOCÊ QUER?", VI), (" ATIVA.", BR)], GOLD if kb else VI, 1, 92 * bate(t, b if kb else a, 7, 0.08), 100)
    quadro_lado(img, t, a, XE, "ATIVADA", "VOCÊ DECIDE", "E PAGA O CUSTO", VI, ka or kb); quadro_lado(img, t, b, XD, "DESENCADEADA", "ACONTECE O EVENTO", "E ELA DISPARA", AM, kb)
def s_fim(img, t, t0):
    u = ramp(t, t0, 10); w = lerp(LG, 920 * 0.56, u); cy = lerp(LCY, 880, u); carta(img, t, "warden", W / 2, cy + 6 * math.sin(2 * math.pi * (t - t0) / 3.0) * u, w, ka=0.8)
    credito(img, "warden", round(lerp(CRD, 1262, u))); caixa(img, ETQ, [("PROCURE NO ", BR), ("TEXTO:", AM)], GOLD, 1, 88 * bate(t, t0, 8, 0.08), 100)
    caixa(img, 1346, [("CUSTO ", BR), (":", AM), (" EFEITO = ", BR), ("ATIVADA", VI)], VI, ramp(t, t0 + 0.30, 6), 62, 84, 60, 1020); caixa(img, 1442, [("QUANDO, SEMPRE QUE, NO INÍCIO = ", BR), ("DESENCADEADA", AM)], AM, ramp(t, t0 + 0.75, 6), 62, 84, 60, 1020)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1552))
CENAS = [(0.0, s_gancho), (EV["c_ativ"], s_ativ), (EV["c_dif"], s_dif), (EV["c_sw"], s_sw), (EV["c_cond"], s_cond), (EV["c_entra"], s_entra), (EV["c_custo"], s_custo), (EV["c_fluxo"], s_fluxo), (EV["c_res"], s_res), (EV["c_comp"], s_perg), (EV["ativa"] - 0.05, s_comp), (EV["c_fim"], s_fim)]
CORTES = [(t0, cor) for (t0, _), cor in zip(CENAS[1:], [VI, None, None, None, VD, GOLD, GOLD, None, GOLD, VI, None]) if cor]
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("HABILIDADE DESENCADEADA", AM)]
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
