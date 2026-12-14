"""MB-VIT01 · mistura: vozes (voz.wav do plano), trilha da série (manaburn/musica.mp3, midnight_throttle) a −22 LUFS sob a voz,
boom grave curto em cada corte de carta, tilintar metálico no sheen do Sol Ring. Alvo −14 LUFS (±0,5), pico < −1 dBTP.
Uso: python3 audio.py <trabalho> <musica.mp3> <inicio_musica_s> <saida.wav>"""
import json, subprocess, sys, numpy as np, scipy.io.wavfile as wf, pyloudnorm as pyln
from scipy.signal import resample_poly
WK, MUS, OFF, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
SR = 48000; P = json.load(open(f"{WK}/plano.json")); EV = P["eventos"]; TOT = P["total"]; N = int(TOT * SR)
meter = pyln.Meter(SR)
def db(x): return 10 ** (x / 20)
def lufs(x): return meter.integrated_loudness(np.stack([x, x], 1) if x.ndim == 1 else x)
voz = wf.read(f"{WK}/voz.wav")[1].astype(np.float32); voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(OFF), "-t", str(TOT + 1), "-i", MUS, "-af", "lowpass=f=5000", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
mus = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()[:N]
t = np.arange(N) / SR
mus *= np.clip(t / 0.35, 0, 1)[:, None]
fx = np.zeros(N, np.float32)
def boom(t0, f=52, d=0.75, g=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * tt * (1 - 0.35 * tt)) * np.exp(-tt * 6.5) + 0.25 * np.random.default_rng(1).normal(0, 1, n) * np.exp(-tt * 40)) * g
    i = int(t0 * SR); m = min(n, N - i); fx[i:i + m] += x[:m].astype(np.float32)
def tink(t0, g=0.35):
    n = int(0.9 * SR); tt = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * dcy) for f, a, dcy in ((2093, 1, 5), (3136, 0.6, 7), (5274, 0.35, 10), (7040, 0.2, 14))) * g
    i = int(t0 * SR); m = min(n, N - i); fx[i:i + m] += x[:m].astype(np.float32)
for k in ("corte_wrath", "corte_decree", "corte_sol"): boom(EV[k])
tink(EV["sheen"] + 0.35)
# níveis: voz → −14,6; música → −22 LUFS medida sozinha; efeitos ~ −8 dB abaixo do pico da voz
voz *= db(-14.6 - lufs(voz))
mus *= db(-22.0 - lufs(mus))
# ducking pela fala: a −22 LUFS nas pausas; durante a fala, ≥ 20 dB abaixo da voz (regra da série para a tradução do Instagram)
env = np.convolve(np.abs(voz), np.ones(int(0.2 * SR)) / int(0.2 * SR), "same") > 0.008
vr = np.sqrt(np.mean(voz[env] ** 2)); mr = np.sqrt(np.mean(mus[env] ** 2))
g_fala = min(1.0, (vr * db(-22.5)) / (mr + 1e-9))
gd = np.convolve(np.where(env, g_fala, 1.0), np.ones(int(0.18 * SR)) / int(0.18 * SR), "same").astype(np.float32)
mus *= gd[:, None]
fx *= (np.max(np.abs(voz)) * db(-8)) / (np.max(np.abs(fx)) + 1e-9)
mix = np.stack([voz, voz], 1) + mus + fx[:, None]
L = lufs(mix); mix *= db(-14.0 - L)
# limitador: ffmpeg alimiter (lookahead), depois volta a −14 LUFS e repete se o true peak passar de −1 dBTP
import tempfile, os
for _ in range(3):
    tp = 20 * np.log10(np.max(np.abs(resample_poly(mix, 4, 1, axis=0))))
    if tp <= -1.2: break
    tmp = tempfile.mktemp(suffix=".wav"); wf.write(tmp, SR, mix.astype(np.float32))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", tmp, "-af", "alimiter=limit=0.70:attack=3:release=60:level=false", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], check=True, capture_output=True).stdout
    os.remove(tmp); mix = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()[:N]
    if len(mix) < N: mix = np.pad(mix, ((0, N - len(mix)), (0, 0)))
    mix *= db(-14.0 - lufs(mix))
mix[-int(0.012 * SR):] *= np.linspace(1, 0, int(0.012 * SR))[:, None]
fala = np.convolve(np.abs(voz), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same") > 0.01
med = {"LUFS_integrado": round(float(lufs(mix)), 2), "true_peak_dBTP": round(float(20 * np.log10(np.max(np.abs(resample_poly(mix, 4, 1, axis=0))))), 2),
       "musica_LUFS_sozinha": -22.0, "voz_menos_musica_dB_durante_fala": round(float(20 * np.log10(np.sqrt(np.mean(voz[fala] ** 2)) / np.sqrt(np.mean(mus[fala] ** 2)))), 1),
       "duracao_s": TOT}
wf.write(OUT, SR, mix.astype(np.float32)); json.dump(med, open(f"{WK}/mix_medidas.json", "w"), indent=1); print(med)
