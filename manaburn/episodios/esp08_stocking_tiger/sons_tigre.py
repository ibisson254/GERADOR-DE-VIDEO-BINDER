"""MB-ESP08: soma à mistura do process.py (_mix.wav) os sons das telas cheias, só com efeitos da biblioteca da série (sfx.py), e regrava trilha_final.wav.
Instantes: a mesma conta do episode.js (DATA.m se houver tempos por palavra; senão a posição da palavra no texto).
Uso, na pasta do kit, depois do processamento:  python3 sons_tigre.py"""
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
poe(.03, sfx.thump(SR), 1.3); poe(em(0, 'booster'), sfx.pop(SR), 1.3); poe(em(0, 'E eu'), sfx.click(SR)); poe(em(0, 'meia'), sfx.thump(SR), .7)
poe(em(1, 'Esse tigre'), sfx.marker(SR), .8); poe(em(1, 'uma meia'), sfx.pop(SR))
poe(em(3, 'E ele'), sfx.click(SR), 1.4); poe(em(3, 'E ele') + .03, sfx.thump(SR), .8)          # lacrado
poe(em(5, 'Tem que'), sfx.marker(SR), .8); poe(em(6, 'No golem'), sfx.flick(SR), 1.2); poe(em(6, 'No golem') + .17, sfx.thump(SR), 1.4)
poe(em(7, 'Golem'), sfx.thump(SR), .7); poe(em(7, 'Tem que'), sfx.marker(SR), .8)
poe(em(9, 'desembrulha') + .08, sfx.shuffle(SR, .45), 1.1); poe(em(9, 'desembrulha') + .1, sfx.marker(SR, .4), 1.2); poe(em(9, 'e põe'), sfx.flick(SR), 1.3); poe(em(9, 'e põe') + .3, sfx.pop(SR))
for k, v in (('Beto', .8), ('Lu,', .8)): poe(em(10, k), sfx.click(SR), v)
poe(em(10, 'A minha'), sfx.pop(SR), 1.4); poe(em(10, 'A minha') + .02, sfx.thump(SR), .9)
poe(em(12, 'A:'), sfx.pop(SR), .8); poe(em(12, 'B:'), sfx.pop(SR), .8)
import cta_final as cta                                               # chamada final: um som por botão
for k, t in enumerate(cta.ENTRA): poe(D['T_SLAM'] + .52 + cta.CORTE + t, sfx.pop(SR), .55 + .15 * k)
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
