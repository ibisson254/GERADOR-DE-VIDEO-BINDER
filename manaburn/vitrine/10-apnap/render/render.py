"""MB-VIT10 «Quem começa? APNAP!» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: pilha da MB-VIT07 e cenas da MB-VIT09.
Novo: comentário do seguidor redesenhado a partir do print, mesa de três jogadores, pilha de três habilidades com a cor de cada jogador. O fim volta à composição do quadro 0 (loop).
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
CORJ = [(186, 140, 255), (98, 216, 126), (255, 130, 90)]   # cor de cada jogador = cor da carta que controla
JOG = ["JOGADOR A", "JOGADOR B", "JOGADOR C"]
CARTAS = {
 "artist":    dict(tipo="preto", n="Blood Artist", dono=0, l="Blood Artist · Eternal Masters (2016) · Arte: Johannes Voss", seed=7),
 "fecundity": dict(tipo="verde", n="Fecundity", dono=1, l="Fecundity · Ultimate Masters (2018) · Arte: Terese Nielsen", seed=11),
 "sharp":     dict(tipo="vermelho", n="Goblin Sharpshooter", dono=2, l="Goblin Sharpshooter · Commander 2013 · Arte: Wayne Reynolds", seed=13),
 "lions":     dict(tipo="branco", n="Savannah Lions", dono=None, l="Savannah Lions · Foundations (2024) · Arte: Winona Nelson", seed=17)}
ORD = ["artist", "fecundity", "sharp"]; N3 = len(ORD)
GAT = {"artist": (0.065, 0.668, 0.935, 0.795), "fecundity": (0.065, 0.703, 0.935, 0.782), "sharp": (0.085, 0.722, 0.80, 0.80)}   # linha do desencadeamento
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
PX, PW, PASSO, THETA = 690, 560, 225, 60.0       # centro x, largura, distância entre cartas, inclinação (graus)
Y4 = 640                                         # centro da carta do topo com três na pilha
def yi(i): return Y4 + (N3 - 1 - i) * PASSO
def slot(i, oy=0): return dict(cx=PX, cy=yi(i) + oy, w=PW, th=THETA)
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
            elif ka * f > 0.02:
                c = (p["th"] > 5 and al >= 0.99, round(ka * f, 3), base, k)
                if not c[0] or c not in nev: nev[c] = np.asarray(A.camada(t, ka * f))
                poe(img, nev[c], src, dst, al)
def etiqueta(img, k, i, u, ordem=None):
    """jogador e carta de onde vem a habilidade, à esquerda da carta na pilha; ordem = número ao colocar."""
    if u <= 0.01: return
    lay, d = nova(); j = CARTAS[k]["dono"]; y = yi(i) + 40; cor = CORJ[j]; x = 36 - 50 * (1 - u)
    d.rounded_rectangle((x, y - 66, x + 366, y + 66), 18, fill=(14, 14, 16, 240), outline=cor + (255,), width=6)
    d.text((x + 22, y - 18), JOG[j], font=F("Bangers", 66), fill=cor, anchor="lm"); d.text((x + 22, y + 38), CARTAS[k]["n"], font=F("Geist-Bold", 31), fill=BR, anchor="lm")
    if ordem: tc(d, (x + 350, y - 16), ordem, F("Bangers", 74), AM, 7, "rm")
    img.alpha_composite(alfa(lay, u))
def linha(img, t, k, i, n, u):
    """lugar vago da pilha → linha da lista: carta pequena inteira, ordem e jogador."""
    y = yi(i); cor = CORJ[CARTAS[k]["dono"]]; cartas(img, t, [(k, dict(cx=120, cy=y, w=136, th=0.0), 1, 0.5)]); lay, d = nova(); z = 1 + 0.25 * (1 - u)
    tc(d, (252, y), f"{n}", F("Bangers", 120 * z), AM, 8, "mm"); tc(d, (330, y - 20), JOG[CARTAS[k]["dono"]], F("Bangers", 88 * z), cor, 7, "lm"); tc(d, (334, y + 50), "RESOLVEU", F("Geist-Bold", 36), VD, 4, "lm"); img.alpha_composite(alfa(lay, u))
def carimbo(img, t, t0, x, y, fs=120, fim=None, s="RESOLVE", cor=VD, fundo=(12, 40, 22), rot=-7):
    """selo que bate."""
    if t < t0 or (fim and t > fim): return
    u = min((t - t0) * FPS / 5, 1); z = 1.7 - 0.7 * ease(u); f = F("Bangers", fs * z); lay, d = nova(); w = d.textlength(s, font=f) / 2 + 34 * z; h = fs * 0.62 * z
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 22, fill=fundo + (240,), outline=cor + (255,), width=10); d.text((x, y + 3), s, font=f, fill=cor, anchor="mm")
    img.alpha_composite(alfa(lay.rotate(rot, center=(x, y), resample=Image.BICUBIC), ease(u)))
# ---------- prioridade ----------
PY = 1490; PC = [285, 795]
# ---------- cenas ----------
GW, GCY = 690, 1060                      # quadro 0, turno e fim
AVA = Image.open(f"{WK}/avatar.png").convert("RGB").resize((124, 124), Image.LANCZOS); _m = Image.new("L", (496, 496), 0); ImageDraw.Draw(_m).ellipse((14, 14, 482, 482), fill=255); AVA.putalpha(_m.resize((124, 124), Image.LANCZOS))
def titulo(img, partes, u=1.0, y=482, fs=146, larg=1000):
    lay, d = nova(); tam = lambda f: sum(d.textlength(p, font=f) for p, _ in partes); f = F("Bangers", fs)
    if tam(f) > larg: f = F("Bangers", fs * larg / tam(f))
    x = (W - tam(f)) / 2
    for p, c in partes: tc(d, (x, y), p, f, c, 9, "lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def seta(img, x, y0, y1, u, cor, e=30, b=58):
    """seta vertical que cresce de y0 para y1."""
    if u <= 0.02: return
    s = 1 if y1 > y0 else -1; y = lerp(y0, y1, u); lay, d = nova()
    for c, k in (((0, 0, 0, 255), 9), (cor + (255,), 0)):
        d.line((x, y0 - s * k, x, y - s * 40), fill=c, width=e + 2 * k); d.polygon([(x - b - 1.6 * k, y - s * (60 + k)), (x + b + 1.6 * k, y - s * (60 + k)), (x, y + s * (26 + 1.6 * k))], fill=c)
    img.alpha_composite(lay)
def bola(img, j, x, y, r, u):
    """círculo com a letra do jogador."""
    if u <= 0.01: return
    lay, d = nova(); r *= 1.5 - 0.5 * u; d.ellipse((x - r, y - r, x + r, y + r), fill=(14, 14, 16, 245), outline=CORJ[j] + (255,), width=9); d.text((x, y + 4), "ABC"[j], font=F("Bangers", r * 1.5), fill=CORJ[j], anchor="mm"); img.alpha_composite(alfa(lay, u))
def par(img, y, sig, frase, sub, cor, u, h=150):
    """caixa de definição: sigla à esquerda, português grande e o termo original por baixo."""
    if u <= 0.01: return
    lay, d = nova(); yy = y + (1 - u) * 36; d.rounded_rectangle((60, yy, 1020, yy + h), 22, fill=(14, 14, 16, 238), outline=cor + (255,), width=7)
    fs = 96; w = d.textlength(sig, font=F("Bangers", fs)); d.text((92, yy + h / 2 + 3), sig, font=F("Bangers", fs), fill=cor, anchor="lm"); x = 92 + w + 34; f = F("Bangers", min(74, 74 * (990 - x) / d.textlength(frase, font=F("Bangers", 74))))
    d.text((x, yy + 54), frase, font=f, fill=BR, anchor="lm"); d.text((x, yy + 112), sub, font=F("Geist-Bold", 33), fill=(205, 205, 212), anchor="lm"); img.alpha_composite(alfa(lay, u))
COMENT = ["Faltou dizer de quem é o turno para", "estabelecer a ordem da primeira troca", "de prioridades (APNAP)."]   # texto e quebras do print, sem alterações
def comentario(img, y, u, uh=0.0):
    """comentário real do seguidor (print do fundador, 31/12/2026), redesenhado em grande; uh = 0..1 acende o perfil."""
    if u <= 0.01: return
    lay, d = nova(); yy = y + (1 - u) * 60; d.rounded_rectangle((50, yy + 10, 1030, yy + 364), 30, fill=(0, 0, 0, 150)); d.rounded_rectangle((50, yy, 1030, yy + 354), 30, fill=(255, 255, 255, 255)); lay.alpha_composite(AVA, (78, round(yy + 32)))
    f = F("Geist-Bold", 52); s = "@minhascartinhasmtg"; w = d.textlength(s, font=f)
    if uh > 0: d.rounded_rectangle((222, yy + 32, 222 + (w + 28) * uh, yy + 104), 14, fill=AM + (255,))
    d.text((236, yy + 68), s, font=f, fill=(17, 17, 20), anchor="lm"); g = F("Geist-Medium", 41)
    for i, l in enumerate(COMENT): d.text((236, yy + 152 + i * 62), l, font=g, fill=(17, 17, 20), anchor="lm")
    img.alpha_composite(alfa(lay, u))
def grande(img, t, t0, k, w=GW, cy=GCY, **kw): carta(img, t, k, W / 2, cy, w * (1 + 0.05 * (1 - ramp(t, t0, 6))), ka=0.8, **kw)
def s_gancho(img, t, t0):
    carta(img, t, "artist", W / 2, GCY, GW * (1 + 0.03 * (1 - ramp(t, 0, 5))), ka=0.8); titulo(img, [("QUEM ", BR), ("COMEÇA?", AM)], fs=190); credito(img, ["artist"], 1690)
def s_com(img, t, t0):
    grande(img, t, t0, "artist", 560, 1230, cinza=0.35); comentario(img, 420, ramp(t, t0, 6), ramp(t, EV["perfil"], 9)); credito(img, ["artist"], 1690)
def s_falta(img, t, t0):
    grande(img, t, t0, "artist", 560, 1250, cinza=0.35); lay, d = nova(); u = ramp(t, t0, 5); h = EV["falta"]; z = bate(t, h, 9, 0.06)
    d.rounded_rectangle((50, 420, 1030, 800), 30, fill=(255, 255, 255, 255)); d.text((W / 2, 504), "FALTOU DIZER", font=F("Bangers", 124), fill=(17, 17, 20), anchor="mm"); f = F("Bangers", 124 * z); w = d.textlength("DE QUEM É O TURNO", font=f) / 2
    d.rounded_rectangle((W / 2 - w - 22, 566, W / 2 - w - 22 + (2 * w + 44) * ramp(t, h, 8), 706), 16, fill=AM + (255,)); d.text((W / 2, 638), "DE QUEM É O TURNO", font=f, fill=(17, 17, 20), anchor="mm"); d.text((W / 2, 752), "@minhascartinhasmtg", font=F("Geist-Bold", 44), fill=(70, 70, 80), anchor="mm")
    img.alpha_composite(alfa(lay, u)); credito(img, ["artist"], 1690)
def s_razao(img, t, t0):
    grande(img, t, t0, "artist", 560, 1230, cinza=0.35 * (1 - ramp(t, EV["razao"], 8))); comentario(img, 420, 1, 1); carimbo(img, t, EV["razao"], W / 2, 1000, 170, s="TEM RAZÃO!", rot=-6); carimbo(img, t, EV["obrig"], W / 2, 1270, 130, s="OBRIGADO!", cor=AM, fundo=(46, 36, 8), rot=4); credito(img, ["artist"], 1690)
def s_ap(img, t, t0):
    a, n = EV["ativo"], EV["nao"]; grande(img, t, t0, "artist", 540, 1262); par(img, 420, "AP", "JOGADOR ATIVO: PRIMEIRO", "Active Player", AM, ramp(t, a - 0.1, 5)); par(img, 592, "NAP", "NÃO ATIVOS: DEPOIS", "Nonactive Players, na ordem dos turnos", (150, 200, 255), ramp(t, n - 0.1, 5))
    if t < a - 0.1: titulo(img, [("AP", AM), ("NAP", (150, 200, 255))], ramp(t, t0, 4), y=560, fs=300)
    credito(img, ["artist"], 1690)
def s_turno(img, t, t0):
    grande(img, t, t0, "artist"); titulo(img, [("JOGADOR ", BR), ("ATIVO", AM)], ramp(t, t0, 4)); carimbo(img, t, EV["turno"], W / 2, 1010, 150, s="É O TURNO DELE", cor=AM, fundo=(46, 36, 8), rot=-6); credito(img, ["artist"], 1690)
def s_prio(img, t, t0):
    grande(img, t, t0, "fecundity", 540, 1262); par(img, 420, "PRIORIDADE", "COMEÇA COM ELE", "jogador ativo recebe primeiro", VD, ramp(t, EV["ele"] - 0.1, 5)); par(img, 592, "APNAP", "ORDEM DAS ESCOLHAS", "e ações feitas ao mesmo tempo", AM, ramp(t, EV["outra"], 5))
    carimbo(img, t, EV["simult"], W / 2, 1080, 112, s="NÃO CONFUNDA!", cor=VM, fundo=(46, 12, 10), rot=-6); credito(img, ["fecundity"], 1690)
XS, MW, MCY = (190, 540, 890), 318, 985
def mesa(img, t, us, ka=(0.6,) * 3, marca=0.0):
    for j, k in enumerate(ORD):
        if us[j] > 0.01: carta(img, t, k, XS[j], MCY + 60 * (1 - us[j]), MW * (1 + 0.04 * (ka[j] > 0.9)), ka=ka[j], al=us[j], sway=0.5, marca=GAT[k] + (marca,) if marca else None)
def s_mesa(img, t, t0):
    q = [EV["a"], EV["b"], EV["c"]]; us = [ramp(t, t0 if j == 0 else q[j] - 0.1, 6) for j in range(3)]; mesa(img, t, us, tuple(0.6 + 0.4 * (t >= q[j]) * (j == 0) for j in range(3))); titulo(img, [("MESA DE ", BR), ("COMMANDER", AM)], ramp(t, t0, 4))
    for j in range(3):
        bola(img, j, XS[j], 672, 62, ramp(t, q[j], 5)); u = ramp(t, q[j], 5); lay, d = nova(); tc(d, (XS[j], 1262), ("TURNO DELE", "PRÓXIMO", "ÚLTIMO")[j], F("Bangers", 72), AM if j == 0 else BR, 7, "mm"); img.alpha_composite(alfa(lay, u))
        if j:
            v = ramp(t, q[j] - 0.1, 6); x0 = XS[j - 1] + 82; x1 = lerp(x0, XS[j] - 100, v); lay, d = nova(); d.line((x0, 672, x1, 672), fill=BR + (255,), width=14); d.polygon([(x1 - 4, 640), (x1 - 4, 704), (x1 + 34, 672)], fill=BR + (255,)); img.alpha_composite(alfa(lay, v))
    caixa(img, 1370, [("ORDEM DOS TURNOS: ", BR), ("A", CORJ[0]), (", DEPOIS ", BR), ("B", CORJ[1]), (", DEPOIS ", BR), ("C", CORJ[2])], AM, ramp(t, EV["c"] + 0.25, 6), 66, 116, 60, 1020); credito(img, ORD, 1580)
def s_morre(img, t, t0):
    h = EV["morre"] + 0.15; m = ramp(t, h, 14); grande(img, t, t0, "lions", cinza=ramp(t, h, 6), rot=8 * m, al=1 - 0.45 * m); titulo(img, [("UMA CRIATURA ", BR), ("MORRE", VM)], ramp(t, EV["morre"], 4)); clarao(img, t, h, (255, 80, 50), 110); credito(img, ["lions"], 1690)
def clarao(img, t, t0, cor, a=110, k=12):
    if t >= t0: img.alpha_composite(Image.new("RGBA", (W, H), cor + (int(a * math.exp(-(t - t0) * k)),)))
def s_tres(img, t, t0):
    h = EV["junto"]; b = 1 + 0.05 * math.exp(-max(0, t - h) * 5) * (t >= h); mesa(img, t, (1, 1, 1), (0.95,) * 3 if t >= h else (0.6,) * 3, ramp(t, t0 + 0.15, 8)); titulo(img, [("3 HABILIDADES", AM)], ramp(t, t0, 4), fs=170)
    for j in range(3): bola(img, j, XS[j], 672, 62 * b, 1)
    caixa(img, 1270, [("AO MESMO ", BR), ("TEMPO!", VM)], VM, ramp(t, h, 5), 120 * b, 170, 130, 950); clarao(img, t, h, (255, 216, 74), 80); credito(img, ORD, 1580)
FRQ = ("PRIMEIRO", "DEPOIS", "POR ÚLTIMO")
def entra(img, t, t0, i, cai, ini):
    """habilidade i: aparece grande e deita-se no topo da pilha."""
    k = ORD[i]; cor = CORJ[i]; u = ramp(t, cai + 0.35, 10); a = ramp(t, ini, 6); alto = dict(cx=W / 2, cy=1010.0 + 200 * (1 - a), w=690 * bate(t, ini, 9, 0.06), th=0.0); pousa = cai + 0.68
    som = 14 * math.exp(-(t - pousa) * 9) if t > pousa else 0; cartas(img, t, [(ORD[j], slot(j, som * 0.5), 1, 1.0) for j in range(i)] + ([(k, slot(i, som), 1, 1.6)] if u >= 1 else []))
    for j in range(i): etiqueta(img, ORD[j], j, 1, f"{j + 1}")
    if u < 1 and a > 0:
        if i: img.alpha_composite(Image.new("RGBA", (W, H), (14, 14, 16, int(200 * a * (1 - u)))))
        cartas(img, t, [(k, mist(alto, slot(i), u), a, 1.5 * (1 - u) + 0.6)]); titulo(img, [(JOG[i] + " COLOCA ", BR), (FRQ[i], cor)], a * (1 - ramp(t, cai + 0.35, 5)), y=470, fs=112)
    etiqueta(img, k, i, ramp(t, pousa, 6), f"{i + 1}"); caixa(img, 1330, [("HABILIDADES ", BR), ("NA PILHA", AM)], AM, ramp(t, pousa, 6) if i == 0 else 1 - (a * (1 - u)), 80, 116, 150, 930); credito(img, ORD[:i + 1], 1580)
def s_pa(img, t, t0): entra(img, t, t0, 0, EV["pa"], t0)
def s_pb(img, t, t0): entra(img, t, t0, 1, EV["pb"], t0)
def s_pc(img, t, t0):
    entra(img, t, t0, 2, EV["pc"], t0)
    if t >= EV["topo"]: selo(img, t, EV["topo"], 905, 520, "TOPO", AM, 110)
def s_res(img, t, t0):
    """resolve do topo para a base: cada uma sobe, leva o selo e vai para a lista."""
    R_ = [EV["r3"], EV["r2"], EV["r1"]]; V_ = [EV["v3"], EV["v2"], EV["v1"]]; at = next((i for i in (2, 1, 0) if t < V_[i] + 0.35), None)
    cartas(img, t, [(ORD[j], slot(j), 1, 1.0) for j in range(N3) if at is not None and (j < at or j == at and t < R_[j])])
    for j in range(N3):
        if at is not None and j <= at: etiqueta(img, ORD[j], j, 1 - ramp(t, R_[j], 4))
        else: linha(img, t, ORD[j], j, N3 - j, 1)
    if t < R_[2]: seta(img, 1016, Y4 - 130, yi(0) + 110, ramp(t, EV["seta"], 12), AM, 26, 46)
    if at is not None and t >= R_[at]:
        u = ramp(t, R_[at], 7); v = ramp(t, V_[at], 9); cy = yi(at); alto = dict(cx=760, cy=min(max(cy, 760), 1060), w=460, th=0.0); fim = dict(cx=120, cy=cy, w=136, th=0.0)
        if v < 1: cartas(img, t, [(ORD[at], mist(mist(slot(at), alto, u), fim, v), 1, 1 + 0.6 * u * (1 - v))])
        carimbo(img, t, R_[at] + 0.28, 760, alto["cy"] + 150, 104, V_[at])
        if v >= 1: linha(img, t, ORD[at], at, N3 - at, ramp(t, V_[at] + 0.3, 4))
    caixa(img, 1330, [("RESOLVE ", BR), ("DE CIMA PARA BAIXO", AM)], VD, ramp(t, EV["seta"], 6), 72, 116, 60, 1020); credito(img, ORD, 1580)
def s_conf(img, t, t0):
    cartas(img, t, [(ORD[j], slot(j), 1, 1.0) for j in range(N3)]); b = t >= EV["baixo"]
    for j in range(N3): etiqueta(img, ORD[j], j, 1, f"{j + 1}" if not b else f"{N3 - j}")
    if not b: seta(img, 1016, yi(0) + 90, Y4 - 100, ramp(t, EV["coloca"], 12), AM, 26, 46)
    else: seta(img, 1016, Y4 - 130, yi(0) + 110, ramp(t, EV["baixo"], 12), VD, 26, 46)
    caixa(img, 1312, [("APNAP: ", AM), ("QUEM COLOCA PRIMEIRO", BR)], AM, ramp(t, EV["coloca"], 6), 66, 112, 60, 1020); caixa(img, 1442, [("PILHA: ", VD), ("RESOLVE DE CIMA PARA BAIXO", BR)], VD, ramp(t, EV["baixo"], 6), 66, 112, 60, 1020); credito(img, ORD, 1580)
def s_sabe(img, t, t0):
    grande(img, t, t0, "artist"); q = EV["quem"]; titulo(img, [("QUEM ", BR), ("COMEÇA?", AM)], ramp(t, t0, 4), fs=190 * bate(t, q, 8, 0.05)); carimbo(img, t, q + 0.35, W / 2, 1010, 138, s="O JOGADOR ATIVO!", cor=AM, fundo=(46, 36, 8), rot=-6); credito(img, ["artist"], 1690)
def s_fim(img, t, t0):
    p = EV["prox"]; carta(img, t - TOT, "artist", W / 2, GCY, GW * (1 + 0.03 * (1 - ramp(t, t0, 7))), ka=0.8)
    if t < p: titulo(img, [("DÚVIDA OU ", BR), ("DICA?", AM)], ramp(t, t0, 4), fs=170)
    else: titulo(img, [("PRÓXIMO ", BR), ("EPISÓDIO?", AM)], fs=170 * bate(t, p, 9, 0.06))
    if t < EV["logo"]: carimbo(img, t, EV["coment"], W / 2, 1010, 140, s="COMENTE AQUI!", cor=AM, fundo=(46, 36, 8), rot=-6)
    else: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1552))
    credito(img, ["artist"], 1690 + round(26 * ramp(t, EV["logo"], 8)))
CENAS = [(0.0, s_gancho), (EV["c_com"], s_com), (EV["c_zoom"], s_falta), (EV["c_razao"], s_razao), (EV["c_ap"], s_ap), (EV["c_turno"], s_turno), (EV["c_prio"], s_prio), (EV["c_mesa"], s_mesa), (EV["c_morre"], s_morre), (EV["c_tres"], s_tres),
         (EV["c_p"], s_pa), (EV["pb0"], s_pb), (EV["pc0"], s_pc), (EV["c_res"], s_res), (EV["c_conf"], s_conf), (EV["c_sabe"], s_sabe), (EV["c_fim"], s_fim)]
CORTES = [EV[k] for k in ("c_com", "c_ap", "c_turno", "c_prio", "c_mesa", "c_morre", "c_tres", "c_p", "c_conf", "c_sabe", "c_fim")]   # com flash
def topo(img, t):
    d = ImageDraw.Draw(img); f = F("Geist-Bold", 38); ps = [("MAGIC SEM MISTÉRIO  ", BR), ("APNAP", AM)]
    x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2 + 20
    for p, c in ps: tc(d, (x, 150), p, f, c, 5, "lm"); x += d.textlength(p, font=f)
def paginas(pal):
    pags, cur, lin, n = [], [], [], 0
    for j, p in enumerate(pal):
        txt = p[0]
        if n + len(txt) > 25 and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + [j]; n += len(txt) + 1
        if txt[-1] in ".?!" or txt[-1] in ",:" and j > 2 and len(pal) - j > 3: cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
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
        if q in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), (255, 216, 74) + (int(255 * (0.26 if q == 0 else 0.11)),)))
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
