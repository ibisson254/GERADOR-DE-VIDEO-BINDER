"""EP12: monta voz_montada.wav a partir dos tempos de palavra do ElevenLabs (tomada principal + frase da final).
Escreve voz_tempos e beats.END em dados/episodio.json."""
import json, subprocess, sys, wave
import numpy as np
SR = 48000
pasta = sys.argv[1]
def load(f):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()
M = load(pasta + '/voz.mp3'); P = load(pasta + '/voz_patch_final.mp3'); N = load(pasta + '/voz_patch_monarchs.mp3')
def rms(x, segs): return np.sqrt(np.mean(np.concatenate([x[int(a * SR):int(b * SR)] for a, b in segs]) ** 2))
P *= rms(M, [(0, 10.5), (12.5, 51.3)]) / rms(P, [(0, 2.4)])
N *= rms(M, [(0, 10.5), (12.5, 51.3)]) / rms(N, [(0, 5.12)])
# (fonte, início, fim, legenda, pausa extra ANTES desta legenda)
S = [('M', 0.00, 4.12, '188 JOGADORES. TRÊS GOLGARI NO TOP 8.', 0),
     ('M', 4.24, 6.08, 'E UM IZZET LESSONS CAMPEÃO.', 0),
     ('M', 6.24, 10.52, 'PIONEER SHOWCASE · MTGO. DADOS DO MTGTOP8:', 0),
     ('P', 0.00, 2.40, 'NA FINAL, DERROTOU UM GOLGARI.', 0),
     ('N', 0.00, 5.12, 'EQUIPES MANTÊM O PIONEER EM MOVIMENTO. A MONARCHS E-SPORTS É UMA DELAS.', 0.63),   # v4: o TUBO diz o nome no cartão da Monarchs
     ('M', 12.56, 15.36, 'SÓ 7 CRIATURAS. 18 LESSONS.', 0.6),
     ('M', 15.52, 19.52, 'COM 3 LESSONS NO CEMITÉRIO, A GRAN-GRAN BARATEIA AS MÁGICAS.', 1.3),
     ('M', 19.60, 22.36, 'E O THOR TRANSFORMA O CUSTO DE CADA UMA EM DANO.', 0.1),
     ('M', 22.48, 25.00, 'O GOLGARI RESPONDE COM DESCARTE E REMOÇÃO.', 0.4),
     ('M', 25.12, 28.20, 'MAS FATAL PUSH E ABRUPT DECAY NÃO MATAM O THOR.', 1.4),
     ('M', 28.32, 33.04, 'NO DIA SEGUINTE, A WIZARDS BANIU O BADGERMOLE CUB, DOS DOIS GOLGARI DO TOP 4.', 0.7),
     ('M', 33.12, 37.28, 'E A ACADEMIC DISPUTE, QUE NÃO ESTAVA NAS 75 CARTAS DO CAMPEÃO.', 0.2),
     ('M', 37.36, 42.24, 'LEITURA DO TUBO: A LISTA CAMPEÃ SAI INTEIRA DA MUDANÇA. O GOLGARI, NÃO.', 0.4),
     ('M', 42.32, 47.32, 'AGORA QUE O PIONEER MUDOU: VOCÊ APOSTARIA NO IZZET LESSONS, OU OUTRO ARQUÉTIPO VAI DOMINAR?', 3.0),   # v3: ficha de campeão (resumo) antes da pergunta
     ('M', 47.44, 51.36, 'PROBABILIDADE CALCULADA. HUMANOS, IMPREVISÍVEIS.', 0.5)]
BASE = 0.12; PRE, POS = 0.04, 0.07
out, t, tl = [], 0.0, []
for i, (src, a, b, txt, extra) in enumerate(S):
    x = {'M': M, 'P': P, 'N': N}[src]
    if i: g = BASE + extra; out.append(np.zeros(int(g * SR), np.float32)); t += g
    s = x[int(max(0, a - PRE) * SR):int(min(len(x) / SR, b + POS) * SR)].copy(); n = int(.012 * SR)
    s[:n] *= np.linspace(0, 1, n); s[-n:] *= np.linspace(1, 0, n)
    tl.append([round(t + PRE if a >= PRE else t, 2), round(t + len(s) / SR - POS, 2), txt]); out.append(s); t += len(s) / SR
v = np.concatenate(out); dur = len(v) / SR
w = (v / max(1e-6, np.abs(v).max()) * 0.95 * 32767).astype(np.int16)
with wave.open(pasta + '/voz_montada.wav', 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(w.tobytes())
dj = pasta + '/dados/episodio.json'; D = json.load(open(dj, encoding='utf-8'))
D['frases'] = [s[3] for s in S]; D['voz_tempos'] = tl; D.setdefault('beats', {})['END'] = round(dur + 0.15, 2)
json.dump(D, open(dj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'{dur:.2f} s, END {dur + .15:.2f}')
for j, r in enumerate(tl): print(j, r)
# legendas: frases longas divididas pelo tempo da palavra (tempo no ficheiro de origem)
CORTES = {4: [(2.64, 'EQUIPES MANTÊM O PIONEER EM MOVIMENTO.', 'A MONARCHS E-SPORTS É UMA DELAS.')],
          6: [(17.32, 'COM 3 LESSONS NO CEMITÉRIO,', 'A GRAN-GRAN BARATEIA AS MÁGICAS.')],
          10: [(31.32, 'NO DIA SEGUINTE, A WIZARDS BANIU O BADGERMOLE CUB,', 'DOS 2 GOLGARI DO TOP 4.')],
          11: [(34.44, 'E A ACADEMIC DISPUTE,', 'QUE NÃO ESTAVA NAS 75 CARTAS DO CAMPEÃO.')],
          12: [(41.0, 'LEITURA DO TUBO: A LISTA CAMPEÃ SAI INTEIRA DA MUDANÇA.', 'O GOLGARI, NÃO.')],
          13: [(43.84, 'AGORA QUE O PIONEER MUDOU:', None), (45.68, 'VOCÊ APOSTARIA NO IZZET LESSONS,', 'OU OUTRO ARQUÉTIPO VAI DOMINAR?')]}
leg = []
for i, (a0, b0, txt) in enumerate(tl):
    if i not in CORTES: leg.append([a0, b0, txt]); continue
    src_a = S[i][1]; ini = a0
    for (tc, t1, t2) in CORTES[i]:
        tm = round(a0 + (tc - src_a), 2); leg.append([ini, round(tm - 0.04, 2), t1]); ini = tm; last = t2
    leg.append([ini, b0, last])
D['legendas'] = leg
json.dump(D, open(dj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for r in leg: print('L', r)
