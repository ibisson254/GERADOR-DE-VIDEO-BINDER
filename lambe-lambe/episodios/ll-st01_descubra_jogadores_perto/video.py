"""Story em vídeo do LL-ST01: o mesmo cartaz, com as frases coladas uma a uma no muro. Física e som do kit_video, 0 créditos.
Uso: python3 video.py <rhystic_study_j22_114.png> <saida.mp4>   (carta fixa; muro, papel, fita e estilos vêm do story.py)"""
import os, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'story.py')).read()
exec(src[:src.index('# folha creme principal')])                                # muro, papel(), t(), cores e fontes da v1
exec(src[src.index('# fita real'):src.index('for x, a in ((62')])
DUR, FPS = 13.0, 30
pecas = []                                                                      # (nome, desenho, textos escuros, textos claros, opções)
def peca(nome, papeis, esc=(), cla=(), extra=None, **op):
    E_, C_ = [], []
    for a in esc: t(E_, *a[0], **a[1])
    for a in cla: t(C_, *a[0], **a[1])
    pecas.append((nome, papeis, V.html_camada(''.join(E_), W, H) if E_ else None, V.html_camada(''.join(C_), W, H) if C_ else None, extra, op))
T_ = lambda *a, **k: (a, k)
VB = lambda a: f'letter-spacing:-4px;transform:rotate({a}deg) scaleY(1.24);transform-origin:50% 50%;'

# base já no muro no quadro 0: folha, fitas, etiqueta do link e carta
b = papel(b, 34, 196, 1012, 1500, 'creme', 11, -.35, 22)
for x, a in ((62, -42), (1016, 42)): b = fita(b, x, 216, a)
b = papel(b, 540, 1482, 482, 104, 'kraft', 61, .5, 8)
cw, ch, cx, cy = 372, 519, 822, 566
g = np.zeros((H, W), np.float32); cv2.rectangle(g, (int(cx - cw / 2 - 4), int(cy - ch / 2 - 4)), (int(cx + cw / 2 + 4), int(cy + ch / 2 + 4)), 1, -1)
g = np.clip(cv2.GaussianBlur(g, (0, 0), 26) * 1.35, 0, 1); g[:, :616] *= np.linspace(0, 1, 616) ** 6
AZ = np.array((255, 120, 20), np.float32)
b = np.clip(b * (1 - g[..., None]) + AZ * g[..., None], 0, 255).astype(np.uint8)
c = cv2.imread(CARTA, cv2.IMREAD_UNCHANGED); c = cv2.resize(c, (cw, ch), interpolation=cv2.INTER_AREA)
b = colar(b, c[..., :3], c[..., 3], cx, cy, 1.2)
cobre = colar(np.zeros((H, W, 3), np.uint8), np.full((ch, cw, 3), 255, np.uint8), c[..., 3], cx, cy, 1.2, sombra=False)[..., 0] / 255.

for i, (v, tipo, cor, a, de) in enumerate((('VENDA.', 'preto', CR, -1.6, (-900, -200)), ('COMPRE.', 'rosa', '#FFFFFF', 1.0, (-900, 100)), ('TROQUE.', 'verde', PR, -1.0, (-800, 500)))):
    y = 338 + i * 192; tx = [T_(60, y + 3, 560, v, 178, 'BC', cor, 'center', 0, 1.0, VB(a), True)]
    peca(v, [(56, y, 560, 192, tipo, 31 + i, a, 12)], tx if cor == PR else (), () if cor == PR else tx, t0=.35 + i * .5, dur=.34, de=de, rot0=(-14, 11, -12)[i], som='grande')
