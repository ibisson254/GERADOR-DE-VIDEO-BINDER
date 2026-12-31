"""LL-R04 «Pause. Seu comandante de 2027» · roleta de pausa, sem narração, em loop. 0 créditos.
Uso: python3 render.py <pasta_cartas> <pasta_saida> [--still]
v2 (fundador, 31/12/2026: «muito mais rápido», escolha aleatória): 3 quadros (0,1 s) por carta, 6 voltas embaralhadas das 18.
Tudo na grelha de 18 quadros (100 BPM a 30 fps): abertura 2 batidas · roleta 18 · fecho 3 · cartão BINDER 1 = 432 quadros.
Na roleta as 18 têm o mesmo tempo (6 × 0,1 s); a v1 (0,57 s por carta) está no commit 6bf7c4c.
Cada quadro tem UMA carta nítida: sem fusão nem desfoque, para qualquer pausa dar um comandante legível."""
import json, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
sys.path.insert(0, os.path.join(R, 'manaburn/kit/vitrine'))
from aura_carta import AuraCarta
W, H, FPS, B, P = 1080, 1920, 30, 18, 3
CARDS, OUT = sys.argv[1], sys.argv[2]
Y = ("y_shtola_night_s_blessed_7", "azul+preto+branco")
ROLETA = [("krenko_mob_boss_204", "vermelho"), ("atraxa_praetors_voice_190", "verde+branco+azul+preto"), ("vivi_ornitier_248", "azul+vermelho"),
          ("ashling_the_limitless_1", "vermelho+azul+verde+branco+preto"), ("giada_font_of_hope_141", "branco"), ("sauron_the_dark_lord_36", "azul+preto+vermelho"),
          ("maralen_fae_ascendant_233", "preto+verde+azul"), ("the_ur_dragon_361", "branco+azul+preto+vermelho+verde"), ("edgar_markov_234", "vermelho+branco+preto"),
          ("ms_bumbleflower_3", "verde+branco+azul"), ("fire_lord_azula_220", "azul+preto+vermelho"), ("witherbloom_the_balancer_245", "preto+verde"),
          ("jace_multiverse_architect_1", "branco+azul+preto+vermelho"), ("auntie_ool_cursewretch_2", "preto+vermelho+verde"),
          ("toph_the_first_metalbender_247", "vermelho+verde+branco"), ("teval_the_balanced_scale_8", "preto+verde+azul"), ("hearthhull_the_worldseed_1", "preto+vermelho+verde")]
CRED = {c['file'].rsplit('.', 1)[0] if 'file' in c else k: c for k, c in (lambda j: j.items() if isinstance(j, dict) else enumerate(j))(json.load(open(os.path.join(CARDS, 'creditos.json'))))}
def ordem(voltas=6, afast=8, seed=2027):
    """voltas embaralhadas; a mesma carta nunca volta em menos de `afast` posições; a 1.ª e a última não são a Y'shtola (vizinha da abertura e do fecho)"""
    rng = np.random.default_rng(seed); C = [Y] + ROLETA; o = []
    while len(o) < voltas * 18:
        v = [C[k] for k in rng.permutation(18)]; t = o + v
        if any(t[a] == t[b] for a in range(max(0, len(o) - afast), len(t)) for b in range(a + 1, min(len(t), a + afast))): continue
        if (not o and v[0] == Y) or (len(t) == voltas * 18 and v[-1] == Y): continue
        o = t
    return o


ORD = ordem(); R0, R1 = 2 * B, 20 * B
SEG = [('abre', Y, 0, 2 * B)] + [('rol', c, 0, 1) for c in [Y] + ROLETA] + [('fecha', Y, R1, 3 * B), ('marca', None, 23 * B, B)]
N = 24 * B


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


