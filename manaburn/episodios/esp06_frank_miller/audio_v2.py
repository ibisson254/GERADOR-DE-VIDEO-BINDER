"""MB-ESP06 v2 · áudio: vozes já geradas (voz2.wav, 0 créditos), pad em ré menor que muda de acorde a cada obra, pancada grave em cada corte,
golpe no choque. Fundo ≥ 24 dB abaixo da voz durante a fala; −14 LUFS. Uso: python3 audio_v2.py saida.wav"""
import json, sys, numpy as np, scipy.io.wavfile as wf, pyloudnorm as pyln
SR = 48000; WK = "/home/user/work"; P = json.load(open(f"{WK}/plano2.json")); EV = P["eventos"]; TOT = P["total"]
N = int(TOT * SR); t = np.arange(N) / SR
def db(x): return 10 ** (x / 20)
def tom(f): return np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t + 0.4) + 0.12 * np.sin(2 * np.pi * 3 * f * t + 1.1)
ac = [(0, [73.42, 87.31, 110.0]), (EV["dd"], [58.27, 73.42, 87.31]), (EV["dkr"], [73.42, 87.31, 110.0]), (EV["y1"], [65.41, 82.41, 98.0]),
      (EV["sin"], [87.31, 110.0, 130.81]), (EV["s300"], [65.41, 82.41, 98.0]), (EV["carta"], [73.42, 87.31, 110.0]), (EV["fim"], [58.27, 87.31, 116.54])]
pad = np.zeros(N, np.float32)
for i, (t0, fs) in enumerate(ac):
    t1 = ac[i + 1][0] if i + 1 < len(ac) else TOT + 2
    env = np.clip((t - t0 + 0.4) / 0.8, 0, 1) * np.clip((t1 + 0.4 - t) / 0.8, 0, 1)
    pad += (sum(tom(f) for f in fs) * env).astype(np.float32)
pad *= np.clip((TOT - t) / 1.5, 0, 1); pad /= np.max(np.abs(pad))
fx = np.zeros(N, np.float32)
def thump(t0, f=55, d=1.2, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.sin(2 * np.pi * f * tt * (1 - 0.3 * tt)) * np.exp(-tt * 4) * g
    i = int(t0 * SR); m = min(n, N - i); fx[i:i + m] += x[:m]
for k in ("dd", "dkr", "y1", "sin", "s300"): thump(EV[k], 60, 0.9, 0.6)
thump(0.0, 50, 1.4); thump(EV["carta"], 55, 1.4); thump(EV["credito"], 72, 0.7, 0.5); thump(EV["choque"], 46, 1.8, 1.2); thump(EV["fim"], 52, 1.6, 0.7)
voz = wf.read(f"{WK}/voz/voz2.wav")[1].astype(np.float32)[:N, 0]; voz = np.pad(voz, (0, N - len(voz)))
env = np.convolve(np.abs(voz), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same") > 0.01
g = np.convolve(np.where(env, db(-31.5), db(-13)), np.ones(int(0.2 * SR)) / int(0.2 * SR), "same").astype(np.float32)
bed = (pad * db(-6) + fx) * g
mix = voz + bed
br = np.sqrt(np.mean(bed[env] ** 2)); vr = np.sqrt(np.mean(voz[env] ** 2))
L = pyln.Meter(SR).integrated_loudness(np.stack([mix, mix], 1)); mix *= db(-12.2 - L)
if np.max(np.abs(mix)) > db(-2.3): mix = np.tanh(mix / db(-2.3)) * db(-2.3)
st = np.stack([mix, mix], 1)
print("fundo sob a voz", round(20 * np.log10(br / vr), 1), "dB · LUFS", round(pyln.Meter(SR).integrated_loudness(st), 1))
wf.write(sys.argv[1], SR, st.astype(np.float32))
