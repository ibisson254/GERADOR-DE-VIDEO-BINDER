"""MB-EP27 v2 — gramática visual do Reel de referência (deck tech), com a narração do Mana & Burn.
Carta grande (~92% da largura) sobre a mesma carta ampliada e desfocada; entrada em voo inclinado
com rasto; zoom no texto com o trecho a verde; etiqueta de secção no topo; legenda em blocos sobre a arte;
contador «VIDA DELE» com golpes «−2 ZO-ZU»; fecho em leque com «SEGUINDO ✓» (sem coração).
Reaproveita out/plano.json e out/audio.wav (vozes de 05/12 10:25; 0 créditos novos).
"""
import json, math, subprocess, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
D = "/home/claude/ep27"
plano = json.load(open(f"{D}/out/plano.json"))
med = json.load(open(f"{D}/out/mix_medidas.json"))
FIM_VOZ = med["fim_voz_s"]; HOLD = 0.45
OUTRO = "/home/claude/repo/comum/outro/outro_binder_916.mp4"
F = lambda n, s: ImageFont.truetype(f"{D}/fonts/{n}", s)
_fc = {}
def BF(s):
    if s not in _fc: _fc[s] = F("Bangers.ttf", s)
    return _fc[s]
GEB = F("Geist-Bold.ttf", 50); GEB_S = F("Geist-Bold.ttf", 30)
AMARELO = (255, 216, 74); VERDE = (16, 185, 129); VERMELHO = (255, 70, 70)

NOMES = {"zozu": "zo_zu_the_punisher", "ankh": "ankh_of_mishra", "dingus": "dingus_egg", "manabarbs": "manabarbs",
         "burning": "burning_earth", "ignus": "tunnel_ignus", "delta": "polluted_delta"}
RAW = {k: Image.open(f"{D}/cards/{v}.png").convert("RGBA").resize((745, 1040), Image.LANCZOS) for k, v in NOMES.items()}

# trechos a verde (caixas em coordenadas da carta 745×1040, do OCR)
HL = {
 "zozu_dmg": ("zozu", [(390, 758, 684, 797), (62, 794, 407, 829)]),
 "zozu_ctrl": ("zozu", [(135, 794, 407, 829)]),
 "ankh_dmg": ("ankh", [(312, 708, 662, 748), (61, 741, 321, 775)]),
 "dingus_dmg": ("dingus", [(70, 693, 534, 727), (71, 728, 391, 769), (71, 764, 607, 804)]),
 "manabarbs_tap": ("manabarbs", [(344, 704, 649, 739), (241, 735, 669, 772)]),
 "burning_nb": ("burning", [(370, 661, 615, 701), (72, 696, 306, 735), (310, 696, 657, 735), (73, 730, 423, 771)]),
 "burning_q": ("burning", [(370, 661, 615, 701), (72, 696, 306, 735)]),
 "delta_cost": ("delta", [(116, 659, 433, 701)]),
 "ignus_cond": ("ignus", [(534, 696, 632, 735), (72, 730, 538, 771), (72, 765, 614, 800), (73, 800, 221, 839)]),
 "ignus_3": ("ignus", [(534, 696, 632, 735), (72, 730, 538, 771), (72, 765, 614, 800), (73, 800, 221, 839),
                       (440, 801, 552, 835), (73, 835, 422, 876)]),
}
def realce(im, caixas):
    a = np.asarray(im).copy()
    for x0, y0, x1, y1 in caixas:
        r = a[y0:y1, x0:x1, :3].astype(np.int32)
        lum = r.mean(axis=2)
        m = lum < 120
        k = (1 - lum / 120.0)[..., None]
        verde = np.array([12, 150, 70])
        r = np.where(m[..., None], (r * (1 - k) + verde * k).astype(np.int32), r)
        a[y0:y1, x0:x1, :3] = r.astype(np.uint8)
    return Image.fromarray(a)
VAR = dict(RAW)
for k, (c, cx) in HL.items(): VAR[k] = realce(RAW[c], cx)
FOCO = {k: ((min(b[0] for b in cx) + max(b[2] for b in cx)) / 2, (min(b[1] for b in cx) + max(b[3] for b in cx)) / 2)
        for k, (c, cx) in HL.items()}

def fundo(im):
    art = im.convert("RGB").crop((20, 40, 725, 600))
    s = max(W / art.width, H / art.height) * 1.05
    big = art.resize((int(art.width * s), int(art.height * s)), Image.BILINEAR)
    x = (big.width - W) // 2; y = (big.height - H) // 2
    bg = big.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.85)
    bg = ImageEnhance.Color(bg).enhance(1.35)
    return bg.convert("RGBA")
BG = {k: fundo(RAW[k]) for k in NOMES}

