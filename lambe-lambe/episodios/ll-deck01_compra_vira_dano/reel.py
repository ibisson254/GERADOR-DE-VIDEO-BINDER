"""LL-DECK01 · «Comprou? Vira dano.» Deck tech em 2 palavras (Niv-Mizzet, Parun), no padrão de vídeo do Lambe-lambe.
Inspiração de formato (não de conteúdo): Reel de deck tech por palavras-chave enviado pelo fundador a 04/12/2026.
Factos = Oracle das cartas (Scryfall, 04/12/2026, cartas/creditos.json). Sem números, sem rankings, sem «ganha sempre».
Uso: python3 -I reel.py <saida.mp4> [--mudo]   · zero créditos externos; música escolhida no Instagram."""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '../../kit_video')))
import motor_video as V
from motor_video import Peca, T, caixa, peca_folha, peca_carta_recortada, PRETO

SAIDA = os.path.abspath(sys.argv[1]); MUDO = '--mudo' in sys.argv
C = lambda n: os.path.join(AQUI, 'cartas', n)
NIV, CUR, OPH, TAN = C('niv_mizzet_parun_192.png'), C('curiosity_147.png'), C('ophidian_eye_70.png'), C('tandem_lookout_53.png')
F2 = ((-.94, -1, -40), (.94, -1, 40))
def GE(txt, fs=22, cor='#2a2a2a', w=900):
    return f'<div style="position:relative;font-family:Geist;font-weight:500;font-size:{fs}px;line-height:1.35;color:{cor};text-align:center;width:{w}px">{txt}</div>'
SETA = V.svg(120, 90, '<path d="M60 8 V70" stroke="#E61E6E" stroke-width="12" stroke-linecap="round"/>'
                      '<path d="M30 48 L60 80 L90 48" stroke="#E61E6E" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

t = {}
t['a1'] = caixa(880, 230, T('Esse dragão transforma<br><span class="k">comprar</span> em <span class="k">dano.</span>', 76, w=880))
t['b1'] = caixa(900, 300, T('O deck<br>em <span style="color:#FFD84A">2 palavras</span>', 120, '#fff', w=900))
t['b2'] = caixa(760, 150, T('1 · Compra', 110, w=760, extra='white-space:nowrap;'))
t['b3'] = caixa(760, 150, T('2 · Dano', 110, '#fff', w=760, extra='white-space:nowrap;'))
t['c1'] = caixa(880, 210, T('Comprou uma carta?<br>Ele causa <span class="k">1 de dano.</span>', 68, w=880))
t['d1'] = caixa(900, 210, T('Causou dano ao oponente?<br><span class="g">Compre uma carta.</span>', 64, '#fff', w=900))
for k, s in (('n1', 'Curiosity'), ('n2', 'Ophidian Eye'), ('n3', 'Tandem Lookout')):
    t[k] = caixa(560, 80, T(s, 44, w=560, extra='white-space:nowrap;letter-spacing:0;'))
for k, s, cor in (('e1', 'Compra', PRETO), ('e2', 'Dano', '#fff'), ('e3', 'Compra', PRETO), ('e4', 'Dano', '#fff')):
    t[k] = caixa(520, 130, T(s, 100, cor, w=520))
t['seta'] = caixa(120, 90, SETA)
t['e5'] = caixa(760, 110, T('…e de novo.', 76, w=760))
t['f1'] = caixa(900, 300, T('Você decide<br><span style="color:#FFD84A">quando parar.</span>', 110, '#fff', w=900))
t['f2'] = caixa(900, 240, T('O dano vai em<br><span class="k">qualquer alvo:</span><br>é só não mirar no oponente.', 50, w=860))
t['f3'] = caixa(860, 130, T('(ou o grimório acaba antes)', 54, w=860))
t['g1'] = caixa(900, 230, T('Esse dragão entra<br>no seu deck?', 86, '#fff', w=900))
t['g2'] = caixa(620, 110, T('A · Já está', 78, w=620))
t['g3'] = caixa(760, 110, T('B · Nunca na mesa', 70, w=760, extra='white-space:nowrap;'))
t['g4'] = caixa(860, 70, T('Responde nos comentários', 42, w=860))
t['z'] = caixa(900, 120, GE('Cartas: Niv-Mizzet, Parun (GRN 192, arte Svetlin Velinov) · Curiosity (JMP 147, Igor Kieryluk) · Ophidian Eye (TSP 70, '
                            'Zoltan Boros &amp; Gabor Szikszai) · Tandem Lookout (MM3 53, Kev Walker). Texto Oracle: Scryfall, 04/12/2026.<br>'
                            '© Wizards of the Coast. Conteúdo de fã não oficial.', 19, '#2a2a2a', 900))
V.render_textos()

L = []; ap = L.append
# 1 · gancho: o comandante em tela cheia no quadro 0 (abertura de objeto)
ap(Peca(peca_carta_recortada(NIV, 600, -1.5, seed=1), 540, 1030, 0, modo='fixa'))
ap(Peca(peca_folha(920, 260, 'creme', 1, -1.2, t['a1'], fitas=F2), 540, 410, .30, .40, de=(-80, -1500), rot0=-8))
# 2 · o deck em 2 palavras
ap(Peca(peca_folha(1040, 1640, 'preto', 3, .4), 540, 955, 3.30, .40, de=(0, -1900), rot0=4, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 330, 'preto', 4, 0, t['b1'], claro=True), 540, 540, 3.55, .22, modo='carimbo', som='pop'))
ap(Peca(peca_folha(800, 180, 'amarelo', 5, -2, t['b2']), 540, 880, 4.45, .32, de=(-900, 0), rot0=-10))
ap(Peca(peca_folha(800, 180, 'verde', 6, 2, t['b3'], claro=True), 540, 1110, 5.25, .32, de=(900, 0), rot0=10))
# 3 · palavra 1: compra → dano (o próprio comandante)
ap(Peca(peca_folha(1010, 1560, 'creme', 7, -.6), 540, 945, 6.90, .40, de=(0, -1900), rot0=-4, z0=1.15, som='grande'))
ap(Peca(peca_folha(920, 240, 'kraft', 8, 1, t['c1'], fitas=F2), 540, 400, 7.15, .34, de=(900, -200), rot0=10))
ap(Peca(peca_carta_recortada(NIV, 560, 1.5, seed=9), 540, 1030, 7.75, .36, de=(-200, 1500), rot0=-12))
# 4 · palavra 2: dano → compra (três peças, a mesma frase de regra)
ap(Peca(peca_folha(1010, 1560, 'kraft', 10, .6), 540, 945, 10.30, .40, de=(0, -1900), rot0=5, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 250, 'preto', 11, -1, t['d1'], claro=True), 540, 390, 10.55, .34, de=(-900, -100), rot0=-10))
for i, (png, k) in enumerate(((CUR, 'n1'), (OPH, 'n2'), (TAN, 'n3'))):
    t0 = 11.25 + 1.2 * i
    ap(Peca(peca_carta_recortada(png, 560, (-1) ** i * 1.5, seed=12 + i), 540, 1020, t0, .34, de=(900 * (-1) ** i, -300), rot0=12 * (-1) ** i))
    ap(Peca(peca_folha(580, 96, 'creme', 15 + i, (-1) ** i * 2, t[k]), 540, 1475, t0 + .4, .2, modo='pop', ang=(-1) ** i * 2, som='pop'))
