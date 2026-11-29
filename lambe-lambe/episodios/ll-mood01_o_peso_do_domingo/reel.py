"""LL-MOOD01 «O peso do domingo» · Reel experimental de 15 s, mudo, sem texto (missão do fundador, 29/11/2026).

Exceção pontual à linguagem do kit_video (sem rosa, sem cartazes que voam, sem texto, sem fecho do scanner, sem som),
pedida pelo fundador. O motor genérico não é alterado: este script só reutiliza do kit_carrossel a fibra de papel real
(`motor_padrao.kraft`) e as bordas rasgadas (`compor.rasgo_alpha`).

Uso (a partir de qualquer pasta; nada é escrito no repositório):
    python3 -I reel.py <pasta_cache> <saida.mp4>
A arte vem do Scryfall (art_crop, impressão original de cada carta), confirmada pelo nome antes de usar.
A ilustração nunca recebe filtro nem cor: só uma reamostragem geométrica (Lanczos) por quadro, a partir do ficheiro original.
Filtros (luz, vinheta, profundidade, grão) só se aplicam ao muro.
"""
import sys, os, json, subprocess, urllib.request
import cv2, numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, '../../..'))
KIT = os.path.join(RAIZ, 'lambe-lambe/kit_carrossel')
sys.path.insert(0, KIT)
_cwd = os.getcwd()
import motor_padrao as M            # muda o cwd para o kit
os.chdir(_cwd)
from compor import rasgo_alpha

# ------------------------------------------------------------------ cartas (ordem obrigatória)
CARTAS = [  # nome, set, número (impressão original da ilustração)
    ('Drown in Sorrow', 'bng', '65'),
    ('Fading Hope', 'mid', '51'),
    ('Bereaved Survivor', 'mid', '4'),     # face da frente (Bereaved Survivor // Dauntless Avenger)
    ('Farewell', 'neo', '13'),
]
UA = {'User-Agent': 'binder-render/1.0', 'Accept': 'application/json'}

def arte(cache, nome, st, num):
    os.makedirs(cache, exist_ok=True)
    js, jpg = os.path.join(cache, f'{st}_{num}.json'), os.path.join(cache, f'{st}_{num}_art.jpg')
    if not os.path.exists(js):
        with urllib.request.urlopen(urllib.request.Request(f'https://api.scryfall.com/cards/{st}/{num}', headers=UA)) as r:
            open(js, 'wb').write(r.read())
    c = json.load(open(js)); f = c['card_faces'][0] if 'card_faces' in c and 'image_uris' not in c else c
    assert f['name'] == nome, f'carta errada: {f["name"]} != {nome}'
    if not os.path.exists(jpg):
        with urllib.request.urlopen(urllib.request.Request(f['image_uris']['art_crop'], headers=UA)) as r:
            open(jpg, 'wb').write(r.read())
    im = cv2.imread(jpg); assert im is not None and im.shape[1] >= 600, jpg
    return im, {'nome': nome, 'set': st, 'numero': num, 'artista': f.get('artist') or c.get('artist'),
                'scryfall_id': c['id'], 'illustration_id': f.get('illustration_id') or c.get('illustration_id'),
                'art_crop': f['image_uris']['art_crop'].split('?')[0], 'px': [im.shape[1], im.shape[0]]}

# ------------------------------------------------------------------ muro (cartazes velhos, frios, sem texto)
CW, CH, FPS, DUR = 1080, 1920, 30, 15.0
MG = 90                                   # margem do mundo em volta do ecrã (para a câmara)
WW, WH = CW + 2 * MG, CH + 2 * MG
def rgb(*c): return np.array(c[::-1], np.float32)          # BGR
TONS = [rgb(74, 88, 104), rgb(31, 58, 66), rgb(138, 144, 150), rgb(182, 178, 166), rgb(96, 110, 118), rgb(52, 70, 82), rgb(160, 160, 156)]

def ruido(rng, h, w, sg):
    n = cv2.GaussianBlur(rng.normal(0, 1, (h, w)).astype(np.float32), (0, 0), sg)
    return n / (n.std() + 1e-6)

