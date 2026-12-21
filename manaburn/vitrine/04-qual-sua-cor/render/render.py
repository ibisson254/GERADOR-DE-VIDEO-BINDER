"""MB-VIT04 v4 (cartas do fundador, todas na primeira impressão) «A cor que você mais gosta» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT02 (só planos normais, punch-in e fim A/B).
Uma carta por cor, na ordem da contagem (1 vermelho … 5 verde); o fim volta à carta do quadro 0 (loop).
Uso: render.py <trabalho> quadros <ini> <fim> <saida.mp4>  |  render.py <trabalho> still <t> <saida.png>"""
import json, math, os, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, "../../../kit/vitrine"))
from aura_carta import AuraCarta
WK = sys.argv[1]; W, H, FPS = 1080, 1920, 30
P = json.load(open(f"{WK}/plano.json")); FALAS = P["falas"]; EV = P["eventos"]; TOT = P["total"]
_f = {}
def F(n, s):
    if (n, s) not in _f: _f[(n, s)] = ImageFont.truetype(f"{WK}/fonts/{n}.ttf", int(s))
    return _f[(n, s)]
AM, BR, VM, VD = (255, 216, 74), (255, 255, 255), (255, 92, 70), (98, 216, 126)
CARTAS = {
 "bolt":    dict(tipo="vermelho", flash=(0xFF, 0x6A, 0x3C), l="Lightning Bolt · Limited Edition Alpha (1993) · Arte: Christopher Rush", c="© Wizards of the Coast", seed=7),
 "counter": dict(tipo="azul", flash=(0x5C, 0xB4, 0xFF), l="Counterspell · Limited Edition Alpha (1993) · Arte: Mark Poole", c="© Wizards of the Coast", seed=11),
 "ritual":  dict(tipo="preto", flash=(0x8E, 0x5C, 0xD0), l="Dark Ritual · Limited Edition Alpha (1993) · Arte: Sandra Everingham", c="© Wizards of the Coast", seed=13),
 "akroma":  dict(tipo="branco", flash=(0xFF, 0xF0, 0xC0), l="Akroma, Angel of Wrath · Legions (2003) · Arte: Ron Spears", c="© Wizards of the Coast", seed=17),
 "birds":   dict(tipo="verde", flash=(0x62, 0xD8, 0x7E), l="Birds of Paradise · Limited Edition Alpha (1993) · Arte: Mark Poole", c="© Wizards of the Coast", seed=19)}
CW, TOPO = 920, 392
_A = {}
def aura(k):
    if k not in _A: _A[k] = AuraCarta(f"{WK}/cards/{k}.png", CARTAS[k]["tipo"], CW, seed=CARTAS[k]["seed"])
    return _A[k]
def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(t, t0, n): return ease((t - t0) * FPS / n)
# planos: (início, carta, modo)
PLANOS = [(0.0, "bolt", "n"), (EV["c_counter"], "counter", "n"), (EV["c_ritual"], "ritual", "n"), (EV["c_akroma"], "akroma", "n"),
          (EV["c_birds"], "birds", "n"), (EV["c_fim"], "bolt", "fim")]
def plano(t): return [p for p in PLANOS if t >= p[0]][-1]
# punch-in a 1,28 no texto de regras, da palavra que a fala cita até ao corte seguinte
PI = [(EV["pi_bolt"], EV["c_counter"] - 0.45, (0.5, 0.73), 1.28), (EV["pi_counter"], EV["c_ritual"] - 0.45, (0.5, 0.71), 1.28),
      (EV["pi_ritual"], EV["c_akroma"] - 0.45, (0.5, 0.73), 1.28), (EV["pi_akroma"], EV["c_birds"] - 0.45, (0.5, 0.69), 1.28),
      (EV["pi_birds"], EV["pi_birds2"] - 0.30, (0.5, 0.35), 1.15, 640), (EV["pi_birds2"], EV["c_fim"] - 0.45, (0.5, 0.74), 1.28)]  # Birds: 1.º na arte (zoom menor e ponto alto, para o crédito ficar livre), 2.º no texto da Alpha (máx. 2 por carta)
def camera(t, ini):
    for a, b, f, z, *ay in PI:
        if a >= ini and a <= t < b + 0.4:
            u = ramp(t, a, 7) * (1 - ramp(t, b, 9)); return 1 + (z - 1) * u, f, u, (ay or [None])[0]
    return 1.0, (0.5, 0.5), 0.0, None
