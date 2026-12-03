"""LL-INT01 · «Comunidade não é camarote» (Lambe-lambe, intervenção cultural no contexto da CCXP26). Missão do fundador de 03/12/2026.
Padrão de vídeo do Lambe-lambe (kit_video/motor_video.py) + uma cena própria: o cartaz da CCXP rasga-se ao meio e revela o cartaz escondido.

Rasgadura (física, não transição): o cartaz impresso (papel + logótipo intacto, só com a textura do papel por cima) divide-se por uma linha
irregular; a frente do rasgo desce de cima para baixo e cada metade de cima roda como um corpo rígido à volta do ponto onde o papel ainda está
inteiro (o logótipo não é esticado nem redesenhado: cada metade é a mesma impressão, só deslocada). Borda com fibra branca, fiapos, fios de cola
entre as metades, sombra das metades descoladas, cartazes antigos por baixo. Depois as metades caem para fora do quadro.

MP4 sempre MUDO (missão: o áudio é só o original escolhido pelo fundador, acrescentado no Instagram). Zero créditos externos.
Uso: python3 -I reel.py <pasta_cartas> <saida.mp4> [--sem-logo]
  <pasta_cartas>: cartas do Scryfall descarregadas com comum/ferramentas/cartas.py (lista em fontes.md)
  --sem-logo: o cartaz da CCXP sai com «LOGÓTIPO CCXP · PENDENTE» (só para testes)
Tempos-chave (sincronização com a música) em TEMPOS e em sincronizacao.md."""
import sys, os
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '../../kit_video')))
import motor_video as V
from motor_video import Peca, T, caixa, peca_folha, matte, PRETO, M, CW, CH
from compor import colar

ARG = sys.argv[1:]
CART = os.path.abspath(ARG[0]); SAIDA = os.path.abspath(ARG[1]); SEM_LOGO = '--sem-logo' in ARG
LOGO = os.path.join(AQUI, 'terceiros/ccxp_logo_recorte.png')
def carta(n): return os.path.join(CART, n)

# ------------------------------------------------------------------ tempos (s) · fonte única da folha de sincronização
TEMPOS = dict(ato2=3.0, ato3=7.0, ccxp_entra=11.0, rasgo=12.6, rasgo_dur=.85, queda_dur=.45,
              ato5a=15.6, ato5b=18.0, ato5c=21.4, fim=24.6)
TR, TD, TQ = TEMPOS['rasgo'], TEMPOS['rasgo_dur'], TEMPOS['queda_dur']

F2 = ((-.94, -1, -40), (.94, -1, 40))
def RB(txt, fs, cor=PRETO, w=880): return T(txt, fs, cor, 'RB', 'font-weight:900;font-style:italic;', w=w)
def CB(txt, fs, cor=PRETO, w=600): return f'<div class="e" style="position:relative;font-family:CB;font-size:{fs}px;line-height:1;color:{cor};text-align:center;width:{w}px">{txt}</div>'
def GE(txt, fs=22, cor='#2a2a2a', w=900): return f'<div style="position:relative;font-family:Geist;font-weight:500;font-size:{fs}px;line-height:1.35;color:{cor};text-align:center;width:{w}px">{txt}</div>'

t = {}
# ato 1 · a pergunta (cartaz já colado, quadro 0)
t['a1'] = caixa(860, 420, T('A cultura<br>geek é<br><span class="k">de quem?</span>', 104, w=860), pad=(0, -380))
t['a_q'] = caixa(200, 200, T('?', 170, '#fff', w=200))
# ato 2 · a barreira
t['b1'] = caixa(860, 150, T('A porta abre.', 96, w=860, extra='white-space:nowrap;'))
t['b2'] = caixa(920, 270, T('Mas o bolso<br>decide quem<br><span style="color:#FFD84A">consegue participar?</span>', 60, '#fff', w=920))
# ato 3 · o custo de pertencer
t['c1'] = caixa(900, 200, T('Quanto custa<br><span class="k">pertencer?</span>', 92, w=900))
for k, s in (('c2', 'Cartas.'), ('c3', 'Decks.'), ('c4', 'Torneios.'), ('c5', 'Viagens.')):
    t[k] = caixa(380, 110, T(s, 66, PRETO, w=380, extra='white-space:nowrap;'))