def fibra(w, h, seed):
    """luminância da fibra real do papel kraft do kit, centrada em 0 (só a textura, sem a cor)"""
    k = M.kraft(w, h, seed % 3, seed).astype(np.float32).mean(2)
    return (k - cv2.GaussianBlur(k, (0, 0), 25)) / 255.0

def relevo(rng, w, h, n):
    """rugas e vincos de papel colado: mapa de altura → sombreado com luz de cima à esquerda"""
    a = ruido(rng, h, w, 40) * .6 + ruido(rng, h, w, 9) * .25
    v = np.zeros((h, w), np.float32)
    for _ in range(n):
        x0, y0 = rng.uniform(0, w), rng.uniform(0, h); ang = rng.uniform(0, np.pi); L = rng.uniform(80, 420)
        p0 = (int(x0), int(y0)); p1 = (int(x0 + L * np.cos(ang)), int(y0 + L * np.sin(ang)))
        cv2.line(v, p0, p1, float(rng.uniform(.6, 1.4)), 2, cv2.LINE_AA)
    a += cv2.GaussianBlur(v, (0, 0), 2.2) * 1.2
    gx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(a, cv2.CV_32F, 0, 1, ksize=3)
    return np.clip(-(gx * .7 + gy * .7) * .09, -.16, .16)

def folha_velha(rng, w, h, tom, seed):
    p = np.zeros((h, w, 3), np.float32) + tom * rng.uniform(.9, 1.06)
    p *= (1 + ruido(rng, h, w, 60)[..., None] * .05 + ruido(rng, h, w, 14)[..., None] * .025)
    p += fibra(w, h, seed)[..., None] * 120 * rng.uniform(.5, 1)
    # desbotado: zonas lavadas pela chuva/sol, para o cinzento
    lav = np.clip(ruido(rng, h, w, 80) * .5 + .2, 0, 1)[..., None] * rng.uniform(.0, .35)
    p = p * (1 - lav) + rgb(150, 152, 154) * lav
    p *= (1 + relevo(rng, w, h, int(rng.integers(3, 9))))[..., None]
    return p

def colar_folha(m, rng, x, y, w, h, tom, seed, amp=6, buraco=.55):
    """cola uma folha com borda rasgada, sombra curta e, às vezes, um pedaço arrancado"""
    H_, W_ = m.shape[:2]
    p = folha_velha(rng, w, h, tom, seed)
    al = rasgo_alpha(w, h, amp, seed).astype(np.float32) / 255
    rim = np.zeros((h, w), np.float32)
    if rng.random() < buraco and min(w, h) > 200:  # rasgão (mostra a camada de baixo), com a alma branca do papel na borda
        k = np.zeros((h, w), np.uint8); cx, cy = rng.uniform(0, w), rng.choice([rng.uniform(0, h * .3), rng.uniform(h * .7, h)])
        R = rng.uniform(60, w * .32); n = 64
        rr = np.convolve(np.r_[rng.normal(0, 1, n)] , np.ones(7) / 7, 'same') * .18 + 1   # contorno suave...
        rr += rng.normal(0, .025, n)                                                       # ...com fibra miúda
        t = np.linspace(0, 2 * np.pi, n, endpoint=False)
        pts = np.array([(cx + R * q * np.cos(a), cy + R * .7 * q * np.sin(a)) for a, q in zip(t, rr)], np.int32)
        cv2.fillPoly(k, [pts], 255); k = cv2.GaussianBlur(k, (0, 0), 1.0).astype(np.float32) / 255
        d = cv2.dilate(k, np.ones((7, 7), np.uint8)); rim = np.clip(d - k, 0, 1) * rng.uniform(.35, .6)
        al *= 1 - k
    al = cv2.GaussianBlur(al, (0, 0), .7)
    x0, y0 = int(x - w / 2), int(y - h / 2)
    xs, ys, xe, ye = max(0, x0), max(0, y0), min(W_, x0 + w), min(H_, y0 + h)
    if xe <= xs or ye <= ys: return
    A = al[ys - y0:ye - y0, xs - x0:xe - x0]
    sh = np.zeros((H_, W_), np.float32); sh[ys:ye, xs:xe] = A
    sh = cv2.GaussianBlur(np.roll(np.roll(sh, 5, 0), 3, 1), (0, 0), 6)
    m *= (1 - sh * .32)[..., None]
    P = p[ys - y0:ye - y0, xs - x0:xe - x0]; Rm = rim[ys - y0:ye - y0, xs - x0:xe - x0][..., None]
    P = P * (1 - Rm) + rgb(196, 194, 186) * Rm
    reg = m[ys:ye, xs:xe]; m[ys:ye, xs:xe] = reg * (1 - A[..., None]) + P * A[..., None]

