# MB-VIT15 · Reel: cenas com a pilha inclinada, uma carta por baixo da outra (poses e deformação da MB-VIT10, aqui com duas cartas).
# Executado dentro de render.py quando o plano é «reel».
PX, PW, THETA, YS = 700, 600, 56.0, (1060, 760)      # centro x, largura, inclinação em graus, centro de cada lugar (0 = base, 1 = topo)
INFO = [("FANATICAL OFFERING", "A mágica", VI), ("GATILHO DO LEMBAS", "A habilidade", AM)]
ORD = ["offering", "lembas"]
def slot(i, oy=0): return dict(cx=PX, cy=YS[i] + oy, w=PW, th=THETA)
def mist(a, b, u): return {k: lerp(a[k], b[k], u) for k in a}
def quad(A, base, p):
    s = p["w"] / base; th = math.radians(p["th"]); r = math.radians(p.get("rot", 0)); dst = []
    for px, py in [(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]:
        X, y = (px - A.W / 2) * s, (py - A.H / 2) * s; z = -y * math.sin(th); Y = y * math.cos(th); q = 2600 / (2600 + z); X, Y = X * q, Y * q
        dst.append((p["cx"] + X * math.cos(r) - Y * math.sin(r), p["cy"] + X * math.sin(r) + Y * math.cos(r)))
    return np.float32([(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]), np.float32(dst)
_C = {}
def so_carta(k, base):
    if (k, base) not in _C:
        A = aura(k, base); o = Image.new("RGBA", (A.W, A.H), (0, 0, 0, 0)); o.alpha_composite(A.sombra); o.alpha_composite(A.carta, (A.M, A.M)); _C[(k, base)] = np.asarray(o)
    return _C[(k, base)]
def poe(img, arr, src, dst, al=1.0):
    x0, y0 = np.maximum(np.floor(dst.min(0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(dst.max(0)), (W, H)).astype(int)
    if x1 <= x0 or y1 <= y0: return
    lay = cv2.warpPerspective(arr, cv2.getPerspectiveTransform(src, dst - np.float32([x0, y0])), (int(x1 - x0), int(y1 - y0)), flags=cv2.INTER_AREA)
    if al < 0.99: lay = lay.copy(); lay[..., 3] = (lay[..., 3] * al).astype(np.uint8)
    img.alpha_composite(Image.fromarray(lay), (int(x0), int(y0)))
def cartas(img, t, ps):
    """ps = [(carta, pose, alfa, força da aura)], de baixo para cima: cada carta com a sua aura, a de cima tapa a de baixo."""
    for k, p, al, f in ps:
        if al <= 0.01: continue
        A = aura(k, 920); src, dst = quad(A, 920, p)
        if f > 0.02: poe(img, np.asarray(A.camada(t, min(1, 0.7 * f))), src, dst, al)
        poe(img, so_carta(k, 920), src, dst, al)
def rot_(img, i, u, n=None, y=None):
    """etiqueta à esquerda da carta: o que é e a ordem."""
    if u <= 0.01: return
    lay, d = nova(); nome, sub, cor = INFO[i]; y = (YS[i] + (70 if i == 0 else -20)) if y is None else y; x = 30 - 50 * (1 - u); d.rounded_rectangle((x, y - 68, x + 378, y + 68), 18, fill=(14, 14, 16, 244), outline=cor + (255,), width=6)
    linha(d, y - 20, [(nome, cor)], 62, 340, 0, x + 189); d.text((x + 189, y + 38), sub if n is None else n, font=F("Geist-Bold", 32), fill=BR, anchor="mm"); img.alpha_composite(alfa(lay, u))
def vago(img, t, s="TOPO DA PILHA"):
    """lugar vazio no topo: contorno tracejado na pose da carta."""
    A = aura("lembas", 920); _, q = quad(A, 920, slot(1)); m = A.M; M_ = cv2.getPerspectiveTransform(np.float32([(0, 0), (A.W, 0), (A.W, A.H), (0, A.H)]), q)
    c = cv2.perspectiveTransform(np.float32([[(m, m), (A.W - m, m), (A.W - m, A.H - m), (m, A.H - m)]]), M_)[0]; lay, d = nova()
    for a, b in zip(c, np.roll(c, -1, 0)):
        n = max(4, int(np.hypot(*(b - a)) / 40))
        for j in range(n): p0, p1 = a + (b - a) * j / n, a + (b - a) * (j + 0.58) / n; d.line((*p0, *p1), fill=(190, 190, 200, 255), width=5)
    linha(d, 690, [(s, (200, 200, 210))], 58, 420, 6, PX); img.alpha_composite(lay)
def escurece(img, a): img.alpha_composite(Image.new("RGBA", (W, H), (14, 14, 16, int(200 * a)))) if a > 0.01 else None
def cred2(img, y=1712):
    d = ImageDraw.Draw(img)
    for i, l in enumerate([CARTAS["offering"]["l"], CARTAS["lembas"]["l"], "© Wizards of the Coast · © MEE"]): d.text((W / 2, y + i * 33), l, font=F("Geist-Medium", 28), fill=(205, 205, 212), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0))
def base(img, t, oy=0, f=1.0): cartas(img, t, [("offering", slot(0, oy), 1, f)])
def queda(t, t0): return 16 * math.exp(-(t - t0) * 9) if t > t0 else 0
ALTO = dict(cx=W / 2, cy=1040.0, w=760, th=0.0)
def s_gancho(img, t, t0):   # quadro 0 = a pilha montada, a composição do fim (loop)
    cartas(img, t, [("offering", slot(0), 1, 1.0), ("lembas", slot(1, -26 * math.sin(math.pi * min(1, max(0, (t - 0.30) / 0.35)))), 1, 1.0 + 0.5 * ramp(t, 0.35, 5))]); rot_(img, 0, 1); rot_(img, 1, 1)
    etq(img, t, [("O CUSTO TAMBÉM ", BR), ("DISPARA?", AM)], GOLD, 0.35, 96); caixa(img, 1420, [("QUEM ", BR), ("RESOLVE PRIMEIRO?", AM)], AM, 1, 104, 130); cred2(img)
_com = s_com
def r_off(img, t, t0):
    """a mágica aparece de frente e deita-se na base da pilha."""
    d = EV["deita"]; u = ramp(t, d, 10); e_ = ramp(t, t0, 6); p = dict(ALTO, cy=1040 + 120 * (1 - e_)); cartas(img, t, [("offering", mist(p, slot(0, queda(t, d + 0.33)), u), e_, 1.0)])
    rot_(img, 0, ramp(t, d + 0.25, 4)); etq(img, t, [("MÁGICA ", BR), ("INSTANTÂNEA", VI)], VI, EV["fanatical"]); credito(img, "offering", CRD)
def r_custo(img, t, t0):
    """a mágica já está na pilha; o Lembas aparece por cima e é sacrificado."""
    a = ramp(t, t0, 6); s_ = EV["sacrifica"]; base(img, t); rot_(img, 0, 1); escurece(img, a); carta(img, t, "lembas", W / 2 + treme(t, s_, 14), 1030 + 200 * (1 - a), 740, al=a, ka=0.9)
    etq(img, t, [("CUSTO ADICIONAL: ", VM), ("SACRIFICAR", BR)], VM, t0 + 0.1, 88); carimbo(img, t, s_, 860, [("SACRIFICADO!", VM)], VM, 124); caixa(img, 1590, [("NÃO É ", BR), ("CUSTO DE ATIVAÇÃO", AM)], AM, ramp(t, EV["adicional"], 5), 74, 96); credito(img, "lembas", CRD)
def r_esp(img, t, t0):
    """pagamento em curso: o topo está vago e o gatilho espera fora da pilha."""
    c = EV["conjurar"]; on = t >= c; base(img, t, f=1.0 + 0.5 * on); vago(img, t); rot_(img, 0, 1, "Conjurada!" if on else "Sendo conjurada"); u = ramp(t, t0, 6)
    lay, d = nova(); d.rounded_rectangle((70, 1400, 1010, 1672), 24, fill=(24, 24, 30, 244), outline=(150, 150, 162, 255), width=6); linha(d, 1484, [("GATILHO DO LEMBAS", AM)], 84, 640, 0, 640); linha(d, 1590, [("ESPERANDO…", BR)], 84 * bate(t, EV["espera"], 8, 0.12), 640, 0, 640); img.alpha_composite(alfa(lay, u))
    if u > 0.5: carta(img, t, "lembas", 180, 1536, 168, ka=0.5, sway=0)
    etq(img, t, [("PRIMEIRO, ", AM), ("TERMINE DE CONJURAR", BR)], VI, c if on else t0, 84)
    if on: carimbo(img, t, c, 1060, [("CONJURADA!", VD)], VD, 104, -6, PX + 20)
    credito(img, "offering", CRD)
def r_topo(img, t, t0):
    """o gatilho aparece de frente e deita-se por cima da mágica."""
    p = EV["pilha"]; u = ramp(t, p, 10); a = ramp(t, t0, 6); pousa = p + 0.33; q = queda(t, pousa); base(img, t, q * 0.5); rot_(img, 0, 1)
    if u < 1: escurece(img, a * (1 - u))
    cartas(img, t, [("lembas", mist(dict(ALTO, cy=1040 + 200 * (1 - a)), slot(1, q), u), a, 1.4)]); rot_(img, 1, ramp(t, pousa, 5))
    etq(img, t, [("O GATILHO ENTRA ", BR), ("POR CIMA", AM)], GOLD, max(t0, EV["cima"]) if t >= EV["cima"] else t0, 88); caixa(img, 1420, [("O TOPO ", AM), ("RESOLVE PRIMEIRO", BR)], AM, ramp(t, EV["cima"], 6), 88, 116); cred2(img)
def r_res(img, t, t0):
    """o topo levanta-se e resolve; a mágica continua por baixo."""
    r = EV["resolve"]; u = ramp(t, r, 8); base(img, t, f=1 - 0.5 * u); rot_(img, 0, 1, "Espera a vez"); cartas(img, t, [("lembas", mist(slot(1), dict(ALTO, cx=690.0, cy=860.0, w=540), u), 1, 1.2)]); rot_(img, 1, 1 - ramp(t, r, 4))
    etq(img, t, [("1. ", AM), ("GATILHO DO LEMBAS", BR)], GOLD, t0, 88); carimbo(img, t, r + 0.22, 1440, [("RESOLVE PRIMEIRO!", VD)], VD, 112, -4); cred2(img)
def r_dep(img, t, t0):
    r = EV["depois"]; u = ramp(t, r, 9); cartas(img, t, [("offering", mist(slot(0), dict(ALTO, w=780), u), 1, 1.2)]); rot_(img, 0, 1 - ramp(t, r, 4), "Agora é a vez dela")
    if u < 0.5: lay, d = nova(); linha(d, 700, [("LEMBAS JÁ RESOLVEU", VD)], 70, 560, 6, PX); img.alpha_composite(alfa(lay, 1 - 2 * u))
    etq(img, t, [("2. ", AM), ("FANATICAL OFFERING", BR)], VI, t0, 88); carimbo(img, t, r + 0.22, 860, [("RESOLVE DEPOIS!", VD)], VD, 120); credito(img, "offering", CRD)
def r_fim(img, t, t0):   # mesma composição do quadro 0
    cartas(img, t, [("offering", slot(0), 1, 1.0), ("lembas", slot(1), 1, 1.0)]); rot_(img, 0, 1, "Resolve depois"); rot_(img, 1, 1, "Resolve primeiro"); etq(img, t, [("O CUSTO TAMBÉM ", BR), ("DISPARA!", AM)], GOLD, t0, 96)
    caixa(img, 1380, [("RESOLVE ", BR), ("DE CIMA PARA BAIXO", AM)], AM, ramp(t, t0 + 0.2, 6), 92, 120); cred2(img)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1540))
CENAS = [(0.0, s_gancho), (EV["c_com"], _com), (EV["c_off"], r_off), (EV["c_custo"], r_custo), (EV["c_cem"], s_cem), (EV["c_disp"], s_disp), (EV["c_esp"], r_esp), (EV["c_pilha"], r_topo), (EV["c_res"], r_res), (EV["c_grim"], s_grim), (EV["c_dep"], r_dep), (EV["c_mapa"], s_mapa), (EV["c_fim"], r_fim)]
CORTES = [(EV[k], cor) for k, cor in (("c_com", GOLD), ("c_off", VI), ("c_cem", VM), ("c_disp", GOLD), ("c_esp", VI), ("c_grim", GOLD), ("c_dep", VI), ("c_mapa", VD), ("c_fim", GOLD))]
