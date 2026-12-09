"""MB-ESP06 v2 (refeito do zero, pedido do fundador 09/12/2026 02:33 UTC): homenagem a Frank Miller, 40 s, 1080×1920.
Capas inteiras e nítidas ~1 s, depois escurecidas com zoom lento e um «push» para um detalhe; Mana & Burn pequenos no canto
inferior esquerdo, a reagir a cada obra (olham, sobem as sobrancelhas, piscam, respiram); um título pequeno por vez; legendas sem
caixa; carta Fight to the Death gigante + zoom no crédito; combate na própria arte da carta; fecho na carta e no nome (sem scanner:
o único que temos é composto). Uso: python3 render_v2.py prev t… | python3 render_v2.py video saida.mp4 [i0 i1]"""
import json, math, os, sys, glob, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS, TOTAL = 1080, 1920, 30, 40.0
WK = "/home/user/work"
F = lambda n, s: ImageFont.truetype(f"{WK}/fonts/{n}", int(s))
BF = lambda s: F("Bangers.ttf", s); GB = lambda s: F("Geist-Bold.ttf", s)
AM = (255, 216, 74); BR = (255, 255, 255)
P = json.load(open(f"{WK}/plano2.json")); FALAS = P["falas"]; EV = P["eventos"]
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def punch(t, t0, d=0.2, a=0.05):
    u = (t - t0) / d; return 1 + a * math.sin(math.pi * u) if 0 <= u <= 1 else 1.0

# ---------- imagens ----------
CARTA = Image.open(f"{WK}/cards/fight_mar90.png").convert("RGBA")
CRED_BOX = (130, 982, 415, 1012); ORACLE = (58, 655, 640, 722)
def nitida(im, w):
    h = int(im.height * w / im.width); return im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 90, 2))
CAPAS = {k: nitida(Image.open(f"{WK}/obras/{k}.jpg").convert("RGB"), 1400) for k in ("dkr", "y1", "sin", "s300")}
CAPAS["dd"] = nitida(CARTA.convert("RGB").crop((290, 118, 744, 600)), 1400)          # Demolidor desenhado por Miller & Janson (arte da carta)
CRED = json.load(open(f"{WK}/obras/creditos.json")); CRED["dd"] = "Da carta Fight to the Death · © Marvel"
TIT = {"dkr": ("BATMAN: THE DARK KNIGHT RETURNS", "1986"), "dd": ("DAREDEVIL", "Arte de Frank Miller & Klaus Janson"),
       "y1": ("BATMAN: YEAR ONE", "1987"), "sin": ("SIN CITY", "1991"), "s300": ("300", "1998")}
# ponto de interesse (fração da imagem) para o «push»
ROI = {"dkr": (0.42, 0.38), "dd": (0.62, 0.45), "y1": (0.5, 0.55), "sin": (0.5, 0.55), "s300": (0.3, 0.45)}
FUNDO = {k: ImageEnhance.Brightness(v.resize((W, int(v.height * W / v.width))).filter(ImageFilter.GaussianBlur(40))).enhance(0.28) for k, v in CAPAS.items()}
SEG = [("dkr", 0.0), ("dd", EV["dd"]), ("dkr", EV["dkr"]), ("y1", EV["y1"]), ("sin", EV["sin"]), ("s300", EV["s300"]), (None, EV["carta"])]
def segmento(t):
    for i in range(len(SEG) - 1):
        if SEG[i][1] <= t < SEG[i + 1][1]: return SEG[i][0], SEG[i][1], SEG[i + 1][1]
    return None, EV["carta"], TOTAL

