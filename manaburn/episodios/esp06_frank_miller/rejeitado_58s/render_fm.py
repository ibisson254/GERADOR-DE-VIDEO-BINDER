"""MB-ESP06 · Especial Frank Miller (1957–2026) · Mana & Burn com fundo em movimento (pedido do fundador 09/12/2026 01:00 UTC).
Técnica do MB-EP30 v2: imagem em tela cheia (recorte 9:16 + reflexo desfocado fora do quadro), escurecida e desfocada
atrás da dupla; um título de obra por vez; zoom lento; carta Fight to the Death gigante + zoom no crédito; scanner limpo
(scan_comp.py + limpa_scan.py) e logo do fecho padrão.
Tempos: PLANO (estimativa da prévia sem voz) ou plano.json (vozes reais) se existir.
Uso: python3 render_fm.py prev t1 t2 …   |   python3 render_fm.py video saida.mp4"""
import json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
WK = os.environ.get("WORK", "/home/user/work")
F = lambda n, s: ImageFont.truetype(f"{WK}/fonts/{n}", int(s))
BF = lambda s: F("Bangers.ttf", s); GB = lambda s: F("Geist-Bold.ttf", s)
AMARELO = (255, 216, 74); BRANCO = (255, 255, 255); FUNDO_APP = (5, 10, 16)

# ---------- plano ----------
PLANO = [  # id, quem, t0, t1, texto (*palavra* = amarelo), estado
    ("B1", "B", 0.35, 1.55, "Frank Miller morreu.", "burnfala"),
    ("M1", "M", 1.75, 3.25, "E deixou uma carta no *Magic*.", "manafala"),
    ("M2", "M", 4.20, 7.30, "Ele quebrou o *Demolidor* para reconstruir o homem.", "manafala"),
    ("B2", "B", 11.0, 13.6, "Fez o *Batman* velho, brutal e humano.", "burnfala"),
    ("M3", "M", 19.2, 21.8, "Em *Sin City*, preto e branco bastavam.", "manafala"),
    ("B3", "B", 27.8, 30.6, "Em *300*, transformou espartanos em mito.", "burnfala"),
    ("M4", "M", 36.0, 39.6, "No Magic, assinou *Fight to the Death* com Klaus Janson.", "olha"),
    ("B4", "B", 43.8, 46.6, "Bloqueou ou foi bloqueado: *ninguém sai vivo*.", "aponta"),
    ("M5", "M", 51.2, 54.8, "Obrigado, Frank. A tua arte fica na *coleção*.", "olha"),
]
EV = {"dd": 3.0, "dkr": 10.0, "y1": 14.2, "sin": 18.0, "s300": 27.0, "ronin": 31.6, "elektra": 33.3,
      "carta": 35.0, "credito": 39.4, "credito_fim": 42.8, "combate": 43.0, "choque": 45.4, "scan": 50.0, "logo": 56.6}
TOTAL = EV["logo"] + (3.866667 - 1.5)
if os.path.exists(f"{WK}/plano.json"):
    P = json.load(open(f"{WK}/plano.json")); PLANO = [tuple(x) for x in P["falas"]]; EV.update(P["eventos"]); TOTAL = P["total"]

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def punch(t, t0, d=0.18, amp=0.05):
    u = (t - t0) / d
    return 1 + amp * math.sin(math.pi * u) if 0 <= u <= 1 else 1.0