def segmento(s, so=None):
    tipo, c, ini, n = s; q = range(n) if so is None else [so]; saida = []
    if tipo == 'marca':
        lg = Image.open(os.path.join(R, 'manaburn/logo/logo_mark.png')).convert('RGBA')
        for i in q:
            im = Image.new('RGBA', (W, H), (5, 10, 16, 255)); z = 1 + .10 * np.exp(-i / 3); t = int(520 * z)
            l = lg.resize((t, t), Image.LANCZOS); im.alpha_composite(l, ((W - t) // 2, 820 - t // 2))
            texto(im, 'BINDER', 1110, 150, caixa=False); texto(im, 'VISION', 1260, 64, caixa=False, cor=(64, 236, 142))
            saida.append(im)
    else:
        slug, cores = c; larg = 918 if tipo == 'rol' else 790
        A = AuraCarta(os.path.join(CARDS, slug + '.png'), cores, larg, margem=170, seed=5 + ini)
        A.carta = A.carta.filter(ImageFilter.UnsharpMask(1.2, 45, 2))
        cor = {'vermelho': (200, 50, 30), 'azul': (30, 98, 200), 'verde': (30, 138, 70), 'preto': (107, 63, 160), 'branco': (190, 160, 90)}
        m = np.mean([cor[x] for x in cores.split('+')], 0); bg = fundo(m if tipo != 'rol' else (90, 80, 130)); inf = info(slug)
        cy = 345 + A.ch / 2 if tipo == 'rol' else 492 + A.ch / 2
        for i in q:
            im = bg.copy(); lay = A.camada((ini + i) / FPS, .75 + (.25 * np.exp(-i / 5) if tipo != 'rol' else 0)); z = 1 + (.022 * np.exp(-i / 1.6) if tipo != 'rol' else 0)
            if z > 1.002: lay = lay.resize((int(lay.width * z), int(lay.height * z)), Image.BICUBIC)
            tmp = Image.new('RGBA', (W + 800, H + 800)); tmp.alpha_composite(lay, (int(400 + W / 2 - lay.width / 2), int(400 + cy - lay.height / 2)))
            im.alpha_composite(tmp.crop((400, 400, 400 + W, 400 + H)))
            if tipo == 'rol': texto(im, 'PAUSE AGORA!', 196, 84)
            else:
                a, b = ('PAUSE.', 'SEU COMANDANTE DE 2027') if tipo == 'abre' else ('VALE O PRIMEIRO.', 'COMENTA O SEU.')
                y = texto(im, a, 196, 118 if tipo == 'abre' else 84); texto(im, b, y + 14, 60)
            y0 = int(cy + A.ch / 2 + 26)
            texto(im, f"Arte: {inf['artist']}  ·  © Wizards of the Coast", y0 - 8, 25, caixa=False, cor=(190, 194, 202), nome='Geist-Medium')
            saida.append(im)
    if so is not None: return saida[0].convert('RGB')
    return tipo, c, [im.convert('RGB').tobytes() for im in saida]


def audio(wav, sr=48000):
    """batida própria sintetizada: bumbo + baixo a cada 17 quadros, estalo de carta em cada corte, subida até ao golpe do fecho"""
    T = N / FPS; n = round(T * sr); x = np.zeros(n + sr * 2); rng = np.random.default_rng(27); b = B / FPS
    def por(t, s, g):
        i = round(t * sr); x[i:i + len(s)] += g * s
    t = np.arange(int(.32 * sr)) / sr
    bumbo = np.sin(2 * np.pi * (48 * t + 9 * (1 - np.exp(-t * 28)))) * np.exp(-t * 11)
    t2 = np.arange(int(.09 * sr)) / sr; r = rng.standard_normal(len(t2)); r = np.diff(r, prepend=0)
    carta = r * np.exp(-t2 * 60) * .8 + np.sin(2 * np.pi * 1900 * t2) * np.exp(-t2 * 90) * .3
    chap = np.diff(rng.standard_normal(int(.05 * sr)), prepend=0) * np.exp(-np.arange(int(.05 * sr)) / sr * 110)
    def nota(f, d, g=6):
        q = np.arange(int(d * sr)) / sr; return sum(np.sin(2 * np.pi * f * k * q) / k ** 1.6 for k in (1, 2, 3, 4)) * np.exp(-q * g) * np.clip(q * 400, 0, 1)
    baixo = [55, 55, 65.41, 49]; arp = [220, 261.63, 329.63, 440, 392, 329.63, 261.63, 329.63]
    for k in range(24):
        por(k * b, bumbo, .95); por(k * b, nota(baixo[(k // 4) % 4], b * .95, 4), .30); por((k + .5) * b, chap, .22)
        if 2 <= k < 20:
            for j in range(6): por((k + j / 6) * b, carta, .20 + .10 * (j % 3 == 0) + .006 * k)      # um estalo por carta
            for j in range(4): por((k + j / 4) * b, nota(arp[(k * 4 + j) % 8] * (2 if k >= 11 else 1), .16, 16), .09 + .006 * k)
    for t0 in (0, 20 * b):
        for f in (110, 164.81, 220, 261.63): por(t0, nota(f, 1.5, 2.6), .16)
        por(t0, carta, .7)
    for f in (220, 329.63, 440): por(23 * b, nota(f, .6, 5), .14)
    y = x[:n]; y[:sr * 2] += x[n:]            # a cauda passa para o início: loop sem corte
    y = np.tanh(y * 1.15); y /= np.abs(y).max() * 1.12
    import wave
    with wave.open(wav, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.repeat(y[:, None], 2, 1) * 32767).astype('<i2').tobytes())


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); preparar()
    with Pool(4) as p: res = p.map(segmento, SEG, chunksize=1)
    rol = {c[0]: q[0] for t, c, q in res if t == 'rol'}; fixo = {t: q for t, c, q in res if t != 'rol'}
    quadros = fixo['abre'] + [rol[c[0]] for c in ORD for _ in range(P)] + fixo['fecha'] + fixo['marca']; assert len(quadros) == N
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', os.path.join(OUT, 'mudo.mp4')], stdin=subprocess.PIPE)
    for q in quadros: ff.stdin.write(q)
    ff.stdin.close(); assert ff.wait() == 0
    json.dump([c[0] for c in ORD], open(os.path.join(OUT, 'ordem.json'), 'w'), indent=0)
    audio(os.path.join(OUT, 'batida.wav')); print('OK', N, 'quadros')
