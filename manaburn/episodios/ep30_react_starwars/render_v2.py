"""MB-EP30 v2 (fundador 08/12/2026 17:30: «tire da TV, tela cheia atrás deles», palpites das cartas, vozes) · Mana & Burn reagem ao teaser oficial Magic × Star Wars (pedido do fundador 08/12/2026 17:10 UTC).
Formato pedido: «MANABURN PARADOXO — REACT, padrão de qualidade V2»: trechos curtos e transformativos do teaser dentro de uma
TV inteira (chassi sem corte lateral), Mana & Burn à frente, pausas, zoom, replay, um texto principal por vez,
payoff «2027» até 7 s, A/B GENIAL × EXAGERO, scanner limpo (Anel Solar composto na gravação do fecho) e logo do fecho padrão.
Tempos das falas: PLANO (estimativa da prévia sem voz) ou plano.json (vozes reais) se existir.
Uso: python3 render_react.py prev t1 t2 …   |   python3 render_react.py video saida_sem_audio.mp4"""
import json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
WK = os.environ.get("WORK", "/home/user/work"); TZ = os.environ.get("TEASER", "/home/user/teaser")
F = lambda n, s: ImageFont.truetype(f"{WK}/fonts/{n}", int(s))
BF = lambda s: F("Bangers.ttf", s); GB = lambda s: F("Geist-Bold.ttf", s); MONO = lambda s: F("GeistMono-Bold.ttf", s)
AMARELO = (255, 216, 74); BRANCO = (255, 255, 255); CINZA = (52, 52, 56); VERDE_OSD = (120, 255, 160)

# ---------- plano (falas) ----------
PLANO = [  # id, quem, t0, t1, texto (palavra entre * fica amarela), estado das personagens
    ("L1", "B", 0.05, 1.85, "Isso é Magic ou Star Wars?", "choque"),
    ("L2", "M", 2.15, 3.95, "Os dois. E é *oficial*.", "manafala"),
    ("L3", "B", 4.85, 7.05, "*2027*? Eu já queria um Vader comandante!", "quer"),
    ("L4", "M", 7.25, 9.30, "Calma. Ainda não mostraram *nenhuma carta*.", "calma"),
    ("L5", "M", 9.95, 13.35, "Por agora é só o anúncio: a jornada começa em *2027*.", "manafala"),
    ("L6", "B", 14.05, 15.25, "Eu voto *GENIAL*!", "genial"),
    ("L7", "M", 15.55, 17.95, "Eu desconfio... e *você*?", "desconf"),
    ("L8", "B", 18.65, 20.75, "Quando sair, escaneia no *BINDER*.", "olha"),
]
EV = {"pausa": 2.0, "zoom": 4.75, "zoom_fim": 5.15, "replay": 9.6, "ab": 13.75, "scan": 18.4, "logo": 21.0}
TOTAL = EV["logo"] + (3.866667 - 1.5)
if os.path.exists(f"{WK}/plano.json"):
    P = json.load(open(f"{WK}/plano.json")); PLANO = [tuple(x) for x in P["falas"]]; EV.update(P["eventos"]); TOTAL = P["total"]

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def punch(t, t0, d=0.18, amp=0.05):
    u = (t - t0) / d
    return 1 + amp * math.sin(math.pi * u) if 0 <= u <= 1 else 1.0

# ---------- recursos ----------
CLIP_A = sorted(glob.glob(f"{TZ}/clipA/*.png")); CLIP_E = sorted(glob.glob(f"{TZ}/clipE/*.png"))
STILL = {k: Image.open(f"{TZ}/fr_{k}.png").convert("RGB") for k in ("19.5", "33", "40", "44")}
SPR = {}
def sprite(nome, mb, mm):
    k = (nome, mb, mm)
    if k not in SPR:
        im = Image.open(f"{WK}/spr/{nome}_{mb}_{mm}.png").convert("RGBA").crop((90, 360, 720, 1000))
        SPR[k] = im.resize((int(im.width * 1.32), int(im.height * 1.32)), Image.LANCZOS)
    return SPR[k]