def _fundos():
    r = np.random.default_rng(5); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1); out = []
    for i in range(4):
        g = cv2.resize(r.normal(0, 4.0, (H // 2, W // 2)).astype(np.float32), (W, H))
        out.append(Image.fromarray(np.clip((np.array([14, 14, 16], np.float32) + g[..., None] * 0.9) * vin[..., None], 0, 255).astype(np.uint8)).convert("RGBA"))
    return out
FUNDOS = _fundos()
SIMB = Image.open(f"{WK}/logo/binder_simbolo.png").convert("RGBA").resize((62, 62), Image.LANCZOS); SIMB.putalpha(SIMB.split()[3].point(lambda v: v // 2))
LOCK = Image.open(f"{WK}/logo/lockup.png").convert("RGBA"); LOCK = LOCK.resize((190, round(LOCK.height * 190 / LOCK.width)), Image.LANCZOS)
_g = np.zeros((H, W, 4), np.uint8); _g[..., :3] = (14, 14, 16); _g[:, :, 3] = (np.clip((470 - np.arange(H)) / 80, 0, 1)[:, None] * 255).astype(np.uint8); FAIXA = Image.fromarray(_g)
def tc(d, xy, s, f, cor, sw=6, a="la"): d.text(xy, s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=a)
def alfa(lay, u): lay.putalpha(lay.split()[3].point(lambda v: int(v * u))); return lay
def nova(): l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)
def gancho(img, t):
    if t >= EV["gancho_fim"]: return
    lay, d = nova(); f = F("Bangers", 86)
    for li, ps in enumerate([[("A COR DE ", BR), ("MAGIC", AM), (" QUE", BR)], [("VOCÊ MAIS GOSTA", BR)], [("DIZ ", BR), ("MUITO", AM), (" SOBRE VOCÊ", BR)]]):
        x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2
        for p, c in ps: tc(d, (x, 104 + li * 92), p, f, c, 7); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, 1 - ramp(t, EV["gancho_fim"] - 0.2, 6)))
NOMES = {"Lightning": 2, "Dark": 2, "Birds": 3}
def paginas(pal):
    un, i = [], 0
    while i < len(pal): n = NOMES.get(pal[i][0], 1); un.append(list(range(i, min(i + n, len(pal))))); i += n
    pags, cur, lin, n = [], [], [], 0
    for u in un:
        txt = " ".join(pal[j][0] for j in u)
        if n + len(txt) > 21 and lin:
            cur.append(lin); lin, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        lin = lin + u; n += len(txt) + 1
        if txt[-1] in ".?!" and len(txt) > 2: cur.append(lin); lin, n = [], 0; pags.append(cur); cur = []
    if lin: cur.append(lin)
    if cur: pags.append(cur)
    return pags
PAGS = {f["id"]: paginas(f["palavras"]) for f in FALAS}
def legenda(img, t):
    f = next((f for f in FALAS if f["ini"] - 0.05 <= t <= f["fim"] + 0.18), None)
    if not f or (f["id"] == "F1" and t < EV["gancho_fim"]): return
    pal = f["palavras"]; at = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0])
    pg = next(g for g in PAGS[f["id"]] if at in sum(g, [])); d = ImageDraw.Draw(img); fn = F("Bangers", 84); b = f["voz"] == "burn"
    tc(d, (W / 2, 168), "BURN" if b else "MANA", F("Geist-Bold", 30), (255, 110, 80) if b else (110, 190, 255), 4, "mm")
    y0 = 210 if len(pg) == 2 else 252
    for li, lin in enumerate(pg):
        ws = [pal[i][0].upper() for i in lin]; x = (W - d.textlength(" ".join(ws), font=fn)) / 2
        for i, w in zip(lin, ws):
            if pal[i][1] - 0.04 <= t: tc(d, (x, y0 + li * 92), w, fn, AM if pal[i][3] else BR, 7)
            x += d.textlength(w + " ", font=fn)
def credito(img, k, cy):
    d = ImageDraw.Draw(img)
    for i, l in enumerate((CARTAS[k]["l"], CARTAS[k]["c"])):
        d.text((W / 2, cy + i * 33), l, font=F("Geist-Medium", 28), fill=(205, 205, 212, 225), anchor="mt", stroke_width=2, stroke_fill=(0, 0, 0, 170))
