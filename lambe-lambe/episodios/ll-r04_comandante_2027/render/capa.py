"""Capa LL-R04 (1080×1920; tudo dentro do recorte 3:4 da grelha, y 240–1680). Uso: python3 capa.py <cartas> <saida>"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *
c = Y; im = fundo((120, 100, 170)); A = AuraCarta(os.path.join(CARDS, c[0] + '.png'), c[1], 690, margem=170, seed=5)
im.alpha_composite(A.camada(0, 1.0), ((W - A.W) // 2, 684 - A.M))
y = texto(im, 'PAUSE.', 258, 150); y = texto(im, 'SEU COMANDANTE', y + 10, 84); texto(im, 'DE 2027', y + 10, 84)
im = im.convert('RGB'); im.save(os.path.join(OUT, 'capa.jpg'), quality=94)
g = im.crop((0, 240, 1080, 1680)).resize((270, 360), Image.LANCZOS); g.save(os.path.join(OUT, 'capa_grelha.jpg'), quality=92)