SCAN = [Image.open(f).convert("RGB") for f in sorted(glob.glob(f"{WK}/scan/*.png"))]
FECHO = sorted(glob.glob(f"{WK}/fecho/*.png"))

# ---------- cenário: parede, TV inteira ----------
TV = (70, 350, 1010, 1105)            # chassi: 70 px de margem dos dois lados (sem corte lateral)
SCR = (112, 392, 792, 1063)           # ecrã 680 x 671
def fundo():
    im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    for x in range(0, W, 72):        # papel de parede da sala (cores do kit), escurecido
        d.rectangle((x, 0, x + 33, H), fill=(92, 86, 62)); d.rectangle((x + 34, 0, x + 71, H), fill=(104, 98, 72)); d.rectangle((x + 34, 0, x + 35, H), fill=(78, 72, 50))
    d.rectangle((0, 1260, W, H), fill=(58, 52, 40))                                  # rodapé / chão
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for i in range(60): dv.ellipse((-300 + i * 6, -200 + i * 8, W + 300 - i * 6, H + 200 - i * 8), fill=int(i * 4.2))
    v = v.filter(ImageFilter.GaussianBlur(80)); dark = Image.new("RGB", (W, H), (8, 10, 14))
    im = Image.composite(im, dark, v)
    # TV: madeira, moldura, painel de botões e grelha
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = TV
    d.rounded_rectangle((x0 + 8, y0 + 14, x1 + 8, y1 + 18), 46, fill=(10, 8, 6))                    # sombra
    d.rounded_rectangle(TV, 46, fill=(104, 64, 34), outline=(28, 18, 10), width=8)
    for k in range(14):                                                                              # veio da madeira
        yy = y0 + 30 + k * 52; d.arc((x0 - 200, yy - 40, x1 + 200, yy + 40), 190, 350, fill=(90, 54, 28), width=3)
    d.rounded_rectangle((SCR[0] - 16, SCR[1] - 16, SCR[2] + 16, SCR[3] + 16), 40, fill=(22, 20, 18), outline=(12, 10, 8), width=6)
    px = SCR[2] + 34
    d.rounded_rectangle((px, SCR[1], x1 - 26, SCR[3]), 22, fill=(70, 44, 24), outline=(28, 18, 10), width=5)
    d.rounded_rectangle((px + 22, SCR[1] + 24, x1 - 48, SCR[1] + 84), 10, fill=(196, 52, 40), outline=(20, 12, 8), width=4)
    d.text(((px + x1 - 26) / 2, SCR[1] + 55), "TV SAL", font=BF(40), fill=AMARELO, anchor="mm")
    for i, cy in enumerate((SCR[1] + 170, SCR[1] + 290)):
        cx = (px + x1 - 26) / 2; d.ellipse((cx - 50, cy - 50, cx + 50, cy + 50), fill=(46, 40, 34), outline=(14, 10, 8), width=6)
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=(150, 140, 120), outline=(14, 10, 8), width=4)
        a = math.radians(-60 + 80 * i); d.line((cx, cy, cx + 26 * math.cos(a), cy + 26 * math.sin(a)), fill=(20, 16, 12), width=6)
    for k in range(10):
        yy = SCR[1] + 380 + k * 26; d.line((px + 26, yy, x1 - 52, yy), fill=(36, 24, 14), width=8)
    d.ellipse((px + 40, SCR[3] - 40, px + 58, SCR[3] - 22), fill=(80, 255, 120))                    # luz de ligada
    for lx in (x0 + 120, x1 - 140):                                                                   # pés
        d.rectangle((lx, y1 - 4, lx + 22, y1 + 40), fill=(40, 26, 14))
    return im
BASE = fundo()

