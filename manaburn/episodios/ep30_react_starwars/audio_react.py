"""MB-REACT01 · áudio. Prévia sem voz: música (Paradoxo) baixa, som original do teaser só nos trechos que passam
(A: 13,0–15,0 s; replay: 20–28 s a 2×), efeitos nas batidas (pancada 0 s, pausa, zoom/2027, rebobinar, votos), fecho padrão na logo.
Com vozes (VOZ=1 e voz/plano): voz à frente, música e teaser ≥ 20 dB abaixo. −14 LUFS. Uso: python3 audio_react.py saida.wav"""
import json, os, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
sys.path.insert(0, os.path.dirname(__file__)); import importlib
SR = 48000; WK = os.environ.get("WORK", "/home/user/work"); TZ = os.environ.get("TEASER", "/home/user/teaser")
import importlib; R = importlib.import_module(os.environ.get('RENDER', 'render_react'))
EV, TOTAL, PLANO = R.EV, R.TOTAL, R.PLANO
N = int(TOTAL * SR) + SR
def load(f, a=None, b=None, af=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a)] if a is not None else []) + (["-to", str(b)] if b is not None else []) + ["-i", f]
    if af: cmd += ["-af", af]
    cmd += ["-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, check=True, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def put(buf, x, t, g=1.0):
    i = int(t * SR); n = min(len(x), len(buf) - i)
    if n > 0: buf[i:i + n] += x[:n] * g
def db(x): return 10 ** (x / 20)
def fade(x, a=0.02, b=0.05):
    fa, fb = int(a * SR), int(b * SR); x[:fa] *= np.linspace(0, 1, fa)[:, None]; x[-fb:] *= np.linspace(1, 0, fb)[:, None]; return x
mus = np.zeros((N, 2), np.float32); tz = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32); voz = np.zeros((N, 2), np.float32)
m = load(f"{WK}/sfx/musica.mp3", 0, TOTAL); put(mus, fade(m, 0.3, 1.2), 0.0)
put(tz, fade(load(f"{TZ}/teaser.mp4", 13.0, 13.0 + EV["pausa"])), 0.0)
put(tz, fade(load(f"{TZ}/teaser.mp4", 20.0, 20.0 + 2 * (EV["ab"] - EV["replay"] - 0.35), "atempo=2.0")), EV["replay"] + 0.35)
put(tz, fade(load(f"{TZ}/teaser.mp4", 26.0, 25.6 + 0.6, "areverse,atempo=2.0")[: int(0.35 * SR)], 0.01, 0.05), EV["replay"])
S = lambda n: load(f"{WK}/sfx/{n}")
thump, thump2, click = S("thump_65hz.wav"), S("thump_55hz_longo.wav"), S("clique_1300hz.wav")
put(fx, thump, 0.0, db(-3)); put(fx, click, EV["pausa"], db(-6)); put(fx, thump2, EV["pausa"], db(-8))
t = np.arange(int(0.4 * SR)) / SR; wh = (np.random.default_rng(3).standard_normal(len(t)) * np.sin(np.pi * t / 0.4) ** 2 * 0.25).astype(np.float32)
put(fx, np.stack([wh, wh], 1), EV["zoom"], 1.0); put(fx, thump, EV["zoom_fim"], db(-2))
put(fx, click, EV["replay"], db(-8)); put(fx, click, EV["ab"], db(-8))
for k in ("palpite_b", "palpite_m"):
    if k in EV: put(fx, thump, EV[k], db(-8))
put(fx, click, EV.get("voto_b", 14.15), db(-6)); put(fx, click, EV.get("voto_m", 15.8), db(-6))
put(fx, thump2, EV["logo"], db(-10))
VOZ = os.path.exists(f"{WK}/voz/voz.wav")
if VOZ:
    v = load(f"{WK}/voz/voz.wav"); put(voz, v, 0.0)
    env = np.convolve(np.abs(voz[:, 0]), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same") > 0.01
    g = np.where(env, db(-25), db(-12)).astype(np.float32)
    g = np.convolve(g, np.ones(int(0.15 * SR)) / int(0.15 * SR), "same")[:, None]
    bed = mus * db(-6) + tz
    mix = voz + fx * db(-6) + bed * g
    vr = np.sqrt(np.mean(voz[env, 0] ** 2)); br = np.sqrt(np.mean((bed * g)[env, 0] ** 2))
    print("fundo sob a voz:", round(20 * np.log10(br / vr), 1), "dB")
else:
    mix = mus * db(-16) + tz * db(-6) + fx * db(-4)
mix = mix[: int(TOTAL * SR)]
import pyloudnorm as pyln
L = pyln.Meter(SR).integrated_loudness(mix); mix *= db(-14 - L); pk = np.max(np.abs(mix))
if pk > db(-2.8): mix = np.tanh(mix / db(-2.8)) * db(-2.8)
print("LUFS antes", round(L, 1), "pico", round(20 * np.log10(np.max(np.abs(mix))), 1))
wf.write(sys.argv[1], SR, mix.astype(np.float32))