def caixa(img, y, partes, borda, u, fs=54, h=96):
    lay, d = nova(); yy = y + (1 - u) * 36
    d.rounded_rectangle((110, yy, 970, yy + h), 20, fill=(14, 14, 16, 225), outline=borda + (255,), width=6); f = F("Bangers", fs)
    x = (W - sum(d.textlength(p, font=f) for p, _ in partes)) / 2
    for p, c in partes: d.text((x, yy + h / 2), p, font=f, fill=c, anchor="lm"); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, u))
def quadro(i):
    t = i / FPS; img = FUNDOS[(i // 2) % 4].copy(); t_in, k, modo = plano(t); A = aura(k); z, foco, u, ay = camera(t, t_in)
    esc = 1 - 0.34 * ramp(t, EV["ab_A"] - 0.4, 10) if modo == "fim" else 1.0
    if t < 0.2: esc *= 1 + 0.06 * (1 - t / 0.2)
    flut = 6 * math.sin(2 * math.pi * (t - t_in) / 3.0); ch = A.ch * esc
    bx, by = (W - CW * esc) / 2, TOPO + flut
    bp = (bx + foco[0] * CW * esc, by + foco[1] * ch); al = (W / 2, ay if ay else min(max(bp[1], 640), 1180))
    sp = (bp[0] + (al[0] - bp[0]) * u, bp[1] + (al[1] - bp[1]) * u); zz = z * esc
    ay = math.radians(3 * math.sin(2 * math.pi * (t - t_in) / 4.2)); ax = math.radians(2 * math.sin(2 * math.pi * (t - t_in) / 5.3 + 1))
    def proj(px, py):
        x, y = px - A.W / 2, py - A.H / 2; x3 = x * math.cos(ay); z3 = x * math.sin(ay) + y * math.sin(ax); y3 = y * math.cos(ax); s = 2600 / (2600 + z3)
        return x3 * s, y3 * s
    fp = proj(A.M + foco[0] * A.cw, A.M + foco[1] * A.ch); src = [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]
    dst = [(sp[0] + zz * (q[0] - fp[0]), sp[1] + zz * (q[1] - fp[1])) for q in (proj(*s) for s in src)]
    lay = cv2.warpPerspective(np.asarray(A.camada(t, 0.6 + 0.4 * u, None)), cv2.getPerspectiveTransform(np.float32(src), np.float32(dst)), (W, H), flags=cv2.INTER_AREA if zz < 0.8 else cv2.INTER_LINEAR)
    img.alpha_composite(Image.fromarray(lay))
    if u > 0.01: img.alpha_composite(alfa(FAIXA.copy(), u))  # zoom: faixa escura atrás da legenda (nunca sobre o nome da carta)
    for t0, kk, _ in PLANOS[1:]:
        n = i - round(t0 * FPS)
        if n in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), CARTAS[kk]["flash"] + (int(255 * (0.40 if n == 0 else 0.18)),)))
    cy = TOPO + A.ch * esc + 20; credito(img, k, cy); y2 = int(cy + 80)
    if modo == "fim":
        if t >= EV["ab_A"]: caixa(img, y2, [("A", (255, 140, 100)), (" · ME ACHEI AQUI", BR)], (0xFF, 0x6A, 0x3C), ramp(t, EV["ab_A"] - 0.05, 6))
        if t >= EV["ab_B"]: caixa(img, y2 + 112, [("B", (110, 190, 255)), (" · LEMBREI DE UM AMIGO", BR)], (0x5C, 0xB4, 0xFF), ramp(t, EV["ab_B"] - 0.05, 6))
    if modo == "fim" and t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, y2 + 222))
    else: img.alpha_composite(SIMB, (40, 70))
    gancho(img, t); legenda(img, t); return img.convert("RGB")
if __name__ == "__main__":
    if sys.argv[2] == "still":
        for j in range(3, len(sys.argv), 2): quadro(round(float(sys.argv[j]) * FPS)).save(sys.argv[j + 1])
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4])
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-threads", "1", "-pix_fmt", "yuv420p", sys.argv[5]], stdin=subprocess.PIPE)
        for i in range(a, b): ff.stdin.write(quadro(i).tobytes())
        ff.stdin.close(); sys.exit(ff.wait())