def cola(m, rng, n):
    """marcas de cola: manchas translúcidas e escorridos curtos (escurecem e amarelam de leve)"""
    H_, W_ = m.shape[:2]; k = np.zeros((H_, W_), np.float32)
    for _ in range(n):
        cx, cy = rng.uniform(0, W_), rng.uniform(0, H_); r = rng.uniform(25, 110)
        pts = np.array([(cx + rr * np.cos(t), cy + rr * .6 * np.sin(t)) for t, rr in zip(np.linspace(0, 2 * np.pi, 30, endpoint=False), r * rng.uniform(.5, 1.1, 30))], np.int32)
        cv2.fillPoly(k, [pts], float(rng.uniform(.25, .6)))
        for _ in range(int(rng.integers(0, 3))):
            x = int(cx + rng.uniform(-r, r)); cv2.line(k, (x, int(cy)), (x, int(cy + rng.uniform(40, 160))), .35, int(rng.integers(2, 5)))
    k = cv2.GaussianBlur(k, (0, 0), 3)
    borda = np.abs(cv2.Laplacian(cv2.GaussianBlur(k, (0, 0), 2), cv2.CV_32F)) * 6
    m *= (1 - k * .16 - np.clip(borda, 0, .12))[..., None]
    m += (k * 6)[..., None] * rgb(1, .9, .5)

def muro(seed):
    """duas gerações de cartazes em grelha solta (como se colam na rua): a de baixo, escura e completa; a de cima,
    mais clara e desbotada, com rasgões que deixam ver a de baixo; poucas tiras soltas; cola por cima"""
    rng = np.random.default_rng(seed)
    m = np.zeros((WH, WW, 3), np.float32) + rgb(36, 46, 52)
    m += fibra(WW, WH, seed + 9)[..., None] * 50 + ruido(rng, WH, WW, 2)[..., None] * 2.5
    velhos = [rgb(44, 62, 72), rgb(58, 72, 86), rgb(36, 54, 60), rgb(66, 78, 88)]
    novos = [rgb(84, 98, 114), rgb(104, 114, 126), rgb(124, 128, 130), rgb(72, 90, 102), rgb(146, 142, 132)]
    k = 0
    for camada, (tons, cw, ch, bur, op) in enumerate(((velhos, 440, 640, .0, 1), (novos, 470, 680, .3, .9))):
        ox, oy = rng.uniform(-cw * .5, 0), rng.uniform(-ch * .5, 0)
        for gy in np.arange(oy, WH + ch / 2, ch * .94):
            for gx in np.arange(ox + (cw / 2 if rng.random() < .5 else 0), WW + cw / 2, cw * .95):
                k += 1
                if camada == 1 and rng.random() > op: continue
                w = int(cw * rng.uniform(.95, 1.08)); h = int(ch * rng.uniform(.95, 1.06))
                colar_folha(m, rng, gx + w / 2 + rng.uniform(-14, 14), gy + h / 2 + rng.uniform(-14, 14), w, h,
                            tons[int(rng.integers(len(tons)))], seed * 31 + k, amp=5, buraco=bur)
    for i in range(int(rng.integers(2, 4))):                       # restos soltos
        colar_folha(m, rng, rng.uniform(0, WW), rng.uniform(0, WH), int(rng.uniform(160, 360)), int(rng.uniform(50, 120)),
                    novos[int(rng.integers(len(novos)))], seed * 57 + i, amp=4, buraco=0)
    cola(m, rng, int(rng.integers(7, 11)))
    # luz fria de janela, de cima à esquerda (presa ao muro)
    yy, xx = np.mgrid[0:WH, 0:WW].astype(np.float32)
    luz = 1.04 - .20 * (yy / WH) - .10 * (xx / WW) + ruido(rng, WH, WW, 300) * .03
    m *= luz[..., None]
    # graduação fria e dessaturada (só o muro)
    g = m.mean(2, keepdims=True); m = g + (m - g) * .62
    mu = m.mean(); m = mu + (m - mu) * .80
    m *= 92.0 / m.mean()                       # muro escuro: a ilustração é a única luz da cena
    m = m * .92 + rgb(70, 86, 98) * .08
    return np.clip(m, 0, 255)