def fundo_obra(k, t, t0, t1):
    fr = Image.new("RGB", (W, H), (0, 0, 0)); bg = FUNDO[k]; fr.paste(bg, (0, (H - bg.height) // 2))
    img = CAPAS[k]; dt = t - t0
    # encaixe inteiro (sem corte lateral): largura W ou altura 1700
    s0 = min(W / img.width, 1700 / img.height)
    z = 1 + 0.045 * eio(dt / max(1, t1 - t0))
    push = eio((dt - 2.4) / 0.6) if t1 - t0 > 4 else 0.0
    zp = 1 + 0.32 * push
    s = s0 * z * zp; w, h = int(img.width * s), int(img.height * s)
    cx, cy = W / 2, 860
    rx, ry = ROI[k]; ox = (0.5 - rx) * img.width * s * push * 0.9; oy = (0.5 - ry) * img.height * s * push * 0.9
    x0, y0 = int(cx - w / 2 + ox), int(cy - h / 2 + oy)
    im = img.resize((w, h), Image.BICUBIC)
    luz = 1.0 - 0.6 * eio((dt - 0.9) / 0.45)                  # nítido ~1 s, depois escurecido
    im = ImageEnhance.Brightness(im).enhance(luz)
    sh = Image.new("L", (w + 80, h + 80), 0); ImageDraw.Draw(sh).rectangle((40, 40, w + 40, h + 40), fill=200)
    fr.paste((0, 0, 0), (x0 - 30, y0 - 10), sh.filter(ImageFilter.GaussianBlur(24)))
    fr.paste(im, (x0, y0))
    if dt < 0.09: fr = Image.blend(fr, Image.new("RGB", (W, H), BR), 0.5 * (1 - dt / 0.09))
    return fr

# ---------- textos ----------
VIG = Image.new("RGBA", (W, H), (0, 0, 0, 0)); _d = ImageDraw.Draw(VIG)
for y in range(0, 330): _d.line((0, y, W, y), fill=(0, 0, 0, int(max(0, 170 - y * 0.52))))
for y in range(1000, H): _d.line((0, y, W, y), fill=(0, 0, 0, int(min(200, (y - 1000) * 0.32))))
def titulo(fr, k, t, t0):
    a = ease((t - t0 - 0.15) / 0.3)
    if a <= 0: return
    tit, ano = TIT[k]; d = ImageDraw.Draw(fr); x = 64 - int(40 * (1 - a))
    d.text((x, 150), tit, font=GB(34), fill=BR + (int(255 * a),), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
    d.text((x, 196), ano, font=GB(28), fill=AM + (int(255 * a),), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    d.text((x, 234), CRED[k], font=GB(20), fill=(220, 215, 200, int(230 * a)), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
def legenda(fr, txt, y=1110, size=50):
    f = GB(size); d = ImageDraw.Draw(fr); words = txt.split(); lines = [[]]
    for w in words:
        c = " ".join(lines[-1] + [w]).replace("*", "")
        if d.textlength(c, font=f) > 940 and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    lh = size * 1.2; top = y - lh * len(lines) / 2; hl = False
    for i, l in enumerate(lines):
        lw = d.textlength(" ".join(l).replace("*", ""), font=f); x = W / 2 - lw / 2; yy = top + i * lh
        for w in l:
            if w.startswith("*"): hl = True
            ww = w.replace("*", "") + " "
            d.text((x, yy), ww, font=f, fill=AM if hl else BR, stroke_width=6, stroke_fill=(0, 0, 0))
            x += d.textlength(ww, font=f)
            if w.rstrip(".,:!?").endswith("*"): hl = False

# ---------- personagens (canto inferior esquerdo, a reagir) ----------
SPR = {}
def sprite(n):
    if n not in SPR:
        im = Image.open(f"{WK}/spr2/{n}.png").convert("RGBA").crop((90, 380, 630, 1140)); sc = 0.62
        SPR[n] = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    return SPR[n]
PISCA = [0.9 + 2.3 * i + 0.6 * math.sin(i * 1.7) for i in range(20)]
CORTES = [s[1] for s in SEG[1:]] + [EV["credito"], EV["combate"], EV["choque"], EV["fim"]]
def fala_em(t):
    for f in FALAS:
        if f[2] - 0.1 <= t <= f[3] + 0.1: return f
    return None
def personagens(fr, t):
    f = fala_em(t); reac = [c for c in CORTES if 0 <= t - c < 1.0]
    if f: est = f[5]
    elif reac: est = "reage"
    elif t >= EV["fim"]: est = "serio"
    else: est = "olha"
    mb = mm = "closed"
    if f and f[2] <= t <= f[3]:
        m = ("mid", "open", "mid", "closed")[int((t - f[2]) * 11) % 4]
        if f[1] == "B": mb = m
        else: mm = m
    bl = (mb == mm == "closed") and any(0 <= t - p < 0.12 for p in PISCA)
    sp = sprite(f"{est}_{mb}_{mm}{'_b' if bl else ''}")
    hop = max([math.sin(math.pi * (t - c) / 0.35) for c in reac if t - c < 0.35] + [0]) * 16
    br = 1 + 0.008 * math.sin(2 * math.pi * 0.5 * t)
    if br != 1: sp = sp.resize((sp.width, int(sp.height * br)), Image.BILINEAR)
    x, y = 26, int(H - 230 - sp.height - hop)
    sh = sp.getchannel("A").point(lambda a: int(a * 0.55)).filter(ImageFilter.GaussianBlur(10))
    fr.paste((0, 0, 0), (x + 10, y + 12), sh); fr.alpha_composite(sp, (x, y))

# ---------- carta ----------
def carta_cam(fr, t):
    """26–40 s: carta gigante → zoom no crédito → arte do combate → fecho na carta e no nome"""
    def put(scale, cx, cy, img=CARTA):
        c = img.resize((int(744 * scale), int(1040 * scale)), Image.BICUBIC)
        x, y = int(cx - c.width / 2), int(cy - c.height / 2)
        sh = Image.new("L", c.size, 0); ImageDraw.Draw(sh).rounded_rectangle((0, 0, c.width, c.height), int(36 * scale), fill=210)
        fr.paste((0, 0, 0), (x + 14, y + 22), sh.filter(ImageFilter.GaussianBlur(20))); fr.alpha_composite(c, (x, y)); return x, y, scale
    def foco(box, largura, cy):
        bw = (box[2] - box[0]); s = largura / bw; bx = (box[0] + box[2]) / 2; by = (box[1] + box[3]) / 2
        return s, W / 2 - (bx - 372) * s, cy - (by - 520) * s
    base = (0.90, W / 2, 830)
    t0 = EV["carta"]
    if t < EV["credito"]:
        dt = t - t0; s = 0.90 * (1.2 - 0.2 * ease(dt / 0.45)) * (1 + 0.03 * eio(dt / 3)); return put(s, W / 2, 830)
    cred = foco(CRED_BOX, W * 0.86, 820)
    if t < EV["combate"]:
        u = eio((t - EV["credito"]) / 0.9); v = eio((t - EV["combate"] + 0.45) / 0.45); k = u * (1 - v)
        s, cx, cy = [a + (b - a) * k for a, b in zip(base, cred)]
        x, y, sc = put(s, cx, cy)
        if k > 0.97:
            a = ease((t - EV["credito"] - 0.9) / 0.4); d = ImageDraw.Draw(fr)
            y1 = y + CRED_BOX[3] * sc + 10; x1 = x + CRED_BOX[0] * sc
            d.rectangle((x1, y1, x1 + (CRED_BOX[2] - CRED_BOX[0]) * sc * a, y1 + 10), fill=AM)
        return
    if t < EV["fim"]:
        s = 0.86 * W / 744; cx, cy = W / 2, 235 + 520 * s          # carta inteira, sem corte lateral; texto de regras acima das personagens
        u = eio((t - EV["combate"]) / 0.5); s0, cx0, cy0 = base
        s, cx, cy = s0 + (s - s0) * u, cx0 + (cx - cx0) * u, cy0 + (cy - cy0) * u
        tc = EV["choque"]; img = CARTA
        if t >= tc:                                             # «ninguém sai vivo»: a arte perde a cor e cai
            g = eio((t - tc) / 0.8); rgb = img.convert("RGB"); gray = ImageEnhance.Brightness(ImageEnhance.Color(rgb).enhance(0)).enhance(0.55)
            img = Image.blend(rgb, gray, g).convert("RGBA"); img.putalpha(CARTA.getchannel("A")); cy += 40 * g
        x, y, sc = put(s, cx, cy, img)
        a = ease((t - EV["combate"] - 0.5) / 0.5); d = ImageDraw.Draw(fr)
        yo = y + ORACLE[3] * sc + 6; xo = x + ORACLE[0] * sc
        if t < tc + 0.9: d.rectangle((xo, yo, xo + (ORACLE[2] - ORACLE[0]) * sc * a, yo + 9), fill=AM)
        if tc <= t < tc + 0.12: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(170 * (1 - (t - tc) / 0.12)))))
        return
    # fecho: carta inteira + nome
    u = eio((t - EV["fim"]) / 0.6); put(0.68 + (0.66 - 0.68) * u, W / 2, 930)
FOTO = Image.open(f"{WK}/obras/foto_fm.png").convert("RGB")
def fecho(fr, t):
    a = ease((t - EV["fim"] - 0.2) / 0.5); d = ImageDraw.Draw(fr)
    d.text((W / 2, 175), "FRANK MILLER", font=BF(112), fill=BR + (int(255 * a),), anchor="mm", stroke_width=7, stroke_fill=(0, 0, 0))
    d.text((W / 2, 268), "1957 – 2026", font=GB(48), fill=AM + (int(255 * a),), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    rr = 110; ph = FOTO.resize((2 * rr, 2 * rr), Image.LANCZOS); m = Image.new("L", ph.size, 0)
    ImageDraw.Draw(m).ellipse((0, 0, 2 * rr - 1, 2 * rr - 1), fill=int(255 * a))
    d.ellipse((W / 2 - rr - 5, 440 - rr - 5, W / 2 + rr + 5, 440 + rr + 5), fill=(255, 255, 255, int(230 * a)))
    fr.paste(ph, (int(W / 2 - rr), 440 - rr), m)
def fundo_carta(t):
    art = Image.open(f"{WK}/cards/fight_art.jpg").convert("RGB")
    return art
ARTE = ImageEnhance.Brightness(Image.open(f"{WK}/cards/fight_art.jpg").convert("RGB").resize((int(1920 * 1.38), 1920)).filter(ImageFilter.GaussianBlur(30))).enhance(0.3)

def quadro(t):
    k, t0, t1 = segmento(t)
    if k:
        fr = fundo_obra(k, t, t0, t1).convert("RGBA")
    else:
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 255)); fr.paste(ARTE, (int(W / 2 - ARTE.width / 2 - 60 * (t - EV["carta"]) / 14), 0))
        if t - EV["carta"] < 0.1: fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(140 * (1 - (t - EV["carta"]) / 0.1)))))
    fr.alpha_composite(VIG)
    if k: titulo(fr, k, t, t0)
    else:
        carta_cam(fr, t)
        if t >= EV["fim"]: fecho(fr, t)
        elif False:
            d = ImageDraw.Draw(fr); a = ease((t - EV["carta"] - 0.3) / 0.3)
            d.text((64, 150), "FIGHT TO THE DEATH", font=GB(34), fill=BR + (int(255 * a),), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
            d.text((64, 196), "Magic: The Gathering · Marvel Universe #90 · 2026", font=GB(24), fill=AM + (int(255 * a),), anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0))
    personagens(fr, t)
    f = fala_em(t)
    if f: legenda(fr, f[4], y=1130 if t < EV["carta"] else ((250 if t < EV["combate"] else 150) if t < EV["fim"] else 1400))
    sh = 0
    if EV["choque"] <= t < EV["choque"] + 0.22: sh = 16 * math.sin((t - EV["choque"]) * 85) * (1 - (t - EV["choque"]) / 0.22)
    out = fr.convert("RGB")
    if sh: out = Image.fromarray(np.roll(np.asarray(out), int(sh), axis=1))
    return out

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        for a in sys.argv[2:]: quadro(float(a)).save(f"{WK}/p2_{float(a):05.2f}.png")
    else:
        out = sys.argv[2]; n = int(round(TOTAL * FPS)); a0, a1 = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(a0, min(a1, n)): pr.stdin.write(quadro(i / FPS).tobytes())
        pr.stdin.close(); pr.wait(); print("ok", out)
