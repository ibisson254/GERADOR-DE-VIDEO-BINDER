"""MB-EP43 v3: sons das quatro mortes e montagem da versão A, sem alterar o kit. Copiado do MB-EP42; muda só a lista de sons.
1) `sons`: soma à mistura do process.py (_mix.wav) a mesma pancada curta e grave em cada carimbo (2013, 2024, 2009, 2009), um toque leve em cada
   linha do obituário, ponto de dano e perda de vida, e regrava trilha_final.wav. Os instantes vêm de DATA.m (processar_vozes_cortes.py)
   e são os mesmos do episode.js.
2) `montar`: versão A (loop: corta depois da última fala + silêncio seco, sem fecho) a partir dos quadros do render.
   A versão B sai do juntar_fecho.py da série.
Uso, na pasta do kit, depois do processamento:  python3 montar_ab.py sons ; (render.py) ; python3 montar_ab.py montar SAIDA_A.mp4"""
import os, sys, json, re, subprocess, wave
import numpy as np
SR = 44100; SILENCIO = 0.34   # 0,34 s: a pancada do fecho começa logo a seguir
D = json.loads(open('data.js').read()[11:-1]); L = D['lines']; M = D['m']
rng = np.random.default_rng(43)


def ler(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768


def gravar(p, x):
    with wave.open(p, 'wb') as o:
        o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def toque(vol, f=190):
    """batida leve e seca: linha do obituário ou ponto de dano"""
    t = np.arange(int(.09 * SR)) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / .022) + rng.standard_normal(len(t)) * np.exp(-t / .006) * .4) * vol


def pancada():
    t = np.arange(int(.55 * SR)) / SR; f = 48 + 70 * np.exp(-t / .035)
    r = rng.standard_normal(len(t)) * np.exp(-t / .02) * .35
    return np.tanh((np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .16) + r) * 1.5) * .42


def normalizar(ent, sai, dur=None):
    """ganho linear até −14 LUFS com limitador (sobreamostrado) abaixo de −1 dBTP"""
    corte = f'atrim=0:{dur:.4f},asetpts=PTS-STARTPTS,afade=t=out:st={dur - .02:.4f}:d=0.02,' if dur else ''
    g = 0.0
    for _ in range(4):
        cad = f'{corte}volume={g:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false,aresample=48000'
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', ent, '-af', cad + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
        i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
        if abs(i + 14) < 0.1: break
        g += -14 - i
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', ent, '-af', cad, '-c:a', 'pcm_s16le', sai], check=True)
    print(f'{sai}: {i} LUFS, ganho {g:.2f} dB')


if sys.argv[1] == 'sons':
    x = ler('_mix.wav').copy()
    def poe(t, s):
        a = int(t * SR); x[a:a + len(s)] += s[:, None]
    morte = pancada()                                                       # o mesmo som, amostra a amostra, nas quatro mortes
    for k in ('treze', 'quatro24', 'nove2', 'nove3'): poe(M[k], morte)
    for j in range(4): poe(M['quatro'] + .10 + j * .17, toque(.20))
    for j in range(4): poe(M['garantir'] + .10 + j * .12, toque(.16, 260))
    for j in range(2): poe(M['bater'] + .02 + j * .14, toque(.16, 260))
    poe(M['sac'], toque(.20, 260)); poe(M['batia'], toque(.24, 260))
    poe(M['vida'], toque(.22, 150))
    gravar('_mix_mortes.wav', x / max(1, np.abs(x).max() * 1.02)); normalizar('_mix_mortes.wav', 'trilha_final.wav')
else:
    assert os.path.exists('cards/starwars_logo.png'), 'falta o logótipo oficial de Star Wars (cards/starwars_logo.png)'
    n = int(np.ceil((L[-1]['start'] + L[-1]['dur'] + SILENCIO) * 30)); assert n / 30 < D['T_SLAM'] - 0.16, 'o clique da pancada entrava na versão A'
    normalizar('_mix_mortes.wav', '_a.wav', n / 30)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', 'frames/%05d.jpg', '-i', '_a.wav', '-frames:v', str(n), '-t', f'{n / 30:.4f}',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
                    '-movflags', '+faststart', sys.argv[2]], check=True)
    print(f'versão A: {n} quadros = {n / 30:.2f} s ->', sys.argv[2])
