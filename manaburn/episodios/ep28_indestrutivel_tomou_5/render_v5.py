"""MB-EP28 v5 — MONTAGEM FINAL 10/10 (fundador 07/12/2026 19:28). 18–19 s, 30 fps, payoff (= 5) até 7 s.
Um texto principal por bloco (sem legenda de palavras por baixo), formato carta em close (sem TV/chassi),
scanner = gravação real do fecho com a Iron Man Armor trocada pela Bocarra e depois pelo Toski (scan_comp.py),
sem preço, sem Confirmar e sem card final; loop: o último quadro é o quadro 0.
Uso: python3 render_v5.py prev t1 t2 …  |  python3 render_v5.py saida.mp4"""
import json, math, os, subprocess, sys
os.environ.setdefault("FECHO_PADRAO", "1")
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
_argv = sys.argv; sys.argv = ["x"]; import render_v2 as R; sys.argv = _argv
from render_v2 import W, H, FPS, RAW, VAR, BG, cola, caixa, titulo, pergunta, vida, punch, ease, BF, GB, AMARELO, VERMELHO, BRANCO, CINZA, ABRE, SOLO, LADO, VX, VY
ABRE = {"dread": (0.85, 400, 880, 0), "toski": (0.50, 835, 1000, 5)}   # Toski à frente só na borda direita: não tapa a Bocarra
P = json.load(open(f"{D}/out/plano_v5.json")); FALAS = P["falas"]; EV = P["eventos"]
SCAN_T, LOOP_T, TOTAL = P["scanner_t0"], P["loop_t0"], P["duracao_s"]
def T(sid, w=None):
    p = next(q for q in FALAS if q["id"] == sid)
    if w is None: return p["t0"]
    return next(s for x, s, e in p["words"] if x.lower().startswith(w.lower()))
CENAS = [(0.0, "abre"), (T("L2"), "toski"), (T("L3"), "dread"), (T("L4"), "conta"), (T("L5"), "regra"),
         (T("L7"), "pergunta"), (SCAN_T, "scanner"), (LOOP_T, "loop")]
def cena(t):
    i = 0
    for k, (s, _) in enumerate(CENAS):
        if s <= t: i = k
    return CENAS[i][0], CENAS[i][1]

# ---------- abertura / loop ----------
IMPACTO = EV["bloqueio"]
def abre_base(tau):
    """enquadramento inicial no instante tau da abertura (0 = quadro 0: Bocarra sozinha, Toski fora)"""
    fr = BG["dread"].copy()
    s, cx, cy, ang = ABRE["dread"]; z = 0.92 + 0.08 * ease(tau / IMPACTO)          # punch-in da Bocarra até à pancada
    sh = 0
    if IMPACTO <= tau < IMPACTO + 0.18: sh = 14 * math.sin((tau - IMPACTO) * 90) * (1 - (tau - IMPACTO) / 0.18)
    cola(fr, RAW["dread"], s * z, cx + sh, cy)
    s2, cx2, cy2, ang2 = ABRE["toski"]
    u = max(0.0, min(1.0, (tau - 0.12) / (IMPACTO - 0.12)))                        # Toski entra pela direita e bloqueia
    if u > 0:
        x = 1450 + (cx2 - 1450) * (u ** 2)
        cola(fr, RAW["toski"], s2 * punch(tau, IMPACTO, .2, .05), x + sh, cy2, ang2 + 14 * (1 - u))
    return fr
def textos_abre(fr, t):
    pergunta(fr, ["BLOQUEOU COM INDESTRUTÍVEL.", "QUANTOS ENTRAM?"])
    q = 1 + 0.08 * math.sin(t * 9); vida(fr, "40", extra=("−?", 150 * q, VERMELHO))
def textos_loop(fr, t, t0):
    pergunta(fr, ["BLOQUEOU.", "ENTRARAM 5."])
    p = ease((t - t0) / 0.2); vida(fr, "40", extra=("−5", 150 * (0.6 + 0.4 * p) * punch(t, t0, .25, .15), VERMELHO))

