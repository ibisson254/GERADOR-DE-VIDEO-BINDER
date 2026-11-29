"""LL-MOOD01 «O peso do domingo» · v4 (pedido do fundador, 29/11/2026 20:26): 30 s, sem a passagem «água a escorrer»
(corte seco entre cartas) e zoom out lento em cada carta. Reaproveita do `reel_v2.py` a chuva, as bordas de papel e a
conferência das cartas; mudo, sem texto, sem logótipo, sem fecho (exceção registada).

Uso:  python3 -I reel_v4.py <pasta_cache> <saida.mp4> [--chuva VIDEO.mp4]
  --chuva: vídeo de banco livre (Pexels 32661246). Mais curto que 30 s → abranda até 1,25× e repete com fusão de 1 s.
"""
import sys, os, json, subprocess
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_v2 as R

R.DUR = DUR = 30.0
R.N = N = int(round(DUR * R.FPS))
CW, CH, FPS = R.CW, R.CH, R.FPS
R.LARG = 940                                  # com o zoom out inicial (1,08×) fica ≤ 1015 px: nunca corta nos lados
# 7 cartas em 30 s: a 1.ª e a última respiram mais
TB = [0, 4.6, 8.65, 12.7, 16.75, 20.8, 24.8, 30.0]
Z0, Z1 = 1.08, 1.00

def ease(u): return .5 - .5 * np.cos(np.pi * u)
def matriz(c, i, t):
    u = np.clip((t - TB[i]) / (TB[i + 1] - TB[i]), 0, 1)
    u = 1 - (1 - u) ** 2 if i == len(R.CARTAS) - 1 else ease(u) * .85 + u * .15    # a última assenta até parar
    z = c['s'] * (Z0 + (Z1 - Z0) * u)
    H, W = c['im'].shape[:2]
    return np.array([[z, 0, CW / 2 - z * W / 2], [0, z, R.CY - z * H / 2]], np.float64)
R.matriz = matriz

def fundo_video(path):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout)
    k = min(1.25, max(1.0, DUR / dur)); d = dur * k; x = 1.0
    n = 1; tot = d
    while tot < DUR + .5: n += 1; tot += d - x
    base = f'setpts={k:.5f}*PTS,fps={FPS},scale={CW}:{CH}:force_original_aspect_ratio=increase,crop={CW}:{CH},setsar=1'
    fc = ';'.join(f'[0:v]{base}[c{j}]' if j == 0 else f'[{j}:v]{base}[c{j}]' for j in range(n))
    cur, off = 'c0', d - x
    for j in range(1, n):
        fc += f';[{cur}][c{j}]xfade=transition=fade:duration={x}:offset={off:.4f}[x{j}]'; cur = f'x{j}'; off += d - x
    fc += f';[{cur}]eq=saturation=0.45:brightness=-0.06:contrast=0.92,gblur=sigma=2.2[o]'
    cmd = ['ffmpeg', '-loglevel', 'error'] + sum((['-i', path] for _ in range(n)), []) + ['-filter_complex', fc, '-map', '[o]', '-an',
           '-frames:v', str(N), '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-']
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    frio = np.array((1.10, 1.00, 0.88), np.float32); ult = None
    for _ in range(N):
        b = p.stdout.read(CW * CH * 3)
        if len(b) < CW * CH * 3: f = ult
        else: f = np.frombuffer(b, np.uint8).reshape(CH, CW, 3).astype(np.float32) * frio * .62; ult = f
        yield f
    p.stdout.close(); p.wait()

def quadro(cs, n, bg):
    t = n / FPS
    i = max(k for k in range(len(R.CARTAS)) if t >= TB[k])
    rgb, al = R.camada(cs[i], i, t)
    f = bg * (1 - R.sombra(al))[..., None]
    return f * (1 - al[..., None]) + rgb * al[..., None]

def main(cache, saida, chuva=None):
    cs = R.prep(cache)
    json.dump([c['meta'] for c in cs], open(os.path.join(cache, 'cartas_v4.json'), 'w'), indent=1, ensure_ascii=False)
    fundo = fundo_video(chuva) if chuva else R.fundo_sintetico()
    yy, xx = np.mgrid[0:CH, 0:CW].astype(np.float32)
    vig = np.clip(1 - .45 * np.clip(np.hypot((xx - CW / 2) / (CW * .62), (yy - R.CY) / (CH * .58)) - .5, 0, 1) ** 1.3, .5, 1)[..., None]
    tmp = saida + '.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{CW}x{CH}', '-r', str(FPS), '-i', '-',
                          '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
                          '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                          '-frames:v', str(N), '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for n, bg in zip(range(N), fundo):
        p.stdin.write(np.clip(quadro(cs, n, bg * vig) + .5, 0, 255).astype(np.uint8).tobytes())
        if n % 150 == 0: print(f'quadro {n}/{N}', flush=True)
    p.stdin.close(); assert p.wait() == 0
    os.replace(tmp, saida); print('ok', saida)

if __name__ == '__main__':
    a = sys.argv[1:]; ch = None
    if '--chuva' in a: k = a.index('--chuva'); ch = os.path.abspath(a[k + 1]); del a[k:k + 2]
    main(os.path.abspath(a[0]), os.path.abspath(a[1]), ch)
