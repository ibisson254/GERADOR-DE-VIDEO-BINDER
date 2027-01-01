"""LL-NP5 / LL-NP6 · tutorial do TUBO no app, com as falas que faltavam e a trilha.
Uso: python3 -I tutorial.py colecionador|loja <gravacao.mp4> <voz2.mp3> <saida.mp4> [stills]"""
import sys, os, subprocess, json, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Q, SRC, VOZ, OUT = sys.argv[1:5]; ST = len(sys.argv) > 5
R = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../../../..') + '/'
W, H, FPS, SR = 1080, 1920, 30, 48000
# mapa do tempo: ('v', ini, fim) = gravação como está; ('x', ini, fim, dur) = a mesma tela em vaivém, para caber a fala nova
# falas: (ini na voz nova, fim, entrada depois do início do bloco k)
if Q == 'colecionador':
    MAPA = [('v', 0, 6.65), ('v', 7.15, 10.35), ('x', 10.35, 11.75, 4.25), ('v', 11.75, 12.95), ('x', 12.95, 15.85, 7.75), ('v', 15.85, 39.3)]
    FALAS = [(0, 1.34, 2, .05), (1.40, 2.78, 2, 1.50), (2.90, 4.22, 2, 2.98), (4.30, 12.35, 4, -.15)]
else:
    MAPA = [('v', 1.5, 8.15), ('v', 9.6, 12.9), ('x', 12.9, 15.2, 3.1), ('v', 15.2, 22.4), ('v', 22.4, 46.85)]
    FALAS = [(12.50, 15.68, 2, .05), (15.75, 21.25, 3, .95)]
ini, t = [], 0.0; qt = []
for m in MAPA:
    ini.append(t); d = m[2] - m[1] if m[0] == 'v' else m[3]; n0, n1 = round(t * FPS), round((t + d) * FPS)
    for n in range(n0, n1):
        u = n / FPS - t
        if m[0] == 'v': qt.append(m[1] + u)
        else: p = m[2] - m[1]; z = u % (2 * p); qt.append(m[1] + (z if z < p else 2 * p - z))
    t += d
CORPO = len(qt) / FPS; NO = 116; TOT = CORPO + NO / FPS; print('corpo', round(CORPO, 2), 'total', round(TOT, 2))
pcm = lambda p, ch=1, af=None: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p] + (['-af', af] if af else []) + ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
def rampa(x, s=.012): n = min(int(s * SR), len(x) // 2); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivel(x): h = SR // 50; e = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]); return np.sqrt((e[e > .03] ** 2).mean())
N = int(TOT * SR); voz = np.zeros(N, np.float32); app = pcm(SRC); nova = pcm(VOZ); g = nivel(app) / nivel(nova); print('ganho da voz nova', round(float(g), 2))
for m, a in zip(MAPA, ini):
    if m[0] == 'v': x = rampa(app[int(m[1] * SR):int(m[2] * SR)].copy()); i = int(a * SR); voz[i:i + len(x)] += x
for a, b, k, off in FALAS: x = rampa(nova[int(a * SR):int(b * SR)].copy()) * g; i = int((ini[k] + off) * SR); voz[i:i + len(x)] += x
mus = pcm(R + 'oraculo/musica/tubo_tema_original.mp3', 2, 'loudnorm=I=-16:TP=-2').reshape(-1, 2)[:N]; assert len(mus) == N, 'trilha curta'
h = SR // 100; e = np.array([np.abs(voz[i:i + h]).max() for i in range(0, N, h)]) > .02
k = 35; e = np.convolve(e, np.ones(k), 'same') > 0; e = np.convolve(np.pad(e.astype(float), 12, 'edge'), np.ones(25) / 25, 'valid')[:len(e)]
duck = np.interp(np.arange(N), np.arange(len(e)) * h, e); mus = mus * (.62 * 10 ** (-20 * duck / 20))[:, None].astype(np.float32); f = int(.6 * SR); mus[-f:] *= np.linspace(1, 0, f)[:, None]
mix = mus + voz[:, None] * 1.1
# ---------- imagem: tela do app num aparelho, sem barra de gravação nem barra do sistema, acima da legenda do Instagram
CX, CY, CW, CH = 14, 100, 1052, 2100; PW, Y0 = 800, 84; PH = round(PW * CH / CW); X0 = (W - PW) // 2
bg = Image.new('RGB', (W, H), (4, 8, 14)); gl = Image.new('L', (W, H), 0); ImageDraw.Draw(gl).ellipse((40, 300, 1040, 1500), fill=70); bg.paste(Image.new('RGB', (W, H), (16, 150, 95)), (0, 0), gl.filter(ImageFilter.GaussianBlur(170)))
def rr(w, h, r): m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 2 * w - 1, 2 * h - 1), 2 * r, fill=255); return m.resize((w, h), Image.LANCZOS)
B = 10; bg.paste((44, 54, 66), (X0 - B, Y0 - B), rr(PW + 2 * B, PH + 2 * B, 66)); bg.paste((8, 12, 18), (X0 - B + 3, Y0 - B + 3), rr(PW + 2 * B - 6, PH + 2 * B - 6, 63)); MASK = rr(PW, PH, 56)
T = tempfile.mkdtemp(); subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-vf', f'fps={FPS},crop={CW}:{CH}:{CX}:{CY},scale={PW}:{PH}:flags=lanczos', '-q:v', '2', T + '/%05d.jpg'], check=True); NF = len(os.listdir(T))
subprocess.run(['ffmpeg', '-v', 'error', '-i', R + 'comum/outro/outro_binder_916.mp4', '-q:v', '2', T + '/o%03d.jpg'], check=True)
def frame(n):
    if n >= len(qt): return Image.open(f'{T}/o{min(NO, n - len(qt) + 1):03d}.jpg').convert('RGB')
    im = bg.copy(); im.paste(Image.open(f'{T}/{min(NF, max(1, round(qt[n] * FPS) + 1)):05d}.jpg'), (X0, Y0), MASK); return im
NT = len(qt) + NO
if ST:
    m = Image.new('RGB', (10 * 200, 3 * 356))
    for i in range(30): m.paste(frame(int(i * NT / 30)).resize((197, 350), Image.LANCZOS), (i % 10 * 200, i // 10 * 356))
    m.save(OUT + '.jpg', quality=90)
wv = T + '/mix.wav'; subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', wv], input=mix.astype(np.float32).tobytes(), check=True)
L = subprocess.run(['ffmpeg', '-hide_banner', '-i', wv, '-af', 'loudnorm=I=-14:TP=-2:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(L[L.rindex('{'):])
af = f"volume={-14 - float(j['input_i']):.2f}dB,alimiter=limit=0.76:level=false"
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wv, '-af', af, '-ar', '48000', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-t', f'{NT / FPS:.3f}', OUT], stdin=subprocess.PIPE)
for n in range(NT): p.stdin.write(frame(n).tobytes())
p.stdin.close(); sys.exit(p.wait())