# ---------- obras (fundo) ----------
# chave, título no ecrã, ano, crédito curto, cor do placeholder
OBRAS = {
    "dkr":     ("BATMAN: THE DARK KNIGHT RETURNS", "1986", "DC Comics", (18, 34, 70)),
    "dd":      ("DAREDEVIL: BORN AGAIN", "1986", "Marvel Comics", (110, 14, 18)),
    "y1":      ("BATMAN: YEAR ONE", "1987", "DC Comics", (40, 40, 48)),
    "sin":     ("SIN CITY", "1991", "Dark Horse Comics", (10, 10, 10)),
    "s300":    ("300", "1998", "Dark Horse Comics", (120, 60, 20)),
    "ronin":   ("RONIN", "1983", "DC Comics", (30, 30, 30)),
    "elektra": ("ELEKTRA: ASSASSIN", "1986", "Epic Comics / Marvel", (120, 20, 30)),
}
CRED = json.load(open(f"{WK}/obras/creditos.json")) if os.path.exists(f"{WK}/obras/creditos.json") else {}
def placeholder(k):
    tit, ano, _, cor = OBRAS[k]
    im = Image.new("RGB", (800, 1200), cor); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(len(k))
    for i in range(40):
        x = rng.integers(-200, 800); d.line((x, 0, x + rng.integers(-300, 300), 1200), fill=tuple(min(255, c + 25) for c in cor), width=int(rng.integers(2, 14)))
    if k == "sin":
        d.rectangle((0, 760, 800, 1200), fill=(235, 235, 235)); d.ellipse((520, 180, 700, 360), fill=(200, 16, 24))
    d.text((400, 600), tit.split(":")[0], font=BF(150 if len(tit) < 10 else 110), fill=tuple(min(255, c + 60) for c in cor), anchor="mm")
    return im
_IMG = {}
def obra(k):
    if k not in _IMG:
        fs = sorted(glob.glob(f"{WK}/obras/{k}.*"))
        fs = [f for f in fs if not f.endswith(".json")]
        _IMG[k] = (Image.open(fs[0]).convert("RGB"), True) if fs else (placeholder(k), False)
    return _IMG[k]

PAD = 900
_PADC = {}
def _pad(img):
    k = id(img)
    if k not in _PADC:
        a = np.asarray(img); p = PAD
        a = np.pad(a, ((p, p), (p, p), (0, 0)), mode="reflect"); im = Image.fromarray(a)
        bl = im.filter(ImageFilter.GaussianBlur(40)); m = Image.new("L", im.size, 255)
        ImageDraw.Draw(m).rectangle((p, p, p + img.width - 1, p + img.height - 1), fill=0); m = m.filter(ImageFilter.GaussianBlur(24))
        _PADC[k] = Image.composite(bl, im, m)
    return _PADC[k]
def recorte(img, cx, cy, cw):
    ch = cw * H / W; x0 = cx - cw / 2 + PAD; y0 = cy - ch / 2 + PAD
    return _pad(img).transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BICUBIC)

VIG = Image.new("RGBA", (W, H), (0, 0, 0, 0)); _dv = ImageDraw.Draw(VIG)
for i in range(70): _dv.rectangle((i * 3, i * 3, W - i * 3, H - i * 3), outline=(0, 0, 0, max(0, 150 - i * 2)), width=3)
for y in range(950, H): _dv.line((0, y, W, y), fill=(0, 0, 0, int(min(225, (y - 950) * 0.45))))
for y in range(0, 330): _dv.line((0, y, W, y), fill=(0, 0, 0, int(max(0, 150 - y * 0.45))))

def fundo_obra(k, t, t0, t1, cinza=False):
    """fundo em movimento: zoom lento (1,00→1,10) e deriva vertical; desfocado e escurecido; personagens legíveis"""
    img, _ = obra(k); u = (t - t0) / max(0.1, t1 - t0)
    cw0 = min(img.width, img.height * W / H) * 0.98; cw = cw0 / (1 + 0.10 * eio(u))
    ch = cw * H / W; cy = img.height / 2 + (0.06 * img.height) * (0.5 - eio(u))
    s = recorte(img, img.width / 2, cy, cw)
    s = s.filter(ImageFilter.GaussianBlur(5)); s = ImageEnhance.Brightness(s).enhance(0.50)
    if cinza: s = ImageEnhance.Color(s).enhance(0.0)
    if t - t0 < 0.10: s = Image.blend(s, Image.new("RGB", s.size, (255, 255, 255)), 0.45 * (1 - (t - t0) / 0.10))
    return s

