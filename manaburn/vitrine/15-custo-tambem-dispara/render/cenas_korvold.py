# MB-VIT15 v2 (Korvold) · cenas. Executado dentro de render.py, depois das funções da pilha de cenas_reel.py (até s_gancho).
VE = (98, 216, 126)
INFO = [("HARROW", "A mágica", VE), ("GATILHO DO KORVOLD", "A habilidade", AM)]
ELE = lambda u: [(0.083, 0.765, 0.850, 0.794, u), (0.083, 0.794, 0.878, 0.823, u)]       # ELD 329: «Whenever you sacrifice a permanent, put a / +1/+1 counter on Korvold and draw a card.»
PAGA = lambda u: [(0.083, 0.647, 0.815, 0.680, u, VM), (0.083, 0.681, 0.565, 0.715, u, VM)]   # EOC 98: «As an additional cost to cast this spell, / sacrifice a land.»
DANO = lambda u: [(0.083, 0.655, 0.735, 0.688, u), (0.083, 0.690, 0.915, 0.723, u), (0.083, 0.724, 0.410, 0.757, u)]   # WAR 204
def base(img, t, oy=0, f=1.0): cartas(img, t, [("harrow", slot(0, oy), 1, f)])
def credN(img, ks, y=1712):
    d = ImageDraw.Draw(img)
    for i, l in enumerate([CARTAS[k]["l"] for k in ks] + ["© Wizards of the Coast"]): d.text((W / 2, y + i * 33), l, font=F("Geist-Medium", 28 if d.textlength(l, font=F("Geist-Medium", 28)) < 1030 else 26), fill=(205, 205, 212), anchor="mt", stroke_width=3, stroke_fill=(0, 0, 0))
def tremor(img, t, t0, amp=16):
    """abanão do quadro no impacto (vertical, para nunca cortar dos lados)."""
    d = round(treme(t, t0, amp))
    if d: img.paste(img.transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, -d), Image.NEAREST))
def raio(img, t, t0, x0, y0, x1, y1, cor=(140, 240, 120)):
    """energia que sai do terreno sacrificado e chega ao Korvold."""
    u = (t - t0) / 0.42
    if not 0 <= u <= 1: return
    lay, d = nova(); r = np.random.default_rng(3)
    for k in range(26):
        v = min(1, max(0, u * 1.5 - 0.5 * k / 26)); a = math.sin(math.pi * v); ox, oy = r.normal(0, 90, 2); x = lerp(x0, x1, ease(v)) + ox * a; y = lerp(y0, y1, ease(v)) + oy * a; q = 5 + 12 * a; d.ellipse((x - q, y - q, x + q, y + q), fill=cor + (int(235 * a),))
    img.alpha_composite(lay)
def contador(img, t, t0, x=800, y=1560):
    """força e resistência do Korvold: 4/4 passa a 5/5."""
    on = t >= t0; z = bate(t, t0, 9, 0.30) if on else 1; lay, d = nova(); w, h = 150 * z, 74 * z; cor = VE if on else BR
    d.rounded_rectangle((x - w, y - h, x + w, y + h), 24, fill=(14, 14, 16, 248), outline=cor + (255,), width=9); linha(d, y, [("5/5" if on else "4/4", cor)], 132 * z, 290 * z, 0, x); img.alpha_composite(lay)
def k_gancho(img, t, t0):   # quadro 0 = Korvold inteiro e o terreno à frente; o terreno é sacrificado e o Korvold dispara
    s_, d_ = EV["sac0"], EV["disp0"]; u = ramp(t, s_, 14); carta(img, t, "korvold", W / 2, LCY - 20, LG * (1 + 0.05 * ramp(t, d_, 6)) * bate(t, d_, 9, 0.05), ka=0.6 + 0.4 * ramp(t, d_, 5)); pulso(img, t, d_, W / 2, LCY - 20, LG)
    carta(img, t, "forest", 800 + treme(t, s_, 12), 1430 + 260 * u, 330, rot=7 + 14 * u, cinza=0.9 * u, al=1 - ramp(t, s_ + 0.30, 9), ka=0.8 * (1 - u)); raio(img, t, s_ + 0.15, 800, 1430, W / 2, 900)
    etq(img, t, [("O CUSTO TAMBÉM ", BR), ("DISPARA?", AM)], GOLD, 0.0 if t < d_ else d_, 96)
    if s_ <= t < d_: carimbo(img, t, s_, 1230, [("SACRIFICADO!", VM)], VM, 120)
    carimbo(img, t, d_, 880, [("DISPAROU!", AM)], AM, 140); credN(img, ["korvold", "forest"]); tremor(img, t, d_)
