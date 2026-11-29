"""LL-MOOD01 «O peso do domingo» · v2 (pedido do fundador, 29/11/2026 19:24): chuva no fundo em vez do muro, mais cartas
melancólicas, hierarquia mais clara e passagens «água a escorrer». Mudo, sem texto, sem logótipo, sem fecho (exceção registada).

Uso:  python3 -I reel_v2.py <pasta_cache> <saida.mp4> [--chuva VIDEO.mp4]
  --chuva: vídeo de banco livre (ex.: Pexels 32661246, vertical). Sem ele, usa uma chuva no vidro sintetizada (provisória).
Regras de imagem: a ilustração nunca recebe filtro nem cor (uma reamostragem Lanczos por quadro a partir do original);
desfoque, escurecimento e cor fria só no fundo. Na passagem, cada pixel mostra a arte A ou a B (mistura só na borda da água).
"""
import sys, os, json, subprocess
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel import arte          # descarga e conferência pelo nome no Scryfall (v1)

CW, CH, FPS, DUR = 1080, 1920, 30, 15.0
N = int(round(DUR * FPS))
# ordem: as 4 cartas do fundador mantêm a ordem relativa; 3 novas entre elas
CARTAS = [('Drown in Sorrow', 'bng', '65'), ('Moorland Haunt', 'isd', '244'), ('Fading Hope', 'mid', '51'),
          ('Haunted Fengraf', 'dka', '157'), ('Bereaved Survivor', 'mid', '4'), ('Silent Departure', 'isd', '75'),
          ('Farewell', 'neo', '13')]
TB = [0, 2.6, 4.5, 6.4, 8.3, 10.3, 12.2, 15.0]     # 1.ª e última mais longas; meio a ~1,9 s
LAV = 1.4                                             # duração da passagem (a água desce sobre a imagem)
LARG = 1000                                           # largura da ilustração no ecrã
CY = 875                                              # centro vertical (fim em y≈1250, acima dos botões do Reels)

def ss(e0, e1, x):
    u = np.clip((x - e0) / (e1 - e0), 0, 1); return u * u * (3 - 2 * u)

# ------------------------------------------------------------------ fundo: vídeo de chuva (ou chuva sintetizada)
def fundo_video(path):
    """lê o vídeo, cobre 1080×1920, estica para 15 s se for mais curto (chuva mais lenta), grade fria e escura, desfoque"""
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    k = max(1.0, DUR / dur * 1.001)
    vf = (f'setpts={k:.5f}*PTS,fps={FPS},scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH},'
          'eq=saturation=0.45:brightness=-0.06:contrast=0.92,gblur=sigma=2.2')
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', path, '-an', '-vf', vf, '-frames:v', str(N),
                          '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    frio = np.array((1.10, 1.00, 0.88), np.float32)       # BGR: puxa para azul-ardósia
    ult = None
    for n in range(N):
        b = p.stdout.read(CW * CH * 3)
        if len(b) < CW * CH * 3: f = ult
        else: f = np.frombuffer(b, np.uint8).reshape(CH, CW, 3).astype(np.float32) * frio * .62; ult = f
        yield f
    p.stdout.close(); p.wait()

