"""LL-R04 · «Pause e descubra seu próximo comandante» (Reel 9:16), no formato do vídeo enviado pelo fundador a 17/12/2026:
fundo claro, título fixo, uma carta grande no mesmo sítio, troca a cada 3 quadros, sem transição (toda pausa cai numa carta limpa).
Uso: python3 -I reel.py <saida.mp4>   · zero créditos; música escolhida no Instagram."""
import sys, os, json, random, subprocess, asyncio
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../../..'))
sys.path.insert(0, os.path.join(RAIZ, 'lambe-lambe/kit_video'))
import cv2, numpy as np, motor_video as V
SAIDA = os.path.abspath(sys.argv[1]); W, H, FPS, PASSO, TROCAS = 1080, 1920, 30, 3, 126   # 12,6 s
LARG, TOPO = 860, 410
CRED = json.load(open(os.path.join(AQUI, 'cartas/creditos.json')))
assert all(c['commander'] == 'legal' and 'Legendary' in c['tipo'] for c in CRED)
i_t = V.html_camada('<div style="position:absolute;left:0;top:215px;width:1080px;text-align:center;font-family:Geist;font-weight:800;font-size:82px;line-height:1.06;'
                    'color:#fff;-webkit-text-stroke:14px #050A10;paint-order:stroke fill;letter-spacing:-1px">Pause e descubra seu<br>próximo comandante</div>', W, H)
V.render_textos(); tx = V._TX[i_t].astype(np.float32)
fundo = np.full((H, W, 3), (246, 247, 247), np.float32)
def sobre(b, im, x, y):
    a = im[..., 3:] / 255.; h, w = im.shape[:2]; b = b.copy(); b[y:y + h, x:x + w] = b[y:y + h, x:x + w] * (1 - a) + im[..., :3] * a; return b
fundo = sobre(fundo, tx, 0, 0); q = []
for c in CRED:
    im = cv2.imread(os.path.join(AQUI, 'cartas', c['ficheiro']), cv2.IMREAD_UNCHANGED)
    im = cv2.resize(im, (LARG, round(im.shape[0] * LARG / im.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32)
    q.append(np.clip(sobre(fundo, im, (W - LARG) // 2, TOPO), 0, 255).astype(np.uint8))
lum = [float(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY).mean()) for x in q]
rng = random.Random(17); seq = [next(i for i, c in enumerate(CRED) if c['nome'] == 'Edgar Markov')]; uso = [0] * len(q); uso[seq[0]] = 1
while len(seq) < TROCAS:                                    # usos iguais, sem repetir em 8 trocas, saltos de brilho pequenos
    k = min((i for i in range(len(q)) if i not in seq[-8:]), key=lambda i: uso[i] * 30 + abs(lum[i] - lum[seq[-1]]) + rng.random() * 25)
    seq.append(k); uso[k] += 1
print('usos', uso, 'salto médio de brilho', round(float(np.mean(np.abs(np.diff([lum[i] for i in seq])))), 1), '/255')
tmp = SAIDA + '.v.mp4'
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V.FECHO, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
    '-filter_complex', '[0:v]setsar=1[a];[1:v]scale=1080:1920,setsar=1,fps=30[b];[a][b]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a', '-shortest', '-c:v', 'libx264', '-preset', 'medium',
    '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', SAIDA], stdin=subprocess.PIPE)
for i in seq:
    for _ in range(PASSO): ff.stdin.write(q[i].tobytes())
ff.stdin.close(); assert ff.wait() == 0
cv2.imwrite(SAIDA.replace('.mp4', '_capa.jpg'), q[seq[0]], [cv2.IMWRITE_JPEG_QUALITY, 95])