t['c6'] = caixa(920, 220, T('E quem não<br>consegue <span style="color:#FFD84A">pagar?</span>', 84, '#fff', w=920))
t['c_tk'] = caixa(260, 150, V.svg(260, 150,
    '<path d="M10 10 h240 v44 a22 22 0 0 0 0 42 v44 h-240 v-44 a22 22 0 0 0 0 -42z" fill="#050A10"/>'
    '<path d="M180 22 v106" stroke="#F2EDE2" stroke-width="5" stroke-dasharray="10 9"/>'
    '<text x="95" y="90" font-family="AB" font-size="34" fill="#F2EDE2" text-anchor="middle">R$</text>'))
# cartaz escondido (impresso no cartaz preto revelado pelo rasgo)
t['d1'] = caixa(900, 520, T('Não é<br>contra<br>quem pode<br><span class="k">ir.</span>', 150, '#fff', w=900))
t['pend'] = caixa(760, 300, T('LOGÓTIPO CCXP<br><span class="k">· PENDENTE ·</span>', 80, w=760))
# ato 5 · a mensagem
t['e1'] = caixa(900, 640, T('É contra<br>quem fica<br><span class="k">de fora.</span>', 150, w=900))
t['f1'] = caixa(940, 210, T('Comunidade', 124, '#10B981', w=940, extra='white-space:nowrap;letter-spacing:-4px;'))
t['f2'] = caixa(420, 150, T('não é', 110, '#fff', w=420, extra='white-space:nowrap;'))
t['f3'] = caixa(940, 200, T('camarote.', 138, PRETO, w=940, extra='white-space:nowrap;letter-spacing:-4px;'))
t['g1'] = caixa(900, 330, T('A cultura<br>é <span class="k">nossa.</span>', 140, w=900))
t['g2'] = caixa(920, 220, T('Não só de quem<br><span style="color:#FFD84A">pode pagar.</span>', 82, '#fff', w=920, extra='white-space:nowrap;'))
t['g3'] = caixa(900, 70, GE('Intervenção do BINDER Originals. Sem afiliação com a CCXP nem com a Wizards of the Coast.', 27, '#3a3a3a', 900))
V.render_textos()

COB = lambda tipo, seed, t0, ang=.6, tx=None, claro=False: Peca(peca_folha(1010, 1560, tipo, seed, ang, tx, claro), 540, 950, t0, .40,
                                                               de=(0, -1900), rot0=5 * np.sign(ang or 1), z0=1.15, som='nada')
def impacto(t0):
    """peça invisível: só dá o tremor de câmara do motor num instante (impacto sem objeto novo)"""
    return Peca((np.zeros((2, 2, 3), np.float32), np.zeros((2, 2), np.float32), (0, 0)), 540, 960, t0 - .05, .05, de=(0, 0), som='nada')
rec = lambda nome, larg, ang, seed: V.peca_carta_recortada(carta(nome), larg, ang, seed)

