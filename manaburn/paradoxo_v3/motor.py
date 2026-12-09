"""Mana & Burn · Paradoxo V3 (reconstrução a partir do MB-EP13, fundador 09/12/2026) · motor de render 9:16.

Regras: manaburn/paradoxo_v3/PROMPT.md. Um episódio = um plano.json na pasta do episódio:
  carta (PNG), linha (caixa da linha-chave no PNG), falas (id, quem, t0, t1, texto, estado), eventos, textos.
Tempos: estimados (prévia sem voz) até existirem vozes; depois o plano.json recebe os tempos medidos.

Uso:
  python3 motor.py <pasta_ep> prev 0.5 3 6.8 …     quadros soltos → <pasta_ep>/out/prev_*.png
  python3 motor.py <pasta_ep> video saida.mp4       vídeo sem áudio (PREVIA=1 põe a marca «PRÉVIA · SEM VOZ»)
  python3 motor.py <pasta_ep> folha                 folha de contacto com timestamps → out/contact_sheet.png
  python3 motor.py <pasta_ep> movimento             confere «movimento com função a cada 0,7–1,2 s»
Precisa: Pillow, numpy, ffmpeg; fontes em $FONTES (Bangers.ttf, Geist-Bold.ttf, GeistMono-Bold.ttf);
sprites da dupla em <pasta_ep>/spr (gerados com ../episodios/ep30_react_starwars/sprites.py, estados abaixo)."""
import json, math, os, sys, subprocess, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H, FPS = 1080, 1920, 30
EP = pathlib.Path(sys.argv[1]).resolve()
OUT = EP / "out"; OUT.mkdir(exist_ok=True)
FONTES = pathlib.Path(os.environ.get("FONTES", "/home/claude/work/fonts"))
F = lambda n, s: ImageFont.truetype(str(FONTES / n), max(8, int(s)))
BF = lambda s: F("Bangers.ttf", s); GB = lambda s: F("Geist-Bold.ttf", s); MONO = lambda s: F("GeistMono-Bold.ttf", s)
AMARELO = (255, 216, 74); BRANCO = (255, 255, 255); VERMELHO = (226, 59, 46); VERDE = (16, 185, 129); INK = (5, 10, 16)
P = json.load(open(EP / "plano.json"))
FALAS = [tuple(x) for x in P["falas"]]; EV = P["eventos"]; TXT = P["textos"]; TOTAL = P["total"]
PREVIA = os.environ.get("PREVIA") == "1"

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def punch(t, t0, d=0.2, amp=0.05):
    u = (t - t0) / d
    return 1 + amp * math.sin(math.pi * u) if 0 <= u <= 1 else 1.0

# ---------- cenário: parede e TV inteira (geometria do MB-EP30: chassi com 70 px de margem, sem corte lateral) ----------
TV = (70, 350, 1010, 1105); SCR = (112, 392, 792, 1063); SW, SH = SCR[2] - SCR[0], SCR[3] - SCR[1]
def fundo():
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for x in range(0, W, 72):
        d.rectangle((x, 0, x + 33, H), fill=(92, 86, 62)); d.rectangle((x + 34, 0, x + 71, H), fill=(104, 98, 72)); d.rectangle((x + 34, 0, x + 35, H), fill=(78, 72, 50))
    d.rectangle((0, 1260, W, H), fill=(58, 52, 40))
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for i in range(60): dv.ellipse((-300 + i * 6, -200 + i * 8, W + 300 - i * 6, H + 200 - i * 8), fill=int(i * 4.2))
    im = Image.composite(im, Image.new("RGB", (W, H), (8, 10, 14)), v.filter(ImageFilter.GaussianBlur(80)))
    d = ImageDraw.Draw(im); x0, y0, x1, y1 = TV
    d.rounded_rectangle((x0 + 8, y0 + 14, x1 + 8, y1 + 18), 46, fill=(10, 8, 6))
    d.rounded_rectangle(TV, 46, fill=(104, 64, 34), outline=(28, 18, 10), width=8)
    for k in range(14):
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
    d.ellipse((px + 40, SCR[3] - 40, px + 58, SCR[3] - 22), fill=(80, 255, 120))
    for lx in (x0 + 120, x1 - 140): d.rectangle((lx, y1 - 4, lx + 22, y1 + 40), fill=(40, 26, 14))
    return im
