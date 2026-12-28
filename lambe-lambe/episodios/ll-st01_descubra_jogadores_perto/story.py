"""Story Lambe-lambe «Venda. Compre. Troque. / Descubra jogadores perto de você» (27/12/2026). Zero créditos, só assets do repositório + carta do Scryfall.
Uso: python3 story.py <rhystic_study_j22_114.png> <saida.png>"""
import sys, os, subprocess, cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(AQUI + '/../../..')
CARTA, SAIDA = map(os.path.abspath, sys.argv[1:3])
sys.path.insert(0, RAIZ + '/lambe-lambe/kit_video'); import motor_video as V
M, colar = V.M, V.colar
def rasgo(w, h, amp=10, seed=3):
    """rasgo à mão: ondas longas + fibra fina (o passeio aleatório do kit serrilha em peças grandes)"""
    r = np.random.default_rng(seed); k = 4                                     # máscara a 4x para borda limpa
    def lado(n):
        x = np.arange(n); y = np.zeros(n)
        for p, a in ((230, .42), (70, .26), (22, .16), (7, .09), (3, .05)):
            q = r.uniform(-1, 1, n // p + 4); y += a * np.interp(x / p, np.arange(len(q)), q)
        return (y + .75) / 1.5 * amp + 1
    T, R, B, L = lado(w), lado(h), lado(w), lado(h)
    pts = [(x, T[x]) for x in range(int(L[0]), w - int(R[0]))] + [(w - R[y], y) for y in range(int(T[-1]), h - int(B[-1]))]
    pts += [(x, h - B[x]) for x in range(w - int(R[-1]) - 1, int(L[-1]), -1)] + [(L[y], y) for y in range(h - int(B[0]) - 1, int(T[0]), -1)]
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.round(np.array(pts) * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return m
W, H = 1080, 1920
CORES = {'creme': (.34, (212, 229, 238)), 'amarelo': (.28, (40, 200, 248)), 'verde': (.14, (129, 185, 16)), 'rosa': (.10, (104, 24, 226)), 'preto': (.07, (16, 11, 6))}
M._kraft[0] = M.cp[205:395, 330:930]                                        # só papel, sem o canto da ilustração do modelo
def papel(b, x, y, w, h, tipo, seed, ang=0., amp=10, fibra=True):
    p = M.kraft(w, h, 0, seed).astype(np.float32)
    if tipo != 'kraft':
        k, c = CORES[tipo]; p = p * k + np.array(c, np.float32) * (1 - k)
    r = np.random.default_rng(seed); vinco = np.zeros((h, w), np.float32)       # rugas de cola
    for _ in range(max(2, w * h // 45000)):
        a = (int(r.integers(0, w)), int(r.integers(0, h))); q = (int(a[0] + r.integers(-150, 150)), int(a[1] + r.integers(-60, 60)))
        cv2.line(vinco, a, q, float(r.choice([-1, 1])) * 26, 2, cv2.LINE_AA)
    p = np.clip(p + cv2.GaussianBlur(vinco, (0, 0), 1.6)[..., None], 0, 255).astype(np.uint8)
    cx, cy = x + w / 2, y + h / 2
    if fibra:                                                                   # borda branca do rasgo
        b = colar(b, np.full((h + 10, w + 10, 3), (222, 232, 238), np.uint8), rasgo(w + 10, h + 10, amp + 2, seed + 90), cx, cy, ang)
    return colar(b, p, rasgo(w, h, amp, seed + 50), cx, cy, ang, sombra=not fibra)

# ------------------------------------------------------------- textos (exatos do pedido)
ESC, CLA = [], []
def t(lista, x, y, w, html, fs, fam, cor, al='left', ang=0, lh=1.0, extra='', gasto=False):
    lista.append(f'<div class="{"e" if gasto else ""}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;text-align:{al};font-family:{fam};font-size:{fs}px;'
                 f'line-height:{lh};color:{cor};transform:rotate({ang}deg);white-space:nowrap;{extra}">{html}</div>')
PR = '#0A0B0E'; CR = '#FFF6E6'
RB, GB, GM = 'RB;font-weight:800', 'Geist;font-weight:700', 'Geist;font-weight:500'

b = V.muro(5); b[:, :112] = b[:, 130:242][:, ::-1]; b[:, W - 112:] = b[:, W - 242:W - 130][:, ::-1]
# textura real do muro: detalhe das bordas dos modelos aprovados, em mosaico com sobreposição
r0 = np.random.default_rng(9); acc = np.zeros((H, W, 3), np.float32); pes = np.zeros((H, W, 1), np.float32)
am = [M.src[i][y0:y0 + 200, x0:x0 + 56].astype(np.float32) for i, x0, y0 in ((0, 1020, 20), (0, 2, 560), (1, 1024, 60), (1, 2, 40), (1, 2, 1130), (0, 2, 960), (0, 2, 1130), (1, 1022, 560))]
am = [p for p in am if ((p[..., 2] > 170) & (p[..., 1] < 110)).mean() > .80]; print('amostras de muro', len(am))
ja = np.outer(np.hanning(202)[1:-1], np.hanning(58)[1:-1])[..., None].astype(np.float32) + 1e-3
for y in range(-100, H, 90):
    for x in range(-28, W, 26):
        p = am[r0.integers(len(am))]; p = p[::r0.choice([-1, 1]), ::r0.choice([-1, 1])]; p = p - cv2.GaussianBlur(p, (0, 0), 14)
        y0, x0, y1, x1 = max(0, y), max(0, x), min(H, y + 200), min(W, x + 56)
        acc[y0:y1, x0:x1] += (p * ja)[y0 - y:y1 - y, x0 - x:x1 - x]; pes[y0:y1, x0:x1] += (ja[y0 - y:y1 - y, x0 - x:x1 - x]) ** 2
b = np.clip(b + acc / np.sqrt(pes) * .75, 0, 255).astype(np.uint8)
# restos de cartazes: só papel, sem figura nem letra
b = papel(b, -60, -30, 470, 120, 'preto', 71, -5, 24); b = papel(b, 700, -50, 460, 150, 'creme', 72, 6, 26); b = papel(b, 860, 40, 300, 90, 'amarelo', 73, -4, 20)
b = papel(b, -70, 1690, 420, 150, 'kraft', 74, 5, 26); b = papel(b, -50, 1800, 330, 160, 'preto', 75, -4, 24)
b = papel(b, 760, 1700, 420, 130, 'amarelo', 76, -6, 24); b = papel(b, 700, 1810, 460, 150, 'creme', 77, 3, 26); b = papel(b, 890, 1770, 260, 80, 'verde', 78, -5, 18)

# folha creme principal
b = papel(b, 34, 196, 1012, 1500, 'creme', 11, -.35, 22)
# fita real do modelo aprovado (canto de cima, à direita), endireitada
def fita(b, cx, cy, ang, w=168, h=56):
    P = cv2.getPerspectiveTransform(np.float32([[966, 5], [1050, 99], [1014, 127], [932, 36]]), np.float32([[0, 0], [w, 0], [w, h], [0, h]]))
    p = cv2.warpPerspective(M.cp, P, (w, h), flags=cv2.INTER_CUBIC); g = p.astype(np.float32); m = g.mean(2, keepdims=True)
    p = np.clip(m * .75 + g * .25 + 12, 0, 255).astype(np.uint8)
    b = colar(b, p * 0, (rasgo(w, h, 4, 5) * .38).astype(np.uint8), cx + 3, cy + 6, ang, sombra=False)
    return colar(b, p, (rasgo(w, h, 4, 5) * .86).astype(np.uint8), cx, cy, ang, sombra=False)
for x, a in ((62, -42), (1016, 42)): b = fita(b, x, 216, a)
# selo amarelo
b = papel(b, 72, 246, 520, 78, 'amarelo', 21, -1.6, 8)
t(ESC, 72, 262, 520, 'MAGIC PERTO DE VOCÊ', 50, 'BC', PR, 'center', -1.6)

# verbos
for i, (v, tipo, cor, a) in enumerate((('VENDA.', 'preto', CR, -1.6), ('COMPRE.', 'rosa', '#FFFFFF', 1.0), ('TROQUE.', 'verde', PR, -1.0))):
    y = 338 + i * 192
    b = papel(b, 56, y, 560, 192, tipo, 31 + i, a, 12)
    t(ESC if cor == PR else CLA, 60, y + 3, 560, v, 178, 'BC', cor, 'center', 0, 1.0, f'letter-spacing:-4px;transform:rotate({a}deg) scaleY(1.24);transform-origin:50% 50%;', True)

# carta com brilho azul
cw, ch = 372, 519; cx, cy = 822, 566
g = np.zeros((H, W), np.float32); cv2.rectangle(g, (int(cx - cw / 2 - 4), int(cy - ch / 2 - 4)), (int(cx + cw / 2 + 4), int(cy + ch / 2 + 4)), 1, -1)
g = np.clip(cv2.GaussianBlur(g, (0, 0), 26) * 1.35, 0, 1); g[:, :616] *= np.linspace(0, 1, 616) ** 6
bf = b.astype(np.float32); b = np.clip(bf * (1 - g[..., None]) + np.array((255, 120, 20), np.float32) * g[..., None], 0, 255).astype(np.uint8)
c = cv2.imread(CARTA, cv2.IMREAD_UNCHANGED); c = cv2.resize(c, (cw, ch), interpolation=cv2.INTER_AREA)
b = colar(b, c[..., :3], c[..., 3], cx, cy, 1.2)
t(ESC, 636, 846, 372, 'Carta: Rhystic Study ·<br>Jumpstart 2022 114 ·<br>Arte: Tatiana Kirgetova ·<br>© Wizards of the Coast', 21, GB, PR, 'center', 0, 1.12)

# segunda chamada e prova
t(ESC, 72, 944, 936, 'Descubra jogadores<br>perto de você', 94, RB, PR, 'center', 0, .98, 'letter-spacing:-2px;')
ESC.append('<svg style="position:absolute;left:225px;top:1122px" width="640" height="22"><path d="M6 14 C 200 4, 420 14, 634 6" stroke="#E61E6E" stroke-width="9" fill="none" stroke-linecap="round"/></svg>')
t(ESC, 72, 1150, 936, 'Veja o fichário de quem está na loja<br>e combine pelo chat.', 43, RB, PR, 'center', 0, 1.06)

# etiquetas kraft
x = 74
for i, (s, w, a) in enumerate((('ATÉ 2 KM', 196, -1.5), ('NA LOJA', 182, 1.2), ('SÓ CARTAS PÚBLICAS', 376, -.8), ('CHAT', 138, 1.8))):
    b = papel(b, x, 1254, w, 64, 'kraft', 41 + i, a, 6)
    t(ESC, x, 1264, w, s, 43, 'BC', PR, 'center', a); x += w + 13

# condição
t(ESC, 60, 1334, 960, 'Negociação combinada entre vocês, fora do app.<br>Distância em faixas, sem mostrar onde ninguém mora.', 35, GB, PR, 'center', 0, 1.14, 'letter-spacing:-.6px;')

# assinatura na faixa preta com risco rosa + área do autocolante
b = papel(b, 52, 1426, 470, 158, 'preto', 51, -.8, 10)
f = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', '3.0', '-i', V.FECHO, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
f = np.frombuffer(f, np.uint8).reshape(1920, 1080, 3)[1020:1125, 236:844].astype(np.float32)
sat = f.max(2) - f.min(2); cols = np.where((f.min(2) > 150).any(0))[0]; verde = np.where(((sat > 90) & (f.max(2) > 120)).any(0))[0]
x1 = verde.min() - 4; al = np.clip((f.min(2) - 12) / 235, 0, 1)[:, :x1]; rows, cc = np.where(al > .3)
al = al[max(0, rows.min() - 2):rows.max() + 3, max(0, cc.min() - 2):cc.max() + 3]
print('wordmark oficial', al.shape)
wh, ww = al.shape; X, Y = int(287 - ww / 2), 1446                               # tamanho nativo, sem redesenho
reg = b[Y:Y + wh, X:X + ww].astype(np.float32); b[Y:Y + wh, X:X + ww] = np.clip(reg * (1 - al[..., None]) + 255 * al[..., None], 0, 255)
CLA.append('<svg style="position:absolute;left:82px;top:1512px" width="410" height="16"><path d="M5 10 C 130 4, 270 11, 405 5" stroke="#E61E6E" stroke-width="6" fill="none" stroke-linecap="round"/></svg>')
t(CLA, 72, 1530, 430, 'a mesa ainda não acabou', 35, GM, '#FFFFFF', 'center', 0, 1.0, 'letter-spacing:-.8px;')
b = papel(b, 540, 1482, 482, 104, 'kraft', 61, .5, 8)                             # etiqueta vazia: autocolante de link
t(ESC, 536, 1424, 472, 'Baixe o BINDER Vision', 44, RB, PR, 'center', 0, 1.0, 'letter-spacing:-1px;')

ie, ic = V.html_camada(''.join(ESC), W, H), V.html_camada(''.join(CLA), W, H); V.render_textos()
b = V.tinta(b, ie); b = V.tinta(b, ic, True)
cv2.imwrite(SAIDA, b); print(SAIDA, b.shape)