S0 = 992 / 745; CX0, CY0 = 540, 905      # carta em repouso
SZ = 1.72; FY = 1180                 # zoom: o trecho vai para y=1010

def seg(sid): return next(p for p in plano if p["id"] == sid)
def T(sid, s=None):
    p = seg(sid); return p["t0"] if s is None else p["t0"] + (s - p["src_a"]) / p["tempo"]

# ---------- planos: (t, carta, etiqueta, realce/zoom) ----------
SHOTS = [
 (T("B1"), "zozu", None, None),
 (T("B1", 2.96), "delta", None, None),
 (T("B1", 3.6), "zozu", None, None),
 (T("B2"), "zozu", "O COMANDANTE", None),
 (T("B2", 7.2), "zozu", "O COMANDANTE", "zozu_dmg"),
 (T("M1"), "zozu", "PEGA EM VOCÊ TAMBÉM", "zozu_ctrl"),
 (T("B3"), "ankh", "TODO TERRENO DÓI", None),
 (T("B3", 12.2), "ankh", "TODO TERRENO DÓI", "ankh_dmg"),
 (T("B3", 13.12), "dingus", "TODO TERRENO DÓI", None),
 (T("B3", 14.08), "dingus", "TODO TERRENO DÓI", "dingus_dmg"),
 (T("B4"), "manabarbs", "MAIS DOR", None),
 (T("B4", 17.04), "burning", "MAIS DOR", None),
 (T("B4", 17.84), "burning", "MAIS DOR", "burning_q"),
 (T("M2"), "burning", "LÊ A CARTA", "burning_q"),
 (T("M2", 7.68), "delta", "LÊ A CARTA", None),
 (T("M2", 8.32), "delta", "LÊ A CARTA", "delta_cost"),
 (T("B5"), "ignus", "MAIS DOR", None),
 (T("B5", 20.96), "ignus", "MAIS DOR", "ignus_3"),
 (T("M3"), "ignus", "LÊ A CARTA", "ignus_cond"),
 (T("B6"), "delta", "A CONTA", None),
 (T("B6", 25.867), "dingus", "A CONTA", None),
 (T("B6", 27.12), "ignus", "A CONTA", None),
 (T("B6", 28.693), "zozu", "A CONTA", None),
 (T("B6", 29.44), "delta", "A CONTA", None),
 (T("B6", 30.88), "zozu", "A CONTA", None),
 (T("B7"), "zozu", None, None),
]
# golpes no contador: (t, valor, texto)
GOLPES = [(T("B6", 24.72), 38, "−2 ZO-ZU"), (T("B6", 25.0), 36, "−2 ANKH"), (T("B6", 26.2), 34, "−2 DINGUS EGG"),
          (T("B6", 27.52), 32, "−2 ZO-ZU"), (T("B6", 27.74), 30, "−2 ANKH"), (T("B6", 27.98), 27, "−3 IGNUS"),
          (T("B6", 30.0), 26, "−1 FETCH")]
POS_G = [(1, 0), (-1, 0), (1, 0), (1, 0), (-1, 0), (1, 130), (1, 0)]
CONT_T0, CONT_T1 = T("B6"), T("B7") + 0.2
LEQUE_T = T("B7"); SEGUE_T = T("B7", 34.08)
ENTRADA = 0.30; ZOOM = 0.28

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def ease_io(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)

def shot_at(t):
    i = 0
    for k, s in enumerate(SHOTS):
        if s[0] <= t: i = k
    return i

def cam(i, t):
    """escala e centro (no ecrã) da carta do plano i no instante t, com transição de zoom."""
    t0, card, lab, hl = SHOTS[i]
    prev = SHOTS[i - 1] if i > 0 else None
    def alvo(h):
        if not h: return S0, CX0, CY0
        fx, fy = FOCO[h]
        return SZ, 540 - (min(max(fx, 330), 415) - 372.5) * SZ, FY - (fy - 520) * SZ
    a1 = alvo(hl)
    if prev and prev[1] == card:
        a0 = alvo(prev[3]); k = ease_io((t - t0) / ZOOM)
        return tuple(a0[j] + (a1[j] - a0[j]) * k for j in range(3))
    return a1

def cola(fr, im, s, cx, cy, ang=0.0, alpha=1.0):
    w, h = int(745 * s), int(1040 * s)
    c = im.resize((w, h), Image.BILINEAR if s > 1.9 else Image.LANCZOS)
    if ang:
        c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        a = c.getchannel("A").point(lambda v: int(v * alpha)); c.putalpha(a)
    fr.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

def sombra(fr, s, cx, cy, ang=0.0):
    w, h = int(745 * s), int(1040 * s)
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 60, w + 60, h + 60), 40, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    if ang: sh = sh.rotate(ang, expand=True)
    fr.alpha_composite(sh, (int(cx - sh.width / 2 + 10), int(cy - sh.height / 2 + 24)))