# 5 · o laço
ap(Peca(peca_folha(1040, 1640, 'creme', 18, -.4), 540, 955, 15.10, .40, de=(0, -1900), rot0=-4, z0=1.15, som='grande'))
for i, (k, tipo, y) in enumerate((('e1', 'amarelo', 420), ('e2', 'preto', 680), ('e3', 'amarelo', 940), ('e4', 'preto', 1200))):
    ap(Peca(peca_folha(560, 160, tipo, 19 + i, (-1) ** i * 2, t[k], claro=(tipo == 'preto')), 540, y, 15.45 + .55 * i, .24,
            de=(-900 * (-1) ** i, 0), rot0=-10 * (-1) ** i))
    if i < 3:
        ap(Peca(peca_folha(130, 100, 'creme', 23 + i, 0, t['seta']), 860, y + 130, 15.70 + .55 * i, .16, modo='pop', som='nada'))
ap(Peca(peca_folha(780, 130, 'kraft', 26, 1.5, t['e5'], fitas=F2), 540, 1420, 17.95, .30, de=(900, 0), rot0=8))
# 6 · você decide quando parar (Oracle: «any target»; Curiosity/Ophidian Eye: «you may draw»)
ap(Peca(peca_folha(1040, 1640, 'preto', 27, .4), 540, 955, 19.40, .40, de=(0, -1900), rot0=4, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 330, 'preto', 28, 0, t['f1'], claro=True), 540, 560, 19.65, .22, modo='carimbo', som='pop'))
ap(Peca(peca_folha(940, 290, 'creme', 29, -1.2, t['f2'], fitas=F2), 540, 930, 20.70, .34, de=(-900, -100), rot0=-10))
ap(Peca(peca_folha(880, 150, 'kraft', 30, 1.2, t['f3']), 540, 1230, 22.10, .30, de=(900, 100), rot0=8))
# 7 · pergunta (uma letra) + créditos
ap(Peca(peca_folha(1010, 1560, 'amarelo', 31, -.5), 540, 945, 23.60, .40, de=(0, -1900), rot0=-5, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 270, 'preto', 32, 1, t['g1'], claro=True), 540, 470, 23.85, .34, de=(0, -1500), rot0=6))
ap(Peca(peca_folha(660, 140, 'creme', 33, -2, t['g2']), 540, 760, 24.60, .24, modo='pop', ang=-2, som='pop'))
ap(Peca(peca_folha(800, 140, 'creme', 34, 2, t['g3']), 540, 940, 25.00, .24, modo='pop', ang=2, som='pop'))
ap(Peca(peca_folha(880, 90, 'kraft', 35, 0, t['g4']), 540, 1100, 25.50, .2, modo='carimbo', som='nada'))
ap(Peca(peca_folha(940, 150, 'creme', 36, 0, t['z']), 540, 1370, 25.70, .2, modo='carimbo', som='nada'))

DUR = 28.6
V.render(L, DUR, SAIDA, audio=not MUDO, abertura=(540, 1030))
V.folha_contacto(SAIDA, SAIDA.replace('.mp4', '_folha.jpg'), [0, .9, 2.6, 4.2, 6.0, 8.6, 11.8, 13.0, 14.4, 17.4, 18.6, 22.6, 26.4, 28.0, 30.5])
