"""Soma à mistura do process.py (_mix.wav) os sons das telas, só com efeitos sintetizados da série (sfx.py), e regrava trilha_final.wav a −14 LUFS.
A lista está em sons.json: [fala, "expressão" ou fração da fala, desvio em s, efeito, volume]. Uso, na pasta do kit, depois do processamento:  python3 sons.py"""
import json, re, subprocess, wave
import numpy as np, sfx
SR = 44100; D = json.loads(open('data.js').read()[11:-1]); L = D['lines']; M = D.get('m', {})
def em(k, w):
    if not isinstance(w, str): return L[k]['start'] + L[k]['dur'] * w
    s = L[k]['text'].replace('*', ''); i = s.index(w)
    return M.get(f'{k}:{w}', L[k]['start'] + L[k]['dur'] * i / len(s))
w = wave.open('_mix.wav'); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(np.float32).reshape(-1, 2) / 32768
x = x.copy()
# MB-ESP09: tique-taque discreto do começo até a badalada, um a cada 0,5 s
FIM_TT = em(4, 'badalada,') - .1
TT = [[-1, 0, .1 + .5 * i, 'tock' if i % 2 else 'tick', .55] for i in range(99) if .1 + .5 * i < FIM_TT]
for k, p, d, ef, v in TT + json.load(open('sons.json')):
    s = getattr(sfx, ef)(SR); a = int(((0 if k < 0 else em(k, p)) + d) * SR); b = min(len(x), a + len(s)); x[a:b] += (s[:b - a] * v)[:, None]
x /= max(1, np.abs(x).max() * 1.02)
with wave.open('_mix_sons.wav', 'wb') as o: o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x * 32767).astype('<i2').tobytes())
g = 0.0
for _ in range(5):
    cad = f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false,aresample=48000'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', '_mix_sons.wav', '-af', cad + ',ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    i = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
    if abs(i + 14) < 0.1: break
    g += -14 - i
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '_mix_sons.wav', '-af', cad, '-c:a', 'pcm_s16le', 'trilha_final.wav'], check=True)
print(f'trilha_final.wav: {i} LUFS, ganho {g:.2f} dB')