def fundo_sintetico(seed=4):
    """provisório: noite azul fora de uma janela (luzes desfocadas) + gotas paradas + gotas que escorrem"""
    r = np.random.default_rng(seed)
    S = 4; h, w = CH // S, CW // S
    base = np.zeros((h, w, 3), np.float32) + (46, 34, 22)
    for _ in range(26):                       # bokeh de luzes da rua, frias e algumas âmbar
        c = (int(r.uniform(0, w)), int(r.uniform(h * .15, h * .9))); rad = int(r.uniform(6, 26))
        col = np.array((150, 120, 80) if r.random() < .75 else (70, 120, 170), np.float32) * r.uniform(.35, .8)
        l = np.zeros_like(base); cv2.circle(l, c, rad, col.tolist(), -1, cv2.LINE_AA); base += cv2.GaussianBlur(l, (0, 0), rad * .5)
    base = cv2.GaussianBlur(base, (0, 0), 3)
    base = cv2.resize(base, (CW, CH), interpolation=cv2.INTER_CUBIC)
    yy = np.linspace(0, 1, CH, dtype=np.float32)[:, None, None]; base *= 1.05 - .35 * yy
    # gotas paradas: refração simples (fundo invertido e mais claro dentro), rebordo escuro, brilho em cima
    gotas = np.zeros((CH, CW, 3), np.float32); masc = np.zeros((CH, CW), np.float32)
    for _ in range(1400):
        x, y, rad = int(r.uniform(0, CW)), int(r.uniform(0, CH)), float(r.uniform(1.5, 7.5) ** 1.0)
        cv2.circle(masc, (x, y), int(rad), 1.0, -1, cv2.LINE_AA)
        cv2.circle(gotas, (x, y + int(rad * .35)), max(1, int(rad * .9)), (-14, -12, -10), 1, cv2.LINE_AA)
        cv2.circle(gotas, (x - int(rad * .3), y - int(rad * .35)), max(1, int(rad * .25)), (60, 60, 64), -1, cv2.LINE_AA)
    masc = cv2.GaussianBlur(masc, (0, 0), .8)[..., None]
    refr = cv2.GaussianBlur(base[::-1, ::-1], (0, 0), 6) * 1.25
    estat = base * (1 - masc) + refr * masc + cv2.GaussianBlur(gotas, (0, 0), .7)
    # gotas que escorrem: cabeça + rasto
    rios = [dict(x=r.uniform(20, CW - 20), y=r.uniform(-400, CH), v=r.uniform(40, 160), rad=r.uniform(3, 6), t0=r.uniform(0, 3)) for _ in range(34)]
    rasto = np.zeros((CH, CW), np.float32)
    for n in range(N):
        t = n / FPS; rasto *= .985
        f = estat.copy(); cab = np.zeros((CH, CW), np.float32)
        for d in rios:
            if t < d['t0']: continue
            y0 = d['y']; d['y'] += d['v'] / FPS * (0.4 + 1.2 * (np.sin(t * 3 + d['x']) > .2)); d['x'] += r.normal(0, .25)
            if d['y'] > CH + 40: d['y'] = r.uniform(-300, -20); d['x'] = r.uniform(20, CW - 20)
            cv2.line(rasto, (int(d['x']), int(y0)), (int(d['x']), int(d['y'])), .55, max(1, int(d['rad'] * .6)), cv2.LINE_AA)
            cv2.ellipse(cab, (int(d['x']), int(d['y'])), (int(d['rad']), int(d['rad'] * 1.3)), 0, 0, 360, 1.0, -1, cv2.LINE_AA)
        m = np.clip(cv2.GaussianBlur(rasto + cab, (0, 0), 1.0), 0, 1)[..., None]
        f = f * (1 - m) + refr * m * 1.1
        yield f + r.normal(0, 1.6, (CH, CW, 1)).astype(np.float32)

# ------------------------------------------------------------------ cartas e passagens
def borda_papel(h, w, seed):
    """textura nas bordas (pedido do fundador, 19:42): papel de impressão com a borda desfiada, irregular em várias
    escalas, com fibras soltas. Come no máximo ~6 px da origem (~10 px no ecrã) na margem; o interior fica intacto."""
    r = np.random.default_rng(100 + seed); H, W = h + 8, w + 8
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.minimum(np.minimum(xx - 4, W - 5 - xx), np.minimum(yy - 4, H - 5 - yy))          # distância à borda (px)
    n = sum(cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sg) * k for sg, k in ((18, 1.6), (5, .9), (1.2, .5)))
    n = n / (n.std() + 1e-6)
    lim = 2.6 + 1.1 * n                                                                      # onde o papel acaba
    al = np.clip((d - lim) / 1.6 + .5, 0, 1)
    fib = (r.random((H, W)) < .006).astype(np.float32)                                     # fibras soltas na orla
    fib = cv2.GaussianBlur(cv2.dilate(fib, np.ones((1, 3), np.uint8)), (0, 0), .6) * ((d > lim - 3) & (d < lim + 1))
    al = np.clip(np.maximum(al, fib * .8), 0, 1)
    rim = np.clip(1 - np.abs(d - lim - 1.4) / 1.3, 0, 1) * .55 * (.6 + .4 * np.clip(n * .5 + .5, 0, 1))   # alma clara do papel rasgado
    return al, rim.astype(np.float32)

def prep(cache):
    out = []
    for nome, st, num in CARTAS:
        im, meta = arte(cache, nome, st, num)
        h, w = im.shape[:2]; s = LARG / w
        al, rim = borda_papel(h, w, len(out))
        im = cv2.copyMakeBorder(im, 4, 4, 4, 4, cv2.BORDER_REPLICATE).astype(np.float32)
        im = (im * (1 - rim[..., None]) + np.array((196, 200, 204), np.float32) * rim[..., None])   # só a orla (≤ 3 px)
        out.append(dict(im=im, al=al, s=s, meta=meta, h=h * s))
    return out