# ---------- textos ----------
def caixa_fala(fr, txt, y=232, size=50):
    """texto principal (caixa cinza translúcida, branco em negrito, palavra *x* em amarelo), 1–2 linhas, centrado"""
    f = GB(size); d = ImageDraw.Draw(fr)
    words = txt.split(); lines = [[]]; maxw = W - 2 * 60 - 60
    for w in words:
        cand = " ".join(lines[-1] + [w]).replace("*", "")
        if d.textlength(cand, font=f) > maxw and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    lh = size * 1.22; bh = lh * len(lines) + 34; top = y - bh / 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    widths = [d.textlength(" ".join(l).replace("*", ""), font=f) for l in lines]; bw = max(widths) + 64
    do.rounded_rectangle((W / 2 - bw / 2, top, W / 2 + bw / 2, top + bh), 18, fill=(58, 58, 62, 225))
    fr.alpha_composite(ov); d = ImageDraw.Draw(fr)
    for i, l in enumerate(lines):
        x = W / 2 - widths[i] / 2; yy = top + 17 + i * lh
        for w in l:
            hl = w.startswith("*") or w.endswith("*") or "*" in w
            ww = w.replace("*", "") + " "
            d.text((x + 2, yy + 3), ww, font=f, fill=(0, 0, 0))
            d.text((x, yy), ww, font=f, fill=AMARELO if hl else BRANCO)
            x += d.textlength(ww, font=f)

def titulo_grande(fr, txt, y, size, cor=AMARELO, esc=1.0):
    f = BF(size * esc); d = ImageDraw.Draw(fr)
    d.text((W / 2, y), txt, font=f, fill=cor, anchor="mm", stroke_width=int(12 * esc), stroke_fill=(5, 10, 16))

def bug(fr):
    d = ImageDraw.Draw(fr)
    d.rectangle((60, 120, 312, 168), fill=(30, 28, 26)); d.text((74, 144), "MANA & BURN", font=BF(40), fill=(240, 232, 210), anchor="lm")
    d.rectangle((60, 168, 200, 200), fill=(42, 150, 140)); d.text((72, 184), "REACT", font=GB(24), fill=BRANCO, anchor="lm")

CRED = ["Trechos do teaser oficial Magic: The Gathering × Star Wars.",
        "© & ™ Lucasfilm Ltd. · © Wizards of the Coast. Reação de fã, conteúdo não oficial."]
def credito(fr):
    d = ImageDraw.Draw(fr); f = GB(19)
    for i, l in enumerate(CRED):
        d.text((W / 2, 368 + i * 23), l, font=f, fill=(225, 220, 205), anchor="mm", stroke_width=3, stroke_fill=(10, 8, 6))

# ---------- ecrã da TV ----------
SW, SH = W, H
PAD = 700
_PADC = {}
def _pad(img):
    k = id(img)
    if k not in _PADC or len(_PADC) > 8:
        if len(_PADC) > 8: _PADC.clear()
        a = np.asarray(img); a = np.pad(a, ((PAD, PAD), (PAD, PAD), (0, 0)), mode="reflect")
        im = Image.fromarray(a); bl = im.filter(ImageFilter.GaussianBlur(30)); m = Image.new("L", im.size, 255)
        ImageDraw.Draw(m).rectangle((PAD, PAD, PAD + img.width - 1, PAD + img.height - 1), fill=0); m = m.filter(ImageFilter.GaussianBlur(20))
        _PADC[k] = (img, Image.composite(bl, im, m))
    return _PADC[k][1]
def recorte(img, cx, cy, cw):
    """recorte 9:16 do quadro do teaser (720x1280) centrado em (cx, cy) com largura cw; fora do quadro: reflexo desfocado"""
    ch = cw * SH / SW; x0 = cx - cw / 2 + PAD; y0 = cy - ch / 2 + PAD
    return _pad(img).transform((SW, SH), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)
def ancora(px, py, ox, oy, cw):
    """centro do recorte que põe o ponto (px, py) do teaser em (ox, oy) do ecrã com largura cw"""
    k = SW / cw; return px + (SW / 2 - ox) / k, py + (SH / 2 - oy) / k
SCANL = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
_d = ImageDraw.Draw(SCANL)
pass
_v = Image.new("L", (SW, SH), 255)
MASK_SCR = _v
VIG = Image.new("RGBA", (SW, SH), (0, 0, 0, 0)); _dv = ImageDraw.Draw(VIG)
for i in range(60): _dv.rectangle((i * 3, i * 3, SW - i * 3, SH - i * 3), outline=(0, 0, 0, max(0, 110 - i * 2)), width=3)
for y in range(900, SH):                                                         # chão escuro por trás da dupla
    _dv.line((0, y, SW, y), fill=(4, 6, 10, int(min(215, (y - 900) * 0.42))))

