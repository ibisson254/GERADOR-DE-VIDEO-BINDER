"""LL-CMD01 · «Commander: duas datas pra anotar.» Agenda do formato (14/12 update, 15/12 live), no padrão de vídeo do Lambe-lambe.
Pedido do fundador 10/12/2026 10:27 («Faça o episódio assim mesmo depois vejo se aproveito») sobre o radar 2026-W50 #1.
Sem palpite: nenhuma carta citada como alvo de banimento ou liberação. Factos = datas em fontes secundárias (Draftsim 30/11,
MTG Rocks), atribuídas a Gavin Verhey; sem horário nem canal confirmados. Carta: Command Tower (CMD 269, Scryfall 10/12/2026).
Uso: python3 -I reel.py <saida.mp4> [--mudo]   · zero créditos externos; música escolhida no Instagram."""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '../../kit_video')))
import motor_video as V
from motor_video import Peca, T, caixa, peca_folha, peca_carta_recortada, PRETO

SAIDA = os.path.abspath(sys.argv[1]); MUDO = '--mudo' in sys.argv
TORRE = os.path.join(AQUI, 'cartas', 'command_tower_269.png')
F2 = ((-.94, -1, -40), (.94, -1, 40))
AM = '#FFD84A'
def GE(txt, fs=22, cor='#2a2a2a', w=900):
    return f'<div style="position:relative;font-family:Geist;font-weight:500;font-size:{fs}px;line-height:1.35;color:{cor};text-align:center;width:{w}px">{txt}</div>'

t = {}
t['a1'] = caixa(880, 230, T('Commander:<br><span class="k">duas datas</span> pra anotar.', 80, w=880))
t['b1'] = caixa(900, 330, T(f'SEG<br><span style="color:{AM}">14/12</span>', 150, '#fff', w=900))
t['b2'] = caixa(900, 130, T('Update do Commander', 56, w=900, extra='white-space:nowrap;'))
t['b3'] = caixa(880, 220, T('Banidas e liberadas:<br>o que muda <span class="k">(se mudar).</span>', 64, w=880))
t['c1'] = caixa(900, 330, T('TER<br><span class="g">15/12</span>', 150, '#fff', w=900))
t['c2'] = caixa(760, 130, T('Live da Wizards', 78, '#fff', w=760, extra='white-space:nowrap;'))
t['c3'] = caixa(880, 220, T('com as datas dos<br><span class="k">próximos updates</span> do formato.', 62, w=880))
t['d1'] = caixa(900, 300, T(f'Palpite?<br><span style="color:{AM}">Aqui não.</span>', 120, '#fff', w=900))
t['d2'] = caixa(880, 220, T('Primeiro o anúncio oficial.<br><span class="k">Depois a gente conversa.</span>', 60, w=880))
t['e1'] = caixa(900, 200, T('E na sua mesa?', 80, '#fff', w=880, extra='white-space:nowrap;'))
t['e2'] = caixa(880, 230, T('Qual carta você<br>acha que <span class="k">mexe?</span>', 72, w=880))
t['e3'] = caixa(700, 100, T('Comenta aí', 64, w=700))
t['z'] = caixa(900, 150, GE('Datas anunciadas por Gavin Verhey (Wizards), via Draftsim (30/11/2026) e MTG Rocks; horário ainda não divulgado.<br>'
                            'Carta: Command Tower (Commander 2011, nº 269, arte Ryan Yee). © Wizards of the Coast. Conteúdo de fã não oficial.', 19, '#2a2a2a', 900))
V.render_textos()

L = []; ap = L.append
# 1 · gancho: Command Tower em tela cheia no quadro 0 (abertura de objeto)
ap(Peca(peca_carta_recortada(TORRE, 600, -1.5, seed=1), 540, 1030, 0, modo='fixa'))
ap(Peca(peca_folha(920, 260, 'creme', 1, -1.2, t['a1'], fitas=F2), 540, 410, .30, .40, de=(-80, -1500), rot0=-8))
# 2 · segunda 14/12
ap(Peca(peca_folha(1040, 1640, 'preto', 3, .4), 540, 955, 3.20, .40, de=(0, -1900), rot0=4, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 360, 'preto', 4, 0, t['b1'], claro=True), 540, 640, 3.45, .22, modo='carimbo', som='pop'))
ap(Peca(peca_folha(960, 160, 'amarelo', 5, -2, t['b2']), 540, 1010, 4.30, .32, de=(-900, 0), rot0=-10))
ap(Peca(peca_folha(920, 260, 'creme', 6, 1.5, t['b3'], fitas=F2), 540, 1290, 5.10, .34, de=(900, 100), rot0=10))
# 3 · terça 15/12
ap(Peca(peca_folha(1010, 1560, 'kraft', 7, -.6), 540, 945, 7.90, .40, de=(0, -1900), rot0=-4, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 360, 'preto', 8, 0, t['c1'], claro=True), 540, 640, 8.15, .22, modo='carimbo', som='pop'))
ap(Peca(peca_folha(800, 160, 'verde', 9, 2, t['c2'], claro=True), 540, 1010, 9.00, .32, de=(900, 0), rot0=10))
ap(Peca(peca_folha(920, 260, 'creme', 10, -1.5, t['c3'], fitas=F2), 540, 1290, 9.80, .34, de=(-900, 100), rot0=-10))
# 4 · sem palpite
ap(Peca(peca_folha(1010, 1560, 'amarelo', 11, .5), 540, 945, 12.60, .40, de=(0, -1900), rot0=5, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 330, 'preto', 12, 0, t['d1'], claro=True), 540, 720, 12.85, .22, modo='carimbo', som='pop'))
ap(Peca(peca_folha(920, 260, 'creme', 13, 1.2, t['d2'], fitas=F2), 540, 1170, 13.90, .34, de=(900, -100), rot0=8))
# 5 · pergunta (uma ação) + créditos
ap(Peca(peca_folha(1040, 1640, 'creme', 14, -.4), 540, 955, 16.20, .40, de=(0, -1900), rot0=-4, z0=1.15, som='grande'))
ap(Peca(peca_folha(940, 230, 'preto', 15, 1, t['e1'], claro=True), 540, 520, 16.45, .34, de=(0, -1500), rot0=6))
ap(Peca(peca_folha(920, 270, 'kraft', 16, -1.5, t['e2'], fitas=F2), 540, 850, 17.10, .32, de=(-900, 0), rot0=-8))
ap(Peca(peca_folha(740, 130, 'amarelo', 17, 2, t['e3']), 540, 1110, 17.90, .24, modo='pop', ang=2, som='pop'))
ap(Peca(peca_folha(940, 180, 'creme', 18, 0, t['z']), 540, 1380, 18.30, .2, modo='carimbo', som='nada'))

DUR = 21.0
V.render(L, DUR, SAIDA, audio=not MUDO, abertura=(540, 1030))
V.folha_contacto(SAIDA, SAIDA.replace('.mp4', '_folha.jpg'), [0, .9, 2.6, 4.0, 5.8, 8.6, 10.6, 13.2, 15.0, 17.2, 19.0, 20.6, 23.0])