def titulo_obra(fr, k, t, t0):
    tit, ano, edit, _ = OBRAS[k]; a = ease((t - t0 - 0.15) / 0.35)
    if a <= 0: return
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f = GB(46 if len(tit) < 24 else 38); y = 420 + int(20 * (1 - a))
    tw = d.textlength(tit, font=f); d.rectangle((W / 2 - tw / 2 - 26, y - 34, W / 2 + tw / 2 + 26, y + 34), fill=(0, 0, 0, int(170 * a)))
    d.text((W / 2, y), tit, font=f, fill=(255, 255, 255, int(255 * a)), anchor="mm")
    d.text((W / 2, y + 62), ano, font=GB(34), fill=AMARELO + (int(255 * a),), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, int(255 * a)))
    real = obra(k)[1]
    c = CRED.get(k, f"© {edit}") if real else ""
    d.text((W / 2, y + 108), c, font=GB(22), fill=(225, 220, 205, int(230 * a)), anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0, int(200 * a)))
    fr.alpha_composite(ov)

# ---------- textos ----------
def caixa_fala(fr, txt, y=224, size=50):
    f = GB(size); d = ImageDraw.Draw(fr)
    words = txt.split(); lines = [[]]; maxw = W - 180
    for w in words:
        cand = " ".join(lines[-1] + [w]).replace("*", "")
        if d.textlength(cand, font=f) > maxw and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    lh = size * 1.22; bh = lh * len(lines) + 34; top = y - bh / 2
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    widths = [d.textlength(" ".join(l).replace("*", ""), font=f) for l in lines]; bw = max(widths) + 64
    do.rounded_rectangle((W / 2 - bw / 2, top, W / 2 + bw / 2, top + bh), 18, fill=(40, 40, 44, 225))
    fr.alpha_composite(ov); d = ImageDraw.Draw(fr); hl = False
    for i, l in enumerate(lines):
        x = W / 2 - widths[i] / 2; yy = top + 17 + i * lh
        for w in l:
            st = w.startswith("*"); en = w.rstrip(".,:!?").endswith("*")
            if st: hl = True
            ww = w.replace("*", "") + " "
            d.text((x + 2, yy + 3), ww, font=f, fill=(0, 0, 0)); d.text((x, yy), ww, font=f, fill=AMARELO if hl else BRANCO)
            x += d.textlength(ww, font=f)
            if en: hl = False

def bug(fr):
    d = ImageDraw.Draw(fr)
    d.rectangle((60, 70, 312, 118), fill=(30, 28, 26)); d.text((74, 94), "MANA & BURN", font=BF(40), fill=(240, 232, 210), anchor="lm")
    d.rectangle((60, 118, 262, 150), fill=(20, 20, 20)); d.text((72, 134), "HOMENAGEM", font=GB(22), fill=BRANCO, anchor="lm")

# ---------- personagens ----------
SPR = {}
def sprite(nome, mb, mm):
    k = (nome, mb, mm)
    if k not in SPR:
        im = Image.open(f"{WK}/spr/{nome}_{mb}_{mm}.png").convert("RGBA").crop((90, 360, 720, 1000))
        SPR[k] = im.resize((int(im.width * 1.32), int(im.height * 1.32)), Image.LANCZOS)
    return SPR[k]
def fala_em(t):
    for p in PLANO:
        if p[2] - 0.25 <= t <= p[3] + 0.25: return p
    prev = [p for p in PLANO if p[2] <= t]
    return prev[-1] if prev else PLANO[0]
def boca(t, p):
    if not (p[2] <= t <= p[3]): return "closed"
    return ("mid", "open", "mid", "closed")[int((t - p[2]) * 11) % 4]
def personagens(fr, t, dy=0):
    p = fala_em(t); m = boca(t, p)
    mb, mm = (m, "closed") if p[1] == "B" else ("closed", m)
    sp = sprite(p[5], mb, mm); z = punch(t, p[2], 0.22, 0.03)
    if z != 1.0: sp = sp.resize((int(sp.width * z), int(sp.height * z)), Image.BILINEAR)
    x = int(W / 2 - sp.width / 2 + 10); y = int(1078 - (sp.height - 845) / 2) + dy
    sh = sp.getchannel("A").point(lambda a: int(a * 0.5)).filter(ImageFilter.GaussianBlur(12))
    fr.paste((0, 0, 0), (x + 14, y + 16), sh); fr.alpha_composite(sp, (x, y))

