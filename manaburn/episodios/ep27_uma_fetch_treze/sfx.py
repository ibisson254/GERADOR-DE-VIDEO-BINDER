"""Junta um whoosh curto a cada entrada de carta (ruído filtrado em varrimento), ~ -22 dB sob a voz."""
import numpy as np, scipy.io.wavfile as wf, json, sys
sys.argv = ["x"]; import render2 as R
sr, a = wf.read("out/audio.wav"); a = a.astype(np.float32) / 32767
rng = np.random.default_rng(3)
def whoosh(d=0.32):
    n = int(sr * d); x = rng.standard_normal(n).astype(np.float32)
    from scipy.signal import butter, sosfilt
    out = np.zeros(n, np.float32); seg = 8
    for k in range(seg):
        f = 400 + 3800 * (k / seg)
        sos = butter(2, [f, f * 1.8], btype="band", fs=sr, output="sos")
        i0, i1 = n * k // seg, n * (k + 1) // seg
        out[i0:i1] = sosfilt(sos, x)[i0:i1]
    env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * env
vr = np.sqrt(np.mean(a[:, 0] ** 2))
ts = [s[0] for k, s in enumerate(R.SHOTS) if k == 0 or R.SHOTS[k - 1][1] != s[1]]
for t in ts:
    w = whoosh(); w *= vr * 10 ** (-16 / 20) / (np.sqrt(np.mean(w ** 2)) + 1e-9)
    i = int(max(0, t - 0.05) * sr); j = min(len(a), i + len(w))
    a[i:j] += w[:j - i, None]
lim = 10 ** (-2.3 / 20); a = np.clip(a, -lim, lim)
wf.write("out/audio_v2.wav", sr, (a * 32767).astype(np.int16)); print(len(ts), "whooshes")
