"""MB-ESP07 · mistura: vozes + trilha de cada série nas suas cenas + efeitos sintetizados (ficha, bip, glitch)."""
import json, subprocess, sys, numpy as np, pathlib
sys.argv = ['render.py', 'none']
D = pathlib.Path(__file__).parent
import importlib.util
spec = importlib.util.spec_from_file_location('r', D / 'render.py'); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
SR = 48000; TOT = R.TOTAL
FECHO = 3.87; TOTF = TOT + FECHO   # v2 (item 1): a trilha continua por baixo do fecho do scanner
N = int(TOTF * SR) + SR
def load(f, sr=SR, ch=1):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-f', 's16le', '-ac', str(ch), '-ar', str(sr), '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768
voz = np.zeros(N, np.float32)
for l in R.LIN:
    x = load(l['arq']); a = int(l['t0'] * SR); voz[a:a + len(x)] += x[:N - a]
# atividade de voz (para o ducking)
win = int(0.05 * SR); act = np.convolve(np.abs(voz) > 0.02, np.ones(win) / win, 'same') > 0.05
act = np.convolve(act.astype(np.float32), np.ones(int(0.25 * SR)) / int(0.25 * SR), 'same')
duck = 10 ** ((-24 * np.clip(act * 3, 0, 1) - 14 * (1 - np.clip(act * 3, 0, 1))) / 20)   # −24 dB com voz, −14 dB nas pausas (rel. à voz)
mb = load(R.REPO / 'manaburn/musica.mp3'); tb = load(R.REPO / 'oraculo/musica/tubo_tema.mp3')
def rms(x): return float(np.sqrt(np.mean(x ** 2)) + 1e-9)
vr = rms(voz[np.abs(voz) > 0.02]); mb *= vr / rms(mb); tb *= vr / rms(tb)
mus = np.zeros(N, np.float32)
mbl = np.tile(mb, int(N / len(mb)) + 1)[:N]
tubo_mask = np.zeros(N, np.float32)
for a, b in ((R.T_MAPA0, R.T_TUBO1),):
    ia, ib = int(a * SR), int(b * SR); tubo_mask[ia:ib] = 1
    seg = np.tile(tb, int((ib - ia) / len(tb)) + 2)[:ib - ia + SR]
    tbl = np.zeros(N, np.float32); tbl[ia:ia + len(seg)] = seg[:N - ia]
    mus += 0  # placeholder
    if 'TBL' not in globals(): TBL = np.zeros(N, np.float32)
    TBL[ia:ib] = seg[:ib - ia]
k = int(0.3 * SR); tm = np.convolve(tubo_mask, np.ones(k) / k, 'same')
mus = mbl * (1 - tm) + TBL * tm
mus *= duck
# depois das falas: música um pouco mais presente na pergunta, com fade final
# v2 (item 1): o nível da pergunta final mantém-se no fecho; fade linear só nos últimos 0,8 s
nf = int(TOTF * SR); fa = int((TOTF - 0.8) * SR); mus[fa:nf] *= np.linspace(1, 0, nf - fa); mus[nf:] = 0
# efeitos
fx = np.zeros(N, np.float32)
def put(x, t, g=1.0):
    a = int(t * SR); fx[a:a + len(x)] += g * x[:N - a]
def tom(f, d, g=0.3, dec=8):
    t = np.arange(int(d * SR)) / SR; return g * np.sin(2 * np.pi * f * t) * np.exp(-dec * t)
def ficha():
    return np.concatenate([tom(1318, 0.09, 0.35, 20), tom(1976, 0.35, 0.35, 9)])
def bip(): return tom(1760, 0.08, 0.18, 30)
def glitch(d=0.35):
    n = np.random.default_rng(3).standard_normal(int(d * SR)).astype(np.float32) * 0.12
    return n * (np.sin(np.arange(len(n)) / SR * 2 * np.pi * 37) > 0)
put(bip(), 0.05); put(bip(), 0.35)
for w in ('brasil', 'rio', 'nova', 'centro'): put(bip(), R.wt(3, w))
put(tom(880, 0.5, 0.25, 4), R.wt(3, 'iguaçu', 1)); put(bip(), R.wt(3, 'alvo'))
for w in ('standard', 'pré', 'circuito'): put(bip(), R.wt(6, w))
put(bip(), R.wt(6, 'campeão'))
put(glitch(), R.lin(10)['t0'] - 0.05); put(glitch(0.2), R.wt(10, 'variável'))
put(ficha(), R.wt(9, 'fliper'), 0.9)
# v5: clique de desligar CRT (sintetizado, ≤ 0,25 s), no início do desligar do fliper
def clique():
    n = int(0.22 * SR); tt = np.arange(n) / SR
    x = np.random.default_rng(7).standard_normal(n).astype(np.float32) * np.exp(-tt * 40) * 0.5
    x += np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 18) * 0.6 + np.sin(2 * np.pi * 9000 * tt * (1 - tt * 2)) * np.exp(-tt * 25) * 0.15
    return x.astype(np.float32)
put(clique(), R.T_DESL0, 0.5)
for i in (0, 1): pass
mix = voz + mus + fx * vr / 0.25 * 0.6
mix = mix[:int(TOTF * SR)]
(np.clip(mix, -1, 1) * 32767).astype(np.int16).tofile(D / 'mix.raw')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', str(D / 'mix.raw'),
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', str(D / 'mix_v5.wav')], check=True)
print('ok', round(TOTF, 2))
