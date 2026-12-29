"""LL-REACT01 v2 · põe a trilha do Mana & Burn (manaburn/musica.mp3) por baixo da mistura da v1.
Um só trecho contínuo, alinhado para a pancada final da faixa (126,30 s) cair no fim da última palavra.
Regra da casa: >= 20 dB abaixo da voz na fala. Uso: musica.py <musica.mp3> <saida.wav> [pasta com mix.wav e v1.wav]"""
import re, subprocess, sys, wave
import numpy as np
MUS, OUT = sys.argv[1:3]; WK = sys.argv[3] if len(sys.argv) > 3 else '/tmp/w'
SR = 48000; ABAIXO = 20.8; GOLPE = 126.30
db = lambda x: 10 ** (x / 20)
def ler(p, *a, af='anull'):
    r = subprocess.run(['ffmpeg', '-v', 'error', *a, '-i', p, '-af', af, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], check=True, capture_output=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
def wav(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
mix = ler(f'{WK}/mix.wav'); voz = ler(f'{WK}/v1.wav'); N = len(mix); voz = np.pad(voz, ((0, max(0, N - len(voz))), (0, 0)))[:N]
k = np.ones(int(.25 * SR)) / int(.25 * SR)
env = np.convolve(np.abs(voz[:, 0]), k, 'same')
fala = env > .008; fim = np.nonzero(np.abs(voz[:, 0]) > .02)[0][-1] / SR
# abre espaço para a voz: menos 1,5–3,5 kHz e sem agudos de pratos
mus = ler(MUS, '-ss', f'{GOLPE - fim:.3f}', '-t', f'{N / SR + 1:.3f}', af='equalizer=f=2300:t=q:w=0.8:g=-5,lowpass=f=6500')[:N]
rms = lambda x: np.sqrt(np.mean(x[fala] ** 2))
mus *= rms(voz) / rms(mus) * db(-ABAIXO)
t = np.arange(N) / SR
g = np.clip(t / .4, 0, 1) * np.interp(t, [fim - .05, fim + .02], [1, db(7)]) * np.clip((N / SR - t) / .45, 0, 1)
mus *= g[:, None].astype(np.float32)
wav(f'{WK}/mus.wav', mus); wav(f'{WK}/mix2.wav', mix + mus)
G = 0
for _ in range(6):
    af = f'volume={G:.2f}dB,aresample=192000,alimiter=limit=0.74:attack=2:release=60:level=false,aresample=48000'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f'{WK}/mix2.wav', '-af', af + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    if abs(i + 14) < .1: break
    G += -14 - i
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{WK}/mix2.wav', '-af', af, OUT], check=True)
j = SR // 2; d = [20 * np.log10(np.sqrt((voz[a:a + j] ** 2).mean() / (mus[a:a + j] ** 2).mean())) for a in range(0, N - j, j) if fala[a:a + j].all()]
print(f'fim da voz {fim:.2f}; voz-musica {20 * np.log10(rms(voz) / rms(mus)):.1f} dB; janelas 0,5 s min {min(d):.1f} mediana {np.median(d):.1f}; {i} LUFS; inicio na faixa {GOLPE - fim:.2f}')
