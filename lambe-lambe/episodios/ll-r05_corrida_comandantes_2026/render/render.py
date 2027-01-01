"""LL-R05 · corrida de barras dos comandantes de 2026 (EDHREC). Muro e papéis do kit_video; 0 créditos.
Uso: python3 render.py <pasta_cartas> <pasta_saida> [--still t1,t2,...]"""
import bisect, json, os, subprocess, sys
from multiprocessing import Pool
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
AQ = os.path.dirname(os.path.abspath(__file__))
CARDS, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
sys.path.insert(0, os.path.join(R, 'lambe-lambe/kit_video'))
import motor_video as V
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
cv2.setNumThreads(1); os.makedirs(OUT, exist_ok=True)
FPS = 30
DJ = json.load(open(os.path.join(AQ, 'dados.json'))); AC = DJ['acumulado']; Y = 'yshtola-nights-blessed'
D0, D1 = 30, 364                                             # 31/01 a 31/12
T0, T1, TF, DUR = 3.2, 26.4, 28.0, 32.6                      # início e fim da corrida, cartaz final, fim (antes do fecho)
NOME = {'ashling-the-limitless': ('Ashling', '#B4532A'), 'atraxa-praetors-voice': ('Atraxa', '#4F7F7A'), 'auntie-ool-cursewretch': ('Auntie Ool', '#5E7A3A'),
        'doran-besieged-by-time': ('Doran', '#7B6A45'), 'edgar-markov': ('Edgar Markov', '#7C2B35'), 'fire-lord-azula': ('Azula', '#2F5D9B'),
        'giada-font-of-hope': ('Giada', '#A98B3C'), 'high-perfect-morcant': ('Morcant', '#3E6B4B'), 'krenko-mob-boss': ('Krenko', '#9C3B22'),
        'maralen-fae-ascendant': ('Maralen', '#5B4A86'), 'sauron-the-dark-lord': ('Sauron', '#33363D'), 'the-ur-dragon': ('The Ur-Dragon', '#8A5A1E'),
        'toph-the-first-metalbender': ('Toph', '#58734F'), 'vivi-ornitier': ('Vivi', '#37609A'), Y: ("Y'shtola", '#E61E6E')}
MES = ['JANEIRO', 'FEVEREIRO', 'MARÇO', 'ABRIL', 'MAIO', 'JUNHO', 'JULHO', 'AGOSTO', 'SETEMBRO', 'OUTUBRO', 'NOVEMBRO', 'DEZEMBRO']
FIM_M = [30, 58, 89, 119, 150, 180, 211, 242, 272, 303, 333, 364]
X0, YB, PASSO, BH, LMAX = 96, 968, 67, 58, 690                # barras: 8 linhas, y 968 a 1504
COLX = 776                                                   # centro da coluna da direita


def fontes():
    for n in ('archivo-black-latin-400-normal', 'Geist-Medium', 'Geist-Bold'):
        o = os.path.join(OUT, n + '.ttf')
        if not os.path.exists(o): f = TTFont(os.path.join(R, 'lambe-lambe/kit_carrossel/fontes', n + '.woff2')); f.flavor = None; f.save(o)
fontes()
def F(t, n='archivo-black-latin-400-normal'): return ImageFont.truetype(os.path.join(OUT, n + '.ttf'), t)
def rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def mil(n): return f'{int(n):,}'.replace(',', '.')


def dia(t):
    """quadro → dia (fração); abranda nos 7 dias à volta da ultrapassagem de julho (dia 207)"""
    return float(np.interp(t, TT, DD))
_d = np.arange(D0, D1 + 1); _p = 1 + 2.2 * np.exp(-((_d - 208) / 5.0) ** 2) + .5 * np.exp(-((_d - 47) / 5.0) ** 2)
_p = _p * np.where(_d > 216, .62, 1.0)                        # depois da liderança, o resto do ano corre mais depressa
_c = np.concatenate([[0], np.cumsum((_p[1:] + _p[:-1]) / 2)]); TT = T0 + _c / _c[-1] * (T1 - T0); DD = _d.astype(float)
def tempo(d): return float(np.interp(d, DD, TT))
def val(n, d):
    i = int(d); return AC[n][i] + (AC[n][min(i + 1, 364)] - AC[n][i]) * (d - i)