# ------------------------------------------------------------------ cenas
TB = [0, 3.75, 7.5, 11.25, 15.0]
DIS = 1.2                                   # dissolução lenta, centrada no limite de cada cena
LARG = 950                                  # largura da ilustração no ecrã (zoom 1); fim abaixo de y≈1240, acima dos botões do Reels
#        semente do muro, rotação (graus), centro y no mundo, zoom (a→b), deriva (px no ecrã, a→b)
CENAS = [(11, -.35, 870 + MG, (1.000, 1.040), ((0, -6), (0, 10))),       # Drown: peso, a imagem desce devagar
         (23, .30, 875 + MG, (1.018, 1.050), ((-9, 0), (9, 2))),         # Fading: deriva lateral lenta
         (37, -.20, 878 + MG, (1.030, 1.037), ((0, 0), (0, 2))),         # Bereaved: quase imóvel
         (52, .25, 875 + MG, (1.015, 1.048), ((0, 3), (0, -3)))]         # Farewell: aproxima e assenta

def ease_out(u): return 1 - (1 - u) ** 2

def prep(cache):
    cenas = []
    for i, ((nome, st, num), (seed, rot, cy, z, dv)) in enumerate(zip(CARTAS, CENAS)):
        im, meta = arte(cache, nome, st, num)
        h, w = im.shape[:2]; s = LARG / w
        # corte à tesoura: borda com irregularidade ≤ 1,5 px de origem (≈ 2 px no ecrã); não toca a ilustração por dentro
        al = np.ones((h, w), np.float32)
        r = np.random.default_rng(seed)
        for lado in range(4):
            n = w if lado < 2 else h; d = np.clip(np.cumsum(r.normal(0, .25, n)) * .3, -1, 1) + .8
            for j in range(n):
                k = int(round(d[j]))
                if k <= 0: continue
                if lado == 0: al[:k, j] = 0
                elif lado == 1: al[h - k:, j] = 0
                elif lado == 2: al[j, :k] = 0
                else: al[j, w - k:] = 0
        al = cv2.GaussianBlur(al, (0, 0), .5)
        # mundo: matriz origem→mundo (escala + rotação ligeira, como colado à mão), centro x a meio
        Ma = cv2.getRotationMatrix2D((w / 2, h / 2), -rot, s); Ma[0, 2] += WW / 2 - w / 2; Ma[1, 2] += cy - h / 2
        wall = muro(seed)
        # sombra curta do papel (só no muro)
        aw = cv2.warpAffine(al, Ma, (WW, WH), flags=cv2.INTER_LINEAR)
        sh = cv2.GaussianBlur(np.roll(np.roll(aw, 7, 0), 3, 1), (0, 0), 9)
        wall *= (1 - sh * .55)[..., None]
        # profundidade: o muro longe da ilustração perde nitidez de leve (lente), em função da distância vertical
        yy = np.arange(WH, dtype=np.float32)[:, None]
        f = np.clip((np.abs(yy - cy) - (h * s / 2 + 40)) / 520, 0, 1)[..., None]
        wall = wall * (1 - f) + cv2.GaussianBlur(wall, (0, 0), 2.6) * f
        cenas.append(dict(im=im, al=al, Ma=Ma, wall=wall.astype(np.float32), z=z, dv=dv, meta=meta, cy=cy))
    return cenas

