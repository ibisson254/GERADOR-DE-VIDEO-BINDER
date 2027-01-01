"""MB-VIT13 · mistura (base: MB-VIT11). Voz Ibisson + trilha manaburn/musica.mp3 (regra da Vitrine de 29/12/2026), boom nos cortes, um som por marca (dois pontos, custo, efeito), −14 LUFS, pico < −1 dBTP.
Os efeitos descem 8 dB enquanto há fala, para não taparem palavras curtas. Com voz.wav: trilha ≥ 20 dB abaixo da voz na fala. Sem voz (prévia): só trilha + efeitos. Uso: audio.py <trabalho> <musica.mp3> <inicio_s> <saida.wav>"""
import json, subprocess, sys, numpy as np, scipy.io.wavfile as wf, pyloudnorm as pyln
from scipy.signal import resample_poly
WK, MUS, OFF, OUT = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
SR = 48000; P = json.load(open(f"{WK}/plano.json")); EV = P["eventos"]; TOT = P["total"]; N = int(round(TOT * 30)) * SR // 30; meter = pyln.Meter(SR)
db = lambda x: 10 ** (x / 20); lufs = lambda x: meter.integrated_loudness(np.stack([x, x], 1) if x.ndim == 1 else x)
tpk = lambda x: 20 * np.log10(np.max(np.abs(resample_poly(x, 4, 1, axis=0))))
def ff(*a): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()
def ajusta(x): x = x[:N]; return np.pad(x, ((0, N - len(x)), (0, 0)))
mus = ajusta(ff("-ss", str(OFF), "-t", str(TOT + 1), "-i", MUS, "-af", "lowpass=f=5000" if P["com_voz"] else "anull"))
mus *= np.clip(np.arange(N) / SR / 0.25, 0, 1)[:, None]; fx = np.zeros(N, np.float32)
def poe(x, t0): i = int(t0 * SR); m = min(len(x), N - i); fx[i:i + m] += x[:m].astype(np.float32)
def boom(t0, g=1.0):
    tt = np.arange(int(0.75 * SR)) / SR; poe((np.sin(2 * np.pi * 52 * tt * (1 - 0.35 * tt)) * np.exp(-tt * 6.5) + 0.25 * np.random.default_rng(1).normal(0, 1, len(tt)) * np.exp(-tt * 40)) * g, t0)
def estalo(t0, f, g=0.5):
    tt = np.arange(int(0.12 * SR)) / SR; poe((np.sin(2 * np.pi * f * tt) * np.exp(-tt * 45) + 0.4 * np.random.default_rng(2).normal(0, 1, len(tt)) * np.exp(-tt * 160)) * g, t0)
def sopro(t0, d=0.30, g=0.45):  # carta a mover-se
    n = int(d * SR); x = np.random.default_rng(3).normal(0, 1, n); x = np.convolve(x, np.ones(9) / 9, "same") - np.convolve(x, np.ones(90) / 90, "same"); poe(x * np.sin(np.pi * np.arange(n) / n) ** 2 * g, t0)
def risco(t0, g=0.8):  # a criatura é sacrificada
    n = int(0.22 * SR); x = np.random.default_rng(7).normal(0, 1, n); x = np.convolve(x, np.ones(5) / 5, "same") - np.convolve(x, np.ones(40) / 40, "same"); poe(x * np.linspace(0.3, 1, n) * np.exp(-np.arange(n) / SR * 4) * g, t0); estalo(t0 + 0.2, 240, 0.6 * g)