# ---------- scanner ----------
SC = {c: [Image.open(f"{D}/scan5/{c}/{f:03d}.png").convert("RGB") for f in range(3, 25)] for c in ("dread", "toski")}
FUNDO_APP = (5, 10, 16)
def scan_img(c, x):
    fs = SC[c]; x = max(0.0, min(len(fs) - 1.0, x)); i = int(x); a = x - i
    im = fs[i] if a < 0.01 or i + 1 >= len(fs) else Image.blend(fs[i], fs[i + 1], a)
    im = im.copy(); d = ImageDraw.Draw(im)
    d.rectangle((0, 1600, W, H), fill=FUNDO_APP); d.rectangle((0, 0, W, 150), fill=FUNDO_APP)                                     # tira a frase do app por baixo do telemóvel
    return im
VEL = float(os.environ.get("SCAN_VEL", 0.6)); HOLD1 = float(os.environ.get("SCAN_HOLD1", 0.5))
LOGO = P.get("logo", False)
import glob
FECHO_FR = sorted(glob.glob(f"{D}/out/fecho_frames/*.png"))
def scanner(t):
    dt = t - SCAN_T; dur1 = 22 / FPS / VEL + HOLD1
    if dt < dur1: c, x, z0 = "dread", dt * FPS * VEL, dt
    else: c, x, z0 = "toski", 5 + (dt - dur1) * FPS * VEL, dt - dur1
    im = scan_img(c, x)
    z = 1 + 0.03 * min(1, z0 / 1.6)                                                 # aproximação lenta, centro na carta
    w, h = int(W * z), int(H * z); im = im.resize((w, h), Image.LANCZOS)
    fr = Image.new("RGBA", (W, H), FUNDO_APP + (255,)); fr.paste(im, (int(540 - 540 * z), int(1000 - 900 * z)))
    if dt < 0.12: fr = Image.blend(Image.new("RGBA", (W, H), FUNDO_APP + (255,)), fr, dt / 0.12)
    if abs(dt - dur1) < 0.07:                                                       # corte com clarão curto entre as cartas
        fl = 1 - abs(dt - dur1) / 0.07; fr = Image.blend(fr, Image.new("RGBA", (W, H), (230, 255, 240, 255)), 0.55 * fl)
    titulo(fr, "ESCANEIA AS SUAS CARTAS", 60, 190)
    d = ImageDraw.Draw(fr); d.text((W / 2, 1735), "BINDER Vision", font=GB(44), fill=(60, 220, 120), anchor="mm")
    return fr

def chip(fr, lab, x, y, tt, t):
    pp = punch(t, tt, .2, .12); f = BF(96 * pp); lw = ImageDraw.Draw(fr).textlength(lab, font=f)
    caixa(fr, lab, x, y, f, pad=((280 * pp - lw) / 2, 6 * pp), cor=CINZA)

