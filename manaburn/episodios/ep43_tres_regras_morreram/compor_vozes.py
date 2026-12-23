"""MB-EP43 v2: monta as duas faixas da versão de quatro regras com as vozes da v1 (burn.mp3, mana.mp3) e as duas falas novas (burn2.mp3, mana2.mp3).
As falas do Mana que ficaram seguidas (sem a resposta do Burn no meio) juntam-se numa só, com 0,18 s entre as partes.
Escreve burn_v2.wav, mana_v2.wav, palavras.json (tempos por palavra na faixa nova) e cortes_falas.json (lido pelo processar_vozes_cortes.py).
Uso, na pasta do kit:  python3 compor_vozes.py"""
import json, subprocess, wave
import numpy as np
SR = 44100; V1 = json.load(open('palavras_v1.json')); V2 = json.load(open('palavras_novas.json'))


def load(caminho):
    """a faixa em mono a 44,1 kHz, como no cortes.py do kit"""
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', caminho, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, '<i2').astype(np.float32) / 32768


B, M = 'burn.mp3', 'mana.mp3'; B2, M2 = 'burn2.mp3', 'mana2.mp3'
# por fala: [(faixa, início, fim, palavras com tempo)]; inícios e fins medidos (ffmpeg silencedetect, −38 dB)
FALAS = {
    'B': [[(B, 0.10, 4.197, V1['B'][0])], [(B, 4.84, 5.732, V1['B'][1])], [(B, 8.211, 10.225, V1['B'][3])], [(B, 12.86, 13.562, V1['B'][5])],
          [(B2, 0.12, 2.50, V2['B'][0])], [(B, 14.25, 16.88, V1['B'][6])]],
    'M': [[(M2, 0.12, 2.54, V2['M'][0])], [(M, 4.93, 9.394, V1['M'][1]), (M, 10.70, 14.09, V1['M'][2])], [(M, 14.943, 21.907, V1['M'][3]), (M, 22.735, 26.579, V1['M'][4])],
          [(M2, 4.06, 10.62, V2['M'][1])], [(M, 27.366, 32.40, V1['M'][5])], [(M, 33.073, 35.25, V1['M'][6])]],
}
SRC = {f: load(f) for f in (B, M, B2, M2)}
pal, cor = {}, {}
for q, falas in FALAS.items():
    y = [np.zeros(int(.3 * SR), np.float32)]; t = .3; pal[q], cor[q] = [], []
    for partes in falas:
        a0 = t; ws = []
        for j, (f, a, b, w) in enumerate(partes):
            if j: y.append(np.zeros(int(.18 * SR), np.float32)); t += int(.18 * SR) / SR
            i0 = int((a - .04) * SR); s = SRC[f][i0:int((b + .06) * SR)].copy(); k = int(.01 * SR)
            s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k)
            ws += [[p, round(t + x - i0 / SR, 3)] for p, x in w]; y.append(s); t += len(s) / SR
        pal[q].append(ws); cor[q].append((round(a0, 3), round(t, 3))); y.append(np.zeros(int(.5 * SR), np.float32)); t += int(.5 * SR) / SR
    y = np.concatenate(y)
    with wave.open('burn_v2.wav' if q == 'B' else 'mana_v2.wav', 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(y, -1, 1) * 32767).astype('<i2').tobytes())
json.dump(pal, open('palavras.json', 'w'), ensure_ascii=False); json.dump(cor, open('cortes_falas.json', 'w'))
print(cor)