def vinheta():
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    d = np.sqrt(((xx - CW / 2) / (CW * .62)) ** 2 + ((yy - CH * .48) / (CH * .60)) ** 2)
    return np.clip(1 - .38 * np.clip(d - .55, 0, 1) ** 1.4, .55, 1)[..., None].astype(np.float32)

def camara(c, i, t):
    """matriz mundo→ecrã no tempo t (s) da cena i; o movimento cobre também a dissolução"""
    a, b = TB[i] - DIS / 2, TB[i + 1] + DIS / 2
    u = np.clip((t - a) / (b - a), 0, 1)
    if i == 3: u = ease_out(np.clip((t - a) / (DUR - a), 0, 1))   # a última assenta até parar
    z = c['z'][0] + (c['z'][1] - c['z'][0]) * u
    dx = c['dv'][0][0] + (c['dv'][1][0] - c['dv'][0][0]) * u
    dy = c['dv'][0][1] + (c['dv'][1][1] - c['dv'][0][1]) * u
    # respiração de câmara na mão: sub-píxel, muito lenta
    dx += .6 * np.sin(2 * np.pi * t / 6.1 + i); dy += .5 * np.sin(2 * np.pi * t / 7.3 + 2 * i)
    cx, cy = WW / 2, c['cy']
    S = np.array([[z, 0, CW / 2 - z * cx + dx], [0, z, (c['cy'] - MG) - z * cy + dy]], np.float64)
    return S

def compor_cena(c, i, t, vig, rng):
    S = camara(c, i, t)
    w = cv2.warpAffine(c['wall'], S, (CW, CH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    w *= vig
    w += cv2.GaussianBlur(rng.normal(0, 2.4, (CH, CW)).astype(np.float32), (0, 0), .6)[..., None]
    # ilustração: uma só reamostragem (origem→mundo→ecrã), sem nenhum filtro de cor
    A = np.vstack([c['Ma'], [0, 0, 1]]); T = (np.vstack([S, [0, 0, 1]]) @ A)[:2]
    art = cv2.warpAffine(c['im'], T, (CW, CH), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
    al = np.clip(cv2.warpAffine(c['al'], T, (CW, CH), flags=cv2.INTER_LINEAR), 0, 1)[..., None]
    return w * (1 - al) + art * al

def quadro(cenas, n, vig, rng):
    t = n / FPS
    viz = [i for i in range(4) if TB[i] - DIS / 2 <= t < TB[i + 1] + DIS / 2 or (i == 0 and t < TB[1]) or (i == 3 and t >= TB[3])]
    if len(viz) == 1:
        return compor_cena(cenas[viz[0]], viz[0], t, vig, rng)
    i, j = viz[0], viz[1]
    u = np.clip((t - (TB[j] - DIS / 2)) / DIS, 0, 1); u = u * u * (3 - 2 * u)      # dissolução suave, sem flash
    return compor_cena(cenas[i], i, t, vig, rng) * (1 - u) + compor_cena(cenas[j], j, t, vig, rng) * u

def main(cache, saida):
    cenas = prep(cache)
    json.dump([c['meta'] for c in cenas], open(os.path.join(cache, 'cartas.json'), 'w'), indent=1, ensure_ascii=False)
    vig = vinheta(); rng = np.random.default_rng(7)
    N = int(round(DUR * FPS))
    tmp = saida + '.tmp.mp4'
    cmd = ['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
           '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
           '-r', str(FPS), '-frames:v', str(N), '-movflags', '+faststart', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(N):
        f = quadro(cenas, n, vig, rng)
        p.stdin.write(np.clip(f + .5, 0, 255).astype(np.uint8).tobytes())
        if n % 60 == 0: print(f'quadro {n}/{N}', flush=True)
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, saida); print('ok', saida)

if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]))
