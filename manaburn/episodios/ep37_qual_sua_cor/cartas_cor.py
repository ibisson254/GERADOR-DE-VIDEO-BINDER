"""MB-EP37 (20/12/2026) · imagens do episódio, só a partir dos PNG oficiais do Scryfall em cards/src/ (comum/ferramentas/cartas.py):
cartas inteiras copiadas, recortes da arte de cada carta (TV SAL a meio das falas do Burn, PERFIL «Informação escrita»)
e duas composições só com as cinco cartas reais, inteiras e sem sobreposição (abertura e pergunta final). Nada é redesenhado.
Uso, na pasta do kit:  python3 cartas_cor.py   → cards/*.png"""
import pathlib
from PIL import Image, ImageOps
SRC = pathlib.Path('cards/src'); OUT = pathlib.Path('cards')
CARTAS = {'elesh': 'elesh_norn_grand_cenobite_9.png', 'jin': 'jin_gitaxias_core_augur_37.png', 'gris': 'griselbrand_106.png',
          'ball': 'ball_lightning_125.png', 'ghalta': 'ghalta_primal_hunger_130.png'}
W, H = 744, 1040
def carta(k): return Image.open(SRC / CARTAS[k]).convert('RGBA').resize((W, H), Image.LANCZOS)
def arte(k):   # caixa da arte (frame 2003 e M15), ampliada para 744x1040 com recorte central
    c = carta(k); a = c.crop((int(.075 * W), int(.105 * H), int(.925 * W), int(.555 * H)))
    return ImageOps.fit(a.convert('RGB'), (W, H), Image.LANCZOS)
def arredonda(im, r=30):
    m = Image.new('L', im.size, 0); from PIL import ImageDraw; ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    im = im.copy(); im.putalpha(m); return im
def grade(ordem, cinza=None, fundo=(15, 23, 42)):
    """as cinco cartas inteiras, sem sobreposição: três em cima, duas em baixo; o topo (~190 px) fica livre."""
    base = Image.new('RGBA', (W, H), fundo + (255,)); cw = 226; ch = round(cw * H / W)
    pos = [(15, 195), (259, 195), (503, 195), (137, 195 + ch + 26), (381, 195 + ch + 26)]
    for k, (x, y) in zip(ordem, pos):
        c = arredonda(carta(k).resize((cw, ch), Image.LANCZOS), 11)
        if cinza and k not in cinza:
            c = Image.merge('RGBA', (*ImageOps.grayscale(c).point(lambda v: int(v * .5)).convert('RGB').split(), c.split()[3]))
        base.alpha_composite(c, (x, y))
    return base.convert('RGB')
ORD = ['elesh', 'jin', 'gris', 'ball', 'ghalta']
def main():
    for k in CARTAS:
        carta(k).convert('RGB').save(OUT / f'{k}.png'); arte(k).save(OUT / f'{k}_arte.png')
    grade(ORD).save(OUT / 'cinco.png')
    grade(ORD, cinza=['jin']).save(OUT / 'cinco_azul.png')
    print('ok:', ', '.join(sorted(p.name for p in OUT.glob('*.png'))))
if __name__ == '__main__': main()