NF = round(DUR * FPS)
def estados():
    """posição vertical suavizada de cada barra, quadro a quadro; líder e valores"""
    pos, S = {}, []
    for f in range(NF):
        d = dia(f / FPS); v = {n: val(n, d) for n in AC}; o = sorted(v, key=lambda n: -v[n])
        for r, n in enumerate(o):
            a = min(r, 9)
            pos[n] = a if f == 0 else pos[n] + (a - pos[n]) * .2
        S.append((d, v, dict(pos), o[0], o.index(Y) + 1))
    return S
S = estados()
assert all(n in NOME for s in S for n in s[2] if s[2][n] < 7.9), [n for s in S for n in s[2] if s[2][n] < 7.9 and n not in NOME]
T_ASH, T_Y = (tempo(DJ['dias'].index(k) - .5) for k in ('2026-02-17', '2026-07-27'))
T_RANK = {}
for f, s in enumerate(S): T_RANK.setdefault(s[4], f / FPS)


def tira(nome, cor, seed):
    """barra de papel: textura + borda rasgada em baixo; o corte à direita faz-se no quadro"""
    w = LMAX + 20; r = np.random.default_rng(seed); k = V.M.kraft(w, BH, seed % 3, seed).astype(np.float32).mean(2, keepdims=True)
    p = np.zeros((BH, w, 3), np.float32) + rgb(cor) + (k - k.mean()) * .35
    im = Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text((16, BH / 2 - 1), nome, font=F(33), fill=(255, 255, 255), anchor='lm')
    jag = np.cumsum(r.normal(0, 1.6, BH)); jag -= jag.mean()
    return np.asarray(im).astype(np.float32), np.clip(jag, -7, 7)


def texto(im, xy, s, tam, cor=(5, 10, 16), anc='mm', larg=None, fn='archivo-black-latin-400-normal'):
    f = F(tam, fn)
    while larg and f.getlength(s) > larg: tam -= 2; f = F(tam, fn)
    ImageDraw.Draw(im).text(xy, s, font=f, fill=cor, anchor=anc)


def card(slug): return os.path.join(CARDS, slug + '.png')
def montar():
    """peças estáticas e os três fundos já cozidos (Maralen, Ashling, Y'shtola), mais o cartaz final"""
    def fixa(b, P, cx, cy): p = V.Peca(P, cx, cy, 0, modo='fixa'); return V.desenha(b, p, p.estado(0))
    b0 = fixa(V.muro(5), V.peca_folha(1000, 1330, 'creme', 11), 540, 918)
    cs = [V.Peca(V.peca_carta_recortada(card(s), 428, a, sd), 316, 596, t, .4, de=de, rot0=r, modo=m)
          for s, a, sd, t, de, r, m in (('maralen_fae_ascendant_233', -1.5, 1, 0, None, 0, 'fixa'), ('ashling_the_limitless_1', 1.2, 2, T_ASH - .1, (-900, -500), -14, 'bate'),
                                        ('y_shtola_night_s_blessed_7', -1, 3, T_Y - .1, (900, -900), 16, 'bate'))]
    fim = [V.Peca(V.peca_folha(1010, 1500, 'preto', 6), 540, 930, TF, .4, de=(0, -1900), rot0=-4, z0=1.15, som='grande'),
           V.Peca(V.peca_carta_recortada(card('y_shtola_night_s_blessed_7'), 556, -1.5, 4), 540, 786, TF + .2, .35, de=(700, -900), rot0=12)]
    return b0, cs, fim