peca('selo', [(72, 246, 520, 78, 'amarelo', 21, -1.6, 8)], [T_(72, 262, 520, 'MAGIC PERTO DE VOCÊ', 50, 'BC', PR, 'center', -1.6)], t0=1.95, dur=.3, de=(-300, -900), rot0=16)
peca('credito', [(660, 842, 324, 102, 'creme', 22, .6, 5)], [T_(636, 846, 372, 'Carta: Rhystic Study ·<br>Jumpstart 2022 114 ·<br>Arte: Tatiana Kirgetova ·<br>© Wizards of the Coast', 21, GB, PR, 'center', 0, 1.12)], t0=2.25, dur=.28, de=(700, 0), rot0=-10)
peca('descubra', [(50, 948, 980, 100, 'creme', 23, -.4, 8)], [T_(72, 944, 936, 'Descubra jogadores', 94, RB, PR, 'center', 0, .98, 'letter-spacing:-2px;')], t0=2.75, dur=.36, de=(1000, 200), rot0=9, som='grande')
peca('perto', [(196, 1040, 690, 102, 'creme', 24, .5, 8)], [T_(72, 1036, 936, 'perto de você', 94, RB, PR, 'center', 0, .98, 'letter-spacing:-2px;')], t0=3.2, dur=.36, de=(-900, 400), rot0=-10, som='grande')
peca('prova', [(130, 1150, 820, 96, 'creme', 25, -.3, 7)], [T_(72, 1150, 936, 'Veja o fichário de quem está na loja<br>e combine pelo chat.', 43, RB, PR, 'center', 0, 1.06)], t0=4.3, dur=.36, de=(900, 500), rot0=8)
x = 74
for i, (s, w, a) in enumerate((('ATÉ 2 KM', 196, -1.5), ('NA LOJA', 182, 1.2), ('SÓ CARTAS PÚBLICAS', 376, -.8), ('CHAT', 138, 1.8))):
    peca(s, [(x, 1254, w, 64, 'kraft', 41 + i, a, 6)], [T_(x, 1264, w, s, 43, 'BC', PR, 'center', a)], t0=5.3 + i * .28, dur=.26, de=((-500, 500), (-200, 800), (200, 800), (500, 500))[i], rot0=(18, -14, 12, -18)[i]); x += w + 13
peca('condicao', [(62, 1328, 956, 90, 'creme', 26, .2, 7)], [T_(60, 1334, 960, 'Negociação combinada entre vocês, fora do app.<br>Distância em faixas, sem mostrar onde ninguém mora.', 35, GB, PR, 'center', 0, 1.14, 'letter-spacing:-.6px;')], t0=6.65, dur=.36, de=(0, 900), rot0=5)
# assinatura: palavra BINDER oficial, em tamanho nativo
f = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', '3.0', '-i', V.FECHO, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True, check=True).stdout
f = np.frombuffer(f, np.uint8).reshape(1920, 1080, 3)[1020:1125, 236:844].astype(np.float32)
sat = f.max(2) - f.min(2); x1 = np.where(((sat > 90) & (f.max(2) > 120)).any(0))[0].min() - 4
al = np.clip((f.min(2) - 12) / 235, 0, 1)[:, :x1]; rows, cc = np.where(al > .3); al = al[max(0, rows.min() - 2):rows.max() + 3, max(0, cc.min() - 2):cc.max() + 3]
def marca(b):
    wh, ww = al.shape; X, Y = int(287 - ww / 2), 1446; b = b.copy(); r = b[Y:Y + wh, X:X + ww].astype(np.float32)
    b[Y:Y + wh, X:X + ww] = np.clip(r * (1 - al[..., None]) + 255 * al[..., None], 0, 255); return b
RISCO = '<svg style="position:absolute;left:82px;top:1512px" width="410" height="16"><path d="M5 10 C 130 4, 270 11, 405 5" stroke="#E61E6E" stroke-width="6" fill="none" stroke-linecap="round"/></svg>'
_t = t
peca('assinatura', [(52, 1426, 470, 158, 'preto', 51, -.8, 10)], (), [T_(72, 1530, 430, 'a mesa ainda não acabou', 35, GM, '#FFFFFF', 'center', 0, 1.0, 'letter-spacing:-.8px;')], extra=marca, t0=7.9, dur=.36, de=(-900, 500), rot0=-9, som='grande')
i_risco = V.html_camada(RISCO, W, H)
peca('baixe', [(528, 1420, 492, 58, 'amarelo', 27, -.4, 6)], [T_(536, 1424, 472, 'Baixe o BINDER Vision', 44, RB, PR, 'center', 0, 1.0, 'letter-spacing:-1px;')], t0=8.75, dur=.36, de=(900, 300), rot0=10, som='grande')
V.render_textos()