FOTO = Image.open(f"{WK}/obras/foto_fm.png").convert("RGB") if os.path.exists(f"{WK}/obras/foto_fm.png") else None

# ---------- carta ----------
CARTA = Image.open(f"{WK}/cards/fight_mar90.png").convert("RGBA")
ART = Image.open(f"{WK}/cards/fight_art.jpg").convert("RGB")
CRED_BOX = (130, 982, 415, 1012)     # «Frank Miller & Klaus Janson» na carta (px da carta 744×1040)
def carta_em(fr, cx, cy, wpx, rot=0.0, glow=0.0):
    c = CARTA.resize((int(wpx), int(wpx * 1040 / 744)), Image.LANCZOS)
    if rot: c = c.rotate(rot, Image.BICUBIC, expand=True)
    sh = c.getchannel("A").point(lambda a: int(a * 0.7)).filter(ImageFilter.GaussianBlur(22))
    x, y = int(cx - c.width / 2), int(cy - c.height / 2)
    if glow:
        g = c.getchannel("A").filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(26)).point(lambda a: int(a * glow))
        fr.paste(AMARELO, (x, y), g)
    fr.paste((0, 0, 0), (x + 16, y + 22), sh); fr.alpha_composite(c, (x, y))
def fundo_carta(t, t0):
    u = (t - t0) / 15.0
    s = recorte(ART, ART.width / 2, ART.height / 2, ART.width * 0.55 / (1 + 0.08 * u))
    return ImageEnhance.Brightness(s.filter(ImageFilter.GaussianBlur(9))).enhance(0.40)

def cena_carta(fr, t):
    """35–43 s: carta gigante; 39,4–42,8 zoom no crédito Frank Miller & Klaus Janson"""
    t0 = EV["carta"]; dt = t - t0
    if t < EV["credito"]:
        z = 1.35 - 0.35 * ease(dt / 0.45); wpx = 560 * z * (1 + 0.04 * eio((t - t0) / 4.4))
        carta_em(fr, W / 2, 740, wpx, rot=4 * (1 - ease(dt / 0.45)), glow=0.6 * (1 - ease(dt / 0.8)))
        return 1.0
    # zoom no crédito: câmara vai da carta inteira até a linha do crédito ocupar ~90 % da largura
    u = eio((t - EV["credito"]) / 1.1); v = eio((t - EV["credito_fim"] + 0.5) / 0.5)
    k = u * (1 - v)
    wpx0 = 560 * 1.04; wpx1 = W * 0.80 / ((CRED_BOX[2] - CRED_BOX[0]) / 744)
    wpx = wpx0 + (wpx1 - wpx0) * k
    s = wpx / 744; ccx, ccy = (CRED_BOX[0] + CRED_BOX[2]) / 2, (CRED_BOX[1] + CRED_BOX[3]) / 2
    # ponto do crédito: de onde está (carta centrada em 720) até ao centro (540, 760)
    px0 = W / 2 + (ccx - 372) * (wpx0 / 744); py0 = 740 + (ccy - 520) * (wpx0 / 744)
    px = px0 + (W / 2 - px0) * k; py = py0 + (760 - py0) * k
    cx = px - (ccx - 372) * s; cy = py - (ccy - 520) * s
    if k > 0.02:
        c = CARTA.resize((int(wpx), int(wpx * 1040 / 744)), Image.BICUBIC)
        fr.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
        if k > 0.95:                                            # sublinhado do crédito
            d = ImageDraw.Draw(fr); a = ease((t - EV["credito"] - 1.1) / 0.4)
            x0 = W / 2 - W * 0.40; d.rectangle((x0, 760 + 58, x0 + W * 0.80 * a, 760 + 67), fill=AMARELO)
    else:
        carta_em(fr, W / 2, 740, wpx0)
    return 1 - k        # visibilidade das personagens

# combate: duas criaturas genéricas (sem nome de carta) chocam e caem
def ficha(nome, cor):
    im = Image.new("RGBA", (330, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 329, 419), 24, fill=(18, 18, 20), outline=cor, width=10)
    d.rounded_rectangle((26, 70, 303, 300), 12, fill=tuple(int(c * 0.35) for c in cor))
    d.text((165, 185), "?", font=BF(170), fill=tuple(int(c * 0.8) for c in cor), anchor="mm")
    d.text((165, 38), "CRIATURA", font=GB(30), fill=BRANCO, anchor="mm")
    d.text((165, 358), nome, font=BF(52), fill=cor, anchor="mm")
    return im
