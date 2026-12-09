"""MB-ESP06 · áudio: pad sintetizado (ré menor, lento, sem bateria: homenagem), pancadas graves na entrada da carta e no choque,
som do fecho padrão na logo. Voz à frente; fundo ≥ 24 dB abaixo da voz durante a fala; −14 LUFS. Uso: python3 audio_fm.py saida.wav"""
import json, subprocess, sys, numpy as np, scipy.io.wavfile as wf, pyloudnorm as pyln
SR = 48000; WK = "/home/user/work"; P = json.load(open(f"{WK}/plano.json")); EV = P["eventos"]; TOT = P["total"]
import render_fm as R; EV = R.EV
N = int(TOT * SR); t = np.arange(N) / SR
def db(x): return 10 ** (x / 20)
def tom(f, a=1.0):
    return a * (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t + 0.4) + 0.12 * np.sin(2 * np.pi * 3 * f * t + 1.1))
# acordes por secção: Dm · Bb · F · C · Dm (raiz, terça, quinta) — muda com o fundo
ac = [(0, [73.42, 87.31, 110.0]), (EV["dkr"], [58.27, 73.42, 87.31]), (EV["sin"], [87.31, 110.0, 130.81]), (EV["s300"], [65.41, 82.41, 98.0]),
      (EV["carta"], [73.42, 87.31, 110.0]), (EV["scan"], [58.27, 87.31, 116.54])]
pad = np.zeros(N, np.float32)
for i, (t0, fs) in enumerate(ac):
    t1 = ac[i + 1][0] if i + 1 < len(ac) else TOT
    env = np.clip((t - t0 + 0.8) / 1.6, 0, 1) * np.clip((t1 + 0.8 - t) / 1.6, 0, 1)
    pad += (sum(tom(f) for f in fs) * env * (1 + 0.15 * np.sin(2 * np.pi * 0.2 * t))).astype(np.float32)
pad /= np.max(np.abs(pad)); pad = np.stack([pad, pad], 1)
fx = np.zeros((N, 2), np.float32)
def thump(t0, f=55, d=1.2, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR; x = np.sin(2 * np.pi * f * tt * (1 - 0.3 * tt)) * np.exp(-tt * 4) * g
    i = int(t0 * SR); m = min(n, N - i); fx[i:i + m] += np.stack([x[:m], x[:m]], 1)
thump(0.0, 50, 1.6); thump(EV["carta"], 55, 1.4); thump(EV["choque"], 48, 1.8, 1.2); thump(EV["credito"], 70, 0.8, 0.5)
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "1.5", "-i", f"{WK}/../repo/comum/outro/outro_binder_916.mp4", "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                     capture_output=True).stdout
fe = np.frombuffer(raw, np.float32).reshape(-1, 2) if raw else np.zeros((0, 2), np.float32)
voz = wf.read(f"{WK}/voz/voz.wav")[1].astype(np.float32)[:N]; voz = np.pad(voz, ((0, N - len(voz)), (0, 0)))
env = np.convolve(np.abs(voz[:, 0]), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same") > 0.01
g = np.convolve(np.where(env, db(-30), db(-14)), np.ones(int(0.2 * SR)) / int(0.2 * SR), "same")[:, None].astype(np.float32)
bed = (pad * db(-6) + fx) * g
vr = np.sqrt(np.mean(voz[env, 0] ** 2)); br = np.sqrt(np.mean(bed[env, 0] ** 2))
mix = voz + bed
i = int(EV["logo"] * SR); m = min(len(fe), N - i)
if m > 0: mix[i:i + m] = mix[i:i + m] * 0.3 + fe[:m] * db(-4)
L = pyln.Meter(SR).integrated_loudness(mix); mix *= db(-12.2 - L)
if np.max(np.abs(mix)) > db(-1.5): mix = np.tanh(mix / db(-1.5)) * db(-1.5)
print("fundo sob a voz:", round(20 * np.log10(br / vr), 1), "dB · LUFS antes", round(L, 1), "→", round(pyln.Meter(SR).integrated_loudness(mix), 1), "· pico", round(20 * np.log10(np.max(np.abs(mix))), 1))
wf.write(sys.argv[1], SR, mix.astype(np.float32))
