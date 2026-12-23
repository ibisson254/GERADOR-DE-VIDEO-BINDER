"""MB-EP44: soma à mistura do process.py (_mix.wav) os sons das telas cheias, só com efeitos da biblioteca da série (sfx.py), e regrava trilha_final.wav.
Instantes: a mesma conta do episode.js (DATA.m se houver tempos por palavra; senão a posição da palavra no texto).
Uso, na pasta do kit, depois do processamento:  python3 sons_bengala.py"""
import json, re, subprocess, wave
import numpy as np, sfx
SR = 44100; D = json.loads(open('data.js').read()[11:-1]); L = D['lines']; M = D.get('m', {})
def em(k, w):
    s = L[k]['text'].replace('*', ''); i = s.index(w)
    return M.get(f'{k}:{w}', L[k]['start'] + L[k]['dur'] * i / len(s))
w = wave.open('_mix.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768
x = x.copy()
def poe(t, s, v=1.0):
    a = int(t * SR); b = min(len(x), a + len(s)); x[a:b] += (s[:b - a] * v)[:, None]
T0 = L[0]['start'] + L[0]['dur'] * .2
poe(T0, sfx.thump(SR), 1.2); poe(T0 + .02, sfx.shuffle(SR, .55), .8)           # as vinte saem juntas
poe(em(0, 'cria'), sfx.pop(SR), 1.3)                                          # uma Comida
for k, p in ((1, 'Uma ou'), (3, 'com selo'), (7, 'uma Comida'), (11, 'O texto')): poe(em(k, p), sfx.marker(SR), .8)
poe(em(1, 'uma única'), sfx.pop(SR)); poe(em(3, 'Não é'), sfx.thump(SR)); poe(em(3, 'nem Comm'), sfx.thump(SR), .8)
poe(em(5, 'Na mesa'), sfx.pop(SR), .8)
for j in range(3): poe(em(7, 'comendo-a') + .22 * j, sfx.click(SR), 1.1); poe(em(7, 'comendo-a') + .22 * j, sfx.flick(SR), .9)   # três dentadas
poe(em(7, 'exila') + .2, sfx.flick(SR), 1.3); poe(em(7, 'exila') + .62, sfx.pop(SR), .8)
poe(em(9, 'Exilou'), sfx.thump(SR)); poe(em(11, 'não dispara'), sfx.thump(SR))
poe(em(12, 'A:'), sfx.pop(SR), .8); poe(em(12, 'B:'), sfx.pop(SR), .8)
x /= max(1, np.abs(x).max() * 1.02)
with wave.open('_mix_sons.wav', 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype('<i2').tobytes())
g = 0.0
for _ in range(4):
    cad = f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false,aresample=48000'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', '_mix_sons.wav', '-af', cad + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    if abs(i + 14) < 0.1: break
    g += -14 - i
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '_mix_sons.wav', '-af', cad, '-c:a', 'pcm_s16le', 'trilha_final.wav'], check=True)
print(f'trilha_final.wav: {i} LUFS, ganho {g:.2f} dB')
