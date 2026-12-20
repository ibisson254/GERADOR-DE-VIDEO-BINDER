"""Conde de Manaforte · Episódio 007 · O Tribunal Estético (Gabriel Angelfire, Legends 1994, nº 226, arte de Daniel Gelon)
Copiado de montar_ep006.py (mesma abertura de objeto, mistura com o fundo 26 dB abaixo da voz, fecho); trocados caminhos,
KEY, coordenadas, cenas e carimbos. Novo: pergunta «Um anjo de guerra… sentado?» no papel do quadro 0 e painel das quatro
escolhas da habilidade (Oracle). Roteiro de origem: ChatGPT (19/12/2026), revisto pela SHOWRUNNER §4.3 (ficha).
Imagens: art.jpg (art_crop 582x467) e card.png (745x1040), Scryfall leg/226 (mesma ilustração em chr/76 e me3/148).
PRÉVIA: sem conde/ep007/audio/narracao.wav e words_novo.json, usa words_previa.json (tempos estimados,
ep007/tempos_previa.py), voz muda e marca "PRÉVIA" no ecrã. Não é episódio pronto.
Uso: python3 montar_ep007.py [saida.mp4] [--preview t1,t2,...] [--audio-only]
"""
import sys, json, math, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

BASE = os.path.dirname(os.path.abspath(__file__))           # .../conde
KIT = os.path.dirname(BASE)                                 # raiz do repositório
EP = f"{BASE}/ep007"
PREVIA = not (os.path.exists(f"{EP}/audio/words_novo.json") and os.path.exists(f"{EP}/audio/narracao.wav"))
WORDS = f"{EP}/audio/" + ("words_previa.json" if PREVIA else "words_novo.json")
W, H, FPS = 1080, 1920, 30
DUR = round(json.load(open(WORDS))[-1][2] + 1.3, 1)   # episódio sem o fecho
OUT_LEN = 3.87                    # fecho do scanner (duração do outro_binder_916.mp4)
TOTAL = DUR + OUT_LEN
INK = (17, 17, 17)
PAPER = (244, 240, 230)
GREY = (119, 115, 108)
BORDO = (118, 47, 50)

STAGE_Y = 352                     # topo do palco
STAGE_H = round(1080 * 467 / 582) # 867: arte inteira em largura total (582x467 -> 1080x867)
CAP_Y = 1372                      # centro da legenda (acima da UI do Instagram)

def font(name, size, var=None):
    path = {
        "lora": "/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf",
        "lorai": "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf",
        "intb": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
        "intsb": "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
        "intm": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    }[name]
    f = ImageFont.truetype(path, size)
    if var:
        f.set_variation_by_name(var)
    return f

F_TITLE = font("lora", 62, "Bold")
F_SUB = font("lorai", 30, "Italic")
F_CAP = font("lora", 58, "Bold")
F_CRED = font("lora", 22, "Regular")
F_LABEL = font("lorai", 36, "SemiBold Italic")
F_QUOTE = font("lorai", 34, "SemiBold Italic")
F_STAMP = font("lora", 40, "Bold")
F_END = font("lora", 44, "Bold")
F_END2 = font("lorai", 32, "Italic")
F_ASK = font("lora", 40, "Bold")
F_ASK2 = font("lora", 34, "Bold")

# ------------------------------------------------------------------ assets
ART = {"f": Image.open(f"{EP}/art.jpg").convert("RGB")}            # 582x467
AW, AH = ART["f"].size
CARD = {"f": Image.open(f"{EP}/card.png").convert("RGBA")}         # 745x1040
medal = Image.open(f"{BASE}/assets/medalhao.png").convert("RGBA")
_mm = Image.new("L", medal.size, 0)
ImageDraw.Draw(_mm).ellipse([4, 2, medal.width - 5, medal.height - 3], fill=255)
medal.putalpha(_mm.filter(ImageFilter.GaussianBlur(1.5)))
expr = {k: Image.open(f"{BASE}/assets/{k}.png").convert("RGB")
        for k in ("neutro", "desconfiado", "indignado", "admirado")}
words = json.load(open(WORDS))
LOGO = Image.open(f"{KIT}/manaburn/logo/logo_mark.png").convert("RGBA")
SCAN = [Image.open(f"{KIT}/comum/outro/scan/{i:03d}.jpg").convert("RGB") for i in range(45)]
OUTRO_MP4 = f"{KIT}/comum/outro/outro_binder_916.mp4"