L = []; ap = L.append
# ------------------------------------------------------------------ ATO 1 · A PERGUNTA (0–3 s): cartaz em tela cheia no quadro 0, câmara recua
ap(Peca(peca_folha(1010, 1560, 'creme', 41, .4, t['a1']), 540, 950, 0, modo='fixa'))     # texto já impresso no cartaz
ap(Peca(rec('gather_the_townsfolk_23.png', 470, -2.5, 3), 560, 1330, 0, modo='fixa'))        # quadro 0 diz «Magic»
# o texto está no terço de cima do cartaz (y≈560); a carta em baixo
ap(Peca(peca_folha(190, 190, 'preto', 43, 8, t['a_q'], claro=True), 905, 900, 1.35, .22, modo='pop', ang=8, som='nada'))
# ------------------------------------------------------------------ ATO 2 · A BARREIRA (3–7 s)
ap(COB('kraft', 44, TEMPOS['ato2'], -.6))
ap(Peca(peca_folha(900, 190, 'creme', 45, -1.3, t['b1'], fitas=F2), 540, 400, 3.25, .34, de=(-900, -200), rot0=-10, som='nada'))
ap(Peca(rec('open_the_gates_151.png', 480, 1.5, 5), 540, 880, 3.70, .32, de=(900, 200), rot0=10, som='nada'))
ap(Peca(peca_folha(940, 290, 'preto', 46, 1.0, t['b2'], claro=True), 540, 1400, 4.85, .32, de=(0, 1400), rot0=6, som='nada'))
# ------------------------------------------------------------------ ATO 3 · O CUSTO DE PERTENCER (7–11 s): acelera
ap(COB('creme', 47, TEMPOS['ato3'], .7))
ap(Peca(peca_folha(920, 230, 'amarelo', 48, 1.2, t['c1'], fitas=F2), 540, 410, 7.20, .30, de=(900, -200), rot0=10, som='nada'))
ap(Peca(rec('smothering_tithe_57.png', 440, -2, 7), 320, 900, 7.65, .28, de=(-900, 100), rot0=-10, som='nada'))
for i, (k, y) in enumerate((('c2', 650), ('c3', 790), ('c4', 930), ('c5', 1070))):
    ap(Peca(peca_folha(400, 120, 'kraft' if i % 2 else 'creme', 49 + i, (-1) ** i * 2.5, t[k]), 800, y, 8.25 + .30 * i, .20,
            de=(900, (-1) ** i * 120), rot0=8 * (-1) ** i, som='nada'))
ap(Peca(peca_folha(280, 170, 'creme', 54, -6, t['c_tk']), 830, 1210, 9.40, .2, modo='pop', ang=-6, som='nada'))
ap(Peca(peca_folha(940, 260, 'preto', 55, -1.0, t['c6'], claro=True), 540, 1420, 9.65, .28, de=(0, 1400), rot0=-6, som='nada'))

# ------------------------------------------------------------------ ATO 4 · A GRANDE RASGADURA
# por baixo do cartaz da CCXP (aparece no instante do rasgo, tapado até lá): restos de cartazes antigos + o cartaz preto escondido
for i, (x, y, w, h, a, tp) in enumerate(((90, 520, 300, 620, -4, 'kraft'), (1000, 1180, 300, 700, 5, 'creme'),
                                         (520, 220, 760, 240, 2, 'amarelo'), (560, 1700, 820, 220, -2, 'kraft'))):
    ap(Peca(peca_folha(w, h, tp, 60 + i, a), x, y, TR, modo='fixa'))
ap(Peca(peca_folha(900, 1430, 'preto', 66, -.5, t['d1'], claro=True), 545, 960, TR, modo='fixa'))

# cartaz impresso da CCXP: papel creme + logótipo intacto (só a textura do papel por cima, como tinta de impressão)
PW, PH, PX, PY = 1010, 1560, 540, 950
def cartaz_ccxp():
    lg = cv2.imread(LOGO, cv2.IMREAD_UNCHANGED)
    D = 820; lg = cv2.resize(lg, (D, D), interpolation=cv2.INTER_CUBIC)
    def d(b):
        b = V.folha(b, PW, PH, 'creme', 70, 0)
        if SEM_LOGO:
            return V.tinta(b, t['pend'])
        y0, x0 = int(CH / 2 - 60 - D / 2), int(CW / 2 - D / 2)
        reg = b[y0:y0 + D, x0:x0 + D].astype(np.float32)
        lum = reg.mean(2, keepdims=True); tex = np.clip(lum / max(1, lum.mean()), .86, 1.08)       # grão do papel sob a tinta
        a = lg[..., 3:4].astype(np.float32) / 255
        b = b.copy(); b[y0:y0 + D, x0:x0 + D] = np.clip(reg * (1 - a) + lg[..., :3].astype(np.float32) * tex * a, 0, 255).astype(np.uint8)
        return b
    return matte(d)
CC = cartaz_ccxp(); CCrgb, CCal, CCoff = CC; ch_, cw_ = CCal.shape
CX0, CY0 = PX + CCoff[0] - cw_ / 2, PY + CCoff[1] - ch_ / 2        # canto superior esquerdo do cartaz no mundo
entrada = Peca(CC, PX, PY, TEMPOS['ccxp_entra'], .40, de=(0, -1900), rot0=4, z0=1.15, som='nada')
for t0 in (entrada.impacto(), TR, TR + .12): ap(impacto(t0))     # tremor: chegada do cartaz, rasgo, segundo puxão