def imagem(i):
    t0, card, lab, hl = SHOTS[i]
    return VAR[hl] if hl else RAW[card]

def etiqueta(fr, txt):
    if not txt: return
    d = ImageDraw.Draw(fr)
    tw = d.textlength(txt, font=GEB) + 60
    x0, y0 = W / 2 - tw / 2, 132
    d.rounded_rectangle((x0, y0, x0 + tw, y0 + 82), 16, fill=(8, 8, 10, 240), outline=(255, 255, 255, 90), width=3)
    d.text((W / 2, y0 + 42), txt, font=GEB, fill="white", anchor="mm")

JUNTA = {"Ankh", "of", "Dingus", "Burning", "Tunnel"}
def blocos(ws):
    m = []
    for w in ws:
        if m and m[-1][0].replace("*", "") in JUNTA or (m and m[-1][0].endswith(" of")):
            a = m.pop(); m.append((a[0] + " " + w[0], a[1], w[2]))
        else: m.append(w)
    ws = m
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w[0].rstrip("*").endswith((".", "!", "?", ":", "…", ",")):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def legenda(fr, t):
    p = None
    for q in plano:
        if q["t0"] - 0.05 <= t <= q["t1"] + 0.15: p = q
    if not p: return
    b = None
    for bl in blocos(p["words"]):
        if t >= bl[0][1] - 0.05: b = bl
    if b is None or t > b[-1][2] + 0.5: return
    d = ImageDraw.Draw(fr)
    pal = [(w.replace("*", "").upper(), "*" in w) for w, s, e in b]
    txt = " ".join(x for x, _ in pal)
    tam = 100
    while d.textlength(txt, font=BF(tam)) > W - 110: tam -= 4
    pop = 1 + 0.12 * max(0, 1 - (t - b[0][1]) / 0.12)
    f = BF(int(tam * pop))
    sp = d.textlength(" ", font=f)
    larg = [d.textlength(x, font=f) for x, _ in pal]
    x = W / 2 - (sum(larg) + sp * (len(pal) - 1)) / 2; y = 880
    for (x_, marc), lw in zip(pal, larg):
        d.text((x + lw / 2, y), x_, font=f, fill=AMARELO if marc else "white", anchor="mm", stroke_width=9, stroke_fill="black")
        x += lw + sp

def contador(fr, t):
    if not (CONT_T0 <= t <= CONT_T1): return
    k = ease((t - CONT_T0) / 0.25)
    val = 40; tg = -9
    for tt, v, _ in GOLPES:
        if t >= tt: val, tg = v, tt
    d = ImageDraw.Draw(fr)
    y = 1735 + (1 - k) * 80
    d.text((W / 2, y - 78), "VIDA DELE", font=GEB_S, fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    pop = 1 + 0.3 * max(0, 1 - (t - tg) / 0.22)
    cor = VERMELHO if t - tg < 0.35 else "white"
    d.text((W / 2, y + 10), str(val), font=BF(int(150 * pop)), fill=cor, anchor="mm", stroke_width=10, stroke_fill="black")
    for gi, (tt, v, txt) in enumerate(GOLPES):
        dt = t - tt
        lado, alt = POS_G[gi]
        if 0 <= dt < 1.1:
            a = 1 if dt < 0.7 else 1 - (dt - 0.7) / 0.4
            n, nome = txt.split(" ", 1)
            yy = y - 10 - dt * 70 - alt
            ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            xx = W / 2 + 130 if lado > 0 else W / 2 - 130
            anc = "lm" if lado > 0 else "rm"
            od.text((xx, yy), n, font=BF(90), fill=VERMELHO + (int(255 * a),), anchor=anc, stroke_width=8, stroke_fill=(0, 0, 0, int(255 * a)))
            od.text((xx, yy + 60), nome, font=GEB_S, fill=(255, 255, 255, int(255 * a)), anchor=anc, stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
            fr.alpha_composite(ov)
    if t >= T("B6", 30.88):
        a = ease((t - T("B6", 30.88)) / 0.3)
        ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.text((W / 2, y + 104), "13 de dano + 1 de vida da fetch", font=F("Geist-Bold.ttf", 36), fill=(255, 255, 255, int(255 * a)), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0, int(255 * a)))
        fr.alpha_composite(ov)

random.seed(7)
BRILHOS = [(random.uniform(60, W - 60), random.uniform(250, 1700), random.uniform(0, 6.28), random.uniform(4, 10)) for _ in range(46)]
def leque(fr, t):
    k = ease((t - LEQUE_T) / 0.45)
    for nome, ang, dx, dy in (("manabarbs", 16, -250, 60), ("ankh", 8, -130, 20), ("ignus", -16, 250, 60), ("dingus", -8, 130, 20)):
        cola(fr, RAW[nome], S0 * 0.8, CX0 + dx * k, CY0 + dy * k, ang * k)

def segue(fr, t):
    if t < SEGUE_T: return
    q = ease((t - SEGUE_T) / 0.22)
    bw, bh = 720 * (0.7 + 0.3 * q), 150 * (0.7 + 0.3 * q)
    x0, y0 = W / 2 - bw / 2, 1180 - bh / 2
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((x0 + 6, y0 + 12, x0 + bw + 6, y0 + bh + 12), 64, fill=(0, 0, 0, int(150 * q)))
    od.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 64, fill=(34, 197, 94, int(255 * q)), outline=(10, 60, 30, int(255 * q)), width=6)
    fr.alpha_composite(ov)
    d = ImageDraw.Draw(fr)
    d.text((W / 2 - 50, y0 + bh / 2 + 4), "SEGUINDO", font=BF(int(92 * (0.7 + 0.3 * q))), fill="white", anchor="mm", stroke_width=5, stroke_fill=(10, 60, 30))
    cx, cy = W / 2 + 235 * (0.7 + 0.3 * q), y0 + bh / 2
    d.ellipse((cx - 34, cy - 34, cx + 34, cy + 34), fill="white")
    d.line([(cx - 17, cy), (cx - 5, cy + 13), (cx + 18, cy - 14)], fill=(34, 197, 94), width=10, joint="curve")
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for x, y, ph, r in BRILHOS:
        a = max(0, math.sin(t * 5 + ph)) * q
        yy = y - (t - SEGUE_T) * 40
        od.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 220, 120, int(220 * a)))
    fr.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.5)))