L = []
for nome, papeis, ie, ic, extra, op in pecas:
    def d(k):
        for p in papeis: k = papel(k, *p)
        if extra: k = extra(k); k = V.tinta(k, i_risco, True)
        if ie is not None: k = V.tinta(k, ie)
        if ic is not None: k = V.tinta(k, ic, True)
        return k
    t0 = op.pop('t0'); L.append(V.Peca(V.matte(d), W / 2, H / 2, t0, **op))

# ------------------------------------------------------------- quadros: câmara parada no fim, para o autocolante do Instagram ficar no sítio
base = b.astype(np.float32); feitos = 0; NF = int(DUR * FPS); bat = [p.impacto() for p in L]
halo = (g * (1 - cobre) * (np.arange(W)[None] > 628) * (np.arange(H)[:, None] < 838)).astype(np.float32)[..., None]
def risco(o, t):                                                                # traço rosa desenhado a marcador sob «perto de você»
    u = V.ease_io(V.cl((t - 3.85) / .4))
    if u <= 0: return o
    X = np.linspace(231, 231 + 628 * u, 60); q = (X - 231) / 628; Y = 1136 - 6 * np.sin(q * np.pi * 1.6) - 5 * q
    im = np.zeros((40, W), np.uint8); cv2.polylines(im, [np.int32(np.round(np.stack([X, Y - 1112], 1) * 16))], False, 255, 9, cv2.LINE_AA, 4)
    m = (im / 255.)[..., None]; o[1112:1152] = o[1112:1152] * (1 - m) + np.array((110, 30, 230)) * m; return o
tmp = SAIDA + '.v.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow',
                       '-crf', '20', '-vf', 'scale=out_color_matrix=bt709', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
for i in range(NF):
    s_ = i / FPS
    while feitos < len(L) and s_ >= L[feitos].assenta:
        p = L[feitos]; base = V.desenha(base, p, p.estado(p.assenta), inplace=True); feitos += 1
    o = base.copy()
    for k, p in enumerate(L[feitos:], feitos):
        st = p.estado(s_)
        if st is not None: o = V.desenha(o, p, st, inplace=True)
    o = risco(o, s_)
    kh = halo * (.16 * np.sin(s_ * 2.4)); o = o + (AZ - o) * np.clip(kh, 0, 1) + (np.float32((212, 229, 238)) - o) * np.clip(-kh, 0, 1)   # brilho da carta respira
    z = .16 * (1 - V.ease_io(V.cl((s_ - .1) / .6))); s = 1 + z; fx, fy = W / 2 + 74 * z / .16, H / 2 - 132 * z / .16; sx = sy = 0
    for q in bat:
        d_ = s_ - q
        if 0 <= d_ < .2: k = np.exp(-18 * d_); sx += 3 * k * np.sin(90 * d_); sy += 5 * k * np.cos(80 * d_)
    fr = cv2.warpAffine(np.clip(o, 0, 255).astype(np.uint8), np.float32([[s, 0, W / 2 - s * fx + sx], [0, s, H / 2 - s * fy + sy]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
wav = SAIDA + '.wav'; V.sfx(L, DUR, wav)
for aj in (0, None):
    if aj is None:
        tp = V._pico_real(SAIDA)
        if tp <= -6.3: break
        aj = -6.6 - tp
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', V.CADEIA + f',volume={aj:.2f}dB', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAIDA], check=True)
os.remove(tmp); os.remove(wav); print(SAIDA)