def coluna(im, t, s):
    d, v, _, lid, rk = s
    if t < T0 - .25:
        for i, (l, tam, c) in enumerate((("Y'SHTOLA", 78, 1), ('ERA A 7ª', 78, 0), ('EM JANEIRO.', 78, 0), ('OLHA ONDE', 66, 0), ('TERMINOU', 66, 0))):
            texto(im, (COLX, 400 + i * 88 + (14 if i > 2 else 0)), l, tam, rgb('#E61E6E') if c else (5, 10, 16), larg=430)
        return
    m = bisect.bisect_left(FIM_M, d - 1e-6); m = min(m, 11)
    tm = tempo(FIM_M[m - 1]) if m else 0; pop = 1 + .14 * np.exp(-9 * max(0, t - tm)) if t - tm < .6 else 1
    texto(im, (COLX, 352), MES[m], int(62 * pop), rgb('#E61E6E'), larg=440)
    texto(im, (COLX, 412), '2026', 44)
    dr = ImageDraw.Draw(im); x0, x1 = COLX - 200, COLX + 200; u = (d + 1) / 365                     # linha do ano
    dr.rounded_rectangle((x0, 452, x1, 464), 6, fill=(200, 190, 170)); dr.rounded_rectangle((x0, 452, x0 + (x1 - x0) * u, 464), 6, fill=(5, 10, 16))
    texto(im, (COLX, 528), 'LÍDER', 34, (110, 100, 85)); texto(im, (COLX, 584), NOME[lid][0], 66, rgb(NOME[lid][1]), larg=430)
    texto(im, (COLX, 644), mil(v[lid]) + ' decks', 40, larg=430)
    tr = T_RANK[rk]; p2 = 1 + .35 * np.exp(-7 * (t - tr)) if t - tr < .8 else 1
    dr.rounded_rectangle((COLX - 205, 706, COLX + 205, 866), 14, fill=rgb('#E61E6E'))
    texto(im, (COLX - 90, 786), f'{rk}º', int(100 * p2), (255, 255, 255)); texto(im, (COLX + 82, 768), "Y'shtola", 38, (255, 255, 255), larg=200)
    texto(im, (COLX + 82, 812), 'agora', 30, (255, 255, 255), larg=200)


def circulo(out, y, u):
    """marcador à volta da barra da Y'shtola no gancho"""
    if u <= 0: return
    n = max(2, int(70 * min(u, 1))); a = np.linspace(-2.6, -2.6 + 2 * np.pi * 1.06 * min(u, 1), n)
    w = (LMAX * AC[Y][30] / AC['maralen-fae-ascendant'][30] + 150) / 2 + 22
    pts = np.stack([X0 + w - 16 + w * np.cos(a) * (1 + .012 * a), y + 48 * np.sin(a) * (1 + .02 * a)], 1)
    cv2.polylines(out, [(pts * 16).astype(np.int32)], False, (20, 20, 20), 9, cv2.LINE_AA, 4)


G = {}
def quadro(f):
    if not G:
        G['b'], G['c'], G['f'] = montar(); G['t'] = {n: tira(*NOME[n], i + 3) for i, n in enumerate(NOME)}; G['cz'] = {}
    t = f / FPS; s = S[f]; d, v, pos, lid, rk = s
    if t < TF + .4 + .02:
        k = tuple(t >= c.assenta for c in G['c'])
        if k not in G['cz']:
            b = G['b']
            for c, q in zip(G['c'], k):
                if q: b = V.desenha(b, c, c.estado(c.assenta))
            G['cz'][k] = b
        out = G['cz'][k].copy(); mx = v[lid]
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)[..., ::-1].copy()); coluna(im, t, s)
        for n in sorted((n for n in pos if pos[n] < 8 and n in NOME), key=lambda n: (n == Y, -pos[n])):
            p = pos[n]; y = YB + p * PASSO; op = float(np.clip((7.55 - p) / .45, 0, 1))
            if op <= 0: continue
            tx, jag = G['t'][n]; L = LMAX * v[n] / mx; m = np.clip(L + jag[:, None] - np.arange(tx.shape[1])[None], 0, 1)
            yi = int(round(y)); mk = Image.fromarray((m * 255 * op).astype(np.uint8))
            im.paste((60, 50, 40), (X0 + 4, yi + 5), mk.point(lambda q: int(q * .35))); im.paste(Image.fromarray(tx.clip(0, 255).astype(np.uint8)), (X0, yi), mk)
            if p < 7.3: texto(im, (X0 + L + 18, yi + BH / 2 - 1), mil(v[n]), 34, rgb('#E61E6E') if n == Y else (5, 10, 16), 'lm')
        texto(im, (540, 1538), 'Decks criados ou atualizados em 2026 · Fonte: EDHREC, 01/01/2027', 26, (70, 62, 50), fn='Geist-Bold', larg=900)
        out = np.asarray(im)[..., ::-1].astype(np.float32).copy()
        if t < T0: circulo(out, YB + 6 * PASSO + BH / 2, (t - .3) / .5)
        for c, q in zip(G['c'], k):
            st = None if q else c.estado(t)
            if st: out = V.desenha(out, c, st)
    else:
        out = G['b'].copy()
    for c in G['f']:
        st = c.estado(t)
        if st: out = V.desenha(out, c, st)
    if t > TF + .9:
        im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)[..., ::-1].copy())
        for t0, y, x, tam, cor in ((TF + .9, 262, 'DO 7º AO 1º LUGAR', 80, '#FFFFFF'), (TF + 1.15, 1262, '43.167 DECKS', 92, '#E61E6E'), (TF + 1.9, 1390, 'E O SEU COMANDANTE?', 66, '#FFFFFF'),
                                   (TF + 1.9, 1456, 'Comenta quem ficou de fora', 40, '#FFD84A')):
            if t >= t0: texto(im, (540, y), x, int(tam * (1 + .18 * np.exp(-10 * (t - t0)))), rgb(cor), larg=900)
        texto(im, (540, 1524), 'Decks criados ou atualizados em 2026 · Fonte: EDHREC, 01/01/2027', 26, (190, 195, 200), fn='Geist-Medium', larg=900)
        out = np.asarray(im)[..., ::-1].astype(np.float32).copy()
    sx = sy = 0; z = 1 + .05 * (1 - V.ease_io(V.cl(t / .5)))
    for c in G['c'][1:] + G['f']:
        e = t - c.impacto()
        if 0 <= e < .25: k = np.exp(-16 * e); sx += 6 * k * np.sin(90 * e); sy += 9 * k * np.cos(80 * e)
    M = np.float32([[z, 0, 540 * (1 - z) + sx], [0, z, 960 * (1 - z) + sy]])
    return cv2.warpAffine(np.clip(out, 0, 255).astype(np.uint8), M, (1080, 1920), borderMode=cv2.BORDER_REFLECT).tobytes()