def quadro(t):
    i = shot_at(t)
    t0, card, lab, hl = SHOTS[i]
    prev = SHOTS[i - 1] if i > 0 else None
    nova = prev is None or prev[1] != card
    p = (t - t0) / ENTRADA
    # fundo (cruzamento na entrada)
    fr = BG[card].copy()
    if nova and prev and p < 1:
        fr = Image.blend(BG[prev[1]], BG[card], ease(p))
    if t >= LEQUE_T: leque(fr, t)
    s, cx, cy = cam(i, t)
    if nova and p < 1:
        if prev:   # carta anterior fica por baixo, em repouso
            sp, cxp, cyp = cam(i - 1, t0)
            cola(fr, imagem(i - 1), sp, cxp, cyp)
        e = ease(p)
        ang = 14 * (1 - e) if i % 2 else -14 * (1 - e)
        ox = (760 if i % 2 else -760) * (1 - e); oy = 260 * (1 - e)
        sc = s * (1.12 - 0.12 * e)
        for g, ga in ((0.55, .18), (0.3, .3)):   # rasto
            eg = ease(max(0, p - g * 0.35))
            cola(fr, imagem(i), s * (1.12 - 0.12 * eg), cx + (760 if i % 2 else -760) * (1 - eg), cy + 260 * (1 - eg),
                 (14 if i % 2 else -14) * (1 - eg), ga)
        sombra(fr, sc, cx + ox, cy + oy, ang)
        cola(fr, imagem(i), sc, cx + ox, cy + oy, ang)
    else:
        imp = 0.0
        if nova: imp = 0.03 * max(0, 1 - (p - 1) * ENTRADA / 0.12)
        sombra(fr, s * (1 + imp), cx, cy)
        cola(fr, imagem(i), s * (1 + imp), cx, cy)
    if i == 0 and t < 0.5:   # brilho laranja da abertura
        ov = Image.new("RGBA", fr.size, (255, 140, 30, int(90 * (1 - t / 0.5)))); fr.alpha_composite(ov)
    etiqueta(fr, lab)
    contador(fr, t)
    segue(fr, t)
    legenda(fr, t)
    return fr.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prev":
        for s in map(float, sys.argv[2:]):
            quadro(s).save(f"{D}/out/v2_{s:05.2f}.png")
        raise SystemExit
    n = int(round((FIM_VOZ + HOLD) * FPS))
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - "
                         f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {D}/out/corpo_v2.mp4", shell=True, stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(quadro(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(f"ffmpeg -v error -y -i {D}/out/corpo_v2.mp4 -i {OUTRO} -i {D}/out/audio_v2.wav "
                   f"-filter_complex \"[0:v][1:v]concat=n=2:v=1:a=0[v]\" -map \"[v]\" -map 2:a -c:v libx264 -preset veryfast -crf 18 "
                   f"-pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest -movflags +faststart {D}/out/MB_EP27_UMA_FETCH_TREZE_v2_916.mp4",
                   shell=True, check=True)
    print("ok")
