"""LL-R04 «Pause. Seu comandante de 2027» · roleta de pausa, sem narração, em loop. 0 créditos.
Uso: python3 render.py <pasta_cartas> <pasta_saida> [--still]
v3 (fundador, 31/12/2026 21:45 UTC: sem propaganda no fim, 6 s, «tem que parecer infinito»): só a roleta, do 1.º ao último quadro.
180 quadros = 3 voltas embaralhadas das 18; cada carta soma 10 quadros (3+3+4). Sem faixa de áudio (fundador, 21:46 UTC: «Sem som»).
v1 no commit 6bf7c4c, v2 no 33fce30.
Cada quadro tem UMA carta nítida: sem fusão nem desfoque, para qualquer pausa dar um comandante legível."""
import json, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
sys.path.insert(0, os.path.join(R, 'manaburn/kit/vitrine'))
from aura_carta import AuraCarta
W, H, FPS, N = 1080, 1920, 30, 180
CARDS, OUT = sys.argv[1], sys.argv[2]
Y = ("y_shtola_night_s_blessed_7", "azul+preto+branco")
ROLETA = [("krenko_mob_boss_204", "vermelho"), ("atraxa_praetors_voice_190", "verde+branco+azul+preto"), ("vivi_ornitier_248", "azul+vermelho"),
          ("ashling_the_limitless_1", "vermelho+azul+verde+branco+preto"), ("giada_font_of_hope_141", "branco"), ("sauron_the_dark_lord_36", "azul+preto+vermelho"),
          ("maralen_fae_ascendant_233", "preto+verde+azul"), ("the_ur_dragon_361", "branco+azul+preto+vermelho+verde"), ("edgar_markov_234", "vermelho+branco+preto"),
          ("ms_bumbleflower_3", "verde+branco+azul"), ("fire_lord_azula_220", "azul+preto+vermelho"), ("witherbloom_the_balancer_245", "preto+verde"),
          ("jace_multiverse_architect_1", "branco+azul+preto+vermelho"), ("auntie_ool_cursewretch_2", "preto+vermelho+verde"),
          ("toph_the_first_metalbender_247", "vermelho+verde+branco"), ("teval_the_balanced_scale_8", "preto+verde+azul"), ("hearthhull_the_worldseed_1", "preto+vermelho+verde")]
CRED = {c['file'].rsplit('.', 1)[0] if 'file' in c else k: c for k, c in (lambda j: j.items() if isinstance(j, dict) else enumerate(j))(json.load(open(os.path.join(CARDS, 'creditos.json'))))}
def ordem(afast=8, seed=2027):
    """3 voltas: em cada volta, as posições 2, 5, 8... duram 4 quadros e cada carta passa por elas exatamente uma vez → todas com 10 quadros.
    A mesma carta nunca volta em menos de `afast` posições, contando também a emenda do loop."""
    rng = np.random.default_rng(seed); C = [Y] + ROLETA
    while True:
        g = rng.permutation(18).reshape(3, 6); o = []
        for v in range(3):
            longas = list(rng.permutation(g[v])); outras = list(rng.permutation(np.delete(g, v, 0).ravel()))
            for _ in range(6): o += [outras.pop(), outras.pop(), longas.pop()]
        if all(o[a] != o[(a + d) % 54] for a in range(54) for d in range(1, afast)): return [(C[k], 4 if i % 3 == 2 else 3) for i, k in enumerate(o)]


ORD = ordem()


def fonte(nome, tam):
    ttf = os.path.join(OUT, nome + '.ttf')
    return ImageFont.truetype(ttf, tam)


def preparar():
    from fontTools.ttLib import TTFont
    for n in ('archivo-black-latin-400-normal', 'Geist-Medium'):
        f = TTFont(os.path.join(R, 'lambe-lambe/kit_carrossel/fontes', n + '.woff2')); f.flavor = None; f.save(os.path.join(OUT, n + '.ttf'))


def info(slug):
    for k, c in CRED.items():
        if slug in json.dumps(c) or slug in str(k): return c
    raise KeyError(slug)


def texto(im, s, y, tam, larg=960, caixa=True, cor=(255, 255, 255), nome='archivo-black-latin-400-normal'):
    """linha centrada; caixa cinza-escura com texto branco (padrão da casa)"""
    f = fonte(nome, tam)
    while f.getlength(s) > larg - 60: tam -= 2; f = fonte(nome, tam)
    d = ImageDraw.Draw(im, 'RGBA'); x0, t, x1, b = d.textbbox((0, 0), s, font=f); w = x1 - x0; h = b - t
    if caixa: d.rounded_rectangle((W / 2 - w / 2 - 30, y, W / 2 + w / 2 + 30, y + h + 40), 16, fill=(38, 40, 46, 255))
    d.text((W / 2 - w / 2 - x0, y + 20 - t), s, font=f, fill=cor)
    return y + h + 40


def fundo(cor):
    yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32); r = np.hypot((xx - W / 16) / (W / 11), (yy - H / 16) / (H / 13))
    k = np.clip(1 - r, 0, 1)[..., None] ** 1.4
    a = np.array((8, 10, 16), np.float32) + k * np.array(cor, np.float32) * .30
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).convert('RGBA')


def quadro(c):
    slug, cores = c
    A = AuraCarta(os.path.join(CARDS, slug + '.png'), cores, 850, margem=170, seed=5); A.carta = A.carta.filter(ImageFilter.UnsharpMask(1.2, 45, 2))
    im = fundo((90, 80, 130)); inf = info(slug); top = 474                        # fundo e texto iguais em todos os quadros
    im.alpha_composite(A.camada(1.0, .8), ((W - A.W) // 2, top - A.M))
    y = texto(im, 'PAUSE.', 190, 118); texto(im, 'SEU COMANDANTE DE 2027', y + 14, 60)
    texto(im, f"Arte: {inf['artist']}  ·  © Wizards of the Coast", top + A.ch + 14, 25, caixa=False, cor=(190, 194, 202), nome='Geist-Medium')
    return slug, im.convert('RGB').tobytes()


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); preparar()
    with Pool(4) as p: img = dict(p.map(quadro, [Y] + ROLETA, chunksize=1))
    quadros = [img[c[0]] for c, d in ORD for _ in range(d)]; assert len(quadros) == N
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', os.path.join(OUT, 'final.mp4')], stdin=subprocess.PIPE)
    for q in quadros: ff.stdin.write(q)
    ff.stdin.close(); assert ff.wait() == 0
    json.dump([[c[0], d] for c, d in ORD], open(os.path.join(OUT, 'ordem.json'), 'w'), indent=0)
    print('OK', N, 'quadros')