def som(total, wav):
    """efeitos do kit: papel nas trocas de líder e no cartaz, autocolante em cada subida da Y'shtola e em cada mês"""
    class E:
        def __init__(s, t, modo='pop', som='pop', dur=.35): s.t0, s.modo, s.som, s.dur = t, modo, som, dur
        def impacto(s): return s.t0
    _, cs, fim = montar(); L = [E(.03, 'bate', 'grande', .03)] + [E(p.impacto(), 'bate', p.som, p.dur) for p in cs[1:] + fim]
    L += [E(.3)] + [E(T_RANK[r]) for r in range(6, 1, -1)] + [E(tempo(x)) for x in FIM_M[:-1]] + [E(TF + .9), E(TF + 1.15), E(TF + 1.9)]
    V.sfx(L, total, wav)


if __name__ == '__main__':
    print('subidas', {k: round(x, 1) for k, x in T_RANK.items()}, 'Ashling', round(T_ASH, 1), "Y'shtola", round(T_Y, 1))
    if '--still' in sys.argv:
        ts = [float(x) for x in sys.argv[-1].split(',')]
        ims = [cv2.resize(np.frombuffer(quadro(min(NF - 1, int(x * FPS))), np.uint8).reshape(1920, 1080, 3), (540, 960), interpolation=cv2.INTER_AREA) for x in ts]
        cv2.imwrite(os.path.join(OUT, 'still.jpg'), np.hstack(ims), [cv2.IMWRITE_JPEG_QUALITY, 88]); sys.exit()
    cv2.imwrite(os.path.join(OUT, 'LL-R05_capa.jpg'), np.frombuffer(quadro(45), np.uint8).reshape(1920, 1080, 3), [cv2.IMWRITE_JPEG_QUALITY, 94])
    SAI = os.path.join(OUT, 'LL-R05_corrida-comandantes-2026_v1.mp4'); tmp = SAI + '.v.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-i', V.FECHO, '-filter_complex',
                           '[0:v]setsar=1[a];[1:v]scale=1080:1920,setsar=1,fps=30[b];[a][b]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
                           '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    with Pool(4) as p:
        for q in p.imap(quadro, range(NF), 12): ff.stdin.write(q)
    ff.stdin.close(); assert ff.wait() == 0
    tot = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', tmp])); wav = SAI + '.wav'; som(tot, wav)
    aj = 0
    for _ in range(3):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', V.CADEIA + f',volume={aj:.2f}dB', '-c:a', 'aac', '-b:a', '192k', '-shortest', SAI], check=True)
        tp = V._pico_real(SAI)
        if tp <= -6.3: break
        aj += -6.7 - tp
    os.remove(tmp); os.remove(wav); print(SAI, round(tot, 2), 's · pico', tp)
