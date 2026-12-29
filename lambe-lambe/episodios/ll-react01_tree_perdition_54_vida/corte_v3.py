"""LL-REACT01 v3 · tira «Fala aí, galera.» e abre em «Quarenta de vida» (pedido do fundador, 29/12/2026).
Corta o mesmo número de quadros na voz, nos efeitos e na imagem; repõe a batida do quadro 0. Uso: corte_v3.py <quadros>"""
import json, sys, wave
import numpy as np
sys.path.insert(0, '/home/user/gerador-de-video-binder/manaburn'); import sfx
SR = 48000; Q = int(sys.argv[1]); I = Q * SR // 30
def ler(p):
    w = wave.open(p); return np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, w.getnchannels()).astype(np.float32) / 32768
def wav(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()); w.close()
r = np.linspace(0, 1, int(.008 * SR))[:, None]
for n in ('v1', 'mix'):
    x = ler(f'/tmp/w/{n}.wav')[I:].copy(); x[:len(r)] *= r
    if n == 'mix':
        s = sfx.thump(SR).astype(np.float32) * .5; x[:len(s)] += s[:, None]
    wav(f'/tmp/w/v3/{n}.wav', x)
t = json.load(open('/tmp/w/t.json')); t = {'N': t['N'] - Q, 'D': (t['N'] - Q) / 30, 'w': [[a, round(b - Q / 30, 3)] for a, b in t['w'][3:]]}
json.dump(t, open('/tmp/w/v3/t.json', 'w'), ensure_ascii=False); print(t['N'], t['D'], t['w'][:3])
