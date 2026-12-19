"""Recorte das camadas da personagem v2 (19/12/2026), primeiro uso no LM-EP02.

Mesmo processo para todas as camadas: rembg `isnet-anime` (local, sem custo) com post_process_mask, só a maior
componente ligada (tira as «orelhas fantasma» do topo de várias camadas), erosão de 1 px + desfoque de 1,2 px na
borda (sem halo) e descontaminação da cor da borda (o fundo claro não fica a brilhar no contorno).
Cada camada é alinhada com a `base_X` por correlação de fase na zona dos óculos; desvio > 0,5 px é corrigido.

uso: python3 -I recortar_v2.py PASTA_SAIDA   (lê lisa-marie/kit/personagem_v2/rosto/)
Saída: <PASTA>/<nome>.png (RGBA, 1536×2752) + <PASTA>/alinhamento.json. Os PNG não se versionam.
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageFilter
from rembg import remove, new_session
from scipy import ndimage

AQUI = os.path.dirname(os.path.abspath(__file__))
ROSTO = os.path.join(AQUI, '..', 'personagem_v2', 'rosto')
SAI = sys.argv[1]
os.makedirs(SAI, exist_ok=True)
CAMADAS = ['base_X', 'boca_C', 'boca_E', 'olhos_fechados', 'exp_curiosidade', 'exp_surpresa', 'exp_admiracao',
           'exp_ironia', 'exp_pensar']
OCULOS = (330, 760, 1230, 1150)          # caixa (x0, y0, x1, y1) dos óculos na base_X 1536×2752
SESS = new_session('isnet-anime')


def recorta(im):
    a = np.asarray(remove(im, session=SESS, post_process_mask=True, only_mask=True), np.float32) / 255
    lab, n = ndimage.label(a > 0.5)
    if n > 1:
        tam = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
        a = a * ndimage.binary_dilation(lab == (1 + int(np.argmax(tam))), iterations=6)
    a = ndimage.grey_erosion(a, size=(3, 3))
    a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    rgb = np.asarray(im, np.float32)
    # descontaminação: na borda (0<a<1) puxa a cor para a do interior mais próximo
    dentro = a > 0.97
    _, (iy, ix) = ndimage.distance_transform_edt(~dentro, return_indices=True)
    borda = (a > 0) & (a < 0.97)
    rgb[borda] = rgb[iy[borda], ix[borda]]
    return Image.fromarray(np.dstack([rgb, a * 255]).clip(0, 255).astype(np.uint8), 'RGBA')


def cinza(im):
    g = np.asarray(im.convert('L').crop(OCULOS), np.float32)
    g = ndimage.sobel(g, 0) ** 2 + ndimage.sobel(g, 1) ** 2
    return np.sqrt(g)


def desvio(ref, img):
    A, B = np.fft.fft2(ref), np.fft.fft2(img)
    R = A * np.conj(B)
    r = np.abs(np.fft.ifft2(R / (np.abs(R) + 1e-9)))
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    h, w = r.shape
    return (dx - w if dx > w / 2 else dx), (dy - h if dy > h / 2 else dy)


base = Image.open(os.path.join(ROSTO, 'base_X.png')).convert('RGB')
ref = cinza(base)
rel = {}
for nome in CAMADAS:
    im = Image.open(os.path.join(ROSTO, nome + '.png')).convert('RGB')
    dx, dy = (0, 0) if nome == 'base_X' else desvio(ref, cinza(im))
    if abs(dx) > 0.5 or abs(dy) > 0.5:
        im = im.transform(im.size, Image.AFFINE, (1, 0, -dx, 0, 1, -dy), resample=Image.BICUBIC)
    recorta(im).save(os.path.join(SAI, nome + '.png'))
    rel[nome] = {'dx': int(dx), 'dy': int(dy)}
    print(nome, 'desvio', dx, dy)
json.dump(rel, open(os.path.join(SAI, 'alinhamento.json'), 'w'), indent=1)
