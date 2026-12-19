"""MB-VIT03 «Liberaram a Sylvan» · render 1080×1920, 30 fps. Base: render da MB-VIT02 (formato Vitrine).
Exceções do roteiro do fundador (19/12/2026): painel de preço com fonte, A/B, e fecho com o scanner real
(comum/outro/outro_binder_916.mp4 inteiro, sem mexer na tela do app; só a legenda da fala 5 no topo, fora do telemóvel).
Uso: render.py <trabalho> quadros <ini> <fim> <saida.mp4>  |  render.py <trabalho> still <t> <saida.png> ..."""
import json, math, os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.environ.get("KIT_VITRINE", os.path.join(AQ, "../../../kit/vitrine")))
from aura_carta import AuraCarta
WK = sys.argv[1]; W, H, FPS = 1080, 1920, 30
P = json.load(open(f"{WK}/plano.json")); FALAS = P["falas"]; EV = P["eventos"]; TOT = P["total"]
_f = {}
def F(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"{WK}/fonts/{n}.ttf", int(s))
    return _f[(n, s)]
AM, BR, VM, VD, CZ = (255, 216, 74), (255, 255, 255), (255, 92, 70), (98, 216, 126), (170, 172, 180)
CARTA = dict(tipo="verde", flash=(0x62, 0xD8, 0x7E), l="Sylvan Primordial · Gatecrash · Arte: Stephan Martiniere", c="© Wizards of the Coast", seed=19)
CW, TOPO = 920, 392
A = AuraCarta(f"{WK}/cards/sylvan.png", CARTA["tipo"], CW, seed=CARTA["seed"])
def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(t, t0, n): return ease((t - t0) * FPS / n)
PLANOS = [(0.0, "n"), (EV["c_preco"], "preco"), (EV["c_mesa"], "n"), (EV["c_ab"], "fim"), (EV["c_outro"], "outro")]
def plano(t): return [p for p in PLANOS if t >= p[0]][-1]
# punch-ins: custo (canto superior direito) e caixa de texto com o 6/8 à vista
PI = [(EV["custo"], EV["entra"], (0.87, 0.077), 1.6), (EV["entra"], EV["c_ab"], (0.5, 0.78), 1.28)]
def camera(t, ini):
    for a, b, f, z in PI:
        if a >= ini and a <= t < b + 0.4:
            u = ramp(t, a, 7) * (1 - ramp(t, b, 9)); return 1 + (z - 1) * u, f, u
    return 1.0, (0.5, 0.5), 0.0
def _fundos():
    r = np.random.default_rng(5); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1); out = []
    for i in range(4):
        g = cv2.resize(r.normal(0, 4.0, (H // 2, W // 2)).astype(np.float32), (W, H))
        out.append(Image.fromarray(np.clip((np.array([14, 14, 16], np.float32) + g[..., None] * 0.9) * vin[..., None], 0, 255).astype(np.uint8)).convert("RGBA"))
    return out
FUNDOS = _fundos()
SIMB = Image.open(f"{WK}/logo/binder_simbolo.png").convert("RGBA").resize((62, 62), Image.LANCZOS); SIMB.putalpha(SIMB.split()[3].point(lambda v: v // 2))
_g = np.zeros((H, W, 4), np.uint8); _g[..., :3] = (14, 14, 16); _g[:, :, 3] = (np.clip((470 - np.arange(H)) / 80, 0, 1)[:, None] * 255).astype(np.uint8); FAIXA = Image.fromarray(_g)
def tc(d, xy, s, f, cor, sw=6, a="la"): d.text(xy, s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=a)
def alfa(lay, u): lay.putalpha(lay.split()[3].point(lambda v: int(v * u))); return lay
def nova(): l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)
GANCHO_FIM = 3.0
def gancho(img, t):
    if t >= GANCHO_FIM: return
    lay, d = nova(); f = F("Bangers", 96)
    for li, ps in enumerate([[("LIBERADO ", BR), ("14/12", VD)], [("O PREÇO ", BR), ("DISPAROU.", AM)]]):
        x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2
        for p, c in ps: tc(d, (x, 178 + li * 104), p, f, c, 7); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, 1 - ramp(t, GANCHO_FIM - 0.2, 6)))
def paginas(pal, lim=21):
    pags, cur, lin, n = [], [], [], 0
    for i, p in enumerate(pal):
        txt = p[0]
        if n + len(txt) > lim and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + [i]; n += len(txt) + 1
        if txt[-1] in ".?!:" and len(txt) > 2: cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
    if lin: cur.append(lin)
    if cur: pags.append(cur)
    return pags
PAGS = {f["id"]: paginas(f["palavras"]) for f in FALAS}
def legenda(img, t):
    f = next((f for f in FALAS if f["ini"] - 0.05 <= t <= f["fim"] + 0.18), None)
    if not f or (f["id"] == "F1" and t < GANCHO_FIM): return
    pal = f["palavras"]; at = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0])
    pg = next(g for g in PAGS[f["id"]] if at in sum(g, [])); d = ImageDraw.Draw(img); b = f["voz"] == "burn"
    if f["id"] == "F5":  # por cima do scanner: uma linha por página, acima do telemóvel (y < 150)
        lin = [i for l in pg for i in l]; fn = F("Bangers", 62); ws = [pal[i][0].upper() for i in lin]
        while d.textlength(" ".join(ws), font=fn) > 1000: fn = F("Bangers", fn.size - 4)
        x = (W - d.textlength(" ".join(ws), font=fn)) / 2
        for i, w in zip(lin, ws):
            if pal[i][1] - 0.04 <= t: tc(d, (x, 58), w, fn, AM if pal[i][3] else BR, 6)
            x += d.textlength(w + " ", font=fn)
        return
    fn = F("Bangers", 84)
    tc(d, (W / 2, 168), "BURN" if b else "MANA", F("Geist-Bold", 30), (255, 110, 80) if b else (110, 190, 255), 4, "mm")
    y0 = 210 if len(pg) == 2 else 252
    for li, lin in enumerate(pg):
        ws = [pal[i][0].upper() for i in lin]; x = (W - d.textlength(" ".join(ws), font=fn)) / 2
        for i, w in zip(lin, ws):
            if pal[i][1] - 0.04 <= t: tc(d, (x, y0 + li * 92), w, fn, AM if pal[i][3] else BR, 7)
            x += d.textlength(w + " ", font=fn)
