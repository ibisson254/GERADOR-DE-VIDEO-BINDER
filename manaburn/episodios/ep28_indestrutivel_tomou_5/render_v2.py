"""MB-EP28 v2 — corte de retenção (22–24 s), pedido do fundador de 07/12/2026 17:58.
Pergunta aberta no quadro 0 (sem o 5), um foco por plano, informação nova a cada 1,2–1,8 s, payoff até 8 s,
regra uma vez, SIM/NÃO iguais, scanner real (gravação do fundador) e fecho em loop com o enquadramento inicial.
Sem o fecho padrão (mostra a Iron Man Armor: proibido neste pedido). Informação escrita em caixa cinza com texto branco.
Uso: python3 render_v2.py prev t1 t2 …  |  python3 render_v2.py saida.mp4
Tempos: out/plano_v2.json se existir (vozes), senão os tempos do roteiro (prévia sem voz).
SCAN_DIR=<pasta de quadros da gravação real> — sem ela a cena do scanner sai como «ATIVO EM FALTA» (só prévia).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
D = os.path.dirname(os.path.abspath(__file__))
SCAN_DIR = os.environ.get("SCAN_DIR")
F = lambda n, s: ImageFont.truetype(f"{D}/fonts/{n}", s)
_fc = {}
def BF(s):
    k = ("b", int(s))
    if k not in _fc: _fc[k] = F("Bangers.ttf", int(s))
    return _fc[k]
def GB(s):
    k = ("g", int(s))
    if k not in _fc: _fc[k] = F("Geist-Bold.ttf", int(s))
    return _fc[k]
AMARELO = (255, 216, 74); VERMELHO = (255, 70, 70); CINZA = (52, 52, 56); BRANCO = (255, 255, 255)

RAW = {"dread": Image.open(f"{D}/cards/dreadmaw_pt.png").convert("RGBA").resize((745, 1040), Image.LANCZOS),
       "toski": Image.open(f"{D}/cards/toski_spg.png").convert("RGBA").resize((745, 1040), Image.LANCZOS)}
# destaques (coordenadas na carta 745×1040): d = texto escuro, l = texto claro
HL = {"dread_kw": [((62, 738, 226, 780), "d")], "dread_pt": [((580, 937, 676, 980), "d")],
      "toski_kw": [((62, 698, 298, 744), "l")], "toski_pt": [((598, 922, 684, 968), "l")]}
def realce(im, caixas):
    a = np.asarray(im).copy()
    for (x0, y0, x1, y1), modo in caixas:
        r = a[y0:y1, x0:x1, :3].astype(np.float32); lum = r.mean(axis=2)
        if modo == "d": k = np.clip(1 - lum / 120.0, 0, 1)[..., None]; cor = np.array([12, 150, 70])
        else: k = np.clip((lum - 120) / 135.0, 0, 1)[..., None]; cor = np.array([90, 255, 140])
        a[y0:y1, x0:x1, :3] = (r * (1 - k) + cor * k).astype(np.uint8)
        # moldura fina para o destaque ler em miniatura
    im2 = Image.fromarray(a); d = ImageDraw.Draw(im2)
    for (x0, y0, x1, y1), _ in caixas: d.rounded_rectangle((x0 - 8, y0 - 4, x1 + 8, y1 + 4), 10, outline=(40, 220, 110, 255), width=5)
    return im2
def var(card, keys):
    cx = [c for k in keys for c in HL[f"{card}_{k}"]]
    return realce(RAW[card], cx) if cx else RAW[card]
VAR = {}
for c in RAW:
    for ks in ((), ("kw",), ("pt",), ("kw", "pt")): VAR[(c, tuple(sorted(ks)))] = var(c, ks)

def fundo(im):
    art = im.convert("RGB").crop((20, 40, 725, 600))
    s = max(W / art.width, H / art.height) * 1.05
    big = art.resize((int(art.width * s), int(art.height * s)), Image.BILINEAR)
    x = (big.width - W) // 2; y = (big.height - H) // 2
    bg = big.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(40))
    return ImageEnhance.Color(ImageEnhance.Brightness(bg).enhance(0.62)).enhance(1.2).convert("RGBA")
BG = {k: fundo(RAW[k]) for k in RAW}

# ---------- tempos (roteiro do fundador; substituídos pelos tempos reais das vozes) ----------
FALAS = [  # id, texto da legenda, início, fim (prévia)
 ("L1", "Ele bloqueou com um indestrutível. Quantos *entram?*", 0.10, 1.45),
 ("L2", "Toski é *um* por *um* e *indestrutível.*", 1.55, 3.10),
 ("L3", "Mas a Bocarra é *seis* por *seis* e *atropela.*", 3.25, 4.95),
 ("L4", "*Seis* menos *um:* entram *cinco.*", 5.05, 7.20),
 ("L5", "Toski *vive.* O jogador toma *cinco.*", 8.00, 10.20),
 ("L6", "Indestrutível *sobrevive,* mas não segura o *excesso.*", 10.55, 13.20),
 ("L7", "Na sua mesa, indestrutível devia segurar tudo: *sim* ou *não?*", 13.55, 16.30),
 ("L8", "Escaneei os dois no *BINDER.* A mesa esquece; a coleção, *não.*", 16.60, 21.20),
]
PV = f"{D}/out/plano_v2.json"
if os.path.exists(PV):
    plano = json.load(open(PV)); FIM = plano[-1]["t1"]
else:
    plano = []
    for sid, txt, a, b in FALAS:
        ws = txt.split(); L = sum(len(w) for w in ws); t = a; out = []
        for w in ws:
            d = (b - a) * len(w) / L; out.append((w, t, t + d * 0.9)); t += d
        plano.append({"id": sid, "t0": a, "t1": b, "words": out})
    FIM = 21.5
def seg(sid): return next(p for p in plano if p["id"] == sid)
def T(sid, w=None):
    p = seg(sid)
    if w is None: return p["t0"]
    for x, s, e in p["words"]:
        if x.strip("*").lower().startswith(w.lower()): return s
    raise KeyError(w)

# cenas: (início, nome)
CENAS = [(0.0, "abre"), (T("L2"), "toski"), (T("L3"), "dread"), (T("L4"), "conta"), (T("L5"), "consequencia"),
         (T("L6"), "regra"), (T("L7"), "pergunta")]
FECHO_PADRAO = os.environ.get("FECHO_PADRAO") == "1"     # fundador 07/12 18:26: fecho padrão no lugar do scanner em falta
if FECHO_PADRAO:
    CENAS.append((FIM + 0.15, "fecho")); LOOP_T = FIM + 0.15 + 3.866667
    import glob
    _tmp = f"{D}/out/fecho_frames"
    if not os.path.isdir(_tmp):
        os.makedirs(_tmp); subprocess.run(f"ffmpeg -v error -i {os.environ.get('REPO', '/home/user/repo')}/comum/outro/outro_binder_916.mp4 {_tmp}/%03d.png", shell=True, check=True)
    FECHO_FR = sorted(glob.glob(f"{_tmp}/*.png"))
else:
    CENAS.append((T("L8"), "scanner")); LOOP_T = FIM + 0.25
TOTAL = LOOP_T + (0.0 if os.environ.get("SEM_LOOP") == "1" else 1.5)
CENAS.append((LOOP_T, "loop"))

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def cena(t):
    i = 0
    for k, (s, _) in enumerate(CENAS):
        if s <= t: i = k
    return i, CENAS[i][0], CENAS[i][1]

def cola(fr, im, s, cx, cy, ang=0.0):
    w, h = int(745 * s), int(1040 * s)
    c = im.resize((w, h), Image.LANCZOS)
    if ang: c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", (c.width + 100, c.height + 100), (0, 0, 0, 0))
    sh.paste((0, 0, 0, 160), (50, 50), c.getchannel("A")); sh = sh.filter(ImageFilter.GaussianBlur(24))
    fr.alpha_composite(sh, (int(cx - sh.width / 2 + 8), int(cy - sh.height / 2 + 20)))
    fr.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))

def caixa(fr, txt, cx, cy, font, pad=(30, 14), alpha=1.0, cor=CINZA):
    if alpha <= 0: return
    linhas = txt.split("\n"); d = ImageDraw.Draw(fr)
    lw = max(d.textlength(l, font=font) for l in linhas); asc, desc = font.getmetrics(); lh = asc + desc
    bw, bh = lw + 2 * pad[0], lh * len(linhas) + 2 * pad[1]; x0, y0 = cx - bw / 2, cy - bh / 2
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.rounded_rectangle((x0 + 4, y0 + 8, x0 + bw + 4, y0 + bh + 8), 20, fill=(0, 0, 0, int(110 * alpha)))
    od.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 20, fill=cor + (int(238 * alpha),), outline=(255, 255, 255, int(70 * alpha)), width=3)
    for k, l in enumerate(linhas):
        od.text((cx, y0 + pad[1] + lh * k + lh / 2), l, font=font, fill=(255, 255, 255, int(255 * alpha)), anchor="mm")
    fr.alpha_composite(ov)

def titulo(fr, txt, size=58, y=168):
    d = ImageDraw.Draw(fr); f = GB(size)
    while max(d.textlength(l, font=f) for l in txt.split("\n")) > W - 170: f = GB(f.size - 2)
    caixa(fr, txt, W / 2, y + (f.size * 0.6 if "\n" in txt else 0), f, pad=(34, 14))

def pergunta(fr, linhas, y=330, alpha=1.0):
    """o maior texto do quadro: branco com contorno, sem painel"""
    d = ImageDraw.Draw(fr); f = BF(128)
    while max(d.textlength(l, font=f) for l in linhas) > W - 120: f = BF(f.size - 4)
    for k, l in enumerate(linhas):
        d.text((W / 2, y + k * f.size * 1.02), l, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=11, stroke_fill="black")

def legenda(fr, t, y, tam=84):
    p = None
    for q in plano:
        if q["t0"] - 0.05 <= t <= q["t1"] + 0.1: p = q
    if not p: return
    blocos, cur = [], []
    for w in p["words"]:
        cur.append(w)
        if len(cur) == 3 or w[0].rstrip("*").endswith((".", "!", "?", ":", ",", ";")): blocos.append(cur); cur = []
    if cur: blocos.append(cur)
    b = None
    for bl in blocos:
        if t >= bl[0][1] - 0.04: b = bl
    if b is None or t > b[-1][2] + 0.35: return
    d = ImageDraw.Draw(fr)
    pal = [(w.replace("*", "").upper(), "*" in w) for w, s, e in b]
    txt = " ".join(x for x, _ in pal)
    while d.textlength(txt, font=BF(tam)) > W - 160: tam -= 4
    pop = 1 + 0.1 * max(0, 1 - (t - b[0][1]) / 0.1); f = BF(tam * pop); sp = d.textlength(" ", font=f)
    larg = [d.textlength(x, font=f) for x, _ in pal]; x = W / 2 - (sum(larg) + sp * (len(pal) - 1)) / 2
    for (x_, marc), lw in zip(pal, larg):
        d.text((x + lw / 2, y), x_, font=f, fill=AMARELO if marc else "white", anchor="mm", stroke_width=8, stroke_fill="black")
        x += lw + sp

# contador de vida: posição e tamanho fixos (canto inferior esquerdo, acima da interface)
VX, VY = 220, 1430
def vida(fr, txt, cor=BRANCO, pop=1.0, extra=None):
    d = ImageDraw.Draw(fr)
    d.text((VX, VY - 92), "VIDA DELE", font=GB(32), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    d.text((VX, VY), txt, font=BF(150 * pop), fill=cor, anchor="mm", stroke_width=10, stroke_fill="black")
    if extra: d.text((VX + 150, VY), extra[0], font=BF(extra[1]), fill=extra[2], anchor="lm", stroke_width=10, stroke_fill="black")

# enquadramentos
ABRE = {"dread": (0.72, 470, 925, 0), "toski": (0.42, 835, 760, 6)}       # Toski à frente, sobre a arte da direita
SOLO = (1.10, 540, 950)                                                   # 820 px = 76 % da largura
LADO = {"dread": (0.60, 292, 760), "toski": (0.60, 788, 760)}             # lado a lado, sem se tocarem

def punch(t, t0, d=0.18, amp=0.04):
    x = (t - t0) / d
    return 1 + amp * max(0, 1 - x) if x >= 0 else 1

def quadro(t):
    i, t0, nome = cena(t)
    fr = BG["toski" if nome in ("toski", "regra", "pergunta") else "dread"].copy()
    if nome in ("abre", "loop"):
        loop = nome == "loop"
        for c in ("dread", "toski"):
            s, cx, cy, ang = ABRE[c]; cola(fr, RAW[c], s * (punch(t, t0, .2, .03) if c == "toski" else 1), cx, cy, ang)
        if loop:
            pergunta(fr, ["BLOQUEOU.", "ENTRARAM 5."])
            p = ease((t - t0) / 0.2); vida(fr, "40", extra=("−5", 150 * (0.6 + 0.4 * p), VERMELHO))
        else:
            pergunta(fr, ["BLOQUEOU COM INDESTRUTÍVEL.", "QUANTOS ENTRAM?"])
            q = 1 + 0.08 * math.sin(t * 9)                       # o «?» pulsa: informação viva sem dar a resposta
            vida(fr, "40", extra=("−?", 150 * q, VERMELHO))
        if not loop: legenda(fr, t, 1640, 66) if False else None
    elif nome in ("toski", "dread"):
        s, cx, cy = SOLO; ks = []
        if nome == "toski":
            if t >= T("L2", "um"): ks.append("pt")
            if t >= T("L2", "indestrut"): ks.append("kw")
            titulo(fr, "TOSKI 1/1") if False else None
        else:
            if t >= T("L3", "seis"): ks.append("pt")
            if t >= T("L3", "atropela"): ks.append("kw")
        last = max([T(seg(nome == "toski" and "L2" or "L3")["id"])] + [T("L2", "um") if nome == "toski" else T("L3", "seis")] * ("pt" in ks)
                   + [T("L2", "indestrut") if nome == "toski" else T("L3", "atropela")] * ("kw" in ks))
        z = punch(t, last, 0.2, 0.035)
        cola(fr, VAR[(nome, tuple(sorted(ks)))], s * z, cx, cy)
        titulo(fr, "TOSKI 1/1" if nome == "toski" else "BOCARRA 6/6", 60, 150)
        legenda(fr, t, 282, 76)
    elif nome in ("conta", "consequencia"):
        for c in ("dread", "toski"):
            s, cx, cy = LADO[c]; cola(fr, RAW[c], s, cx, cy)
        if nome == "conta":
            b1, b2, b3 = T("L4", "seis"), T("L4", "menos"), T("L4", "cinco")
            d = ImageDraw.Draw(fr)
            if t < b3:
                txt = "6" + (" − 1" if t >= b2 else "")
                caixa(fr, txt, W / 2, 1250, GB(150 * punch(t, b2 if t >= b2 else b1, .15, .12)), pad=(50, 10))
            else:
                k = ease((t - b3) / 0.18)
                caixa(fr, "6 − 1 =", W / 2, 1180, GB(96), pad=(40, 8))
                f = BF(300 * (0.6 + 0.4 * k) * punch(t, b3 + 0.18, .2, .08))
                d = ImageDraw.Draw(fr); d.text((W / 2, 1420), "5", font=f, fill=AMARELO, anchor="mm", stroke_width=16, stroke_fill="black")
            titulo(fr, "A CONTA", 56, 150)
            legenda(fr, t, 282, 76)
        else:
            a0 = T("L5"); k = ease((t - a0) / 0.4)
            # seta única do excesso: da Bocarra ao contador
            ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            p0, p1 = (300, 1075), (VX + 40, VY - 135); n = 30; pts = []
            for j in range(int(n * k) + 1):
                u = j / n; pts.append((p0[0] + (p1[0] - p0[0]) * u + 90 * math.sin(math.pi * u), p0[1] + (p1[1] - p0[1]) * u))
            if len(pts) > 1:
                od.line(pts, fill=(0, 0, 0, 170), width=26, joint="curve"); od.line(pts, fill="white", width=14, joint="curve")
            if k > .98:
                (xa, ya), (xb, yb) = pts[-3], pts[-1]; a = math.atan2(yb - ya, xb - xa)
                od.polygon([(xb + 34 * math.cos(a), yb + 34 * math.sin(a)), (xb + 30 * math.cos(a + 2.4), yb + 30 * math.sin(a + 2.4)),
                            (xb + 30 * math.cos(a - 2.4), yb + 30 * math.sin(a - 2.4))], fill="white", outline="black")
            fr.alpha_composite(ov)
            if k > .5: caixa(fr, "5", pts[len(pts) // 2][0] + 60, pts[len(pts) // 2][1], BF(80), pad=(24, 4))
            cnt = 0.4 + a0; v = 40 - int(max(0, min(5, (t - cnt) / 0.5 * 5 + 0.999)))
            vida(fr, str(v), VERMELHO if 35 <= v < 40 and t - cnt < 1.1 else BRANCO, punch(t, cnt + 0.5, .2, .2))
            if t >= T("L5", "vive"): caixa(fr, "VIVO", 788, 1110, GB(40), pad=(24, 8))
            titulo(fr, "TOSKI VIVE. O JOGADOR TOMA 5.", 50, 150)
            legenda(fr, t, 282, 76)
    elif nome == "regra":
        s, cx, cy = SOLO; z = punch(t, T("L6", "sobrevive"), .2, .04) * punch(t, T("L6", "excesso"), .2, .04)
        cola(fr, VAR[("toski", ("kw",))], s * z, cx, cy)
        # caixa cinza sobre a arte da carta grande (não tapa o texto de regras)
        caixa(fr, "INDESTRUTÍVEL SOBREVIVE.", W / 2, 700, GB(54), pad=(34, 14))
        if t >= T("L6", "mas"): caixa(fr, "NÃO SEGURA O EXCESSO.", W / 2, 810, GB(54), pad=(34, 14), alpha=ease((t - T("L6", "mas")) / 0.12))
        legenda(fr, t, 282, 76)
    elif nome == "pergunta":
        cola(fr, RAW["toski"], 0.6 * punch(t, t0, .2, .04) * punch(t, T("L7", "indestrut"), .2, .05) * punch(t, T("L7", "tudo"), .2, .04), 540, 740)
        caixa(fr, "VIVO", 540, 1100, GB(40), pad=(24, 8))
        vida(fr, "35")
        for lab, x, tt in (("SIM", 600, T("L7", "sim")), ("NÃO", 880, T("L7", "não"))):
            lw = ImageDraw.Draw(fr).textlength(lab, font=BF(96)); pp = punch(t, tt, .2, .12); f = BF(96 * pp); lw = ImageDraw.Draw(fr).textlength(lab, font=f); caixa(fr, lab, x, 1430, f, pad=((250 * pp - lw) / 2, 6 * pp), cor=CINZA)
        titulo(fr, "INDESTRUTÍVEL DEVIA SEGURAR TUDO?", 50, 150)
        legenda(fr, t, 282, 76)
    elif nome == "fecho":
        k = min(len(FECHO_FR) - 1, int((t - t0) * FPS)); fr = Image.open(FECHO_FR[k]).convert("RGBA")
    elif nome == "scanner":
        if SCAN_DIR:
            fs = sorted(os.listdir(SCAN_DIR)); k = min(len(fs) - 1, int((t - t0) * FPS))
            im = Image.open(f"{SCAN_DIR}/{fs[k]}").convert("RGBA"); s = min(880 / im.width, 1240 / im.height)
            im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
            m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width, im.height), 32, fill=255)
            fr.paste(im, ((W - im.width) // 2, 300 + (1240 - im.height) // 2), m)
        else:
            fr = Image.new("RGBA", (W, H), (20, 20, 24, 255))
            caixa(fr, "ATIVO EM FALTA:\nGRAVAÇÃO REAL DO SCANNER\nCOM AS DUAS CARTAS", W / 2, 900, GB(48), cor=(120, 30, 30))
        titulo(fr, "OS DOIS, DIRETO PRA COLEÇÃO", 52, 150)
        legenda(fr, t, 1640 if SCAN_DIR else 1250, 70)
    if nome == "abre": legenda(fr, t, 1640, 0) if False else None
    return fr.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        for s in map(float, sys.argv[2:]): quadro(s).save(f"{D}/out/v2_{s:05.2f}.png")
        raise SystemExit
    out = sys.argv[1]; n = int(round(TOTAL * FPS))
    aud = f"{D}/out/audio_v2.wav"
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - "
                         + (f"-i {aud} -c:a aac -b:a 192k -shortest " if os.path.exists(aud) else "")
                         + f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart {D}/out/{out}", shell=True, stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(quadro(k / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", out, round(TOTAL, 2))