e = EV
boom(0.0, 1.0); estalo(0.35, 880, 0.6); estalo(0.51, 1100, 0.4); estalo(e["ativ"], 520, 0.45); boom(e["c_nome"], 0.6); sopro(e["nome"] - 0.1, 0.35, 0.5)
boom(e["c_corpo"], 0.6); risco(e["sac"], 0.6); sopro(e["c_usar"] - 0.85, 0.8, 0.8); boom(e["c_usar"], 0.55); estalo(e["c_usar"] + 0.15, 700, 0.5); boom(e["vid"], 0.5); sopro(e["vid"] + 0.1, 0.5, 0.7); estalo(e["vid"] + 0.3, 880, 0.45)
boom(e["c_esc"], 0.6); estalo(e["esc"], 620, 0.5); estalo(e["esc"] + 0.35, 740, 0.35); sopro(e["anun"] - 0.05, 0.3, 0.5); estalo(e["anun"] + 0.1, 700, 0.5); boom(e["paga"], 0.6); estalo(e["paga"] + 0.03, 420, 0.55)
boom(e["c_dica"], 0.7); sopro(e["dois"] - 0.15, 0.25, 0.5); estalo(e["dois"], 880, 0.7); estalo(e["dois"] + 0.16, 1100, 0.6); boom(e["dois"], 0.8); estalo(e["custo"], 420, 0.6); boom(e["custo"], 0.5); estalo(e["efeito"], 990, 0.6); boom(e["efeito"], 0.6)
boom(e["c_mas"], 0.9); estalo(e["nao"], 240, 0.6); boom(e["c_part"], 0.6); boom(e["disp"], 1.1); risco(e["disp"], 0.5); sopro(e["disp"] + 0.1, 0.6, 0.7); sopro(e["c_fim"], 0.35, 0.6); estalo(e["logo"] + 0.15, 880, 0.35); boom(e["prox"], 0.6); estalo(e["prox"], 700, 0.5)
med = {}
if P["com_voz"]:
    voz = wf.read(f"{WK}/voz.wav")[1].astype(np.float32); voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]; voz *= db(-14.6 - lufs(voz)); mus *= db(-22 - lufs(mus))
    k = np.ones(int(0.2 * SR)) / int(0.2 * SR); env = np.convolve(np.abs(voz), k, "same") > 0.008; rms = lambda x: np.sqrt(np.mean(x[env] ** 2))
    segura = np.convolve(env, np.ones(int(0.5 * SR)), "same") > 0.5   # a trilha só volta 0,25 s depois da fala: não tapa o fim das palavras («alvo»)
    g = np.convolve(np.where(segura, min(1, rms(voz) * db(-22.5) / rms(mus)), 1.0), k, "same").astype(np.float32); mus *= g[:, None]
    med["voz_menos_musica_dB"] = round(float(20 * np.log10(rms(voz) / rms(mus))), 1); fx *= np.max(np.abs(voz)) * db(-8) / np.max(np.abs(fx)); fx *= np.convolve(np.where(env, db(-8), 1.0), k, "same").astype(np.float32); mix = np.stack([voz, voz], 1) + mus + fx[:, None]; [wf.write(f"{WK}/_{n}.wav", SR, x.astype(np.float32)) for n, x in (("vm", np.stack([voz, voz], 1) + mus), ("vf", voz + fx), ("fx", fx))] if "--partes" in sys.argv else None
else: mus *= db(-17 - lufs(mus)); fx *= 0.35 / np.max(np.abs(fx)); mix = mus + fx[:, None]
mix *= db(-14 - lufs(mix))
for _ in range(4):
    if tpk(mix) <= -1.2: break
    tmp = f"{WK}/_lim.wav"; wf.write(tmp, SR, mix.astype(np.float32)); mix = ajusta(ff("-i", tmp, "-af", "alimiter=limit=0.70:attack=3:release=60:level=false")); mix *= db(-14 - lufs(mix))
n = int(0.012 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]; wf.write(OUT, SR, mix.astype(np.float32))
med |= {"LUFS": round(float(lufs(mix)), 2), "pico_dBTP": round(float(tpk(mix)), 2), "duracao_s": round(N / SR, 3)}; json.dump(med, open(f"{WK}/mix_medidas.json", "w"), indent=1); print(med)