def par(img, t, t0, ua=0.0):
    """as duas candidatas lado a lado, inteiras."""
    a, b = ramp(t, t0, 6), ramp(t, t0 + 0.10, 6); carta(img, t, "harrow", lerp(-300, 285, a), 1010, 460, ka=0.9, sway=0.6); carta(img, t, "korvold", lerp(1380, 795, b), 1010, 460, ka=0.9, sway=0.6)
def k_quiz(img, t, t0):
    par(img, t, t0); etq(img, t, [("QUEM ", BR), ("RESOLVE PRIMEIRO?", AM)], GOLD, EV["resolve0"] if t >= EV["resolve0"] else t0, 100)
    caixa(img, 1390, [("A  ", AM), ("HARROW", VE)], VE, ramp(t, t0 + 0.15, 5), 92, 120, 65, 505); caixa(img, 1390, [("B  ", AM), ("KORVOLD", BR)], AM, ramp(t, t0 + 0.25, 5), 92, 120, 575, 1015)
    caixa(img, 1545, [("JÁ ESCOLHEU ", BR), ("A SUA?", AM)], GOLD, ramp(t, EV["resolve0"] + 0.35, 6), 80, 104, 230, 850); credN(img, ["harrow", "korvold"])
def k_com(img, t, t0):
    carta(img, t, "korvold", W / 2, 1230, 640, cinza=0.25, ka=0.7); u = ramp(t, t0, 7); y = 430 + (1 - u) * 70; lay, d = nova()
    d.rounded_rectangle((32, y - 8, 1048, y + COM.height + 8), 32, fill=AM + (255,)); lay.alpha_composite(COM, (40, round(y))); img.alpha_composite(alfa(lay, u))
    caixa(img, 800, [("IDEIA DE ", BR), ("@MINHASCARTINHASMTG", AM)], AM, ramp(t, t0 + 0.3, 6), 76, 100); carimbo(img, t, EV["obrigado"], 1230, [("MUITO OBRIGADO!", AM)], AM, 128); credito(img, "korvold", CRD)
def k_kor(img, t, t0):
    grande(img, t, "korvold", t0); etq(img, t, [("KORVOLD ", AM), ("NA MESA", BR)], GOLD, t0, 96)
def k_txt(img, t, t0):
    """o texto que interessa, traduzido em duas etiquetas."""
    g, b = EV["cresce"], EV["compra"]; grande(img, t, "korvold", t0, ramp(t, t0, 8), 1.22, 0.76, entra=False, marca=ELE(ramp(t, EV["sac1"], 8))); etq(img, t, [("SACRIFICOU ALGO?", AM)], GOLD, EV["sac1"] if t >= EV["sac1"] else t0, 96)
    caixa(img, 1490, [("ELE CRESCE", VE)], VE, ramp(t, g, 5), 88, 116, 60, 530); caixa(img, 1490, [("+1 CARTA", VE)], VE, ramp(t, b, 5), 88, 116, 550, 1020)
def k_har(img, t, t0):
    d = EV["deita"]; u = ramp(t, d, 10); a = ramp(t, t0, 6); cartas(img, t, [("harrow", mist(dict(ALTO, cy=1040 + 120 * (1 - a)), slot(0, queda(t, d + 0.33)), u), a, 1.1)])
    rot_(img, 0, ramp(t, d + 0.25, 4)); etq(img, t, [("VOCÊ CONJURA ", BR), ("HARROW", VE)], VE, t0, 96); credito(img, "harrow", CRD)
def k_sac(img, t, t0):
    """Harrow na pilha; o terreno é o preço."""
    a = ramp(t, t0, 6); s_ = EV["sacrificar"]; v = ramp(t, s_ + 0.45, 14); base(img, t); rot_(img, 0, 1); escurece(img, a * 0.9); carta(img, t, "forest", W / 2 + treme(t, s_, 14), 1030 + 200 * (1 - a) + 40 * v, 740 * (1 - 0.05 * v), al=a, ka=0.9 * (1 - 0.6 * v), rot=-4 * v, cinza=0.8 * v)
    etq(img, t, [("PARA PAGAR: ", VM), ("UM TERRENO", BR)], VM, t0 + 0.1, 92); carimbo(img, t, s_, 960, [("SACRIFICADO!", VM)], VM, 128); credito(img, "forest", CRD); tremor(img, t, s_, 12)
def k_disp(img, t, t0):
    d = EV["dispara"]; carta(img, t, "korvold", W / 2, LCY + treme(t, d), LG * bate(t, d, 9, 0.05), ka=0.5 + 0.5 * ramp(t, d, 5), cinza=0.45 * (1 - ramp(t, d, 5)), marca=ELE(ramp(t, d, 7))); pulso(img, t, d, W / 2, LCY, LG); raio(img, t, d - 0.30, W / 2, 1650, W / 2, 900)
    etq(img, t, [("KORVOLD ", BR), ("DISPAROU!", AM)] if t >= d else [("TERRENO ", BR), ("SACRIFICADO…", VM)], GOLD if t >= d else VM, d if t >= d else t0, 96); credito(img, "korvold", CRD); tremor(img, t, d)
