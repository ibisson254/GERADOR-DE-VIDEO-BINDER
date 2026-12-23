"""MB-EP42: sons dos riscos e montagem das duas versões, sem alterar o kit.
1) `sons`: soma à mistura do process.py (_mix.wav) o risco de caneta em cada promessa ("riscos" no episode.json), os 28 riscos rápidos do
   calendário e a pancada no 29 ("calendario"), e regrava trilha_final.wav.
2) `montar`: versão A (loop: corta depois da última fala + silêncio seco, sem fecho) a partir dos quadros do render.
   A versão B sai do juntar_fecho.py da série.
Uso, na pasta do kit, depois do process.py:  python3 montar_ab.py sons ; (render.py) ; python3 montar_ab.py montar SAIDA_A.mp4"""
import sys, json, re, subprocess, wave
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; SILENCIO = 0.40
D = json.loads(open('data.js').read()[11:-1]); L = D['lines']; EP = json.load(open('episode.json')); C = EP['calendario']
rng = np.random.default_rng(29)


def ler(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768


def gravar(p, x):
    with wave.open(p, 'wb') as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def risco(dur, vol):
    """caneta no papel: atrito em banda média, com o arranque seco da ponta"""
    n = int(dur * SR); t = np.arange(n) / SR
    x = rng.standard_normal(n) * (.75 + .25 * np.sin(2 * np.pi * 61 * t))
    y = sosfilt(butter(2, [1500, 5200], 'band', fs=SR, output='sos'), x) * np.minimum(1, t / .006) * np.minimum(1, (dur - t) / (dur * .35))
    return (y + sosfilt(butter(2, [250, 1100], 'band', fs=SR, output='sos'), x) * np.exp(-t / .012) * .8) * vol


def pancada():
    t = np.arange(int(.55 * SR)) / SR; f = 48 + 70 * np.exp(-t / .035)
    r = rng.standard_normal(len(t)) * np.exp(-t / .02) * .35
    return np.tanh((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16) + r) * 1.5) * .42


def normalizar(ent, sai, dur=None):
    """ganho linear até −14 LUFS com limitador (sobreamostrado) abaixo de −1 dBTP"""
    corte = f'atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,afade=t=out:st={dur - .02:.4f}:d=0.02,' if dur else ''
    g = 0.0
    for _ in range(4):
        cad = f'{corte}volume={g:.2f}dB,aresample=192000,alimiter=limit=0.78:attack=2:release=60:level=false,aresample=48000'
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', ent, '-af', cad + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
        if abs(i + 14) < 0.1: break
        g += -14 - i
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ent, '-af', cad, '-c:a', 'pcm_s16le', sai], check=True)
    print(f'{sai}: {i} LUFS, ganho {g:.2f} dB')


if sys.argv[1] == 'sons':
    x = ler('_mix.wav').copy()
    def poe(fala, frac, s):
        a = int((L[fala]['start'] + L[fala]['dur'] * frac) * SR); x[a:a + len(s)] += s[:, None]
    for f, d in EP['riscos']: poe(f, d, risco(.24, .55))
    for k in range(28): poe(C['fala'], C['de'] + (C['ate'] - C['de']) * k / 27, risco(.05, .28))
    poe(C['fala'], C['circulo'], pancada())
    gravar('_mix_riscos.wav', x / max(1, np.abs(x).max() * 1.02)); normalizar('_mix_riscos.wav', 'trilha_final.wav')
else:
    n = int(np.ceil((L[-1]['start'] + L[-1]['dur'] + SILENCIO) * 30)); assert n / 30 < D['T_SLAM'] - 0.16, 'o clique da pancada entrava na versão A'
    normalizar('_mix_riscos.wav', '_a.wav', n / 30)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'frames/%05d.jpg', '-i', '_a.wav', '-frames:v', str(n), '-t', f'{n / 30:.4f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', sys.argv[2]], check=True)
    print(f'versão A: {n} quadros = {n / 30:.2f} s ->', sys.argv[2])