FA, FB = [f.resize((280, 356), Image.LANCZOS) for f in (ficha("BLOQUEADA", (220, 60, 50)), ficha("BLOQUEADORA", (240, 236, 220)))]
def cena_combate(fr, t):
    t0 = EV["combate"]; tc = EV["choque"]
    carta_em(fr, W / 2, 520, 280 * punch(t, tc, 0.3, 0.12), glow=0.9 if t >= tc else 0.0)
    for i, f in enumerate((FA, FB)):
        s = -1 if i == 0 else 1
        if t < tc:
            u = ease((t - t0) / 0.6); x = W / 2 + s * (700 - 540 * u) - f.width / 2; y = 700; r = 0
            if t > tc - 0.35: x -= s * 60 * math.sin(math.pi * (t - tc + 0.35) / 0.35)
        else:
            g = t - tc; x = W / 2 + s * 160 - f.width / 2 + s * 120 * g; y = 700 + 2200 * g * g - 300 * g; r = -s * 70 * g
        im = f.rotate(r, Image.BICUBIC, expand=True) if r else f
        if t >= tc:
            a = max(0.0, 1 - (t - tc) / 1.4); im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        fr.alpha_composite(im, (int(x), int(y)))
    if tc <= t < tc + 0.12:
        ov = Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - (t - tc) / 0.12)))); fr.alpha_composite(ov)

# ---------- scanner + logo ----------
SCAN = [Image.open(f).convert("RGB") for f in sorted(glob.glob(f"{WK}/scan/*.png"))]
FECHO = sorted(glob.glob(f"{WK}/fecho/*.png"))
def scanner(t):
    dt = t - EV["scan"]; x = min(len(SCAN) - 1.0, dt * FPS * 0.35); i = int(x); a = x - i
    im = SCAN[i] if a < 0.01 or i + 1 >= len(SCAN) else Image.blend(SCAN[i], SCAN[i + 1], a)
    z = 1 + 0.05 * eio(dt / 6.0); w, h = int(W * z), int(H * z); im = im.resize((w, h), Image.LANCZOS)
    fr = Image.new("RGBA", (W, H), FUNDO_APP + (255,)); fr.paste(im, (int(540 - 540 * z), int(1000 - 900 * z)))
    d = ImageDraw.Draw(fr); d.rectangle((0, 1600, W, H), fill=FUNDO_APP); d.rectangle((0, 0, W, 150), fill=FUNDO_APP)
    fr = Image.blend(fr, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.18)                    # tom baixo
    if dt < 0.4: fr = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), fr, dt / 0.4)
    p = [q for q in PLANO if q[0] == "M5"][0]
    if t >= p[2] - 0.25: caixa_fala(fr, p[4], y=232)
    d = ImageDraw.Draw(fr); d.text((W / 2, 1735), "BINDER Vision", font=GB(44), fill=(60, 220, 120), anchor="mm")
    return fr

# ---------- quadro ----------
SEQ = [("dkr", 0.0, "dd"), ("dd", 3.0, "dkr"), ("dkr", 10.0, "y1"), ("y1", 14.2, "sin"), ("sin", 18.0, "s300"),
       ("s300", 27.0, "ronin"), ("ronin", 31.6, "elektra"), ("elektra", 33.3, "carta")]
def segmento(t):
    keys = {"dd": "dd", "dkr": "dkr", "y1": "y1", "sin": "sin", "s300": "s300", "ronin": "ronin", "elektra": "elektra"}
    starts = [(0.0, "dkr"), (EV["dd"], "dd"), (EV["dkr"], "dkr"), (EV["y1"], "y1"), (EV["sin"], "sin"), (EV["s300"], "s300"),
              (EV["ronin"], "ronin"), (EV["elektra"], "elektra"), (EV["carta"], None)]
    for i in range(len(starts) - 1):
        if starts[i][0] <= t < starts[i + 1][0]: return starts[i][1], starts[i][0], starts[i + 1][0]
    return None, EV["carta"], EV["scan"]

