"""MB-VIT02 «Baniram o elfo» · render 1080×1920, 30 fps, formato Vitrine (padroes/vitrine/PADRAO.md). Base: render da MB-VIT01 v2.
Novo aqui: ciclo do combo (a carta vira 90° reduzida, sem corte lateral, com contador de vida EXEMPLO) e a conta das manas por baixo da carta.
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
 "bow":    dict(tipo="vermelho", flash=(0xFF, 0x6A, 0x3C), l="Hawkeye's Bow · Marvel Super Heroes · Arte: Marc Aspinall", c="© Wizards of the Coast · Marvel", seed=7),
 "seeker": dict(tipo="verde", flash=(0x62, 0xD8, 0x7E), l="Seeker of Skybreak · Tempest · Arte: Daren Bader", c="© Wizards of the Coast", seed=11),
 "myr":    dict(tipo="incolor", flash=(0xC9, 0xCE, 0xD6), l="Silver Myr · Neon Dynasty Commander · Arte: Kev Walker", c="© Wizards of the Coast", seed=13),
 "freed":  dict(tipo="azul", flash=(0x5C, 0xB4, 0xFF), l="Freed from the Real · Masters 25 · Arte: Scott M. Fischer", c="© Wizards of the Coast", seed=17)}
CW, TOPO = 920, 392
_A = {}
def aura(k):
    if k not in _A: _A[k] = AuraCarta(f"{WK}/cards/{k}.png", CARTAS[k]["tipo"], CW, seed=CARTAS[k]["seed"])
    return _A[k]
def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(t, t0, n): return ease((t - t0) * FPS / n)
# planos: (início, carta, modo)
PLANOS = [(0.0, "bow", "n"), (EV["ins_ini"], "seeker", "n"), (EV["ins_fim"], "bow", "n"), (EV["c_seeker"], "seeker", "n"), (EV["c_myr"], "myr", "n"),
          (EV["c_freed"], "freed", "n"), (EV["c_loop"], "myr", "loop"), (EV["c_conta"], "freed", "conta"), (EV["c_fim"], "bow", "n"), (EV["troca"] - 0.05, "seeker", "n"), (min(p["ini"] for p in FALAS if p["id"] == "F13") - 0.12, "bow", "fim")]
def plano(t): return [p for p in PLANOS if t >= p[0]][-1]
# punch-ins a 1,28: o bloco de texto inteiro cabe na largura (sem corte lateral do texto)
PI = [(EV["bow_txt"], EV["bow_out"], (0.5, 0.735), 1.28), (EV["seeker_txt"], EV["seeker_out"], (0.5, 0.70), 1.28),
      (EV["myr_txt"], EV["c_freed"], (0.5, 0.70), 1.28), (EV["freed_txt"], EV["c_loop"], (0.5, 0.71), 1.28)]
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
LOCK = Image.open(f"{WK}/logo/lockup.png").convert("RGBA"); LOCK = LOCK.resize((190, round(LOCK.height * 190 / LOCK.width)), Image.LANCZOS)
_g = np.zeros((H, W, 4), np.uint8); _g[..., :3] = (14, 14, 16); _g[:, :, 3] = (np.clip((470 - np.arange(H)) / 80, 0, 1)[:, None] * 255).astype(np.uint8); FAIXA = Image.fromarray(_g)
def tc(d, xy, s, f, cor, sw=6, a="la"): d.text(xy, s, font=f, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=a)
def alfa(lay, u): lay.putalpha(lay.split()[3].point(lambda v: int(v * u))); return lay
def nova(): l = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return l, ImageDraw.Draw(l)
def gancho(img, t):
    if t >= EV["gancho_fim"]: return
    lay, d = nova(); f = F("Bangers", 92)
    for li, ps in enumerate([[("BANIRAM O ", BR), ("ELFO.", VD)], [("O ARCO AINDA É ", BR), ("INFINITO?!", AM)]]):
        x = (W - sum(d.textlength(p, font=f) for p, _ in ps)) / 2
        for p, c in ps: tc(d, (x, 178 + li * 100), p, f, c, 7); x += d.textlength(p, font=f)
    img.alpha_composite(alfa(lay, 1 - ramp(t, EV["gancho_fim"] - 0.2, 6)))
NOMES = {"Silver": 2, "Freed": 4}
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
def conta(img, t, y):
    """conta das manas: 4 disponíveis no turno 3; o combo pede 5; no turno 4 a quinta acende."""
    u = ramp(t, EV["c_conta"] + 0.05, 7); t4 = t >= EV["conta_t4"]; lay, d = nova(); r = 44; xs = [W / 2 + (i - 2) * 128 for i in range(5)]
    n = 0 if t < EV["conta4"] - 0.25 else min(4, 1 + int((t - EV["conta4"] + 0.25) / 0.09))
    for i, x in enumerate(xs):
        on = i < n or (i == 4 and t4); cor = VD if (i == 4 and t4) else (0x5C, 0xB4, 0xFF)
        if i == 4 and not t4:
            if t >= EV["conta5"]:
                for a in range(0, 360, 30): d.arc((x - r, y, x + r, y + 2 * r), a, a + 18, fill=VM, width=7)
                d.text((x, y + r), "?", font=F("Bangers", 62), fill=VM, anchor="mm")
            continue
        d.ellipse((x - r, y, x + r, y + 2 * r), fill=cor + (255,) if on else (26, 28, 34, 255), outline=(230, 236, 244, 255) if on else (84, 90, 100, 255), width=5)
        if on: d.text((x, y + r), str(i + 1), font=F("Bangers", 54), fill=(12, 16, 24), anchor="mm")
    img.alpha_composite(alfa(lay, u))
    if t4: a, b = [("TURNO 4: ", BR), ("5 DE 5", VD)], VD
    elif t >= EV["conta5"]: a, b = [("TURNO 3: ", BR), ("FALTA 1 MANA", VM)], VM
    elif t >= EV["conta4"] - 0.25: a, b = [("TURNO 3: ", BR), ("3 TERRENOS + MYR", AM)], AM
    else: a, b = [("DÁ NO TURNO 3?", AM)], AM
    caixa(img, y + 2 * r + 22, a, b, u)
def vida(t): return 20 - sum(t >= x for x in EV["vira"]) - sum(t >= x for x in EV["tiques"])
def angulo(t):
    v, dv, tk = EV["vira"], EV["desvira"], EV["tiques"]
    if t < tk[0]: return 90 * (ramp(t, v[0], 4) - ramp(t, dv[0], 4) + ramp(t, v[1], 4) - ramp(t, dv[1], 4))
    if t > tk[-1]: return 90 * ramp(t, tk[-1], 4)
    return 90 * (0.5 - 0.5 * math.cos(2 * math.pi * 2.4 * (t - tk[0])))  # ilustração do ciclo a 2,4 voltas/s; a conta corre no contador
def quadro(i):
    t = i / FPS; img = FUNDOS[(i // 2) % 4].copy(); t_in, k, modo = plano(t); A = aura(k); z, foco, u = camera(t, t_in); rot = 0.0; topo = TOPO
    if modo == "loop": esc = 1 - 0.35 * ramp(t, t_in, 6); rot = angulo(t)  # diagonal < 1080: nenhum canto sai do quadro ao virar
    elif modo == "conta": esc = 1 - 0.34 * ramp(t, t_in, 8)
    elif modo == "fim": esc = 1 - 0.34 * ramp(t, EV["ab_A"] - 0.4, 10)
    else: esc = 1.0
    if t < 0.2: esc *= 1 + 0.06 * (1 - t / 0.2)
    flut = 6 * math.sin(2 * math.pi * (t - t_in) / 3.0); ch = A.ch * esc
    bx, by = (W - CW * esc) / 2, topo + flut
    if modo == "loop": by = 900 - ch / 2 + flut
    bp = (bx + foco[0] * CW * esc, by + foco[1] * ch); al = (W / 2, min(max(bp[1], 640), 1180))
    sp = (bp[0] + (al[0] - bp[0]) * u, bp[1] + (al[1] - bp[1]) * u); zz = z * esc
    ay = math.radians(3 * math.sin(2 * math.pi * (t - t_in) / 4.2)); ax = math.radians(2 * math.sin(2 * math.pi * (t - t_in) / 5.3 + 1)); rr = math.radians(rot)
    def proj(px, py):
        x, y = px - A.W / 2, py - A.H / 2; x3 = x * math.cos(ay); z3 = x * math.sin(ay) + y * math.sin(ax); y3 = y * math.cos(ax); s = 2600 / (2600 + z3)
        X, Y = x3 * s, y3 * s; return X * math.cos(rr) - Y * math.sin(rr), X * math.sin(rr) + Y * math.cos(rr)
    fp = proj(A.M + foco[0] * A.cw, A.M + foco[1] * A.ch); src = [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]
    dst = [(sp[0] + zz * (q[0] - fp[0]), sp[1] + zz * (q[1] - fp[1])) for q in (proj(*s) for s in src)]
    it = 0.6 + (0.4 * max([1 - (t - x) / 0.3 for x in EV["vira"] + EV["tiques"] if 0 <= t - x < 0.3] or [0]) if modo == "loop" else 0.4 * u)
    if k == "seeker" and t >= EV["ban"]: it = 1.0
    sheen = (t - t_in) / 0.9 if (modo == "n" and k == "myr" and t - t_in <= 0.9) else None
    lay = cv2.warpPerspective(np.asarray(A.camada(t, it, sheen)), cv2.getPerspectiveTransform(np.float32(src), np.float32(dst)), (W, H), flags=cv2.INTER_AREA if zz < 0.8 else cv2.INTER_LINEAR)
    if modo == "loop" and t >= EV["resposta"]:  # Myr morto em resposta: a carta perde a cor
        lay = lay.copy(); g = cv2.cvtColor(cv2.cvtColor(lay[..., :3], cv2.COLOR_RGB2GRAY), cv2.COLOR_GRAY2RGB); ug = ramp(t, EV["resposta"], 8)
        lay[..., :3] = cv2.addWeighted(lay[..., :3], 1 - ug, g, 0.6 * ug, 0)
    img.alpha_composite(Image.fromarray(lay))
    if u > 0.01: img.alpha_composite(alfa(FAIXA.copy(), u))  # zoom: faixa escura atrás da legenda (nunca sobre o nome da carta)
    for t0, kk, _ in PLANOS[1:]:
        n = i - round(t0 * FPS)
        if n in (0, 1): img.alpha_composite(Image.new("RGBA", (W, H), CARTAS[kk]["flash"] + (int(255 * (0.40 if n == 0 else 0.18)),)))
    y2 = 0
    if modo == "loop":
        credito(img, k, 1350); v = vida(t); d = ImageDraw.Draw(img); tique = [t - x for x in EV["vira"] + EV["tiques"] if 0 <= t - x < 0.12]
        if t < EV["resposta"]:
            tc(d, (W / 2, 1500), str(v), F("Bangers", 168 + (14 if tique else 0)), VM if (tique or v == 0) else BR, 9, "mm")
            tc(d, (W / 2, 1606), "VIDA DO OPONENTE · EXEMPLO", F("Geist-Bold", 28), (205, 205, 212), 3, "mm")
        else: caixa(img, 1450, [("SEM MYR, ", BR), ("SEM LOOP", VM)], VM, ramp(t, EV["resposta"], 6))
    else:
        cy = TOPO + A.ch * esc + 20; credito(img, k, cy); y2 = int(cy + 80)
    if k == "seeker" and t >= EV["ban"] and modo == "n" and t >= EV["c_seeker"]:
        ub = ramp(t, EV["ban"], 5); lay, d = nova(); d.rounded_rectangle((160, 800, 920, 930), 18, fill=(190, 30, 24, 240), outline=(255, 255, 255, 255), width=6)
        d.text((540, 866), "BANIDO NO PAUPER · 29/06/2026", font=F("Bangers", 58), fill=BR, anchor="mm")
        lay = lay.rotate(5, Image.BICUBIC, center=(540, 866)); img.alpha_composite(alfa(lay, ub))
    if modo == "conta": conta(img, t, y2)
    if modo == "fim":
        if t >= EV["ab_A"]: caixa(img, y2, [("A", (255, 140, 100)), (" · FICA O ARCO", BR)], (0xFF, 0x6A, 0x3C), ramp(t, EV["ab_A"] - 0.05, 6))
        if t >= EV["ab_B"]: caixa(img, y2 + 112, [("B", VD), (" · VOLTA O ELFO", BR)], VD, ramp(t, EV["ab_B"] - 0.05, 6))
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