def osd(img, txt, t=0.0):
    d = ImageDraw.Draw(img); img = img; OY = 420
    if txt == "PAUSA":
        for bx in (40, 62): d.rectangle((bx, OY + 8, bx + 13, OY + 46), fill=VERDE_OSD, outline=(0, 40, 10), width=2)
        d.text((92, OY), txt, font=MONO(40), fill=VERDE_OSD, stroke_width=3, stroke_fill=(0, 40, 10)); return
    d.text((40, OY), txt, font=MONO(40), fill=VERDE_OSD, stroke_width=3, stroke_fill=(0, 40, 10))

def tela(t):
    """imagem do ecrã da TV no instante t (SW x SH, RGB)"""
    if t < EV["pausa"]:                                          # A · cartas a voar (teaser 13,0–15,0 s)
        k = min(len(CLIP_A) - 1, int(t * FPS)); im = Image.open(CLIP_A[k]).convert("RGB")
        z = 1.0 + 0.06 * ease(t / 2.0); s = recorte(im, 360, 640, 720 / z)
        if t < 0.35: s = ImageEnhance.Brightness(s).enhance(1 + 0.8 * (1 - t / 0.35))
        return s, None
    if t < EV["zoom"]:                                           # B · pausa nos dois sóis / silhueta (teaser 27 s)
        u = (t - EV["pausa"]) / (EV["zoom"] - EV["pausa"])
        cw = 720 / (1.0 + 0.10 * ease(u)); cx, cy = ancora(330, 420, 540, 560, cw); s = recorte(STILL["19.5"], cx, cy, cw)
        s = ImageEnhance.Color(s).enhance(0.85)
        if t - EV["pausa"] < 0.08: s = Image.blend(s, Image.new("RGB", s.size, (255, 255, 255)), 0.6)
        return s, "PAUSA"
    if t < EV["palpite_b"]:                                      # C/D · zoom no «2027» (teaser 44 s)
        u = ease((t - EV["zoom"]) / (EV["zoom_fim"] - EV["zoom"]))
        q = ease((t - EV["zoom_fim"]) / 3.0); cw = (720 + (580 - 720) * u) / (1 + 0.03 * q)
        ax, ay = ancora(360, 975, 540, 700, cw); cx = 360 + (ax - 360) * u; cy = 640 + (ay - 640) * u
        s = recorte(STILL["44"], cx, cy, cw)
        if 0 < t - EV["zoom_fim"] < 0.1: s = Image.blend(s, Image.new("RGB", s.size, (255, 255, 255)), 0.5)
        return s, ("ZOOM" if t >= EV["zoom_fim"] else None)
    if t < EV["palpite_m"]:                                      # palpite do Burn: figura em vermelho e preto
        u = ease((t - EV["palpite_b"]) / 5.0); cw = 600 / (1 + 0.15 * u); cx, cy = ancora(150, 640, 330, 660, cw); s = recorte(STILL["33"], cx, cy, cw)
        s = Image.blend(ImageEnhance.Color(s).enhance(0.2), Image.new("RGB", s.size, (120, 10, 14)), 0.35)
        if t - EV["palpite_b"] < 0.08: s = Image.blend(s, Image.new("RGB", s.size, (255, 255, 255)), 0.5)
        return s, None
    if t < EV["replay"]:                                         # palpite do Mana: verde e branco
        u = ease((t - EV["palpite_m"]) / 5.0); cw = 600 / (1 + 0.15 * u); cx, cy = ancora(150, 640, 330, 660, cw); s = recorte(STILL["33"], cx, cy, cw)
        s = Image.blend(ImageEnhance.Color(s).enhance(0.2), Image.new("RGB", s.size, (40, 150, 80)), 0.30)
        if t - EV["palpite_m"] < 0.08: s = Image.blend(s, Image.new("RGB", s.size, (255, 255, 255)), 0.5)
        return s, None
    if t < EV["ab"]:                                             # E · replay da silhueta a formar-se (teaser 18–26 s a 2×)
        dt = t - EV["replay"]
        if dt < 0.35:                                            # rebobinar
            k = int((1 - dt / 0.35) * (len(CLIP_E) - 1)); im = Image.open(CLIP_E[k]).convert("RGB")
            s = recorte(im, *ancora(200, 620, 420, 700, 640), 640); s = ImageEnhance.Contrast(s).enhance(1.3)
            return s, "◀◀ REPLAY"
        k = min(len(CLIP_E) - 1, int((dt - 0.35) * FPS * 2)); im = Image.open(CLIP_E[k]).convert("RGB")
        return recorte(im, *ancora(200, 620, 420, 700, 640), 640), "▶ REPLAY ×2"
    # F · A/B sobre o quadro das marcas (teaser 40 s), escurecido
    s = recorte(STILL["40"], *ancora(360, 260, 540, 530, 720), 720); s = ImageEnhance.Brightness(s).enhance(0.5)
    return s, None