def quadro(t):
    if t >= EV["logo"]:
        k = min(len(FECHO) - 1, 45 + int((t - EV["logo"]) * FPS)); return Image.open(FECHO[k]).convert("RGB")
    if t >= EV["scan"]: return scanner(t).convert("RGB")
    k, t0, t1 = segmento(t); vis = 1.0
    if k:
        fr = fundo_obra(k, t, t0, t1, cinza=(k == "sin")).convert("RGBA")
    else:
        fr = fundo_carta(t, EV["carta"]).convert("RGBA")
    fr.alpha_composite(VIG)
    if k == "sin":                                              # «uma cor de violência»: só o vermelho volta
        img, real = obra(k)
        if real:
            s = fundo_obra(k, t, t0, t1); a = np.asarray(s).astype(np.int16)
            red = ((a[..., 0] - np.maximum(a[..., 1], a[..., 2])) > 40).astype(np.uint8) * 255
            m = Image.fromarray(red).filter(ImageFilter.GaussianBlur(2)); fr.paste(s, (0, 0), m)
    if k:
        if t >= EV["dd"]: titulo_obra(fr, k, t, t0)
    elif t < EV["combate"]:
        vis = cena_carta(fr, t)
    else:
        cena_combate(fr, t)
    if t < EV["dd"]:                                            # abertura: nome e datas (um texto por vez)
        a = ease(t / 0.5) * (1 - ease((t - EV["dd"] + 0.3) / 0.3))
        if FOTO is not None:                                  # foto enviada pelo fundador (09/12 02:21), círculo P&B
            rr = int(230 * (1 + 0.04 * eio(t / EV["dd"]))); ph = FOTO.resize((2 * rr, 2 * rr), Image.LANCZOS)
            m = Image.new("L", ph.size, 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * rr - 1, 2 * rr - 1), fill=int(255 * a))
            ImageDraw.Draw(fr).ellipse((W / 2 - rr - 6, 560 - rr - 6, W / 2 + rr + 6, 560 + rr + 6), fill=(255, 255, 255, int(220 * a)))
            fr.paste(ph, (int(W / 2 - rr), 560 - rr), m)
        d = ImageDraw.Draw(fr); ty = 880 if FOTO is not None else 640
        d.text((W / 2, ty), "FRANK MILLER", font=BF(150 * punch(t, 0.0, 0.35, 0.06)), fill=BRANCO + (int(255 * a),), anchor="mm", stroke_width=10, stroke_fill=(0, 0, 0))
        d.text((W / 2, ty + 125), "1957 – 2026", font=GB(64), fill=AMARELO + (int(255 * a),), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    if vis > 0.01:
        if vis < 1:
            tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0)); personagens(tmp, t, int(300 * (1 - vis)))
            tmp.putalpha(tmp.getchannel("A").point(lambda v: int(v * vis))); fr.alpha_composite(tmp)
        else:
            personagens(fr, t)
    bug(fr)
    p = fala_em(t)
    if p[0] != "M5" and p[2] - 0.25 <= t <= p[3] + 0.6: caixa_fala(fr, p[4], y=262, size=50 if len(p[4]) < 48 else 44)
    sh = 0
    if EV["choque"] <= t < EV["choque"] + 0.2: sh = 14 * math.sin((t - EV["choque"]) * 90) * (1 - (t - EV["choque"]) / 0.2)
    out = fr.convert("RGB")
    if sh: out = Image.fromarray(np.roll(np.asarray(out), int(sh), axis=1))
    return out

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        for a in sys.argv[2:]:
            quadro(float(a)).save(f"{WK}/prev_{float(a):05.2f}.png"); print("ok", a)
    elif sys.argv[1] == "video":
        out = sys.argv[2]; n = int(round(TOTAL * FPS))
        a0, a1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(a0, min(a1, n)):
            pr.stdin.write(quadro(i / FPS).tobytes())
            if i % 150 == 0: print(f"{i}/{n}", flush=True)
        pr.stdin.close(); pr.wait(); print("ok", out, n / FPS)
