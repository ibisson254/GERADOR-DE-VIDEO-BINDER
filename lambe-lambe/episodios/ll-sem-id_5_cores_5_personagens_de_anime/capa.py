"""Capa do Reel (1080×1920, texto dentro do recorte 3:4 da grelha). Uso: BINDER_RAIZ=<repo> python3 capa.py <voz> <figuras> <cartas> capa.jpg"""
import sys
from reel import *
t2 = {}
t2['a'] = caixa(960, 170, T('5 cores de Magic', cabe('5 cores de Magic', 150, 880), PRETO, w=960, extra='white-space:nowrap;'))
t2['b'] = caixa(960, 170, T('5 personagens de anime', cabe('5 personagens de anime', 150, 880), '#fff', w=960, extra='white-space:nowrap;'))
t2['c'] = caixa(960, 150, T('E o último ganha de todos!', cabe('E o último ganha de todos!', 120, 860), PRETO, w=960, extra='white-space:nowrap;'))
V.render_textos()
P = [Peca(folha_cor((26, 20, 16), 12), 540, 960, 0, modo='fixa')]
def fig(n, larg, cx, cy, ang=0): P.append(Peca(recorte(n, larg, 14), cx, cy, 0, modo='fixa', ang=ang))
fig(FIG['senku'], 450, 215, 830, 4); fig(FIG['tanjiro'], 450, 865, 830, -4)
P.append(Peca(recorte(png('interr'), 330, 14), 540, 850, 0, modo='fixa'))
fig(FIG['naruto'], 500, 285, 1120, 2); fig(FIG['light'], 500, 795, 1120, -2)
P.append(Peca(V.peca_folha(1000, 190, 'amarelo', 4, -1.5, t2['a']), 540, 375, 0, modo='fixa'))
P.append(Peca(V.peca_folha(1000, 170, 'preto', 5, 1.2, t2['b'], True), 540, 535, 0, modo='fixa'))
for i, c in enumerate('RUBWG'): P.append(Peca(mana(c, 170), 166 + i * 187, 1385, 0, modo='fixa', ang=(-8, 5, -4, 7, -6)[i]))
P.append(Peca(V.peca_folha(1000, 170, 'creme', 9, -1, t2['c']), 540, 1545, 0, modo='fixa'))
im = MURO.copy()
for p in P: im = V.desenha(im, p, p.estado(1), inplace=True)
im = np.clip(im, 0, 255).astype(np.uint8)
im = im[(im.shape[0] - 1920) // 2:, (im.shape[1] - 1080) // 2:][:1920, :1080]
cv2.imwrite(sys.argv[4], im, [cv2.IMWRITE_JPEG_QUALITY, 93]); print(im.shape)