def credito(img, cy):
    d = ImageDraw.Draw(img)
    for i, l in enumerate((CARTA["l"], CARTA["c"])):
        d.text((W / 2, cy + i * 33), l, font=F("Geist-Medium", 28), fill=(205, 205, 212, 225), anchor="mt", stroke_width=2, stroke_fill=(0, 0, 0, 170))
def caixa(img, y, partes, borda, u, fs=54, h=96):
    lay, d = nova(); yy = y + (1 - u) * 36
    d.rounded_rectangle((110, yy, 970, yy + h), 20, fill=(14, 14, 16, 225), outline=borda + (255,), width=6); f = F("Bangers", fs)
    x = (W - sum(d.textlength(p, font=f) for p, _ in partes)) / 2
    for p, c in partes: d.text((x, yy + h / 2), p, font=f, fill=c, anchor="lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def selo(img, t, cx, cy, esc):
    u = 1.0; s = 1 + 0.18 * (1 - ramp(t, EV["selo"], 6))  # carimbo já no quadro 0; assenta em 0,2 s
    lay, d = nova(); w2, h2 = 380 * esc * s, 70 * esc * s
    d.rounded_rectangle((cx - w2, cy - h2, cx + w2, cy + h2), int(18 * esc), fill=(26, 120, 60, 240), outline=(255, 255, 255, 255), width=max(3, int(6 * esc)))
    d.text((cx, cy - 2), "LIBERADO · 14/12", font=F("Bangers", int(76 * esc * s)), fill=BR, anchor="mm")
    lay = lay.rotate(-6, Image.BICUBIC, center=(cx, cy)); img.alpha_composite(alfa(lay, u))
def preco(img, t, y):
    """painel do preço (Draftsim, 16/12/2026, dados MTGStocks): antes ~US$ 2 → média depois US$ 14,45"""
    ua = ramp(t, EV["p_antes"] - 0.1, 6); ud = ramp(t, EV["p_depois"] - 0.1, 6)
    lay, d = nova(); d.rounded_rectangle((90, y, 990, y + 380), 24, fill=(14, 14, 16, 235), outline=(60, 64, 72, 255), width=3)
    tc(d, (140, y + 40), "ANTES", F("Geist-Bold", 34), CZ, 0); tc(d, (940, y + 22), "~US$ 2", F("Bangers", 76), BR if t < EV["p_depois"] else CZ, 5, "ra")
    img.alpha_composite(alfa(lay, ua))
    if t >= EV["p_depois"] - 0.1:
        lay, d = nova(); v = 2 + (14.45 - 2) * ease((t - EV["p_depois"]) / 0.7)
        if t >= EV["p_depois"] + 0.05:  # risco no antes
            d.line((690, y + 64, 690 + 250 * ramp(t, EV["p_depois"] + 0.05, 4), y + 64), fill=VM + (255,), width=7)
        tc(d, (140, y + 150), "MÉDIA DEPOIS", F("Geist-Bold", 34), VD, 0)
        tc(d, (940, y + 118), f"US$ {v:.2f}".replace(".", ","), F("Bangers", 112 if t > EV["p_depois"] + 0.7 else 104), VD, 6, "ra")
        d.text((W / 2, y + 288), "Fonte: Draftsim, 16/12/2026 (gráfico do MTGStocks)", font=F("Geist-Medium", 28), fill=(205, 205, 212, 235), anchor="mm")
        img.alpha_composite(alfa(lay, ud))
    if t >= EV["p_depois"] + 0.3:  # R2 (19/12): razão do preço (Scryfall: GTC 136 rara; PIO 197 só digital)
        lay, d = nova(); d.text((W / 2, y + 336), "Rara · só 1 impressão em papel (Gatecrash, 2013)", font=F("Geist-Medium", 28), fill=(205, 205, 212, 235), anchor="mm")
        img.alpha_composite(alfa(lay, ramp(t, EV["p_depois"] + 0.3, 6)))
_O = {}
def outro(i):
    n = min(115, i - round(EV["c_outro"] * FPS)); return Image.open(f"{WK}/outro/{n + 1:03d}.jpg").convert("RGBA")
def quadro(i):
    t = i / FPS; t_in, modo = plano(t)
    if modo == "outro":
        img = outro(i); legenda(img, t); return img.convert("RGB")
    img = FUNDOS[(i // 2) % 4].copy(); z, foco, u = camera(t, t_in)
    if modo == "preco": esc = 1 - 0.45 * ramp(t, t_in, 8)
    elif modo == "fim": esc = 1 - 0.34 * ramp(t, t_in, 8)
    else: esc = 1.0
    if t < 0.2: esc *= 1 + 0.06 * (1 - t / 0.2)
    flut = 6 * math.sin(2 * math.pi * (t - t_in) / 3.0); ch = A.ch * esc
    bx, by = (W - CW * esc) / 2, TOPO + flut
    bp = (bx + foco[0] * CW * esc, by + foco[1] * ch); al = (W / 2, min(max(bp[1], 640), 1180))
    sp = (bp[0] + (al[0] - bp[0]) * u, bp[1] + (al[1] - bp[1]) * u); zz = z * esc
    ay = math.radians(3 * math.sin(2 * math.pi * (t - t_in) / 4.2)); ax = math.radians(2 * math.sin(2 * math.pi * (t - t_in) / 5.3 + 1))
    def proj(px, py):
        x, y = px - A.W / 2, py - A.H / 2; x3 = x * math.cos(ay); z3 = x * math.sin(ay) + y * math.sin(ax); y3 = y * math.cos(ax); s = 2600 / (2600 + z3); return x3 * s, y3 * s
    fp = proj(A.M + foco[0] * A.cw, A.M + foco[1] * A.ch); src = [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]
    dst = [(sp[0] + zz * (q[0] - fp[0]), sp[1] + zz * (q[1] - fp[1])) for q in (proj(*s) for s in src)]
    it = 0.6 + 0.4 * max(u, 1 - ramp(t, 0.0, 20), ramp(t, EV["destroi"], 4) * (1 - ramp(t, EV["destroi"] + 0.8, 10)), ramp(t, EV["p_depois"], 4) * (1 - ramp(t, EV["p_depois"] + 1.0, 10)))
    lay = cv2.warpPerspective(np.asarray(A.camada(t, it, None)), cv2.getPerspectiveTransform(np.float32(src), np.float32(dst)), (W, H), flags=cv2.INTER_AREA if zz < 0.8 else cv2.INTER_LINEAR)
    img.alpha_composite(Image.fromarray(lay))
    if u > 0.01: img.alpha_composite(alfa(FAIXA.copy(), u))
    for t0, _ in PLANOS[1:]:
        n = i - round(t0 * FPS)
        if n in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), CARTA["flash"] + (int(255 * (0.40 if n == 0 else 0.18)),)))
    cy = TOPO + ch + 20
    if u < 0.5: credito(img, cy)
    if modo == "preco": preco(img, t, int(cy + 82))  # R2 (19/12): sem selo sobre a carta (PERFIL 05/12); o selo fica só na capa
    if modo == "fim":
        y2 = int(cy + 80)
        if t >= EV["ab_A"] - 0.05: caixa(img, y2, [("A", VD), (" · ENTRA", BR)], VD, ramp(t, EV["ab_A"] - 0.05, 6))
        if t >= EV["ab_B"] - 0.05: caixa(img, y2 + 112, [("B", VM), (" · BANIDO DE NOVO", BR)], VM, ramp(t, EV["ab_B"] - 0.05, 6))
    img.alpha_composite(SIMB, (40, 70))
    gancho(img, t); legenda(img, t); return img.convert("RGB")
if __name__ == "__main__":
    if sys.argv[2] == "still":
        for j in range(3, len(sys.argv), 2): quadro(round(float(sys.argv[j]) * FPS)).save(sys.argv[j + 1])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4])
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", sys.argv[5]], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(quadro(i).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