def k_esp(img, t, t0):
    c = EV["conjurar"]; on = t >= c; base(img, t, f=1.0 + 0.5 * on); vago(img, t); rot_(img, 0, 1, "Conjurada!" if on else "Sendo conjurada"); u = ramp(t, t0, 6)
    lay, d = nova(); d.rounded_rectangle((70, 1400, 1010, 1672), 24, fill=(24, 24, 30, 244), outline=(150, 150, 162, 255), width=6); linha(d, 1484, [("GATILHO DO KORVOLD", AM)], 84, 640, 0, 640); linha(d, 1590, [("ESPERANDO…", BR)], 84 * bate(t, EV["espera"], 8, 0.12), 640, 0, 640); img.alpha_composite(alfa(lay, u))
    if u > 0.5: carta(img, t, "korvold", 180, 1536, 168, ka=0.5, sway=0)
    etq(img, t, [("PRIMEIRO, ", AM), ("TERMINE DE CONJURAR", BR)], VE, c if on else t0, 84)
    if on: carimbo(img, t, c, 1060, [("CONJURADA!", VD)], VD, 104, -6, PX + 20)
    credito(img, "harrow", CRD)
def k_pilha(img, t, t0):
    """o Korvold paira e deita-se por cima do Harrow."""
    p = EV["cima"]; a = ramp(t, p - 0.45, 6); u = ramp(t, p, 10); pousa = p + 0.33; q = queda(t, pousa); base(img, t, q * 0.5, 1.0 + 0.5 * (EV["embaixo"] <= t < p)); rot_(img, 0, 1, "Embaixo" if t >= EV["embaixo"] else None)
    if t < p - 0.3: vago(img, t)
    if 0 < u < 1 or (a > 0 and u == 0): escurece(img, a * (1 - u) * 0.7)
    cartas(img, t, [("korvold", mist(dict(ALTO, cy=1040 + 200 * (1 - a)), slot(1, q), u), a, 1.4)]); rot_(img, 1, ramp(t, pousa, 5), "Em cima")
    etq(img, t, [("OLHA A ", BR), ("PILHA", AM)], GOLD, t0, 100); caixa(img, 1420, [("QUEM ", BR), ("SAI PRIMEIRO?", AM)], AM, ramp(t, pousa + 0.15, 6), 92, 120); credN(img, ["harrow", "korvold"]); tremor(img, t, pousa, 10)
def k_res(img, t, t0):
    r = EV["resolve"]; u = ramp(t, r, 8); base(img, t, f=1 - 0.5 * u); rot_(img, 0, 1, "Espera a vez"); cartas(img, t, [("korvold", mist(slot(1), dict(ALTO, cx=690.0, cy=860.0, w=540), u), 1, 1.2)]); rot_(img, 1, 1 - ramp(t, r, 4), "Em cima")
    etq(img, t, [("RESPOSTA: ", BR), ("B, KORVOLD!", VD)] if t >= r else [("QUEM ESTÁ ", BR), ("EM CIMA…", AM)], VD if t >= r else GOLD, r if t >= r else t0, 96); carimbo(img, t, r + 0.15, 1440, [("RESOLVE PRIMEIRO!", VD)], VD, 112, -4); credN(img, ["harrow", "korvold"])
def k_cre(img, t, t0):
    g, b = EV["cresce2"], EV["compra2"]; u = ramp(t, g, 12); v = ramp(t, b - 0.06, 8); carta(img, t, "korvold", W / 2, LCY - 20, lerp(760, LG, u) * bate(t, g, 9, 0.05), ka=0.6 + 0.4 * u); pulso(img, t, g, W / 2, LCY - 20, LG, VE); contador(img, t, g)
    if v > 0: carta(img, t, "back", 250, lerp(2150, 1470, v), 300, rot=-7, ka=0.8, sway=0.4); caixa(img, 1610, [("+1 CARTA", VD)], VD, ramp(t, b + 0.15, 5), 74, 92, 90, 410)
    etq(img, t, [("KORVOLD ", BR), ("CRESCE", VE)] + ([(" E VOCÊ ", BR), ("COMPRA", VE)] if t >= b else []), VE, b if t >= b else t0, 92); credito(img, "korvold", CRD); tremor(img, t, g, 10)
