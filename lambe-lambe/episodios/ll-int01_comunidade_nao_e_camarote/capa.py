"""LL-INT01 · capa do Reel (1080×1920) a partir do quadro do rasgo do vídeo final + faixa «Comunidade não é camarote».
Tudo o que importa fica no recorte 3:4 da grelha do perfil (y 240–1680). Gera também a prévia da grelha.
Uso: python3 -I capa.py <video_final.mp4> <pasta_saida> [segundo do quadro]"""
import sys, os, subprocess
import cv2, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '../../kit_video')))
import motor_video as V
from motor_video import T, caixa, peca_folha, PRETO

VID, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); os.makedirs(OUT, exist_ok=True)
T_QUADRO = float(sys.argv[3]) if len(sys.argv) > 3 else 13.0          # quadro do rasgo aberto (v1: 13,0 s; v2 de 12 s: 2,95 s)

f = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(T_QUADRO), '-i', VID, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'],
                   capture_output=True, check=True).stdout
base = np.frombuffer(f, np.uint8).reshape(1920, 1080, 3).astype(np.float32).copy()

t1 = caixa(960, 300, T('Comunidade<br>não é <span class="k">camarote.</span>', 90, '#fff', w=960, extra='white-space:nowrap;'))
V.render_textos()
faixa = V.Peca(peca_folha(1000, 330, 'preto', 90, -1.5, t1, claro=True), 540, 1430, 0, modo='fixa')
out = V.desenha(base, faixa, faixa.estado(1), inplace=True)
capa = np.clip(out, 0, 255).astype(np.uint8)
cv2.imwrite(os.path.join(OUT, 'LL-INT01_CAPA.png'), capa)
g = capa[240:1680]                                     # 1080×1440 = 3:4 da grelha
cv2.imwrite(os.path.join(OUT, 'LL-INT01_CAPA_grelha.png'), cv2.resize(g, (540, 720), interpolation=cv2.INTER_AREA))
print('ok', OUT)