def quadro(t):
    t0, nome = cena(t)
    if nome == "loop" and LOGO:                                                       # v6: logo do fecho padrão, sem as cartas
        k = min(len(FECHO_FR) - 1, 45 + int((t - t0) * FPS)); return Image.open(FECHO_FR[k]).convert("RGB")
    if nome == "abre":
        fr = abre_base(t); textos_abre(fr, t)
    elif nome == "loop":
        fim = TOTAL - 1 / FPS; u = max(0.0, min(1.0, (t - (fim - 0.3)) / 0.3))
        tau = IMPACTO + 0.6 if u == 0 else (IMPACTO + 0.05) * (1 - u)                   # nos últimos 0,3 s volta ao quadro 0
        a = abre_base(tau); textos_loop(a, t, t0)
        if u > 0:
            b = abre_base(tau); textos_abre(b, 0.0); fr = Image.blend(a, b, ease(u)) if u < 1 else b
        else: fr = a
    elif nome in ("toski", "dread"):
        fr = BG[nome].copy(); s, cx, cy = SOLO; ks = []; L = "L2" if nome == "toski" else "L3"
        b1, b2 = (T("L2", "um"), T("L2", "indestrut")) if nome == "toski" else (T("L3", "seis"), T("L3", "atropela"))
        if t >= b1: ks.append("pt")
        if t >= b2: ks.append("kw")
        z = punch(t, t0, .2, .05) * punch(t, b1, .2, .035) * punch(t, b2, .2, .035)
        cola(fr, VAR[(nome, tuple(sorted(ks)))], s * z, cx, cy + 40)
        titulo(fr, "TOSKI 1/1" if nome == "toski" else "BOCARRA 6/6", 64, 190)
    elif nome == "conta":
        fr = BG["dread"].copy()
        for c in ("dread", "toski"):
            s, cx, cy = LADO[c]; cola(fr, RAW[c], s, cx, cy - 60)
        b1, b2, b3 = EV["seis"], EV["menos"], EV["igual5"]
        if t < b3:
            txt = "6" + (" − 1" if t >= b2 else "")
            caixa(fr, txt, W / 2 + 120, 1260, GB(150 * punch(t, b2 if t >= b2 else b1, .15, .12)), pad=(50, 10))
            vida(fr, "40")
        else:
            k = ease((t - b3) / 0.18)
            caixa(fr, "6 − 1 =", W / 2 + 120, 1150, GB(96), pad=(40, 8))
            d = ImageDraw.Draw(fr); d.text((W / 2 + 120, 1420), "5", font=BF(330 * (0.6 + 0.4 * k) * punch(t, b3 + 0.18, .2, .08)), fill=AMARELO, anchor="mm", stroke_width=16, stroke_fill="black")
            cnt = EV["vida"]; v = 40 - int(max(0, min(5, (t - cnt) / 0.35 * 5 + 0.999))) if t >= cnt else 40
            vida(fr, str(v), VERMELHO if v < 40 else BRANCO, punch(t, cnt + 0.35, .2, .2))
    elif nome == "regra":
        fr = BG["toski"].copy(); ks = ("kw",) if t >= T("L5", "indestrut") else ()
        z = punch(t, t0, .2, .04) * punch(t, T("L5", "vive"), .2, .05) * punch(t, T("L5", "excesso"), .2, .04)
        cola(fr, VAR[("toski", ks)], 0.86 * z, 610, 850)
        caixa(fr, "VIVO", 610, 1330, GB(42), pad=(24, 8), alpha=ease((t - T("L5", "vive")) / 0.12))
        vida(fr, "35")
        if t >= T("L5", "excesso"):
            d = ImageDraw.Draw(fr); d.text((VX + 5, VY - 170), "−5", font=BF(90 * punch(t, T("L5", "excesso"), .2, .2)), fill=VERMELHO, anchor="mm", stroke_width=8, stroke_fill="black")
        f = GB(54)
        if t < T("L5", "indestrut"): caixa(fr, "TOSKI VIVE.", W / 2, 215, f, pad=(34, 14))
        else:
            l2 = "\nNÃO SEGURA O EXCESSO." if t >= T("L5", "mas") else ""
            titulo(fr, "INDESTRUTÍVEL SOBREVIVE." + l2 if l2 else "INDESTRUTÍVEL SOBREVIVE.", 52, 170)
    elif nome == "pergunta":
        fr = BG["toski"].copy()
        cola(fr, RAW["toski"], 0.56 * punch(t, t0, .2, .04) * punch(t, T("L7", "indestrut"), .2, .05) * punch(t, T("L7", "tudo"), .2, .04), 330, 820)
        d = ImageDraw.Draw(fr)
        d.text((800, 640), "VIDA DELE", font=GB(36), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
        d.text((800, 790), "35", font=BF(230), fill=BRANCO, anchor="mm", stroke_width=12, stroke_fill="black")
        caixa(fr, "VIVO", 330, 1160, GB(40), pad=(24, 8))
        chip(fr, "SIM", 345, 1420, T("L7", "sim"), t); chip(fr, "NÃO", 705, 1420, T("L7", "não"), t)
        titulo(fr, "INDESTRUTÍVEL DEVIA\nSEGURAR TUDO?", 58, 170)
    elif nome == "scanner":
        fr = scanner(t)
    return fr.convert("RGB")

if __name__ == "__main__":
    if sys.argv[1] == "prev":
        for s in map(float, sys.argv[2:]): quadro(s).save(f"{D}/out/v5_{s:05.2f}.png")
        raise SystemExit
    out = sys.argv[1]; n = int(round(TOTAL * FPS)); aud = f"{D}/out/audio_v5.wav"
    p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {aud} -c:a aac -b:a 192k -shortest "
                         f"-c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -movflags +faststart {D}/out/{out}", shell=True, stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(quadro(k / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", out, n, round(n / FPS, 3))
