"""MB-EP28 — junta voz + trilha + efeitos (whoosh nas trocas de plano, pancada no gancho e no dano que passa,
clique na conta), normaliza a −14 LUFS (medido até ao fim da voz) com limitador a −2,3 dBFS."""
import json, math, os, sys
import numpy as np, pyloudnorm as pyln, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt
from scipy.ndimage import minimum_filter1d, uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import render as R
SR = 48000
v = np.load(f"{D}/out/voz.npy"); m = np.load(f"{D}/out/mus.npy"); mask = np.load(f"{D}/out/mask.npy")
N = len(v); fx = np.zeros(N, np.float32); rng = np.random.default_rng(28)
rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12)); vr = rms(v[mask > .5])
def whoosh(d=0.32):
    n = int(SR * d); x = rng.standard_normal(n).astype(np.float32); out = np.zeros(n, np.float32)
    for k in range(8):
        f = 400 + 3800 * k / 8; sos = butter(2, [f, f * 1.8], btype="band", fs=SR, output="sos")
        i0, i1 = n * k // 8, n * (k + 1) // 8; out[i0:i1] = sosfilt(sos, x)[i0:i1]
    return out * np.sin(np.linspace(0, np.pi, n)) ** 2
def thump(d=0.45, f0=70):
    tt = np.arange(int(SR * d)) / SR; f = f0 * (1 + 1.5 * np.exp(-tt * 18))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 7)).astype(np.float32)
def clique(d=0.08):
    tt = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * 1400 * tt) * np.exp(-tt * 60)).astype(np.float32)
def put(sig, t, db):
    sig = sig * vr * 10 ** (db / 20) / (rms(sig) + 1e-9); i = int(max(0, t) * SR); j = min(N, i + len(sig)); fx[i:j] += sig[:j - i]
for k, s in enumerate(R.SHOTS):
    if k and (s[1], s[2]) != (R.SHOTS[k - 1][1], R.SHOTS[k - 1][2]): put(whoosh(), s[0] - 0.05, -16)
put(thump(), 0.0, -8); put(thump(), R.T("B1", "CINCO"), -12)
put(thump(0.5, 60), R.SETA5 + 0.4, -9); put(whoosh(0.25), R.SETA1 - 0.05, -18); put(whoosh(0.35), R.SETA5 - 0.05, -16)
for tt, _ in R.EQ: put(clique(), tt, -14)
for tt in (R.SIM, R.NAO): put(clique(), tt, -16)
mix = v + m + fx
meter = pyln.Meter(SR); LU = lambda x: meter.integrated_loudness(np.stack([x, x], 1).astype(np.float64))
fim = json.load(open(f"{D}/out/mix_medidas.json"))["fim_voz_s"]; lim = 10 ** (-2.3 / 20)
G = 10 ** ((-14 - LU(mix[:int(fim * SR)])) / 20)
for _ in range(15):
    req = np.minimum(1.0, lim / (np.abs(mix * G) + 1e-9))
    env = uniform_filter1d(minimum_filter1d(req, int(0.008 * SR)), int(0.004 * SR)); env = np.minimum(env, minimum_filter1d(req, int(0.002 * SR)))
    mg = mix * G * env; Lc = LU(mg[:int(fim * SR)])
    if abs(Lc + 14) < 0.2: break
    G *= 10 ** ((-14 - Lc) / 20)
out = np.clip(mg, -lim, lim); fala = mask > .9
med = json.load(open(f"{D}/out/mix_medidas.json"))
med.update({"lufs_integrado_ate_fim_voz": round(Lc, 2), "lufs_integrado_total": round(LU(out), 2),
            "pico_dbfs": round(20 * math.log10(np.max(np.abs(out))), 2),
            "voz_sobre_trilha_na_fala_db": round(20 * math.log10(rms(v[fala]) / rms(m[fala])), 1)})
json.dump(med, open(f"{D}/out/mix_medidas.json", "w"), indent=1); print(med)
wf.write(f"{D}/out/audio.wav", SR, (np.stack([out, out], 1) * 32767).astype(np.int16))
