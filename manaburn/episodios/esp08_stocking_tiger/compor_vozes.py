"""MB-ESP08 v3: versão curta. Monta as duas faixas com as vozes da v1 (burn.mp3, mana.mp3), só com as partes que ficam, e a fala final nova do Burn (burn2.mp3).
Escreve burn_v3.wav, mana_v3.wav, palavras.json (tempos por palavra na faixa nova) e cortes_falas.json (lidos pelo processar_vozes.py).
Uso, na pasta do kit:  python3 compor_vozes.py"""
import json, subprocess, wave
import numpy as np
SR = 44100; V = json.load(open('palavras_v1.json')); B, M, B2 = 'burn.mp3', 'mana.mp3', 'burn2.mp3'
N = [['Segue,', .16], ['salva,', .8], ['compartilha', 1.4], ['e', 2.16], ['baixa', 2.4], ['o', 2.8], ['BINDER!', 2.92], ['Senão', 3.96], ['eu', 4.24], ['ataco', 4.48], ['a', 4.8], ['SUA', 4.88], ['vó!', 5.28]]
def load(f):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, '<i2').astype(np.float32) / 32768
# por fala: [(faixa, início, fim, palavras com tempo)]; inícios e fins nos silêncios medidos (ffmpeg silencedetect, −38 dB)
b, m = V['B'], V['M']
FALAS = {
    'B': [[(B, .09, 3.54, b[0]), (B, 6.60, 7.74, b[1][4:])], [(B, 9.25, 10.46, b[2][2:])], [(B, 11.20, 14.27, b[3])], [(B, 15.04, 18.74, b[4])],
          [(B, 19.43, 20.61, b[5][:4]), (B, 20.98, 22.23, b[5][4:6]), (B, 23.75, 24.56, b[5][8:])], [(B, 25.01, 30.36, b[6])], [(B2, .06, 3.45, N[:7])], [(B2, 3.64, 5.70, N[7:])]],
    'M': [[(M, 5.43, 6.62, m[1][1:])], [(M, 7.72, 10.68, m[2])], [(M, 11.45, 13.68, m[3])], [(M, 14.46, 16.93, m[4])], [(M, 17.54, 19.71, m[5])], [(M, 20.44, 20.95, m[6])]],
}
SRC = {f: load(f) for f in (B, M, B2)}; pal, cor = {}, {}
for q, falas in FALAS.items():
    y = [np.zeros(int(.3 * SR), np.float32)]; n = len(y[0]); pal[q], cor[q] = [], []
    for partes in falas:
        a0 = n / SR; ws = []
        for j, (f, a, z, w) in enumerate(partes):
            if j: y.append(np.zeros(int(.10 * SR), np.float32)); n += len(y[-1])
            i0 = max(0, int((a - .02) * SR)); s = SRC[f][i0:int((z + .04) * SR)].copy(); k = int(.01 * SR)
            s[:k] *= np.linspace(0, 1, k); s[-k:] *= np.linspace(1, 0, k)
            ws += [[p, round(n / SR + x - i0 / SR, 3)] for p, x in w]; y.append(s); n += len(s)
        pal[q].append(ws); cor[q].append((round(a0, 3), round(n / SR, 3))); y.append(np.zeros(int(.5 * SR), np.float32)); n += len(y[-1])
    with wave.open('burn_v3.wav' if q == 'B' else 'mana_v3.wav', 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(np.concatenate(y), -1, 1) * 32767).astype('<i2').tobytes())
json.dump(pal, open('palavras.json', 'w'), ensure_ascii=False); json.dump(cor, open('cortes_falas.json', 'w')); print(cor)