def paper_bg():
    bg = Image.new("RGB", (W, H), PAPER)
    n = Image.effect_noise((W // 2, H // 2), 18).resize((W, H), Image.BICUBIC)
    n = n.point(lambda v: 128 + (v - 128) * 0.35)
    bg = ImageChops.multiply(bg, Image.merge("RGB", (n, n, n)).point(lambda v: min(255, v + 120)))
    d = ImageDraw.Draw(bg)
    d.line([(60, 168), (W - 60, 168)], fill=INK, width=3)
    d.line([(60, 176), (W - 60, 176)], fill=INK, width=1)
    d.text((W // 2, 228), "O TRIBUNAL ESTÉTICO", font=F_TITLE, fill=INK, anchor="mm")
    d.text((W // 2, 292), "pareceres do Conde de Manaforte  ·  processo nº 007", font=F_SUB, fill=GREY, anchor="mm")
    d.line([(60, 330), (W - 60, 330)], fill=INK, width=1)
    return bg

BG = paper_bg()

def paper_plain():
    bg = Image.new("RGB", (W, H), PAPER)
    n = Image.effect_noise((W // 2, H // 2), 18).resize((W, H), Image.BICUBIC)
    n = n.point(lambda v: 128 + (v - 128) * 0.35)
    return ImageChops.multiply(bg, Image.merge("RGB", (n, n, n)).point(lambda v: min(255, v + 120)))

BG_NOHEAD = paper_plain()

def oval_inset(img, w, h, border=6):
    im = img.resize((w, int(img.height * w / img.width)), Image.LANCZOS)
    top = max(0, (im.height - h) // 3)
    im = im.crop((0, top, w, top + h))
    out = Image.new("RGBA", (w + 2 * border + 12, h + 2 * border + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    d.ellipse([0, 0, out.width - 1, out.height - 1], fill=PAPER + (255,), outline=INK + (255,), width=4)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).ellipse([0, 0, w - 1, h - 1], fill=255)
    out.paste(im, (border + 6, border + 6), m)
    d.ellipse([border + 4, border + 4, border + w + 8, border + h + 8], outline=INK + (255,), width=3)
    return out

INSETS = {k: oval_inset(v, 236, 268) for k, v in expr.items()}

def stamp(text, w=360, h=150, rot=-8, color=BORDO):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], radius=14, outline=color + (255,), width=7)
    d.rounded_rectangle([16, 16, w - 17, h - 17], radius=8, outline=color + (255,), width=2)
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        y = h / 2 + (i - (len(lines) - 1) / 2) * 46
        d.text((w / 2, y), ln, font=F_STAMP, fill=color + (255,), anchor="mm")
    n = Image.effect_noise((w, h), 50).point(lambda v: 255 if v > 45 else 0)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), n))
    back = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(back).rounded_rectangle([4, 4, w - 5, h - 5], radius=14, fill=PAPER + (235,))
    back.alpha_composite(im)
    return back.rotate(rot, expand=True, resample=Image.BICUBIC)

ST_REU = stamp("RÉU · 1994", 340, 110, -84)     # na margem esquerda da carta, sem a cobrir
ST_REU0 = stamp("RÉU · 1994", 380, 120, -6)     # abertura de objeto: no papel, sob a obra
ST_NOTAVEL = stamp("OBRA NOTÁVEL", 400, 110, 84) # na margem direita da carta, sem a cobrir
ST_PARECER = stamp("PARECER\nEMITIDO", 380, 180, -9)

# ------------------------------------------------------------------ util
def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def prog(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)

def lerp(a, b, k):
    return a + (b - a) * k

def wt(word, n=1):
    """Início da n-ésima ocorrência de uma palavra na narração."""
    c = 0
    for w in words:
        if w[0] == word:
            c += 1
            if c == n:
                return w[1]
    raise KeyError(word)

def art_view(face, cx, cy, z):
    """Arte enquadrada: z=1 mostra a arte inteira na largura do ecrã (sem corte lateral)."""
    vw = AW / z
    vh = vw * STAGE_H / W
    x0 = min(max(cx - vw / 2, 0), AW - vw)
    y0 = min(max(cy - vh / 2, 0), max(0, AH - vh))
    if vh > AH:
        y0 = (AH - vh) / 2
    box = (x0, y0, x0 + vw, y0 + vh)
    return ART[face].transform((W, STAGE_H), Image.EXTENT, box, Image.BICUBIC), box

def to_stage(box, ax, ay):
    x0, y0, x1, y1 = box
    return ((ax - x0) / (x1 - x0) * W, STAGE_Y + (ay - y0) / (y1 - y0) * STAGE_H)

def ink_ellipse(d, c, rx, ry, k, rot=-0.3):
    if k <= 0:
        return
    n = max(2, int(80 * k))
    pts = []
    for i in range(n + 1):
        a = rot + 2.15 * math.pi * k * i / n
        wob = 1 + 0.03 * math.sin(a * 3)
        pts.append((c[0] + rx * wob * math.cos(a), c[1] + ry * wob * math.sin(a)))
    d.line(pts, fill=INK, width=13, joint="curve")
    d.line(pts, fill=PAPER, width=6, joint="curve")

def ink_path(d, pts, k, head=True):
    """Seta de tinta ao longo de uma polilinha (revelada por k)."""
    if k <= 0:
        return
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    L = sum(seg) * k
    out = [pts[0]]
    for i, s in enumerate(seg):
        if L >= s:
            out.append(pts[i + 1]); L -= s
        else:
            f = L / s
            out.append((lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)))
            break
    d.line(out, fill=INK, width=13, joint="curve")
    d.line(out, fill=PAPER, width=6, joint="curve")
    if head and k > 0.95:
        p, q0 = out[-1], out[-2]
        ang = math.atan2(p[1] - q0[1], p[0] - q0[0])
        for s in (-1, 1):
            q = (p[0] - 38 * math.cos(ang + s * 0.45), p[1] - 38 * math.sin(ang + s * 0.45))
            d.line([p, q], fill=INK, width=13)
            d.line([p, q], fill=PAPER, width=6)

def label(d, xy, text, anchor="mm"):
    x, y = xy
    bb = d.textbbox((x, y), text, font=F_LABEL, anchor=anchor)
    d.rounded_rectangle([bb[0] - 14, bb[1] - 8, bb[2] + 14, bb[3] + 8], radius=6, fill=PAPER, outline=INK, width=3)
    d.text((x, y), text, font=F_LABEL, fill=INK, anchor=anchor)

def paste_center(frame, im, cx, cy, alpha=1.0, scale=1.0):
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: int(v * alpha))
        im = im.copy(); im.putalpha(a)
    frame.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

def stamp_in(frame, st, cx, cy, t, t0):
    if t < t0:
        return
    k = prog(t, t0, t0 + 0.18)
    paste_center(frame, st, cx, cy, alpha=k, scale=lerp(1.6, 1.0, k))

def magnifier(frame, region_fn, center, radius, mag, k):
    if k <= 0:
        return
    r = int(radius * (0.6 + 0.4 * k))
    cx, cy = center
    region = region_fn(cx, cy, r, mag)
    m = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    frame.paste(region.resize((2 * r, 2 * r), Image.LANCZOS).filter(ImageFilter.UnsharpMask(3, 120, 2)), (int(cx - r), int(cy - r)), m)
    d = ImageDraw.Draw(frame)
    d.ellipse([cx - r - 9, cy - r - 9, cx + r + 9, cy + r + 9], outline=INK, width=18)
    d.ellipse([cx - r - 3, cy - r - 3, cx + r + 3, cy + r + 3], outline=PAPER, width=5)
    ang = math.radians(48)
    h0 = (cx + (r + 14) * math.cos(ang), cy + (r + 14) * math.sin(ang))
    h1 = (cx + (r + 95) * math.cos(ang), cy + (r + 95) * math.sin(ang))
    d.line([h0, h1], fill=INK, width=40)
    d.line([h0, h1], fill=GREY, width=22)

def card_full(frame, face="f", alpha=1.0, highlight=None, hk=0.0, sx=1.0):
    """Carta inteira, rodapé visível. sx<1 encolhe na horizontal (flip 2D)."""
    c = CARD[face]
    ch = STAGE_H - 10
    cw = int(c.width * ch / c.height)
    im = c.resize((cw, ch), Image.LANCZOS)
    if highlight and hk > 0:
        d = ImageDraw.Draw(im)
        s = ch / c.height
        for (a, b, e, g) in highlight:
            d.rectangle([a * s, b * s, e * s, g * s], outline=PAPER + (255,), width=5)
            d.rectangle([a * s - 5, b * s - 5, e * s + 5, g * s + 5], outline=BORDO + (255,), width=5)
    if sx < 1.0:
        im = im.resize((max(2, int(cw * sx)), ch), Image.LANCZOS)
    if alpha < 1:
        a = im.getchannel("A").point(lambda v: int(v * alpha)); im.putalpha(a)
    frame.paste(im, ((W - im.width) // 2, STAGE_Y + 5), im)

def credit(d, dy=0):
    for i, ln in enumerate([
            "Na tela: Gabriel Angelfire (Legends, 1994), nº 226.",
            "Arte: Daniel Gelon.  © Wizards of the Coast.",
            "Conteúdo de fã não oficial, sem aprovação ou endosso da Wizards."]):
        d.text((W // 2, STAGE_Y + STAGE_H + 24 + i * 29 + dy), ln, font=F_CRED, fill=GREY, anchor="mm")

# ------------------------------------------------------------------ legendas
KEY = {"Angelfire.", "sentada,", "contemplativa.", "guerra...", "cerimônia?", "voar,", "iniciativa,", "atropelar", "3.", "Sete", "quatro", "sentar.", "notável.", "esperar.", "não.", "réu"}

def chunks():
    out, cur = [], []
    for w in words:
        cur.append(w)
        if w[0][-1] in ".:?" or (w[0][-1] == "," and len(cur) >= 2) or len(cur) >= 4:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out

CHUNKS = chunks()

def caption(d, t):
    for i, ch in enumerate(CHUNKS):
        nxt = CHUNKS[i + 1][0][1] - 0.05 if i + 1 < len(CHUNKS) else 1e9
        if ch[0][1] - 0.05 <= t <= min(ch[-1][2] + 0.25, nxt):
            parts = [(w[0], w) for w in ch]
            total = sum(d.textlength(p + " ", font=F_CAP) for p, _ in parts) - d.textlength(" ", font=F_CAP)
            lines = [parts[:len(parts) // 2], parts[len(parts) // 2:]] if total > W - 120 else [parts]
            for li, ln in enumerate(lines):
                lw = sum(d.textlength(p + " ", font=F_CAP) for p, _ in ln) - d.textlength(" ", font=F_CAP)
                x = (W - lw) / 2
                y = CAP_Y + (li - (len(lines) - 1) / 2) * 72
                for p, w in ln:
                    col = BORDO if w[0] in KEY else INK
                    if t < w[1] - 0.04:
                        col = (190, 184, 172)
                    d.text((x, y), p, font=F_CAP, fill=col, anchor="lm")
                    x += d.textlength(p + " ", font=F_CAP)
            return

# ------------------------------------------------------------------ coordenadas (art_crop 582x467 e card 745x1040, medidas na grelha)
FACE = (290, 128)                     # rosto (olhos e boca)
LEGS = (300, 385)                     # pernas cruzadas: a pose sentada
WING_L = (110, 150)                   # asa esquerda
WING_R = (480, 140)                   # asa direita
SWORD = [(82, 432), (220, 300), (362, 146)]     # espada, da ponta ao punho
HL_NAME = [(52, 38, 345, 88)]         # nome no topo da carta
HL_COST = [(485, 36, 692, 88)]        # custo {3}{W}{W}{G}{G}
HL_TEXT = [(88, 668, 660, 822)]       # caixa de texto (habilidade)
HL_ART = [(70, 92, 680, 560)]         # a ilustração impressa na carta
HL_LEGS = [(250, 400, 560, 520)]      # pernas cruzadas, na carta
INSET_XY = (140, STAGE_Y + 600)       # inserto na areia à esquerda, sob a asa (longe do rosto, das pernas e da assinatura «Gelon»)

# tempos (ancorados na narração)
T_REC = wt("O") - 0.1                     # a obra recua para o Tribunal (abertura de objeto)
T_CARD1 = T_REC + 0.3                     # entra a carta
T_REU = wt("1994.")
T_NOME = wt("Gabriel") - 0.05
T_OBS = wt("Observem:") - 0.15            # arte inteira
T_ASAS = wt("asas") - 0.05
T_ESPADA = wt("espada") - 0.05
T_FIG = wt("figura") - 0.05
T_SENT = wt("sentada,") - 0.05
T_SOLENE = wt("Há") - 0.1
T_MAS = wt("Mas,") - 0.1                  # a insolência
T_ANJO = wt("anjo") - 0.05
T_GUERRA = wt("guerra...") - 0.05
T_SOLID = wt("solenidade") - 0.05
T_CADA = wt("cada", 1) - 0.05
T_ALGUEM = wt("alguém") - 0.05
T_HAB = wt("Sua") - 0.15                  # facto: o texto da carta
T_K = [wt("voar,"), wt("iniciativa,"), wt("atropelar"), wt("rampage")]
T_SETE = wt("Sete") - 0.1                 # a ferroada
T_QUATRO = wt("quatro") - 0.05
T_CAV = wt("cavalheiro") - 0.1
T_PARECER = wt("Parecer:") - 0.15
T_NOTAVEL = wt("notável.")
T_BAT = wt("batalha") - 0.1
T_POSE = wt("pose,") - 0.1
T_QUAL = wt("Qual") - 0.1
T_EMITIDO = wt("Tribunal", 2) - 0.05
# âncoras da música (mesmos nomes do Ep. 006)
T_RESTO, T_ROSE, T_FLAV = T_MAS, T_HAB, T_SETE

def scene_art(frame, face, cx=None, cy=None, z=1.0, y=STAGE_Y, frame_box=True):
    im, box = art_view(face, AW / 2 if cx is None else cx, AH / 2 if cy is None else cy, z)
    frame.paste(im, (0, int(y)))
    if frame_box:
        ImageDraw.Draw(frame).rectangle([0, int(y), W - 1, int(y) + STAGE_H - 1], outline=INK, width=4)
    return box

def lupa(f, face, box, center_art, mag, k, radius=230, offset=(0, 0), at=None):
    lc = to_stage(box, *center_art)
    src_im = ART[face]
    pos = at or (lc[0] + offset[0], lc[1] + offset[1])

    def region(cx, cy, r, m):
        ax, ay = center_art
        half = r / m * (box[2] - box[0]) / W
        return src_im.transform((2 * r, 2 * r), Image.EXTENT, (ax - half, ay - half, ax + half, ay + half), Image.BICUBIC)

    magnifier(f, region, pos, radius, mag, k)
    return lc

F_PANEL = font("lorai", 44, "SemiBold Italic")
F_PANEL_B = font("lora", 46, "Bold")
F_PANEL_K = font("lora", 64, "Bold")
F_SMALL = font("lora", 26, "Regular")
F_HOOK = font("lorai", 50, "SemiBold Italic")

def panel_frame(f):
    """Painel de papel no lugar do palco (a ilustração não recebe texto por cima)."""
    d = ImageDraw.Draw(f)
    d.rectangle([40, STAGE_Y, W - 41, STAGE_Y + STAGE_H - 1], fill=PAPER, outline=INK, width=4)
    d.rectangle([56, STAGE_Y + 16, W - 57, STAGE_Y + STAGE_H - 17], outline=INK, width=1)
    return d

def habilidade(f, t):
    """O facto: as quatro escolhas do texto Oracle, uma por palavra."""
    d = panel_frame(f)
    d.text((W / 2, STAGE_Y + 92), "TEXTO DA CARTA  ·  ORACLE (SCRYFALL)", font=F_SMALL, fill=GREY, anchor="mm")
    kc = 1.0
    d.text((W / 2, STAGE_Y + 168), "A cada manutenção, escolha:", font=F_PANEL, fill=tuple(int(lerp(244, v, kc)) for v in INK), anchor="mm")
    d.line([(200, STAGE_Y + 222), (W - 200, STAGE_Y + 222)], fill=INK, width=2)
    for i, (t0, txt) in enumerate(zip(T_K, ["VOAR", "INICIATIVA", "ATROPELAR", "RAMPAGE 3"])):
        k = prog(t, t0 - 0.05, t0 + 0.2)
        if k <= 0:
            continue
        y = STAGE_Y + 300 + i * 118
        col = tuple(int(lerp(244, v, k)) for v in BORDO)
        d.text((W / 2 + (1 - k) * 40, y), txt, font=F_PANEL_K, fill=col, anchor="mm")
    d.text((W / 2, STAGE_Y + STAGE_H - 92), "ganha a escolhida até a próxima manutenção", font=F_SMALL, fill=GREY, anchor="mm")
    d.text((W / 2, STAGE_Y + STAGE_H - 58), "(no Legends: «flying, first strike, trample, or rampage: 3»)", font=F_SMALL, fill=GREY, anchor="mm")

OPEN_Y = 150                          # abertura de objeto: a obra um pouco acima do palco, sem cabeçalho

def render_frame(t):
    if t < T_CARD1:                                          # 0 · abertura de objeto: obra inteira, lupa nas pernas, RÉU + pergunta
        k = prog(t, T_REC, T_REC + 0.3)
        f = Image.blend(BG_NOHEAD, BG, k) if k > 0 else BG_NOHEAD.copy()
        y = lerp(OPEN_Y, STAGE_Y, k)
        box = scene_art(f, "f", y=y)
        off = (0, y - STAGE_Y)
        lupa(f, "f", box, LEGS, 1.6, 1.0 - k, radius=165, offset=(0, off[1] - 95))
        if k < 1:
            dd = ImageDraw.Draw(f)
            a = 1 - k
            cor = tuple(int(lerp(244, v, a)) for v in INK)
            dd.text((760, OPEN_Y + STAGE_H + 150), "Um anjo de guerra…", font=F_HOOK, fill=cor, anchor="mm")
            dd.text((760, OPEN_Y + STAGE_H + 216), "sentado?", font=F_HOOK, fill=cor, anchor="mm")
            paste_center(f, ST_REU0, 225, OPEN_Y + STAGE_H + 183, alpha=a, scale=lerp(1.2, 1.0, prog(t, 0.0, 0.18)))
        credit(ImageDraw.Draw(f), dy=y - STAGE_Y)
    else:
        f = BG.copy()
        d = ImageDraw.Draw(f)
    if t < T_CARD1:
        pass
    elif t < T_OBS:                                          # 1 · carta inteira + carimbo na margem
        card_full(f, highlight=HL_NAME, hk=prog(t, T_NOME - 0.1, T_NOME + 0.15))
        stamp_in(f, ST_REU, 116, STAGE_Y + STAGE_H / 2, t, T_REU)
        credit(ImageDraw.Draw(f))
    elif t < T_MAS:                                          # 2 · composição: asas, espada, figura sentada
        box = scene_art(f, "f")
        d = ImageDraw.Draw(f)
        if t < T_ESPADA:
            kk = prog(t, T_ASAS, T_ASAS + 0.5)
            ink_ellipse(d, to_stage(box, *WING_L), 190, 250, kk, rot=2.9)
            ink_ellipse(d, to_stage(box, *WING_R), 190, 250, kk, rot=0.2)
        elif t < T_FIG:
            ink_path(d, [to_stage(box, *p) for p in SWORD], prog(t, T_ESPADA, T_ESPADA + 0.7))
        elif t < T_SOLENE:
            if t >= T_SENT:
                ink_ellipse(d, to_stage(box, *LEGS), 360, 120, prog(t, T_SENT, T_SENT + 0.5), rot=2.9)
            else:
                ink_ellipse(d, to_stage(box, *FACE), 120, 140, prog(t, T_FIG, T_FIG + 0.4), rot=2.9)
        else:
            ink_ellipse(d, to_stage(box, 295, 250), 330, 400, prog(t, T_SOLENE, T_SOLENE + 0.6), rot=2.9)
            if t >= T_SOLID:
                paste_center(f, INSETS["admirado"], *INSET_XY, alpha=prog(t, T_SOLID, T_SOLID + 0.3))
        credit(ImageDraw.Draw(f))
    elif t < T_HAB:                                          # 3 · a insolência: guerra ou cerimónia?
        box = scene_art(f, "f")
        d = ImageDraw.Draw(f)
        if t < T_ALGUEM:
            paste_center(f, INSETS["desconfiado"], *INSET_XY)
            if t >= T_GUERRA:
                ink_path(d, [to_stage(box, *p) for p in SWORD], prog(t, T_GUERRA, T_GUERRA + 0.5))
            elif t >= T_ANJO:
                kk = prog(t, T_ANJO, T_ANJO + 0.4)
                ink_ellipse(d, to_stage(box, *WING_L), 190, 250, kk, rot=2.9)
                ink_ellipse(d, to_stage(box, *WING_R), 190, 250, kk, rot=0.2)
        else:
            paste_center(f, INSETS["desconfiado"], *INSET_XY)
            lupa(f, "f", box, FACE, 1.7, prog(t, T_ALGUEM, T_ALGUEM + 0.35), radius=200)
        credit(d)
    elif t < T_SETE:                                         # 4 · o facto: o texto da carta, depois as quatro escolhas
        if t < T_CADA:
            card_full(f, highlight=HL_TEXT, hk=prog(t, T_HAB + 0.1, T_HAB + 0.4))
        else:
            habilidade(f, t)
        credit(ImageDraw.Draw(f))
    elif t < T_CAV:                                          # 5a · a ferroada: sete manas, quatro possibilidades
        hl = HL_COST if t < T_QUATRO else HL_TEXT
        card_full(f, highlight=hl, hk=prog(t, T_SETE + 0.05, T_SETE + 0.3) if t < T_QUATRO else 1)
        credit(ImageDraw.Draw(f))
    elif t < T_PARECER:                                      # 5b · ... e encontrou tempo para se sentar
        box = scene_art(f, "f")
        d = ImageDraw.Draw(f)
        lupa(f, "f", box, LEGS, 1.7, prog(t, T_CAV, T_CAV + 0.35), radius=200, offset=(0, -120))
        paste_center(f, INSETS["indignado"], *INSET_XY, alpha=prog(t, T_CAV, T_CAV + 0.25))
        credit(d)
    elif t < T_QUAL:                                         # 6 · veredito e carimbo (na margem da carta)
        if t < T_POSE:
            hl, hk = HL_ART, prog(t, T_BAT, T_BAT + 0.2)
        else:
            hl, hk = HL_LEGS, 1
        card_full(f, highlight=hl, hk=hk)
        stamp_in(f, ST_NOTAVEL, W - 116, STAGE_Y + STAGE_H / 2, t, T_NOTAVEL + 0.05)
        credit(ImageDraw.Draw(f))
    else:                                                    # 7 · fecho do Conde
        mh = int(STAGE_H * 0.86)
        mw = int(medal.width * mh / medal.height)
        paste_center(f, medal.resize((mw, mh), Image.LANCZOS), W / 2, STAGE_Y + mh / 2 + 6)
        stamp_in(f, ST_PARECER, W / 2 + 230, STAGE_Y + mh - 60, t, T_EMITIDO)
        if t > T_QUAL + 0.4:
            d.text((W / 2, STAGE_Y + STAGE_H + 16), "Qual réu o Tribunal julga a seguir?", font=F_ASK2, fill=INK, anchor="mm")
            d.text((W / 2, STAGE_Y + STAGE_H + 66), "responda no comentário fixado", font=F_END2, fill=GREY, anchor="mm")

    caption(ImageDraw.Draw(f), t)
    ImageDraw.Draw(f).text((W // 2, 1530), "@binder_vision", font=F_CRED, fill=GREY, anchor="mm")
    if PREVIA:
        ImageDraw.Draw(f).text((W // 2, 118), "PRÉVIA · SEM VOZ · TEMPOS ESTIMADOS", font=F_CRED, fill=BORDO, anchor="mm")
    return f

# ------------------------------------------------------------------ fecho do scanner
def outro_frame(t):
    """Reconstrução do fecho (quadros reais de comum/outro/scan/ + logótipo), como oraculo/episodios/ep02_render.py.
    Só é usada se comum/outro/outro_binder_916.mp4 não existir."""
    BGD, EM, WHITE = (5, 10, 16), (16, 185, 129), (236, 241, 245)
    eio = lambda x: 1 - (1 - min(1, max(0, x))) ** 3
    if t < 1.5:
        return SCAN[min(44, int(t * 30))].copy()
    im = Image.new("RGB", (W, H), BGD); d = ImageDraw.Draw(im, "RGBA")
    v = eio((t - 1.5) / 0.6); size = int(60 + 260 * v)
    lg = LOGO.resize((size, size), Image.LANCZOS).rotate(-140 * (1 - v), resample=Image.BICUBIC)
    im.paste(lg, (int(W / 2 - lg.width / 2), int(760 - lg.height / 2)), lg)
    q = ease((t - 1.9) / 0.3); r = ease((t - 2.1) / 0.3)
    d.text((W / 2, 1000 + (1 - q) * 20), "BINDER Vision", font=font("intb", 92), fill=WHITE + (int(255 * q),), anchor="ma")
    d.text((W / 2, 1130), "Escaneie suas cartas e organize seus decks.", font=font("intm", 38), fill=(190, 200, 210, int(255 * q)), anchor="ma")
    d.text((W / 2, 1250), "Disponível no Google Play · Link na bio", font=font("intsb", 40), fill=EM + (int(255 * r),), anchor="ma")
    if t > 3.4:
        im = Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), min(1, (t - 3.4) / 0.47))
    return im

def frame_at(t):
    return render_frame(t) if t < DUR else outro_frame(t - DUR)

# ------------------------------------------------------------------ áudio
BEAT = 60 / 68                        # grelha medida no tema: 136 BPM (pulso forte a cada 2 tempos), fase 0,03 s
FASE = 0.03
CUT_A = FASE + 25 * BEAT              # 22,09 s (emenda do Ep. 004)
CUT_B = CUT_A - 16 * BEAT             # recuo de 16 pulsos
XF = 0.25
TEMA_DUR = 44.184

def pulso(k):
    """Tempo do pulso k na música já emendada (as emendas caem em pulsos, a numeração continua)."""
    return FASE + k * BEAT

def ancoras():
    """(tempo no vídeo, pulso da música): os pontos fortes da montagem caem num pulso.
    Pulsos escolhidos pelo arredondamento do intervalo, para o andamento ficar perto de 1."""
    ts = [T_REU, T_RESTO, T_ROSE, T_FLAV, T_NOTAVEL + 0.05, T_EMITIDO, DUR]
    k = max(1, math.floor((ts[0] - FASE) / BEAT))      # 1.º pulso o mais perto possível do quadro 0 (a música entra cedo)
    out = [(ts[0], k)]
    for a, b in zip(ts, ts[1:]):
        k += max(1, round((b - a) / BEAT))
        out.append((b, k))
    return out

def voltas():
    """Voltas extra de 16 pulsos necessárias para o tema cobrir a narração e o fecho."""
    precisa = ancoras()[-1][1] + OUT_LEN / BEAT + 1
    n = 0
    while 25 + 16 * n + (TEMA_DUR - CUT_B) / BEAT < precisa:
        n += 1
    return n

def build_music(path):
    """Emenda o tema (com voltas extra se for preciso) e ajusta o andamento entre âncoras, sem mudar a altura."""
    TEMA = f"{BASE}/musica/tema.mp3"
    SR = 48000
    n = voltas()
    # emenda em numpy (o filtro do ffmpeg com várias cópias do mesmo trecho deixava as voltas do meio vazias)
    t = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", TEMA, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                                     capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)
    segs = [(0, CUT_A + XF / 2)] + [(CUT_B - XF / 2, CUT_A + XF / 2)] * n + [(CUT_B - XF / 2, None)]
    xf = int(XF * SR)
    rampa = np.linspace(0, 1, xf, dtype=np.float32)[:, None]   # float32: um float64 aqui estragava o áudio inteiro
    x = None
    for a_, b_ in segs:
        seg = t[int(a_ * SR):(int(b_ * SR) if b_ else len(t))].copy()
        if x is None:
            x = seg
        else:
            x = np.concatenate([x[:-xf], x[-xf:] * (1 - rampa) + seg[:xf] * rampa, seg[xf:]])
    x = x.astype(np.float32)
    print(f"tema: {n} volta(s) extra, {len(x) / SR:.2f} s")
    an = ancoras()
    entrada = an[0][0] - pulso(an[0][1])           # a música entra atrasada para o 1.º pulso cair no carimbo
    out = [np.zeros((int(entrada * SR), 2), np.float32), x[:int(pulso(an[0][1]) * SR)]]
    fade = int(0.012 * SR)
    for (t0, k0), (t1, k1) in zip(an, an[1:]):
        m0, m1 = pulso(k0), pulso(k1)
        r = (m1 - m0) / (t1 - t0)
        seg = x[int(m0 * SR):int(m1 * SR) + SR // 2]
        y = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                                          "-af", f"atempo={r:.5f}", "-f", "f32le", "-"], input=seg.tobytes(), capture_output=True,
                                         check=True).stdout, np.float32).reshape(-1, 2).copy()
        n_ = int(round(t1 * SR)) - sum(len(o) for o in out)
        y = y[:n_ + fade]
        cauda = out[-1][-fade:]
        k = np.linspace(0, 1, fade, dtype=np.float32)[:, None]
        y[:fade] = y[:fade] * k + cauda * (1 - k)      # 12 ms de cruzamento na junção
        out[-1] = out[-1][:-fade]
        out.append(y)
        print(f"{t0:6.2f} -> {t1:6.2f}  pulsos {k0}-{k1}  andamento {r:.3f}")
    out.append(x[int(pulso(an[-1][1]) * SR):])         # sob o fecho: andamento original até ao fim do tema
    y = np.concatenate(out).astype(np.float32)
    assert y.dtype == np.float32
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", path], input=y.tobytes(), check=True)

def stamps():
    return [0.02, T_NOTAVEL + 0.05, T_EMITIDO]   # carimbo da abertura de objeto no quadro 0

DUCK_FALA_DB = 26      # fundo (música) abaixo da voz enquanto o Conde fala (04/12/2026, tradução automática do Instagram)
DUCK_PAUSA_DB = 10     # nas pausas a música sobe até 10 dB abaixo do nível da voz
CARIMBO_DB = -8        # pico dos carimbos face ao pico da voz

def _ler(path, ch):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", "48000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()

def _rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-12)

def build_audio(path):
    """Mistura em numpy: ducking pela fala (tempos por palavra) em vez do sidechain do Ep. 005 (voz ~13 dB acima),
    para o Instagram conseguir traduzir. Mede e grava a diferença voz/fundo em audio/mix_medidas.json."""
    SR = 48000
    N = int(round(TOTAL * SR))
    mus = f"{EP}/audio/musica_sync.wav"
    build_music(mus)
    M = np.zeros((N, 2), np.float32); m = _ler(mus, 2)[:N]; M[:len(m)] = m
    V = np.zeros((N, 2), np.float32)
    if not PREVIA:
        v = _ler(f"{EP}/audio/narracao.wav", 1)[:N]; V[:len(v)] = np.repeat(v, 2, axis=1)
    # atividade de fala a partir das palavras (+80 ms de cada lado), ataque 120 ms e libertação 350 ms
    fala = np.zeros(N, np.float32)
    for w in words:
        fala[max(0, int((w[1] - 0.08) * SR)):min(N, int((w[2] + 0.08) * SR))] = 1
    e = 0.0
    dec = fala[::48]                                      # envolvente a 1 kHz (rápido em Python) e depois interpolada
    a1, r1 = 1 - np.exp(-1 / (0.12 * 1000)), 1 - np.exp(-1 / (0.35 * 1000))
    envd = np.empty(len(dec), np.float32)
    for i, f_ in enumerate(dec):
        e += (f_ - e) * (a1 if f_ > e else r1); envd[i] = e
    env = np.interp(np.arange(N) / 48, np.arange(len(envd)), envd).astype(np.float32)
    msk = fala > 0
    v_db = _rms_db(V[msk, 0]) if not PREVIA else -20.0     # nível da voz durante a fala
    m_db = _rms_db(M[:int(DUR * SR), 0])
    g_fala = 10 ** ((v_db - DUCK_FALA_DB - m_db) / 20)
    g_pausa = 10 ** ((v_db - DUCK_PAUSA_DB - m_db) / 20)
    gain = g_pausa + (g_fala - g_pausa) * env
    rise = words[-1][2] + 0.1                             # no fim da fala a música sobe para o nível de pausa (fecho)
    bed = M * gain[:, None]
    # carimbos (síntese do Ep. 004), fora do ducking, -8 dB do pico da voz
    S = np.zeros(N, np.float32)
    tt = np.arange(int(0.35 * SR)) / SR
    rng = np.random.default_rng(6)
    golpe = (0.9 * np.sin(2 * np.pi * 70 * tt) * np.exp(-18 * tt) + 0.35 * (rng.random(len(tt)) - 0.5) * np.exp(-40 * tt)).astype(np.float32)
    for s_ in stamps():
        i = int(s_ * SR); n = min(len(golpe), N - i)
        if n > 0:
            S[i:i + n] += golpe[:n]
    pico_v = np.abs(V).max() if not PREVIA else 10 ** (-6 / 20)
    S *= pico_v * 10 ** (CARIMBO_DB / 20) / max(1e-6, np.abs(S).max())
    x = V + bed + S[:, None]
    fade = int(0.6 * SR); x[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)[:, None]
    # -14 LUFS sem passar -1,5 dBTP (ganho linear: a relação voz/fundo não muda)
    tmp = f"{EP}/audio/mix_raw.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", tmp], input=x.astype(np.float32).tobytes(), check=True)
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    import re
    i_lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]); tp = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", log)[-1])
    g = -14.0 - i_lufs      # Ep. 007: o teto de pico deixava -15,1 LUFS; um limitador só nos picos (-1,5 dBFS) leva a -14
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-af", f"volume={g:.2f}dB,alimiter=limit=0.84:attack=2:release=60:level=disabled",
                    "-ar", str(SR), "-ac", "2", path], check=True)
    # medição: voz vs fundo durante a fala, em janelas de 50 ms com voz presente
    if not PREVIA:
        W_ = int(0.05 * SR); dif = []
        for i in range(0, int(DUR * SR) - W_, W_):
            if fala[i:i + W_].mean() > 0.9:
                vv, bb = _rms_db(V[i:i + W_, 0]), _rms_db(bed[i:i + W_, 0])
                if vv > v_db - 15:
                    dif.append(vv - bb)
        pz = (~msk[:int(DUR * SR)]) & (np.arange(int(DUR * SR)) / SR > 0.5)
        med = {"voz_acima_do_fundo_mediana_db": round(float(np.median(dif)), 1),
               "voz_acima_do_fundo_p10_db": round(float(np.percentile(dif, 10)), 1),
               "janelas": len(dif), "fundo_pausas_vs_fala_db": round(_rms_db(bed[:int(DUR * SR)][pz, 0]) - _rms_db(bed[:int(DUR * SR)][msk[:int(DUR * SR)], 0]), 1),
               "ganho_final_db": round(g, 2), "DUCK_FALA_DB": DUCK_FALA_DB, "DUCK_PAUSA_DB": DUCK_PAUSA_DB}
        json.dump(med, open(f"{EP}/audio/mix_medidas.json", "w"), indent=1)
        print("medidas:", med)

def main():
    args = sys.argv[1:]
    if "--preview" in args:
        os.makedirs(f"{BASE}/prev2", exist_ok=True)   # prev2/ está no .gitignore
        for t in [float(x) for x in args[args.index("--preview") + 1].split(",")]:
            frame_at(t).save(f"{BASE}/prev2/p_{t:05.2f}.png")
        return
    out = args[0] if args and not args[0].startswith("--") else f"{BASE}/saida/EP007_CONDE_GABRIEL_ANGELFIRE" + ("_PREVIA" if PREVIA else "") + ".mp4"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    mixp = f"{EP}/audio/mix.wav"
    build_audio(mixp)
    if "--audio-only" in args:
        return
    usa_mp4 = os.path.exists(OUTRO_MP4)
    corpo = out.replace(".mp4", "_corpo.mp4") if usa_mp4 else out
    n = int(round((DUR if usa_mp4 else TOTAL) * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-i", mixp, "-map", "0:v", "-map", "1:a",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", corpo],
                         stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame_at(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    if usa_mp4:      # fecho oficial: concatena o vídeo, o áudio da mistura cobre os 3,87 s
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", corpo, "-i", OUTRO_MP4, "-i", mixp,
                        "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,fps=30,format=yuv420p[v]", "-map", "[v]", "-map", "2:a",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-shortest", "-movflags", "+faststart", out], check=True)
    print(out)

if __name__ == "__main__":
    main()