def k_dep(img, t, t0):
    r = EV["harrow"]; u = ramp(t, r, 8); cartas(img, t, [("harrow", mist(slot(0), dict(ALTO, w=780), u), 1, 1.2)]); rot_(img, 0, 1 - ramp(t, r, 4), "Agora é a vez dela")
    if u < 0.5: lay, d = nova(); linha(d, 700, [("KORVOLD JÁ RESOLVEU", VD)], 70, 560, 6, PX); img.alpha_composite(alfa(lay, 1 - 2 * u))
    etq(img, t, [("SÓ DEPOIS, ", AM), ("HARROW", VE)], VE, t0, 96); credito(img, "harrow", CRD)
def k_ter(img, t, t0):
    a, b = ramp(t, t0, 7), ramp(t, t0 + 0.14, 7); carta(img, t, "mountain", lerp(-300, 285, a), 1030, 470, rot=-3, ka=1.0, sway=0.6); carta(img, t, "swamp", lerp(1380, 795, b), 1030, 470, rot=3, ka=1.0, sway=0.6)
    etq(img, t, [("HARROW ", VE), ("BUSCA DOIS BÁSICOS", BR)], VE, t0, 92); carimbo(img, t, EV["dois"], 1470, [("+2 TERRENOS!", VD)], VD, 124, -4); credito(img, "mountain", CRD)
def k_dev(img, t, t0):
    d = EV["dano"]; grande(img, t, "devil", t0, marca=DANO(ramp(t, d - 0.1, 8))); pulso(img, t, d, W / 2, LCY, LG, VM); etq(img, t, [("DANO ", VM), ("ANTES DA MÁGICA", BR)] if t >= EV["antes"] else [("MAYHEM DEVIL: ", BR), ("IGUAL!", AM)], VM, EV["antes"] if t >= EV["antes"] else t0, 92)
    carimbo(img, t, d, 860, [("1 DE DANO!", VM)], VM, 140); tremor(img, t, d)
def k_reg(img, t, t0):
    """a regra em três passos, com a pilha a montar-se ao lado de cada palavra."""
    p = EV["vai"]; u = ramp(t, p, 9); base(img, t); rot_(img, 0, 1, "Embaixo"); cartas(img, t, [("korvold", mist(slot(1, -105), slot(1, queda(t, p + 0.30)), u), ramp(t, EV["disparou"], 6), 1.2)]); rot_(img, 1, ramp(t, p + 0.25, 5), "Em cima")
    etq(img, t, [("GUARDE ", BR), ("ASSIM:", AM)], GOLD, t0, 100); ps = [("PAGOU", AM if t >= EV["pagou"] else CZ), (" » ", BR), ("DISPAROU", AM if t >= EV["disparou"] else CZ), (" » ", BR), ("VAI POR CIMA", AM if t >= p else CZ)]
    caixa(img, 1420, ps, GOLD, ramp(t, t0 + 0.1, 6), 84, 120, 50, 1030); credN(img, ["harrow", "korvold"])
def k_fim(img, t, t0):   # volta ao Korvold do quadro 0
    u = ramp(t, t0, 9); w = lerp(LG, 590, u); carta(img, t, "korvold", W / 2, lerp(LCY - 20, 930, u), w, ka=1.0); etq(img, t, [("QUAL CARTA FAZ ISSO ", BR), ("NO SEU DECK?", AM)], GOLD, t0, 92)
    caixa(img, 1390, [("CONTE ", BR), ("NOS COMENTÁRIOS!", AM)], AM, ramp(t, EV["seu"], 6), 88, 116, 130, 950); credito(img, "korvold", CRD)
    if t >= EV["logo"]: img.alpha_composite(alfa(LOCK.copy(), ramp(t, EV["logo"], 8)), ((W - 190) // 2, 1540))
CENAS = [(0.0, k_gancho), (EV["c_quiz"], k_quiz), (EV["c_com"], k_com), (EV["c_kor"], k_kor), (EV["c_txt"], k_txt), (EV["c_har"], k_har), (EV["c_sac"], k_sac), (EV["c_disp"], k_disp), (EV["c_esp"], k_esp), (EV["c_pilha"], k_pilha), (EV["c_res"], k_res), (EV["c_cre"], k_cre), (EV["c_dep"], k_dep), (EV["c_ter"], k_ter), (EV["c_dev"], k_dev), (EV["c_reg"], k_reg), (EV["c_fim"], k_fim)]
CORTES = [(EV[k], cor) for k, cor in (("c_quiz", GOLD), ("c_com", GOLD), ("c_har", VE), ("c_disp", GOLD), ("c_esp", VE), ("c_cre", VE), ("c_dep", VE), ("c_ter", VE), ("c_dev", VM), ("c_reg", GOLD), ("c_fim", GOLD))]
