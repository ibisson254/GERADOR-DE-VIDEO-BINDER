"""MB-EP28 v5 — scanner: troca a Iron Man Armor (gravação real do fecho, comum/outro/scan) por uma carta do episódio.
Pedido do fundador 07/12/2026 19:28. Tracking: quadrilátero medido no quadro 15 + translação por correlação de fase
em cada quadro; cor e luz da câmara transferidas da carta original (média/desvio por canal + luz de baixa frequência);
polegar recortado por cor de pele; moldura verde da interface reaplicada por cima; rótulo «Iron Man Armor» apagado.
Uso: python3 scan_comp.py <carta.png> <pasta_saida>   (quadros 003–024: fase de câmara, antes do ecrã com preço)"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
REPO = os.environ.get("REPO", "/home/user/repo"); SC = f"{REPO}/comum/outro/scan"
Q15 = np.array([(251, 500), (818, 525), (823, 1322), (246, 1306)], float)   # TL TR BR BL da carta no quadro 15
FR = list(range(3, 25))
def gray(a): return a[..., :3].astype(np.float32).mean(2)
def shift(ref, cur):
    """translação de cur relativamente a ref (correlação de fase na zona da carta)"""
    y0, y1, x0, x1 = 520, 1100, 280, 800
    a, b = gray(ref)[y0:y1, x0:x1], gray(cur)[y0:y1, x0:x1]
    a = a - a.mean(); b = b - b.mean(); w = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1])); a *= w; b *= w
    R = np.fft.fft2(b) * np.conj(np.fft.fft2(a)); R /= np.abs(R) + 1e-9; r = np.abs(np.fft.ifft2(R))
    dy, dx = np.unravel_index(np.argmax(r), r.shape)
    if dy > r.shape[0] / 2: dy -= r.shape[0]
    if dx > r.shape[1] / 2: dx -= r.shape[1]
    return dx, dy
def homog(src, dst):
    A = []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
    h = np.linalg.svd(np.array(A))[2][-1]; return (h / h[-1]).reshape(3, 3)
def warp(card, quad, size):
    """carta (RGBA) projetada no quadrilátero; devolve RGBA do tamanho do quadro"""
    w, h = card.size; Hm = homog(quad, [(0, 0), (w, 0), (w, h), (0, h)])   # destino → origem
    c = Hm.flatten()[:8]
    return card.transform(size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC)
def main(card_path, out):
    os.makedirs(out, exist_ok=True)
    card = Image.open(card_path).convert("RGBA").resize((745, 1040), Image.LANCZOS)
    ref = np.asarray(Image.open(f"{SC}/015.jpg").convert("RGB"))
    # polegar: máscara medida no quadro 22 (nítido, sem o clarão verde) e seguida com a mesma translação da carta
    global PELE
    p = np.asarray(Image.open(f"{SC}/022.jpg").convert("RGB")).astype(np.float32); r, g, b = p[..., 0], p[..., 1], p[..., 2]
    pele = np.clip(((r - b) - 8) / 14, 0, 1) * np.clip(((r - g) + 2) / 8, 0, 1) * (r > 50)
    yy, xx = np.mgrid[0:p.shape[0], 0:p.shape[1]]; pele *= (yy > 1150) & (xx < 600)   # só o polegar (a armadura vermelha da Iron Man não conta)
    PELE = np.asarray(Image.fromarray((pele * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32) / 255
    for f in FR:
        im = Image.open(f"{SC}/{f:03d}.jpg").convert("RGB"); a = np.asarray(im).astype(np.float32)
        dx, dy = shift(ref, a.astype(np.uint8)); q = Q15 + [dx, dy]
        wc = np.asarray(warp(card, q, im.size)).astype(np.float32); al = wc[..., 3:] / 255
        m = al[..., 0] > 0.5
        # cor/luz da câmara: estatística por canal da carta original dentro do quadrilátero
        src = a[m]; dst = wc[..., :3][m]
        g_s, g_d = src.mean(1), dst.mean(1); wc3 = (wc[..., :3] - g_d.mean()) / (g_d.std() + 1e-6) * (g_s.std() * 0.85) + g_s.mean(); wc3 = 0.8 * wc3 + 0.2 * wc[..., :3]   # FM: só luz (sem transferir a cor da Iron Man)
        # luz de baixa frequência (reflexo da gravação)
        lo = np.asarray(Image.fromarray(a.astype(np.uint8)).filter(ImageFilter.GaussianBlur(60))).astype(np.float32).mean(2)
        lm = lo[m].mean(); wc3 = wc3 * np.clip((lo / lm) ** 0.6, 0.7, 1.4)[..., None]
        wc3 = np.asarray(Image.fromarray(np.clip(wc3, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32)
        wc3 += np.random.default_rng(f).normal(0, 3.0, wc3.shape)        # grão da câmara
        # máscara: carta menos polegar (pele) menos moldura verde da interface
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        pele = np.roll(PELE, (int(dy), int(dx)), (0, 1))
        verde = np.clip(((g - np.maximum(r, b)) - 45) / 50, 0, 1)
        # faixa da moldura da interface (posição fixa): a barra de progresso branca também fica por cima
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
        dist = np.minimum.reduce([np.abs(xx - 251), np.abs(xx - 836), np.abs(yy - 468), np.abs(yy - 1290)])
        dentro = (xx > 225) & (xx < 862) & (yy > 442) & (yy < 1316)
        banda = (dist < 16) & dentro
        claro = np.clip((a.min(2) - 150) / 50, 0, 1) * (g >= r)
        verde = np.maximum(verde, claro * banda)
        k = al[..., 0] * (1 - pele) * (1 - verde)
        o = a * (1 - k[..., None]) + wc3 * k[..., None]
        # rótulo «Iron Man Armor» por cima da moldura: preenchido a partir das linhas de cima e de baixo, desfocado
        y0, y1, x0, x1 = 392, 452, 360, 720
        top, bot = o[y0 - 4:y0].mean(0), o[y1:y1 + 4].mean(0)
        u = np.linspace(0, 1, y1 - y0)[:, None, None]; o[y0:y1, x0:x1] = (top * (1 - u) + bot * u)[:, x0:x1]
        reg = Image.fromarray(np.clip(o[y0 - 20:y1 + 20, x0 - 20:x1 + 20], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))
        o[y0 - 20:y1 + 20, x0 - 20:x1 + 20] = np.asarray(reg)
        Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(f"{out}/{f:03d}.png")
        print(f, dx, dy)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
