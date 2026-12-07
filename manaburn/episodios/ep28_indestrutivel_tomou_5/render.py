"""MB-EP28 «Um indestrutível bloqueou. Mesmo assim, entraram 5 de dano.» — formato Narração (gramática do MB-EP27 v2).
Cartas reais grandes sobre a arte desfocada; informação escrita só em caixa cinza com texto branco (sem painel amarelo);
trecho de regra a verde na carta; legenda palavra a palavra; contador «VIDA DELE»; scanner real no fim (gravação do fundador).
Uso: python3 render.py prev t1 t2 …   |   python3 render.py   (corpo + fecho)
Lê out/plano.json, out/mix_medidas.json e (para o vídeo) out/audio.wav. SCAN=<mp4> usa a gravação real do scanner.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
D = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get("REPO", "/home/user/repo")
OUTRO = f"{REPO}/comum/outro/outro_binder_916.mp4"
SCAN = os.environ.get("SCAN")           # gravação real do scanner (as duas cartas)
PREVIA = os.environ.get("PREVIA") == "1"
plano = json.load(open(f"{D}/out/plano.json"))
FIM_VOZ = json.load(open(f"{D}/out/mix_medidas.json"))["fim_voz_s"]; HOLD = 0.45

F = lambda n, s: ImageFont.truetype(f"{D}/fonts/{n}", s)
_fc = {}
def BF(s):
    if s not in _fc: _fc[s] = F("Bangers.ttf", s)
    return _fc[s]
def GB(s):
    k = ("g", s)
    if k not in _fc: _fc[k] = F("Geist-Bold.ttf", s)
    return _fc[k]
AMARELO = (255, 216, 74); VERMELHO = (255, 70, 70); CINZA = (52, 52, 56)

RAW = {"dread": Image.open(f"{D}/cards/dreadmaw.png").convert("RGBA").resize((745, 1040), Image.LANCZOS),
       "toski": Image.open(f"{D}/cards/toski_spg.png").convert("RGBA").resize((745, 1040), Image.LANCZOS)}
# trechos a verde (coordenadas na carta 745×1040; medidas no PNG): modo d = texto escuro, l = texto claro
HL = {"dread": [((60, 722, 208, 762), "d"), ((583, 935, 678, 980), "d")],      # Trample · 6/6
      "toski": [((62, 698, 298, 744), "l"), ((598, 922, 684, 968), "l")]}      # Indestructible · 1/1
def realce(im, caixas):
    a = np.asarray(im).copy()
    for (x0, y0, x1, y1), modo in caixas:
        r = a[y0:y1, x0:x1, :3].astype(np.float32); lum = r.mean(axis=2)
        if modo == "d":
            k = np.clip(1 - lum / 120.0, 0, 1)[..., None]; cor = np.array([12, 150, 70])
        else:
            k = np.clip((lum - 120) / 135.0, 0, 1)[..., None]; cor = np.array([90, 255, 140])
        a[y0:y1, x0:x1, :3] = (r * (1 - k) + cor * k).astype(np.uint8)
    return Image.fromarray(a)
VAR = {k: realce(RAW[k], HL[k]) for k in RAW}

def fundo(im):
    art = im.convert("RGB").crop((20, 40, 725, 600))
    s = max(W / art.width, H / art.height) * 1.05
    big = art.resize((int(art.width * s), int(art.height * s)), Image.BILINEAR)
    x = (big.width - W) // 2; y = (big.height - H) // 2
    bg = big.crop((x, y, x + W, y + H)).filter(ImageFilter.GaussianBlur(40))
    bg = ImageEnhance.Brightness(bg).enhance(0.8)
    return ImageEnhance.Color(bg).enhance(1.3).convert("RGBA")
BG = {k: fundo(RAW[k]) for k in RAW}

# ---------- tempos ----------
def seg(sid): return next(p for p in plano if p["id"] == sid)
def T(sid, i=None):
    p = seg(sid)
    if i is None: return p["t0"]
    if isinstance(i, str): i = next(k for k, w in enumerate(p["words"]) if w[0].strip("*").lower().startswith(i.lower()))
    return p["words"][i][1]

S0 = 992 / 745; CX0, CY0 = 540, 905
DUO = {"dread": (0.9, 400, 880, -2), "toski": (0.6, 808, 745, 5)}

# planos: (t, layout, carta, realce, etiqueta)
SHOTS = [
 (0.0, "duo", None, False, "BLOQUEOU. ENTRARAM 5."),
 (T("B2"), "solo", "toski", False, "TOSKI É INDESTRUTÍVEL"),
 (T("B2", "esquilo"), "solo", "toski", True, "TOSKI É INDESTRUTÍVEL"),
 (T("M1"), "solo", "dread", False, "SÓ TEM UM DETALHE: ATROPELAR"),
 (T("M1", "Só"), "solo", "dread", True, "SÓ TEM UM DETALHE: ATROPELAR"),
 (T("M2"), "duo", None, False, "A CONTA"),
 (T("M3"), "duo", None, False, "INDESTRUTÍVEL SOBREVIVE.\nNÃO SEGURA O EXCESSO."),
 (T("B3"), "duo", None, False, "INDESTRUTÍVEL DEVIA SEGURAR TUDO?"),
 (T("M4"), "scan", None, False, "OS DOIS, DIRETO PRA COLEÇÃO"),
]
EQ = [(T("M2", "Seis"), "6"), (T("M2", "Um"), "− 1"), (T("M2", "Sobram"), "= 5")]
SETA1 = T("M3", "um")          # 1 de dano letal no Toski
SETA5 = T("M3", "resto")       # 5 passam para o jogador
SIM, NAO = T("B3", "sim"), T("B3", "não")
ENTRADA = 0.30

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def shot_at(t):
    i = 0
    for k, s in enumerate(SHOTS):
        if s[0] <= t: i = k
    return i

def cola(fr, im, s, cx, cy, ang=0.0, alpha=1.0):
    w, h = int(745 * s), int(1040 * s)
    c = im.resize((w, h), Image.LANCZOS)
    if ang: c = c.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        c.putalpha(c.getchannel("A").point(lambda v: int(v * alpha)))
    fr.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height / 2)))
def sombra(fr, s, cx, cy, ang=0.0):
    w, h = int(745 * s), int(1040 * s)
    sh = Image.new("RGBA", (w + 120, h + 120), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((60, 60, w + 60, h + 60), int(40 * s), fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    if ang: sh = sh.rotate(ang, expand=True)
    fr.alpha_composite(sh, (int(cx - sh.width / 2 + 10), int(cy - sh.height / 2 + 22)))

def caixa(fr, txt, cx, cy, font, pad=(30, 16), alpha=1.0, cor=CINZA):
    """caixa cinza com texto branco (regra de 05/12/2026)"""
    if alpha <= 0: return
    linhas = txt.split("\n"); d = ImageDraw.Draw(fr)
    lw = max(d.textlength(l, font=font) for l in linhas); asc, desc = font.getmetrics(); lh = asc + desc
    bw, bh = lw + 2 * pad[0], lh * len(linhas) + 2 * pad[1]
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    x0, y0 = cx - bw / 2, cy - bh / 2
    od.rounded_rectangle((x0 + 4, y0 + 8, x0 + bw + 4, y0 + bh + 8), 18, fill=(0, 0, 0, int(110 * alpha)))
    od.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 18, fill=cor + (int(236 * alpha),), outline=(255, 255, 255, int(70 * alpha)), width=3)
    for k, l in enumerate(linhas):
        od.text((cx, y0 + pad[1] + lh * k + lh / 2), l, font=font, fill=(255, 255, 255, int(255 * alpha)), anchor="mm")
    fr.alpha_composite(ov)
    return (x0, y0, x0 + bw, y0 + bh)

def etiqueta(fr, txt):
    if not txt: return
    f = GB(50 if "\n" not in txt else 44)
    d = ImageDraw.Draw(fr)
    while max(d.textlength(l, font=f) for l in txt.split("\n")) > W - 160: f = GB(f.size - 2)
    caixa(fr, txt, W / 2, 175 + (28 if "\n" in txt else 0), f, pad=(32, 14))

def blocos(ws):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or w[0].rstrip("*").endswith((".", "!", "?", ":", "…", ",", ";")):
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def legenda(fr, t, y):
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
    txt = " ".join(x for x, _ in pal); tam = 100
    while d.textlength(txt, font=BF(tam)) > W - 130: tam -= 4
    pop = 1 + 0.12 * max(0, 1 - (t - b[0][1]) / 0.12)
    f = BF(int(tam * pop)); sp = d.textlength(" ", font=f)
    larg = [d.textlength(x, font=f) for x, _ in pal]
    x = W / 2 - (sum(larg) + sp * (len(pal) - 1)) / 2
    for (x_, marc), lw in zip(pal, larg):
        d.text((x + lw / 2, y), x_, font=f, fill=AMARELO if marc else "white", anchor="mm", stroke_width=9, stroke_fill="black")
        x += lw + sp

# ---------- contador de vida (exemplo de mesa: 40) ----------
VIDA_Y = 1462
def vida(fr, t, val, golpe_t=None, mostra_golpe=False):
    d = ImageDraw.Draw(fr)
    d.text((W / 2, VIDA_Y - 82), "VIDA DELE", font=GB(30), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    pop = 1.0; cor = "white"
    if golpe_t is not None and t >= golpe_t:
        pop = 1 + 0.3 * max(0, 1 - (t - golpe_t) / 0.22); cor = VERMELHO if t - golpe_t < 0.6 else "white"
    d.text((W / 2, VIDA_Y + 4), str(val), font=BF(int(140 * pop)), fill=cor, anchor="mm", stroke_width=10, stroke_fill="black")
    if mostra_golpe:
        d.text((W / 2 + 120, VIDA_Y - 6), "−5", font=BF(96), fill=VERMELHO, anchor="lm", stroke_width=8, stroke_fill="black")

def seta(fr, p0, p1, k, rot, curva=0):
    """seta branca que se desenha de p0 até p1 (k = 0..1), com o número numa caixa cinza"""
    if k <= 0: return
    n = 40; pts = []
    for j in range(int(n * k) + 1):
        u = j / n
        x = p0[0] + (p1[0] - p0[0]) * u + curva * math.sin(math.pi * u)
        y = p0[1] + (p1[1] - p0[1]) * u
        pts.append((x, y))
    ov = Image.new("RGBA", fr.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.line(pts, fill=(0, 0, 0, 170), width=26, joint="curve")
    od.line(pts, fill=(255, 255, 255, 255), width=14, joint="curve")
    if k >= 0.999 and len(pts) > 2:
        (xa, ya), (xb, yb) = pts[-3], pts[-1]; a = math.atan2(yb - ya, xb - xa)
        tri = [(xb + 34 * math.cos(a), yb + 34 * math.sin(a)),
               (xb + 30 * math.cos(a + 2.4), yb + 30 * math.sin(a + 2.4)),
               (xb + 30 * math.cos(a - 2.4), yb + 30 * math.sin(a - 2.4))]
        od.polygon(tri, fill="white", outline="black")
    fr.alpha_composite(ov)
    m = pts[len(pts) // 2] if k >= 0.5 else None
    if m: caixa(fr, rot, m[0], m[1], BF(78), pad=(26, 6))

def duo(fr, t, t0, nova, treme=0.0, hl=()):
    p = (t - t0) / ENTRADA if nova else 9
    for nome in ("dread", "toski"):
        s, cx, cy, ang = DUO[nome]
        e = ease(p)
        dx = (-700 if nome == "dread" else 700) * (1 - e)
        if nome == "toski" and treme: cx += treme
        sombra(fr, s, cx + dx, cy, ang)
        cola(fr, (VAR if nome in hl else RAW)[nome], s * (1.03 if nome in hl else 1), cx + dx, cy, ang * (1 + 2 * (1 - e)))

def scanner(fr, t, t0):
    """Gravação real do scanner do BINDER Vision (as duas cartas). Sem ela: aviso de prévia."""
    if SCAN and os.path.exists(f"{D}/out/scan_frames"):
        fs = sorted(os.listdir(f"{D}/out/scan_frames"))
        k = min(len(fs) - 1, int((t - t0) * FPS))
        im = Image.open(f"{D}/out/scan_frames/{fs[k]}").convert("RGBA")
        s = min(860 / im.width, 1330 / im.height)
        im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        x, y = (W - im.width) // 2, 300 + (1330 - im.height) // 2
        sh = Image.new("RGBA", fr.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x - 6, y - 6, x + im.width + 6, y + im.height + 6), 36, fill=(0, 0, 0, 200))
        fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width, im.height), 30, fill=255)
        fr.paste(im, (x, y), m)
    else:
        duo(fr, t, t0, False)
        caixa(fr, "PRÉVIA · AQUI ENTRA A GRAVAÇÃO REAL\nDO SCANNER COM AS DUAS CARTAS", W / 2, 1460, GB(34), cor=(120, 30, 30))

def quadro(t):
    i = shot_at(t); t0, lay, card, hl, lab = SHOTS[i]
    prev = SHOTS[i - 1] if i > 0 else None
    nova = prev is None or (prev[1], prev[2]) != (lay, card)
    if i == 0: nova = False                                  # quadro 0 já completo (gancho)
    base = card or "dread"
    fr = BG[base].copy()
    if nova and prev and t - t0 < ENTRADA:
        fr = Image.blend(BG[prev[2] or "dread"], BG[base], ease((t - t0) / ENTRADA))
    cap_y = 880
    if lay == "solo":
        p = (t - t0) / ENTRADA
        im = VAR[card] if hl else RAW[card]
        if nova and p < 1:
            e = ease(p); ang = (14 if i % 2 else -14) * (1 - e); ox = (760 if i % 2 else -760) * (1 - e)
            sombra(fr, S0, CX0 + ox, CY0 + 200 * (1 - e), ang); cola(fr, im, S0 * (1.1 - 0.1 * e), CX0 + ox, CY0 + 200 * (1 - e), ang)
        else:
            z = 1 + 0.025 * min(1, (t - t0) / 3)              # aproximação lenta
            sombra(fr, S0 * z, CX0, CY0); cola(fr, im, S0 * z, CX0, CY0)
    elif lay == "duo":
        cap_y = 340
        treme = 0.0
        if t0 == T("M3") and SETA1 <= t < SETA1 + 0.35: treme = 14 * math.sin((t - SETA1) * 70) * (1 - (t - SETA1) / 0.35)
        hl_duo = ()
        if t0 == T("M3"): hl_duo = ("toski",) + (("dread",) if t >= T("M3", "dano") else ())
        if t0 == T("M2"): hl_duo = (("dread",) if t >= T("M2", "Seis") else ()) + (("toski",) if t >= T("M2", "Um") else ())
        duo(fr, t, t0, nova, treme, hl_duo)
        if t0 == 0.0:                                        # gancho: vida já caiu 5
            vida(fr, t, 35, golpe_t=T("B1", "CINCO"), mostra_golpe=True)
        elif t0 == T("M2"):
            ys = 1462; d = ImageDraw.Draw(fr)
            txt = " ".join(s for tt, s in EQ if t >= tt)
            if txt:
                box = caixa(fr, txt, W / 2, ys, GB(128), pad=(50, 12))
        elif t0 == T("M3"):
            k1 = ease((t - SETA1) / 0.35); k5 = ease((t - SETA5) / 0.45)
            seta(fr, (330, 640), (700, 700), k1, "1", curva=-50)
            seta(fr, (900, 1070), (650, 1420), k5, "5", curva=40)
            vida(fr, t, 35 if t >= SETA5 + 0.45 else 40, golpe_t=SETA5 + 0.45)
            if t >= SETA1 + 0.35:
                caixa(fr, "SOBREVIVE", 808, 1095, GB(36), alpha=ease((t - SETA1 - 0.35) / 0.2))
        elif t0 == T("B3"):
            vida(fr, t, 35)
            caixa(fr, "SOBREVIVE", 808, 1095, GB(36))
            if t >= SIM: caixa(fr, "SIM", W / 2 - 290, VIDA_Y, BF(88), pad=(40, 4), alpha=ease((t - SIM) / 0.15))
            if t >= NAO: caixa(fr, "NÃO", W / 2 + 290, VIDA_Y, BF(88), pad=(40, 4), alpha=ease((t - NAO) / 0.15))
            cap_y = 340
    else:
        cap_y = 1700 if (SCAN and os.path.exists(f"{D}/out/scan_frames")) else 1290
        scanner(fr, t, t0)
    if i == 0 and t < 0.5:
        fr.alpha_composite(Image.new("RGBA", fr.size, (255, 140, 30, int(80 * (1 - t / 0.5)))))
    etiqueta(fr, lab)
    legenda(fr, t, cap_y)
    if PREVIA:
        ImageDraw.Draw(fr).text((W - 40, 1880), "PRÉVIA SEM VOZ", font=GB(30), fill=(255, 255, 255, 200), anchor="rm")
    return fr.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "prev":
        for s in map(float, sys.argv[2:]): quadro(s).save(f"{D}/out/q_{s:05.2f}.png")
        raise SystemExit
    nome = sys.argv[1] if len(sys.argv) > 1 else "MB_EP28_916.mp4"
    n = int(round((FIM_VOZ + HOLD) * FPS))
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - "
                         f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p {D}/out/corpo.mp4", shell=True, stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(quadro(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    aud = f"{D}/out/audio.wav"
    amap = f"-i {aud} -map 2:a -c:a aac -b:a 192k" if os.path.exists(aud) and not PREVIA else "-f lavfi -i anullsrc=r=48000:cl=stereo -map 2:a -c:a aac"
    subprocess.run(f"ffmpeg -v error -y -i {D}/out/corpo.mp4 -i {OUTRO} {amap} "
                   f"-filter_complex \"[0:v][1:v]concat=n=2:v=1:a=0[v]\" -map \"[v]\" -c:v libx264 -preset veryfast -crf 18 "
                   f"-pix_fmt yuv420p -r 30 -shortest -movflags +faststart {D}/out/{nome}", shell=True, check=True)
    print("ok", nome)