def matriz(c, i, t):
    """câmara por carta: aproximação lenta (1,00 → 1,04) com leve descida (peso); a última assenta e para"""
    a, b = TB[i] - LAV, TB[i + 1] + LAV
    u = np.clip((t - a) / (b - a), 0, 1)
    if i == len(CARTAS) - 1: u = 1 - (1 - np.clip((t - a) / (DUR - a), 0, 1)) ** 2
    z = c['s'] * (1.0 + .04 * u); dy = -6 + 14 * u
    H, W = c['im'].shape[:2]
    return np.array([[z, 0, CW / 2 - z * W / 2], [0, z, CY + dy - z * H / 2]], np.float64)

def camada(c, i, t):
    M = matriz(c, i, t)
    rgb = cv2.warpAffine(c['im'], M, (CW, CH), flags=cv2.INTER_LANCZOS4).astype(np.float32)
    al = np.clip(cv2.warpAffine(c['al'], M, (CW, CH), flags=cv2.INTER_LINEAR), 0, 1)
    return rgb, al

rngm = np.random.default_rng(21)
COLS = [cv2.GaussianBlur(rngm.normal(0, 1, (1, CW)).astype(np.float32), (0, 0), 34).ravel() for _ in range(len(CARTAS))]
GOTAS = [np.where(rngm.random(CW) < .006, rngm.uniform(40, 120, CW), 0).astype(np.float32) for _ in range(len(CARTAS))]
def lavagem(j, u):
    """máscara da passagem: a nova imagem desce como água pelo vidro (frente irregular, com escorridos à frente)"""
    off = COLS[j] / (np.abs(COLS[j]).max() + 1e-6) * 70 + cv2.GaussianBlur(GOTAS[j][None], (0, 0), 14).ravel() * 9
    frente = (CY - 560) + ss(0, 1, u) * 1120   # só atravessa a ilustração: toda a passagem é visível                           # posição da água (y), por coluna
    y = np.arange(CH, dtype=np.float32)[:, None]
    return ss(-150, 150, (frente + off)[None, :] - y)          # 1 acima da frente (já lavado), 0 abaixo

def sombra(al):
    return cv2.GaussianBlur(al, (0, 0), 22) * .55

def quadro(cs, n, bg):
    t = n / FPS
    k = max(i for i in range(len(CARTAS)) if t >= TB[i])
    f = bg.copy()
    # passagem centrada no limite: de TB[k]-LAV/2 a TB[k]+LAV/2
    j = next((i for i in range(1, len(CARTAS)) if TB[i] - LAV / 2 <= t < TB[i] + LAV / 2), None)
    if j is None:
        i = k
        rgb, al = camada(cs[i], i, t)
        f *= (1 - sombra(al))[..., None]
        return f * (1 - al[..., None]) + rgb * al[..., None]
    u = (t - (TB[j] - LAV / 2)) / LAV
    m = lavagem(j, u)
    ra, aa = camada(cs[j - 1], j - 1, t); rb, ab = camada(cs[j], j, t)
    A = aa * (1 - m); B = ab * m
    f *= (1 - np.maximum(sombra(aa) * (1 - m), sombra(ab) * m))[..., None]
    f = f * (1 - A[..., None]) + ra * A[..., None]
    f = f * (1 - B[..., None]) + rb * B[..., None]
    return f

def main(cache, saida, chuva=None):
    cs = prep(cache)
    json.dump([c['meta'] for c in cs], open(os.path.join(cache, 'cartas_v2.json'), 'w'), indent=1, ensure_ascii=False)
    fundo = fundo_video(chuva) if chuva else fundo_sintetico()
    tmp = saida + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-frames:v', str(N), '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    vig = np.clip(1 - .45 * np.clip(np.hypot((xx - CW / 2) / (CW * .62), (yy - CY) / (CH * .58)) - .5, 0, 1) ** 1.3, .5, 1)[..., None]
    for n, bg in zip(range(N), fundo):
        f = quadro(cs, n, bg * vig)
        p.stdin.write(np.clip(f + .5, 0, 255).astype(np.uint8).tobytes())
        if n % 90 == 0: print(f'quadro {n}/{N}', flush=True)
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, saida); print('ok', saida)

if __name__ == '__main__':
    a = sys.argv[1:]; ch = None
    if '--chuva' in a: k = a.index('--chuva'); ch = os.path.abspath(a[k + 1]); del a[k:k + 2]
    main(os.path.abspath(a[0]), os.path.abspath(a[1]), ch)