def botoes_ab(scr, t):
    d = ImageDraw.Draw(scr); f = BF(84); bw, bh = 330, 160; y = 820
    vot = {"GENIAL": EV.get("voto_b", 14.15), "EXAGERO": EV.get("voto_m", 15.8)}
    titulo = "GENIAL OU EXAGERO?"
    d.text((SW / 2, 680), titulo, font=BF(70), fill=AMARELO, anchor="mm", stroke_width=8, stroke_fill=(5, 10, 16))
    for i, lab in enumerate(("GENIAL", "EXAGERO")):
        x = SW / 2 - bw - 20 + i * (bw + 40); p = punch(t, vot[lab], 0.22, 0.10)
        ww, hh = bw * p, bh * p; cx, cy = x + bw / 2, y + bh / 2
        on = t >= vot[lab]
        d.rounded_rectangle((cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2), 22, fill=(52, 52, 56), outline=AMARELO if on else (200, 200, 200), width=8 if on else 4)
        d.text((cx, cy + 4), lab, font=BF(70 * p), fill=BRANCO, anchor="mm")
        d.text((cx, y - 34), "A" if i == 0 else "B", font=BF(50), fill=AMARELO, anchor="mm", stroke_width=6, stroke_fill=(5, 10, 16))

def compor_tela(fr, t):
    s, o = tela(t)
    s = s.convert("RGBA")
    if t >= EV["ab"]: botoes_ab(s, t)
    s.alpha_composite(SCANL); s.alpha_composite(VIG)
    if o: osd(s, o, t)
    fr.paste(s, (0, 0))

# ---------- personagens ----------
def fala_em(t):
    for p in PLANO:
        if p[2] - 0.25 <= t <= p[3] + 0.25: return p
    prev = [p for p in PLANO if p[2] <= t]
    return prev[-1] if prev else PLANO[0]
def boca(t, p):
    if not (p[2] <= t <= p[3]): return "closed"
    k = int((t - p[2]) * 11) % 4; return ("mid", "open", "mid", "closed")[k]
def personagens(fr, t):
    p = fala_em(t); est = p[5]; m = boca(t, p)
    mb, mm = (m, "closed") if p[1] == "B" else ("closed", m)
    sp = sprite(est, mb, mm)
    z = punch(t, p[2], 0.22, 0.035)
    if z != 1.0: sp = sp.resize((int(sp.width * z), int(sp.height * z)), Image.BILINEAR)
    x = int(W / 2 - sp.width / 2 + 10); y = int(1118 - (sp.height - 845) / 2) - 40
    sh = Image.new("RGBA", sp.size, (0, 0, 0, 0)); sh.putalpha(sp.getchannel("A").point(lambda a: a * 0.45))
    sh = Image.composite(Image.new("RGBA", sp.size, (0, 0, 0, 255)), Image.new("RGBA", sp.size, (0, 0, 0, 0)), sh.getchannel("A")).filter(ImageFilter.GaussianBlur(12))
    fr.alpha_composite(sh, (x + 14, y + 16)); fr.alpha_composite(sp, (x, y))

