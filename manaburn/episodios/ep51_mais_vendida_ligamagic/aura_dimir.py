"""Quadros de aura (90, 15 por s) para as cores do MB-EP51, com o componente da Vitrine; a carta não vai no quadro."""
import sys,pathlib; sys.path.insert(0,'kit/vitrine')
from aura_carta import AuraCarta
from PIL import Image
import numpy as np
O=pathlib.Path('cards/aura')
a=AuraCarta('cards/src/snack.png','azul+preto')
a.carta=Image.new('RGBA',a.carta.size,(0,0,0,0))
for i in range(90): a.camada(i/15,.85).save(O/f'dimir_{i:03d}.webp',quality=82)