# linha do rasgo (coordenadas do cartaz): ligeiramente fora do centro, irregular
rng = np.random.default_rng(23)
yy = np.arange(ch_, dtype=np.float32)
bx = cw_ / 2 + 14 + 26 * np.sin(yy / 97 + .7) + 13 * np.sin(yy / 31 + 2.1) + np.cumsum(rng.normal(0, 1.1, ch_)) * .9
bx = cv2.GaussianBlur(bx.reshape(-1, 1), (1, 0), 2).ravel()
X = np.arange(cw_, dtype=np.float32)[None, :]; DIST = X - bx[:, None]                      # <0 lado esquerdo, >0 direito
fib = sum(cv2.GaussianBlur(rng.normal(0, 1, (ch_, cw_)).astype(np.float32), (0, 0), s) * k for s, k in ((.7, 3.2), (2.0, 2.4)))
fw = (13 + 9 * (np.sin(yy / 13) * .5 + .5) + 5 * rng.random(ch_)).astype(np.float32)[:, None]    # largura da franja branca
def lado(s):
    """alfa e cor de uma metade (s=-1 esquerda, +1 direita) com borda fibrosa e franja branca da alma do papel"""
    d = (-DIST) if s < 0 else DIST                       # distância à linha, positiva dentro da metade
    borda = np.clip((d + fib * 1.3 + 1.5) / 1.6, 0, 1)
    al = CCal * borda
    fr = np.clip(1.25 - (d + fib * 1.6) / fw, 0, 1)[..., None] * (d < 40)[..., None]
    alma = np.array((226, 233, 236), np.float32) + fib[..., None] * 6
    rgb = CCrgb * (1 - .97 * fr) + alma * .97 * fr
    sombra = np.clip(1 - np.abs(d) / 60, 0, 1)[..., None] * .10                                   # papel arqueado junto ao rasgo
    return rgb * (1 - sombra), al.astype(np.float32)
LE, RD = lado(-1), lado(1)

def M3(A): return np.vstack([A, [0, 0, 1]]).astype(np.float64)
def mundo(dx=0., dy=0.): return np.array([[1, 0, CX0 + dx], [0, 1, CY0 + dy], [0, 0, 1]], np.float64)
def rot(px, py, deg):
    return M3(cv2.getRotationMatrix2D((float(px), float(py)), float(deg), 1.0))
def ease_out(u): return 1 - (1 - u) ** 2

def cena_rasgo(out, tt):
    """desenha o cartaz da CCXP: entrada (antes do rasgo), rasgo (TR→TR+TD), queda das metades (→TR+TD+TQ)"""
    if tt < entrada.t0: return out
    if tt < TR:
        return V.desenha(out, entrada, entrada.estado(tt), inplace=True)
    u = (tt - TR) / TD
    if u >= 1 + TQ / TD: return out
    if u < 1:
        # o puxão: rápido no início (violento), abranda no fim; um primeiro rasgo curto já no instante do impacto
        yf = ch_ * min(1, .06 + .94 * ease_out(u) ** .9); th = 16 * (yf / ch_) ** .85; queda = 0
    else:
        q = (tt - TR - TD) / TQ; yf = ch_; th = 16 + 40 * q ** 1.6; queda = q
    iy = int(min(ch_ - 1, yf)); pxv = bx[iy]
    cima = (yy < yf)[:, None]
    for s, (rgb, al) in ((-1, LE), (1, RD)):
        a_up = al * cima
        R = rot(pxv, yf, -s * th)
        if queda:
            R = np.array([[1, 0, s * 900 * queda ** 2], [0, 1, 700 * queda ** 2.2], [0, 0, 1]]) @ R
        Mx = mundo() @ R
        # sombra da metade descolada (mais afastada da parede quanto mais abre)
        so = np.array([[1, 0, 10 + 30 * th / 16], [0, 1, 16 + 40 * th / 16], [0, 0, 1]]) @ Mx
        out = V.blend(out, None, cv2.GaussianBlur(a_up, (0, 0), 6 + th), so, .45, inplace=True)
        out = V.blend(out, rgb, a_up, Mx, 1.0, inplace=True)
    if u < 1:
        # parte de baixo ainda inteira (as duas metades juntas, no lugar)
        baixo = CCal * (~cima)
        out = V.blend(out, CCrgb, baixo.astype(np.float32), mundo(), 1.0, inplace=True)
        # fios de cola esticados entre as duas bordas, logo acima da frente do rasgo
        Le, Rd = mundo() @ rot(pxv, yf, th), mundo() @ rot(pxv, yf, -th)
        r2 = np.random.default_rng(int(tt * 30))
        ov = out
        for _ in range(9):
            y = yf - r2.uniform(4, 150)
            if y < 0: continue
            yi = int(y); p1 = Le @ [bx[yi] - 3, y, 1]; p2 = Rd @ [bx[yi] + 3, y, 1]
            if abs(p2[0] - p1[0]) > 120: continue
            cv2.line(ov, (int(p1[0]), int(p1[1])), (int(p2[0]), int(p2[1] + r2.uniform(2, 9))), (205, 212, 214), 1, cv2.LINE_AA)
    return out

