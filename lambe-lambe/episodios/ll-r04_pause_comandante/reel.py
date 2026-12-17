"""LL-R04 · «Pause e descubra seu próximo comandante» (Reel 9:16), no formato do vídeo enviado pelo fundador a 17/12/2026:
fundo claro, título fixo, uma carta grande no mesmo sítio, troca a cada 2 quadros (15 por segundo), sem transição: toda pausa cai
numa carta limpa. Sem fecho, em loop infinito (pedido do fundador, 17/12/2026 17:04): o fim emenda no começo como mais uma troca.
Uso: python3 -I reel.py <saida.mp4>   · zero créditos; música escolhida no Instagram."""
import sys, os, json, random, subprocess, asyncio
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.normpath(os.path.join(AQUI, '../../..'))
sys.path.insert(0, os.path.join(RAIZ, 'lambe-lambe/kit_video'))
import cv2, numpy as np, motor_video as V
SAIDA = os.path.abspath(sys.argv[1]); W, H, FPS, PASSO, VOLTAS = 1080, 1920, 30, 2, 10   # 12 s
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
N, GAP, rng = len(q), 8, random.Random(17); ini = next(i for i, c in enumerate(CRED) if c['nome'] == 'Edgar Markov')
def tenta():                                                # cada volta passa todas as cartas; nenhuma volta antes de GAP trocas, também na emenda
    seq = [ini]
    for v in range(VOLTAS):
        resto = set(range(N)) - ({ini} if v == 0 else set())
        while resto:
            falta = N * VOLTAS - len(seq); proib = set(seq[-GAP:]) | set(seq[:max(0, GAP - falta + 1)])
            c = [i for i in resto if i not in proib]
            if not c: return None
            k = min(c, key=lambda i: abs(lum[i] - lum[seq[-1]]) + rng.random() * 12); seq.append(k); resto.discard(k)
    return seq
seq = next(x for x in (tenta() for _ in range(5000)) if x); L = len(seq)
assert all(seq[j] != seq[(j + d) % L] for j in range(L) for d in range(1, GAP + 1))
print(N, 'cartas ·', L, 'trocas ·', L * PASSO / FPS, 's · salto médio de brilho', round(float(np.mean([abs(lum[seq[j]] - lum[seq[j - 1]]) for j in range(L)])), 1), '/255')
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-an', '-c:v', 'libx264',
    '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', SAIDA], stdin=subprocess.PIPE)
for i in seq:
    for _ in range(PASSO): ff.stdin.write(q[i].tobytes())
ff.stdin.close(); assert ff.wait() == 0
cv2.imwrite(SAIDA.replace('.mp4', '_capa.jpg'), q[seq[0]], [cv2.IMWRITE_JPEG_QUALITY, 95])