BASE = fundo().convert("RGBA")
CHAO = Image.new("RGBA", (W, H), (0, 0, 0, 0)); _dc = ImageDraw.Draw(CHAO)
for y in range(900, H): _dc.line((0, y, W, y), fill=(4, 6, 10, int(min(215, (y - 900) * 0.42))))

# ---------- carta ----------
CARTA = Image.open(EP / P["carta"]).convert("RGBA")
def carta_em(w):
    return CARTA.resize((int(w), int(w * CARTA.height / CARTA.width)), Image.LANCZOS)
CARTA_ECRA = carta_em(int((SH - 30) * CARTA.width / CARTA.height))

def ecra(t):
    """conteúdo do ecrã da TV (SW x SH) por segmento de P['tela']: carta · linha · payoff · ab"""
    seg = next((s for s in P["tela"] if s[0] <= t < s[1]), P["tela"][-1]); t0, t1, modo = seg[:3]; prm = seg[3] if len(seg) > 3 else {}
    u = (t - t0) / max(0.01, t1 - t0)
    s = Image.new("RGBA", (SW, SH), (14, 16, 20, 255))
    arte = CARTA.crop(P["arte"]).convert("RGB").resize((SW, int(SW * (P["arte"][3] - P["arte"][1]) / (P["arte"][2] - P["arte"][0]))))
    s.paste(ImageEnhance.Brightness(arte.filter(ImageFilter.GaussianBlur(18))).enhance(0.45), (0, (SH - arte.height) // 2))
    if modo in ("carta", "payoff", "ab"):
        z = 1 + 0.05 * ease(u)                                              # aproximação lenta (movimento contínuo)
        c = CARTA_ECRA if z == 1 else CARTA_ECRA.resize((int(CARTA_ECRA.width * z), int(CARTA_ECRA.height * z)), Image.BILINEAR)
        if modo == "payoff" and t >= EV["payoff"] and P.get("payoff_fx", "cai") == "cai":   # o anjo sai: carta sem cor, racha, cai
            k = ease((t - EV["payoff"]) / 0.45)
            c = ImageEnhance.Color(c.convert("RGB")).enhance(1 - k).convert("RGBA")
            c = c.rotate(-14 * k, resample=Image.BICUBIC, expand=True)
            ImageDraw.Draw(c).line((c.width * 0.2, 0, c.width * 0.55, c.height * 0.45, c.width * 0.35, c.height), fill=(20, 20, 20, 255), width=int(10 * k) + 1)
            dy = int(SH * 0.55 * ease((t - EV["payoff"] - 0.25) / 0.5))
        else: dy = 0
        if modo == "ab": c = ImageEnhance.Brightness(c.convert("RGB")).enhance(0.45).convert("RGBA")
        s.alpha_composite(c, ((SW - c.width) // 2, (SH - c.height) // 2 + dy))
    elif modo == "linha":                                                   # aproximação à linha-chave, destaque
        x0, y0, x1, y1 = P["linha"]; k = ease(u / 0.25)
        cw = (CARTA.width * (1 - k) + (x1 - x0 + 90) * k); cx = CARTA.width / 2 * (1 - k) + (x0 + x1) / 2 * k; cy = CARTA.height / 2 * (1 - k) + (y0 + y1) / 2 * k
        ch = cw * SH / SW; box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        crop = CARTA.transform((SW, SH), Image.EXTENT, box, Image.BICUBIC)
        s.alpha_composite(crop)
        if u > 0.25:                                                        # marcador verde por baixo da linha
            sc = SW / cw; hx0 = (x0 - box[0]) * sc; hx1 = (x1 - box[0]) * sc; hy0 = (y0 - box[1]) * sc; hy1 = (y1 - box[1]) * sc
            prog = ease((u - 0.25) / 0.3); ov = Image.new("RGBA", s.size, (0, 0, 0, 0))
            ImageDraw.Draw(ov).rounded_rectangle((hx0 - 10, hy0 - 6, hx0 - 10 + (hx1 - hx0 + 20) * prog, hy1 + 6), 10, fill=VERDE + (90,), outline=VERDE + (255,), width=5)
            s.alpha_composite(ov)
    # vida (OSD da TV), com contagem e queda
    vida = prm.get("vida")
    if vida is not None and modo != "linha":
        d = ImageDraw.Draw(s); cor = (255, 90, 80) if str(vida).startswith("-") else (120, 255, 160)
        z = punch(t, t0, 0.25, 0.25); bx = (SW - CARTA_ECRA.width) / 4          # na faixa livre à esquerda da carta
        d.text((bx, 40), "VIDA", font=MONO(30), fill=cor, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((bx, 92), str(vida), font=MONO(52 * z), fill=cor, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    vn = prm.get("veneno")                                                  # opcional (MB-EP32): contador de veneno à direita, com contagem [t0, t1, de, até]
    if vn is not None and modo != "linha":
        if isinstance(vn, list): vt0, vt1, va, vb = vn; vn = int(round(va + (vb - va) * ease((t - vt0) / max(0.01, vt1 - vt0))))
        d = ImageDraw.Draw(s); cor = (190, 255, 90); bx = SW - (SW - CARTA_ECRA.width) / 4; z = 1.0
        for k in P.get("veneno_beats", []): z *= punch(t, k, 0.2, 0.22)
        d.text((bx, 40), "VENENO", font=MONO(24), fill=cor, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
        d.text((bx, 92), str(vn), font=MONO(52 * z), fill=(255, 90, 80) if vn >= 10 else cor, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    if modo == "payoff" and t >= EV["perdeu"]:
        k = ease((t - EV["perdeu"]) / 0.18); z = punch(t, EV["perdeu"], 0.3, 0.18)
        ov = Image.new("RGBA", s.size, (150, 0, 0, int(110 * k))); s.alpha_composite(ov)
        d = ImageDraw.Draw(s)
        d.text((SW / 2, SH / 2 - 30), TXT["payoff_grande"], font=BF(190 * z), fill=BRANCO, anchor="mm", stroke_width=12, stroke_fill=(60, 0, 0))
        d.text((SW / 2, SH / 2 + 110), TXT["payoff_sub"], font=BF(64), fill=AMARELO, anchor="mm", stroke_width=7, stroke_fill=INK)
    if modo == "ab": botoes_ab(s, t)
    for i in range(0, SH, 4): ImageDraw.Draw(s).line((0, i, SW, i), fill=(0, 0, 0, 26))   # linhas de CRT
    return s

def botoes_ab(s, t):
    d = ImageDraw.Draw(s); bw, bh = 280, 150; y = SH / 2 + 20
    d.text((SW / 2, y - 150), TXT["ab_titulo"], font=BF(76), fill=AMARELO, anchor="mm", stroke_width=8, stroke_fill=INK)
    for i, (lab, tv) in enumerate(((TXT["a"], EV["voto_a"]), (TXT["b"], EV["voto_b"]))):
        p = punch(t, tv, 0.25, 0.10); on = t >= tv
        cx = SW / 2 + (-1 if i == 0 else 1) * (bw / 2 + 18); cy = y + bh / 2
        d.rounded_rectangle((cx - bw * p / 2, cy - bh * p / 2, cx + bw * p / 2, cy + bh * p / 2), 22, fill=(52, 52, 56), outline=AMARELO if on else (200, 200, 200), width=8 if on else 4)
        d.text((cx, cy + 4), lab, font=BF(78), fill=BRANCO, anchor="mm")                  # mesmo tamanho nos dois
        d.text((cx, y - 40), "A" if i == 0 else "B", font=BF(50), fill=AMARELO, anchor="mm", stroke_width=6, stroke_fill=INK)

# ---------- textos ----------
def caixa(fr, txt, y=232, size=50):
    """texto principal: caixa cinza translúcida, branco em negrito, *palavra* a amarelo; 1–2 linhas"""
    f = GB(size); d = ImageDraw.Draw(fr); words = txt.split(); lines = [[]]; maxw = W - 180
    for w in words:
        cand = " ".join(lines[-1] + [w]).replace("*", "")
        if d.textlength(cand, font=f) > maxw and lines[-1]: lines.append([w])
        else: lines[-1].append(w)
    lh = size * 1.22; bh = lh * len(lines) + 34; top = y - bh / 2
    widths = [d.textlength(" ".join(l).replace("*", ""), font=f) for l in lines]; bw = max(widths) + 64
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle((W / 2 - bw / 2, top, W / 2 + bw / 2, top + bh), 18, fill=(58, 58, 62, 225))
    fr.alpha_composite(ov); d = ImageDraw.Draw(fr)
    for i, l in enumerate(lines):
        x = W / 2 - widths[i] / 2; yy = top + 17 + i * lh; on = False
        for w in l:
            if w.startswith("*"): on = True
            ww = w.replace("*", "") + " "
            d.text((x + 2, yy + 3), ww, font=f, fill=(0, 0, 0)); d.text((x, yy), ww, font=f, fill=AMARELO if on else BRANCO)
            if w.endswith("*") or w.rstrip(".,!?:").endswith("*"): on = False
            x += d.textlength(ww, font=f)

def bug(fr):
    d = ImageDraw.Draw(fr)
    d.rectangle((60, 120, 312, 168), fill=(30, 28, 26)); d.text((74, 144), "MANA & BURN", font=BF(40), fill=(240, 232, 210), anchor="lm")
    d.rectangle((60, 168, 230, 200), fill=VERDE); d.text((72, 184), "PARADOXO", font=GB(24), fill=BRANCO, anchor="lm")

# ---------- personagens (sempre em movimento: respiração, boca, mudança de estado com impulso) ----------
SPR = {}
def sprite(nome, mb, mm):
    k = (nome, mb, mm)
    if k not in SPR:
        im = Image.open(EP / "spr" / f"{nome}_{mb}_{mm}.png").convert("RGBA").crop((90, 360, 720, 1000))
        SPR[k] = im.resize((int(im.width * 1.32), int(im.height * 1.32)), Image.LANCZOS)
    return SPR[k]
def fala_em(t):
    for p in FALAS:
        if p[2] - 0.2 <= t <= p[3] + 0.2: return p
    prev = [p for p in FALAS if p[2] <= t]
    return prev[-1] if prev else FALAS[0]
def boca(t, p):
    if not (p[2] <= t <= p[3]): return "closed"
    return ("mid", "open", "mid", "closed")[int((t - p[2]) * 11) % 4]
def personagens(fr, t):
    p = fala_em(t); est = P.get("estado_override", {}).get(f"{t:.1f}", p[5]); m = boca(t, p)
    mb, mm = (m, "closed") if p[1] == "B" else ("closed", m)
    sp = sprite(est, mb, mm)
    z = punch(t, p[2], 0.22, 0.04) * (1 + 0.006 * math.sin(t * 2 * math.pi / 2.4))     # impulso na fala + respiração
    for e in EV.get("reacoes", []): z *= punch(t, e, 0.25, 0.06)
    if z != 1.0: sp = sp.resize((int(sp.width * z), int(sp.height * z)), Image.BILINEAR)
    x = int(W / 2 - sp.width / 2 + 10); y = int(1118 - (sp.height - 845) / 2) - 40 + int(3 * math.sin(t * 2 * math.pi / 1.9))
    a = sp.getchannel("A").point(lambda v: v * 0.45)
    sh = Image.composite(Image.new("RGBA", sp.size, (0, 0, 0, 255)), Image.new("RGBA", sp.size, (0, 0, 0, 0)), a).filter(ImageFilter.GaussianBlur(12))
    fr.alpha_composite(sh, (x + 14, y + 16)); fr.alpha_composite(sp, (x, y))

# ---------- abertura: carta gigante + número, depois voa para dentro da TV ----------
def abertura(fr, t):
    fim = EV["abertura_fim"]; voo = 0.32
    k = ease((t - (fim - voo)) / voo) if t > fim - voo else 0.0
    w0 = 760; w1 = CARTA_ECRA.width
    w = w0 + (w1 - w0) * k; z = punch(t, 0.0, 0.22, 0.06)
    c = carta_em(w * z); cx0, cy0 = W / 2, 350 + 760 * CARTA.height / CARTA.width / 2
    cx1, cy1 = (SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2
    cx = cx0 + (cx1 - cx0) * k; cy = cy0 + (cy1 - cy0) * k
    sh = 10 * math.sin(t * 90) * max(0, 1 - t / 0.2)
    dim = Image.new("RGBA", (W, H), (5, 8, 12, int(200 * (1 - k)))); fr.alpha_composite(dim)
    fr.alpha_composite(c, (int(cx - c.width / 2 + sh), int(cy - c.height / 2)))
    if k < 0.5:                                                         # número do paradoxo no quadro 0, sem tapar a criatura
        zz = punch(t, 0.0, 0.3, 0.12) * punch(t, EV.get("abertura_beat", 0.9), 0.25, 0.08)
        d = ImageDraw.Draw(fr)
        sz = 170
        while d.textlength(TXT["abertura_numero"], font=BF(sz)) > 980 and sz > 60: sz -= 4
        d.text((W / 2, 250), TXT["abertura_numero"], font=BF(sz * zz), fill=VERMELHO, anchor="mm", stroke_width=12, stroke_fill=INK)

def marca_previa(fr):
    if not PREVIA: return
    d = ImageDraw.Draw(fr); d.rounded_rectangle((640, 120, 1020, 168), 10, fill=(180, 20, 20)); d.text((830, 144), "PRÉVIA · SEM VOZ", font=GB(26), fill=BRANCO, anchor="mm")

def quadro(t):
    fr = BASE.copy()
    sc = ecra(t)
    kick = 1.0
    for e in EV.get("kicks", []): kick *= punch(t, e, 0.22, 0.035)
    if kick != 1.0: sc = sc.resize((int(SW * kick), int(SH * kick)), Image.BILINEAR).crop((int((SW * kick - SW) / 2), int((SH * kick - SH) / 2), int((SW * kick - SW) / 2) + SW, int((SH * kick - SH) / 2) + SH))
    fr.paste(sc, SCR[:2])
    fr.alpha_composite(CHAO)
    if t < EV["abertura_fim"]: abertura(fr, t)
    personagens(fr, t)
    if t >= EV["abertura_fim"] - 0.3: bug(fr)
    if t >= EV["abertura_fim"] - 0.15:                                    # um texto principal por vez
        fim = [x for x in TXT.get("finais", []) if x[0] <= t]
        if fim: caixa(fr, fim[-1][1], y=268, size=48)
        else:
            p = fala_em(t); caixa(fr, p[4], y=268, size=50 if len(p[4]) < 52 else 44)
    marca_previa(fr)
    return fr.convert("RGB")

def folha():
    ts = P["folha"]; th = [quadro(t).resize((270, 480), Image.LANCZOS) for t in ts]
    cols = 5; rows = math.ceil(len(ts) / cols); sh = Image.new("RGB", (cols * 290 + 20, rows * 540 + 80), (18, 18, 20)); d = ImageDraw.Draw(sh)
    d.text((20, 26), P["id"] + " · folha de contacto · " + ("prévia sem voz (tempos estimados)" if PREVIA else "render final"), font=GB(28), fill=BRANCO)
    for i, (t, im) in enumerate(zip(ts, th)):
        x = 20 + (i % cols) * 290; y = 80 + (i // cols) * 540; sh.paste(im, (x, y))
        lab = next((n for tt, n in P.get("folha_rotulos", []) if abs(tt - t) < 1e-6), "")
        d.text((x, y + 486), f"{t:05.2f} s  {lab}", font=GB(22), fill=AMARELO)
    sh.save(OUT / "contact_sheet.png"); print("ok", OUT / "contact_sheet.png")

def movimento():
    """lista os eventos com movimento (falas, kicks, reações, cortes de tela, payoff, votos) e o maior intervalo"""
    ev = sorted(set([f[2] for f in FALAS] + EV.get("kicks", []) + EV.get("reacoes", []) + [s[0] for s in P["tela"]]
                    + [EV[k] for k in ("abertura_beat", "abertura_fim", "payoff", "perdeu", "voto_a", "voto_b") if k in EV] + [x[0] for x in TXT.get("finais", [])]))
    ev = [e for e in ev if e < TOTAL] + [TOTAL]
    gaps = [(b - a, a, b) for a, b in zip(ev, ev[1:])]; g = max(gaps)
    print("eventos:", ", ".join(f"{e:.2f}" for e in ev)); print(f"maior intervalo sem evento: {g[0]:.2f} s ({g[1]:.2f}–{g[2]:.2f})", "OK" if g[0] <= 1.2 else "FALHA (> 1,2 s)")
    return g[0] <= 1.2

if __name__ == "__main__":
    cmd = sys.argv[2]
    if cmd == "prev":
        for a in sys.argv[3:]: quadro(float(a)).save(OUT / f"prev_{float(a):05.2f}.png"); print("ok", a)
    elif cmd == "folha": folha()
    elif cmd == "movimento": sys.exit(0 if movimento() else 1)
    elif cmd == "video":
        out = sys.argv[3]; n = int(round(TOTAL * FPS))
        pr = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(n):
            pr.stdin.write(quadro(i / FPS).tobytes())
            if i % 90 == 0: print(f"{i}/{n}", flush=True)
        pr.stdin.close(); pr.wait(); print("ok", out, n / FPS)