def soco(out, tt):
    """impacto visual imediato no rasgo (aproximação curta com mola; o tremor vem dos impactos) + câmara que acompanha o rasgo"""
    d = tt - TR; tot = TD + TQ + .6
    if not (0 <= d < tot): return out
    s = 1 + (.055 * np.exp(-9 * d) * np.cos(14 * d) if d < .35 else 0)
    s += .07 * np.sin(np.pi * d / tot)                                   # a câmara acompanha a abertura e volta
    fy = 600 + 520 * min(1, d / TD)                                      # foco segue a frente do rasgo (de cima para baixo)
    A = np.float32([[s, 0, CW / 2 * (1 - s)], [0, s, fy * (1 - s)]])
    return cv2.warpAffine(out, A, (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ------------------------------------------------------------------ ATO 5 · A MENSAGEM ESCONDIDA
ap(impacto(TEMPOS['ato5a'] + .40))
ap(COB('creme', 71, TEMPOS['ato5a'], .7, t['e1']))
ap(COB('preto', 72, TEMPOS['ato5b'], -.6))
ap(Peca(peca_folha(980, 260, 'preto', 73, -1.5, t['f1'], claro=True), 540, 640, 18.25, .30, de=(-900, -200), rot0=-10, som='nada'))
ap(Peca(peca_folha(440, 170, 'creme', 74, 3, None), 540, 900, 18.70, .2, modo='pop', ang=3, som='nada'))
ap(Peca(peca_folha(420, 150, 'preto', 75, 3, t['f2'], claro=True), 540, 900, 18.72, .2, modo='pop', ang=3, som='nada'))
ap(Peca(peca_folha(980, 260, 'amarelo', 76, 1.5, t['f3']), 540, 1170, 19.10, .30, de=(900, 200), rot0=10, som='nada'))
ap(COB('creme', 77, TEMPOS['ato5c'], .6))
ap(Peca(peca_folha(920, 360, 'creme', 78, -1, t['g1'], fitas=F2), 540, 560, 21.65, .30, de=(-900, -200), rot0=-10, som='nada'))
ap(Peca(peca_folha(940, 270, 'preto', 79, 1.2, t['g2'], claro=True), 540, 1010, 22.20, .30, de=(900, 0), rot0=8, som='nada'))
ap(Peca(peca_folha(900, 80, 'creme', 80, 0, t['g3']), 540, 1260, 22.60, .2, modo='carimbo', som='nada'))

CHAVE = [0, .3, 1.0, 2.0, 3.5, 5.6, 7.5, 9.0, 10.3, 11.8, TR, TR + .15, TR + .3, TR + .45, TR + .6, TR + .85, TR + 1.05, TR + 1.3,
         14.5, 16.5, 18.4, 19.6, 20.8, 22.4, 23.8]
if __name__ == '__main__':
    V.render(L, TEMPOS['fim'], SAIDA, fecho=True, audio=False, extras=(cena_rasgo, soco), abertura=(540, 950), zoom0=.30, folha=CHAVE)
    print('ok', SAIDA)