# ---------- scanner + logo ----------
FUNDO_APP = (5, 10, 16)
def scanner(t):
    dt = t - EV["scan"]; x = min(len(SCAN) - 1.0, dt * FPS * 0.9); i = int(x); a = x - i
    im = SCAN[i] if a < 0.01 or i + 1 >= len(SCAN) else Image.blend(SCAN[i], SCAN[i + 1], a)
    z = 1 + 0.03 * min(1, dt / 1.6); w, h = int(W * z), int(H * z); im = im.resize((w, h), Image.LANCZOS)
    fr = Image.new("RGBA", (W, H), FUNDO_APP + (255,)); fr.paste(im, (int(540 - 540 * z), int(1000 - 900 * z)))
    d = ImageDraw.Draw(fr); d.rectangle((0, 1600, W, H), fill=FUNDO_APP); d.rectangle((0, 0, W, 150), fill=FUNDO_APP)
    if dt < 0.12: fr = Image.blend(Image.new("RGBA", (W, H), FUNDO_APP + (255,)), fr, dt / 0.12)
    p = [q for q in PLANO if q[0] == "B5"][0]
    caixa_fala(fr, p[4], y=232)
    d = ImageDraw.Draw(fr); d.text((W / 2, 1735), "BINDER Vision", font=GB(44), fill=(60, 220, 120), anchor="mm")
    return fr

def etiqueta(fr, txt, cores, z=1.0):
    """selo «PALPITE DO …» com as duas cores imaginadas (só desejo; nenhuma carta foi anunciada)"""
    d = ImageDraw.Draw(fr); f = BF(64 * z); tw = d.textlength(txt, font=f); x0 = W - 70 - tw - 150 * z; y = 760
    d.rounded_rectangle((x0 - 24, y - 56 * z, W - 50, y + 56 * z), 18, fill=(5, 10, 16, 230))
    d.text((x0, y), txt, font=f, fill=AMARELO, anchor="lm")
    for i, c in enumerate(cores):
        cx = x0 + tw + 50 * z + i * 66 * z
        d.ellipse((cx - 28 * z, y - 28 * z, cx + 28 * z, y + 28 * z), fill=c, outline=(250, 240, 210), width=5)

def quadro(t):
    if t >= EV["logo"]:
        k = min(len(FECHO) - 1, 45 + int((t - EV["logo"]) * FPS)); return Image.open(FECHO[k]).convert("RGB")
    if t >= EV["scan"]: return scanner(t).convert("RGB")
    fr = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    sh = 0
    for tt in (0.0, EV["pausa"], EV["zoom_fim"]):
        if tt <= t < tt + 0.16: sh = 10 * math.sin((t - tt) * 95) * (1 - (t - tt) / 0.16)
    compor_tela(fr, t)
    if sh: fr = Image.fromarray(np.roll(np.asarray(fr), int(sh), axis=1))
    personagens(fr, t)
    if t < EV["ab"]: credito(fr)                                  # no A/B as marcas oficiais já estão à vista
    # um texto principal por vez
    if t < EV["pausa"]:
        titulo_grande(fr, "MAGIC × STAR WARS?", 230, 112, esc=punch(t, 0.0, 0.3, 0.12))
    else:
        p = fala_em(t)
        if p[0] != "B5": caixa_fala(fr, p[4], y=224, size=50 if len(p[4]) < 60 else 44)
    for k, quem, cores in (("palpite_b", "PALPITE DO BURN", [(20, 20, 22), (200, 40, 36)]), ("palpite_m", "PALPITE DO MANA", [(40, 150, 70), (240, 236, 220)])):
        t0 = EV[k]; t1 = EV["palpite_m"] if k == "palpite_b" else EV["replay"]
        if t0 <= t < t1: etiqueta(fr, quem, cores, punch(t, t0, 0.22, 0.12))
    return fr.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        for a in sys.argv[2:]:
            quadro(float(a)).save(f"{WK}/prev_{float(a):05.2f}.png"); print("ok", a)
    elif sys.argv[1] == "video":
        out = sys.argv[2]; n = int(round(TOTAL * FPS))
        pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(n):
            pr.stdin.write(quadro(i / FPS).tobytes())
            if i % 60 == 0: print(f"{i}/{n}", flush=True)
        pr.stdin.close(); pr.wait(); print("ok", out, n / FPS)
