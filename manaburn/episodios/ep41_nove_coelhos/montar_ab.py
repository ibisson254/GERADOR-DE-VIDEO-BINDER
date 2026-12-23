"""MB-EP41: sons da conta e montagem das duas versões, sem alterar o kit.
1) `sons`: soma à mistura do process.py (_mix.wav) um toque curto por coelho, a subir de tom, e a pancada no 45
   (tempos = "conta" no episode.json) e regrava trilha_final.wav.
2) `montar`: versão A (loop: corta depois de «Faltou um coelho» + silêncio seco, sem fecho) a partir dos quadros do render.
   A versão B sai do juntar_fecho.py da série.
Uso, na pasta do kit, depois do process.py:  python3 montar_ab.py sons ; (render.py) ; python3 montar_ab.py montar SAIDA_A.mp4"""
import sys, json, re, subprocess, wave
import numpy as np
SR = 44100; SILENCIO = 0.40
D = json.loads(open('data.js').read()[11:-1]); L = D['lines']; EP = json.load(open('episode.json')); C = EP['conta']


def ler(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768


def gravar(p, x):
    with wave.open(p, 'wb') as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def toque(k):
    """marimba curta: escala maior a partir de dó5"""
    f = 523.25 * 2 ** ([0, 2, 4, 5, 7, 9, 11, 12, 14][k] / 12); t = np.arange(int(.16 * SR)) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / .045) + .35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / .012)) * np.minimum(1, t / .002) * .15


def pancada():
    t = np.arange(int(.55 * SR)) / SR; f = 48 + 70 * np.exp(-t / .035)
    r = np.random.default_rng(45).standard_normal(len(t)) * np.exp(-t / .02) * .35
    return np.tanh((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16) + r) * 1.5) * .42


def normalizar(ent, sai, dur=None, extra=''):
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
    x = ler('_mix.wav').copy(); l = L[C['fala']]
    for k, d in enumerate(C['degraus'] + [C['nono'], C['total']]):
        s = pancada() if k == 9 else toque(k); a = int((l['start'] + l['dur'] * d) * SR); x[a:a + len(s)] += s[:, None]
    gravar('_mix_conta.wav', x / max(1, np.abs(x).max() * 1.02)); normalizar('_mix_conta.wav', 'trilha_final.wav')
    print(f"45 no ecrã durante {L[C['fala'] + 1]['start'] - l['start'] - l['dur'] * C['total']:.2f} s")
else:
    n = int(np.ceil((L[-1]['start'] + L[-1]['dur'] + SILENCIO) * 30)); assert n / 30 < D['T_SLAM'], 'a pancada entrava na versão A'
    normalizar('_mix_conta.wav', '_a.wav', n / 30)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'frames/%05d.jpg', '-i', '_a.wav', '-frames:v', str(n), '-t', f'{n / 30:.4f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', sys.argv[2]], check=True)
    print(f'versão A: {n} quadros = {n / 30:.2f} s ->', sys.argv[2])
