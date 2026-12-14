"""MB-VIT01 «Vitrine #01 · Doomsdrop» · render 1080×1920, 30 fps. Só cartas + vozes off (formato Vitrine, DECISOES 14/12/2026).
Fundo carvão #0E0E10 com grão e vinheta; uma carta de cada vez (~85 % da largura) com aura na sua cor (aura_carta.py), flutuação ±6 px
(3 s) e inclinação ±3°; corte seco com flash de 2 quadros na cor da carta seguinte; punch-ins 1,0→1,5 em 7 quadros; sheen no Sol Ring;
A/B; legenda palavra a palavra na faixa de cima; crédito por baixo da carta; marca d'água e logótipo BINDER no fim.
Uso: python3 render.py <trabalho> quadros <ini> <fim> <pasta>  |  python3 render.py <trabalho> still <t> <saida.png>"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
WK = sys.argv[1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../kit/vitrine"))
from aura_carta import AuraCarta
W, H, FPS = 1080, 1920, 30
P = json.load(open(f"{WK}/plano.json")); FALAS = P["falas"]; EV = P["eventos"]; TOT = P["total"]
F = lambda n, s: ImageFont.truetype(f"{WK}/fonts/{n}", int(s))
AM = (255, 216, 74); BR = (255, 255, 255)
CARTAS = {
 "necro":   dict(png="necropotence", tipo="preto", denso=False, flash=(0x6B, 0x3F, 0xA0), nome="Necropotence", art="Leonardo Vincent (Levinky)"),
 "wrath":   dict(png="wrath", tipo="branco", denso=False, flash=(0xFF, 0xF4, 0xD6), nome="Wrath of God", art="Terry Dodson"),
 "decree":  dict(png="decree", tipo="preto", denso=True, flash=(0x6B, 0x3F, 0xA0), nome="Decree of Pain", art="Peter Scanlan"),
 "solring": dict(png="solring", tipo="incolor", denso=False, flash=(0xC9, 0xCE, 0xD6), nome="Sol Ring", art="Veronica Fish"),
}
CW = 920; TOPO = 392  # largura da carta (85 %) e topo da carta em repouso
_AUR = {}
SEMENTE = {"necro": 7, "wrath": 11, "decree": 13, "solring": 17}
def aura(k):
    if k not in _AUR:
        c = CARTAS[k]; _AUR[k] = AuraCarta(f"{WK}/cards/{c['png']}.png", c["tipo"], CW, denso=c["denso"], seed=SEMENTE[k])  # v2: semente fixa (hash() mudava por processo)
    return _AUR[k]

def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)
def ramp(t, t0, n_quadros): return ease((t - t0) * FPS / n_quadros)

def carta_em(t):
    if EV["ins_sol_ini"] <= t < EV["ins_sol_fim"]: return "solring", EV["ins_sol_ini"]  # v2: insert na fala 1
    if t < EV["corte_wrath"]: return "necro", 0.0
    if t < EV["corte_decree"]: return "wrath", EV["corte_wrath"]
    if t < EV["corte_sol"]: return "decree", EV["corte_decree"]
    return "solring", EV["corte_sol"]

# punch-ins: (início, fim/saída, foco em frações da carta, zoom máx)
PI = {
 "necro": [(EV["pi_necro_nome"], EV["pi_necro_pay"], (0.30, 0.062), 1.5), (EV["pi_necro_pay"], EV["necro_out"], (0.50, 0.785), 1.5)],
 "wrath": [(EV["pi_wrath_txt"], 99, (0.50, 0.755), 1.5)],
 "decree": [(EV["pi_decree_nome"], EV["pi_decree_txt"], (0.32, 0.062), 1.5), (EV["pi_decree_txt"], 99, (0.50, 0.715), 1.5)],
 "solring": [(EV["pi_sol_arte"], EV["sol_out"], (0.50, 0.09), 1.35)],  # v2: foco alto para o nome ficar abaixo da legenda
}
def camera(k, t):
    """(zoom, foco_frac, peso) — interpola entre repouso e o punch-in ativo; troca direta entre punch-ins seguidos."""
    z, foco, u = 1.0, (0.5, 0.5), 0.0
    lst = PI[k]
    for i, (a, b, f, zm) in enumerate(lst):
        if t >= a:
            ui = ramp(t, a, 7)
            prev = lst[i - 1] if i > 0 and abs(lst[i - 1][1] - a) < 1e-3 else None
            if prev and ui < 1:  # de um punch-in para o seguinte
                pf, pz = prev[2], prev[3]
                return (pz + (zm - pz) * ui, (pf[0] + (f[0] - pf[0]) * ui, pf[1] + (f[1] - pf[1]) * ui), 1.0)
            uo = ramp(t, b, 10) if t >= b else 0
            nxt = lst[i + 1] if i + 1 < len(lst) else None
            if nxt and abs(nxt[0] - b) < 1e-3 and t >= b: continue
            u = ui * (1 - uo); z = 1 + (zm - 1) * u; foco = f
    return z, foco, u

def intensidade(k, t):
    kk = 0.6
    if k == "necro": kk += 0.4 * (ramp(t, EV["pulso_necro"] - 0.1, 6) * (1 - ramp(t, EV["pulso_necro"] + 0.6, 14)))
    if k == "solring": kk += 0.4 * ramp(t, EV["aura_sol_sobe"], 12)
    return kk

def homografia(src, dst):
    A = []; B = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]; B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float))

# fundo: carvão + grão + vinheta (4 variantes de grão)
def _fundos():
    r = np.random.default_rng(5); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vin = 1 - 0.55 * np.clip(((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2, 0, 1)
    out = []
    for i in range(4):
        g = r.normal(0, 4.0, (H // 2, W // 2)).astype(np.float32)
        g = np.asarray(Image.fromarray(np.clip(g + 128, 0, 255).astype(np.uint8)).resize((W, H), Image.BILINEAR), np.float32) - 128
        base = (np.array([14, 14, 16], np.float32)[None, None] + g[..., None] * 0.9) * vin[..., None]
        out.append(Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA"))
    return out
FUNDOS = _fundos()

SIMB = Image.open(f"{WK}/logo/binder_simbolo.png").convert("RGBA")
LOCK = Image.open(f"{WK}/logo/lockup.png").convert("RGBA")
def marca_agua(img):
    s = SIMB.resize((62, 62), Image.LANCZOS); a = np.asarray(s.split()[3], np.float32) * 0.5; s.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(s, (40, 70))

def texto_contorno(d, xy, txt, fnt, cor, sw=6, anchor="la"):
    d.text(xy, txt, font=fnt, fill=cor, stroke_width=sw, stroke_fill=(0, 0, 0), anchor=anchor)

def gancho(img, t):
    if t >= EV["gancho_fim"]: return
    al = 1 - ramp(t, EV["gancho_fim"] - 0.2, 6)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); f = F("Bangers.ttf", 76)
    linhas = [[("17", AM), (" CARTAS PRO DESTINO.", BR)], [("A MAIS JOGADA FOI PRUM ", BR), ("ESQUILO?", AM)]]
    if max(d.textlength("".join(p for p, _ in l), font=f) for l in linhas) > 980: f = F("Bangers.ttf", 70)  # v2
    for li, partes in enumerate(linhas):
        tw = sum(d.textlength(p, font=f) for p, _ in partes); x = (W - tw) / 2; y = 196 + li * 88
        for p, c in partes:
            texto_contorno(d, (x, y), p, f, c, 7); x += d.textlength(p, font=f)
    if al < 1:
        a = np.asarray(lay.split()[3], np.float32) * al; lay.putalpha(Image.fromarray(a.astype(np.uint8)))
    img.alpha_composite(lay)

def fala_em(t):
    for f in FALAS:
        if f["ini"] - 0.05 <= t <= f["fim"] + 0.18: return f
    return None

NOMES = {"Wrath": 3, "Decree": 3, "Sol": 2, "Secret": 2, "Garota": 2, "Doutor": 2}
def paginas(pal):
    """páginas de até 2 linhas de ~18 caracteres; nomes de cartas nunca se partem; frase nova (. ? :) abre página."""
    unid, i = [], 0
    while i < len(pal):
        n = NOMES.get(pal[i][0], 1); unid.append(list(range(i, min(i + n, len(pal))))); i += n
    pags, cur, linha, n = [], [], [], 0
    for u in unid:
        txt = " ".join(pal[j][0] for j in u)
        if n + len(txt) > 20 and linha:
            cur.append(linha); linha, n = [], 0
            if len(cur) == 2: pags.append(cur); cur = []
        linha += u; n += len(txt) + 1
        if txt[-1] in ".?:" and len(txt) > 2:
            cur.append(linha); linha, n = [], 0; pags.append(cur); cur = []
    if linha: cur.append(linha)
    if cur: pags.append(cur)
    return pags

def legenda(img, t):
    f = fala_em(t)
    if not f: return
    pal = f["palavras"]
    if f["id"] == "F1" and t < EV["gancho_fim"]: return  # o gancho cobre o início da fala 1
    atual = max([i for i, p in enumerate(pal) if p[1] - 0.04 <= t] or [0])
    pags = paginas(pal)
    pg = next((pg for pg in pags if atual in sum(pg, [])), pags[-1])
    d = ImageDraw.Draw(img); fn = F("Bangers.ttf", 84)
    tag = "BURN" if f["voz"] == "burn" else "MANA"; ctag = (255, 110, 80) if tag == "BURN" else (110, 190, 255)
    texto_contorno(d, (W / 2, 168), tag, F("Geist-Bold.ttf", 30), ctag, 4, "mm")
    y0 = 210 if len(pg) == 2 else 252
    for li, linha in enumerate(pg):
        ws = [pal[i][0].upper() for i in linha]
        tw = d.textlength(" ".join(ws), font=fn); x = (W - tw) / 2; y = y0 + li * 92
        for i, w in zip(linha, ws):
            p = pal[i]
            if p[1] - 0.04 <= t:
                cor = AM if p[3] else BR
                texto_contorno(d, (x, y), w, fn, cor, 7)
            x += d.textlength(w + " ", font=fn)

def credito(img, k, cy):
    """v2: Geist-Medium 28 px (letra ≥ 24 px de altura), entrelinha 33; parte a 1.ª linha em duas se passar de 1000 px. Devolve o n.º de linhas."""
    c = CARTAS[k]; d = ImageDraw.Draw(img); fn = F("Geist-Medium.ttf", 28)
    l1 = f"{c['nome']} · Secret Lair x Marvel · Arte: {c['art']}"
    linhas = [l1] if d.textlength(l1, font=fn) <= 1000 else [f"{c['nome']} · Secret Lair x Marvel", f"Arte: {c['art']}"]
    linhas.append("© Wizards of the Coast · Marvel")
    for i, l in enumerate(linhas):
        d.text((W / 2, cy + i * 33), l, font=fn, fill=(205, 205, 212, 225), anchor="mt", stroke_width=2, stroke_fill=(0, 0, 0, 170))
    return len(linhas)

def ab(img, t, y0):
    """v2: caixas por baixo do crédito (96 px, intervalo 16), fora da carta."""
    if t < EV["ab_A"]: return
    d = ImageDraw.Draw(img); fn = F("Bangers.ttf", 54)
    itens = [(EV["ab_A"], "A", " · NECRO DO DESTINO", (0xB8, 0x92, 0xFF), (0x6B, 0x3F, 0xA0), y0),
             (EV["ab_B"], "B", " · SOL RING DO ESQUILO", (0xE6, 0xEA, 0xF0), (0xC9, 0xCE, 0xD6), y0 + 112)]
    for t0, L, txt, cl, co, y in itens:
        if t < t0: continue
        u = ramp(t, t0 - 0.05, 6); yy = y + (1 - u) * 40
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        dl.rounded_rectangle((110, yy, 970, yy + 96), 20, fill=(14, 14, 16, 225), outline=co + (255,), width=6)
        tw = dl.textlength(L + txt, font=fn); x = (W - tw) / 2
        dl.text((x, yy + 48), L, font=fn, fill=cl, anchor="lm"); dl.text((x + dl.textlength(L, font=fn), yy + 48), txt, font=fn, fill=BR, anchor="lm")
        if u < 1:
            a = np.asarray(lay.split()[3], np.float32) * u; lay.putalpha(Image.fromarray(a.astype(np.uint8)))
        img.alpha_composite(lay)

def quadro(i):
    t = i / FPS
    img = FUNDOS[(i // 2) % 4].copy()
    k, t_in = carta_em(t); A = aura(k)
    z, foco, u = camera(k, t)
    # fecho: carta encolhe e sobe para o logótipo entrar por baixo
    # v2: a partir do A/B a carta encolhe para 0,66 em 10 quadros (topo fixo), para o A/B ficar por baixo
    uf = ramp(t, EV["ab_A"] - 0.40, 10) if (k == "solring" and t >= EV["corte_sol"]) else 0
    esc = 1 - 0.34 * uf
    ch = A.ch * esc
    # posição base do canto da carta (repouso) + flutuação
    flut = 6 * math.sin(2 * math.pi * (t - t_in) / 3.0)
    base_x = (W - CW * esc) / 2; base_y = TOPO + flut
    fx, fy = foco
    bp = (base_x + fx * CW * esc, base_y + fy * ch)  # foco em repouso
    alvo = (W / 2, min(max(bp[1], 640), 1240))
    sp = (bp[0] + (alvo[0] - bp[0]) * u, bp[1] + (alvo[1] - bp[1]) * u)
    zz = z * esc
    ay = math.radians(3.0 * math.sin(2 * math.pi * (t - t_in) / 4.2)); ax = math.radians(2.0 * math.sin(2 * math.pi * (t - t_in) / 5.3 + 1))
    # cantos do canvas da aura (carta + margem) → ecrã
    M = A.M; cw, chh = A.W, A.H
    cx_card, cy_card = M + fx * A.cw, M + fy * A.ch  # foco em coordenadas do canvas
    def proj(px, py):
        x = (px - cw / 2); y = (py - chh / 2); zf = 2600.0
        x3 = x * math.cos(ay); z3 = x * math.sin(ay); y3 = y * math.cos(ax) + z3 * math.sin(ax) * 0.0; z3 += y * math.sin(ax)
        s = zf / (zf + z3); return x3 * s, y3 * s
    fpx, fpy = proj(cx_card, cy_card)
    dst = [];
    for (px, py) in [(0, 0), (cw, 0), (cw, chh), (0, chh)]:
        qx, qy = proj(px, py); dst.append((sp[0] + zz * (qx - fpx), sp[1] + zz * (qy - fpy)))
    src = [(0, 0), (cw, 0), (cw, chh), (0, chh)]
    coef = homografia(dst, src)
    sheen = None
    if k == "solring" and EV["sheen"] <= t <= EV["sheen"] + 0.9: sheen = (t - EV["sheen"]) / 0.9
    lay = A.camada(t, intensidade(k, t), sheen)
    tr = lay.transform((W, H), Image.PERSPECTIVE, tuple(coef), Image.BILINEAR)
    img.alpha_composite(tr)
    # flash de 2 quadros na cor da carta nova
    for tc, kk in ((EV["ins_sol_ini"], "solring"), (EV["ins_sol_fim"], "necro"), (EV["corte_wrath"], "wrath"), (EV["corte_decree"], "decree"), (EV["corte_sol"], "solring")):
        n = i - round(tc * FPS)
        if n in (0, 1):
            fl = Image.new("RGBA", (W, H), CARTAS[kk]["flash"] + (int(255 * (0.55 if n == 0 else 0.25)),)); img.alpha_composite(fl)
    # crédito por baixo da carta (posição de repouso, sem acompanhar o punch-in)
    cy = TOPO + A.ch * esc + 14
    nl = credito(img, k, cy)
    y_ab = int(cy + nl * 33 + 14)
    ab(img, t, y_ab)
    if t >= EV["logo"]:
        ul = ramp(t, EV["logo"], 8); lw = 190; lk = LOCK.resize((lw, round(LOCK.height * lw / LOCK.width)), Image.LANCZOS)
        a = np.asarray(lk.split()[3], np.float32) * ul; lk.putalpha(Image.fromarray(a.astype(np.uint8)))
        img.alpha_composite(lk, ((W - lw) // 2, y_ab + 112 + 96 + 14))
    else:
        marca_agua(img)
    gancho(img, t)
    legenda(img, t)
    return img.convert("RGB")

if __name__ == "__main__":
    modo = sys.argv[2]
    if modo == "still":
        quadro(round(float(sys.argv[3]) * FPS)).save(sys.argv[4])
    else:
        a, b, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; os.makedirs(out, exist_ok=True)
        for i in range(a, b):
            quadro(i).save(f"{out}/{i:05d}.jpg", quality=94)
