"""MB-VIT07 · mistura (base: MB-VIT06). Voz Ibisson + trilha manaburn/musica.mp3 (regra da Vitrine de 29/12/2026), boom nos cortes, som próprio para assentar, resolver e passar a prioridade, −14 LUFS, pico < −1 dBTP.
Com voz.wav: trilha ≥ 20 dB abaixo da voz na fala. Sem voz (prévia): só trilha + efeitos. Uso: audio.py <trabalho> <musica.mp3> <inicio_s> <saida.wav>"""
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
def cai(t0, g=1.0): sopro(t0, 0.28, 0.5); boom(t0 + 0.31, 0.75 * g); estalo(t0 + 0.31, 240, 0.7 * g)      # carta que assenta na pilha
def resolve(t0, sel, some): sopro(t0, 0.25, 0.5); estalo(sel + 0.10, 880, 0.55); estalo(sel + 0.17, 1320, 0.5); boom(sel + 0.10, 0.45); sopro(some, 0.28, 0.4)   # sobe, selo, vai para a lista
def passa(t0): estalo(t0 + 0.05, 620, 0.35)   # a ficha da prioridade muda de mão
fim = {f["id"]: f["fim"] for f in P["falas"]}; e = EV
boom(0.0, 0.8); sopro(e["g1"] - 0.32)
for k in ("g1", "g2", "g3", "g4"): boom(e[k] + 0.20, 0.6); estalo(e[k] + 0.20, 260, 0.6)
estalo(e["quem"], 760, 0.5)
for k in ("c_prio", "c_inst", "c_passa", "c_opt", "c9", "c10"): boom(e[k], 0.6)
for t in (e["direito"] + 0.1, e["direito"] + 0.95, e["c_passa"] + 0.55, e["c4"] + 0.45, e["c5"] + 0.40, e["c6"] + 0.40, e["p7a"] + 0.25, e["p7c"], e["r2"] - 0.55, e["r2"] - 0.18, fim["F8"] + 0.94, e["r3"] - 0.05, fim["F8b"] + 0.56, e["r4"] - 0.75, e["r4"] - 0.25, e["prio9"], e["nov9"] + 0.1, e["resp9"] + 0.7): passa(t)
for t in (e["inst"], e["habil"], e["c_passa"], e["terreno"] - 0.1, e["terreno"] + 0.35, e["prio9"] + 0.1, e["resp9"], e["conta"], e["logo"]): estalo(t, 700, 0.45)
for k in ("jogo", "con", "imp", "thi"): sopro(e[k] - 0.05, 0.25, 0.45)
for k in ("opt_cai", "con_cai", "imp_cai", "thi_cai"): cai(e[k])
for i in range(4): estalo(e["quatro"] + i * 0.14, 520 + 110 * i, 0.45)
resolve(e["r1"], e["sel1"], fim["F7"] + 0.12); resolve(e["r2"], e["r2"] + 0.28, fim["F8"] + 0.12); resolve(e["r3"], e["r3"] + 0.28, fim["F8b"] + 0.12); resolve(e["r4"], e["r4"] + 0.24, e["c_lista"])
boom(e["c_lista"] + 0.35, 1.0); estalo(e["c_lista"] + 0.35, 420, 0.6); estalo(e["res9"], 880, 0.5); sopro(e["res9"] + 0.25)
for k, d in (("q1", -0.25), ("q2", 0), ("q3", 0), ("q4", 0)): boom(e[k] + d + 0.20, 0.55); estalo(e[k] + d + 0.20, 260, 0.6)
sopro(e["tira"] + 0.1); estalo(e["tira"] + 0.3, 880, 0.5); boom(e["volta"] + 0.28, 0.6); estalo(e["c_fim"], 700, 0.4)
med = {}
if P["com_voz"]:
    voz = wf.read(f"{WK}/voz.wav")[1].astype(np.float32); voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]; voz *= db(-14.6 - lufs(voz)); mus *= db(-22 - lufs(mus))
    k = np.ones(int(0.2 * SR)) / int(0.2 * SR); env = np.convolve(np.abs(voz), k, "same") > 0.008; rms = lambda x: np.sqrt(np.mean(x[env] ** 2))
    g = np.convolve(np.where(env, min(1, rms(voz) * db(-22.5) / rms(mus)), 1.0), k, "same").astype(np.float32); mus *= g[:, None]
    med["voz_menos_musica_dB"] = round(float(20 * np.log10(rms(voz) / rms(mus))), 1); fx *= np.max(np.abs(voz)) * db(-8) / np.max(np.abs(fx)); mix = np.stack([voz, voz], 1) + mus + fx[:, None]
else: mus *= db(-17 - lufs(mus)); fx *= 0.35 / np.max(np.abs(fx)); mix = mus + fx[:, None]
mix *= db(-14 - lufs(mix))
for _ in range(4):
    if tpk(mix) <= -1.2: break
    tmp = f"{WK}/_lim.wav"; wf.write(tmp, SR, mix.astype(np.float32)); mix = ajusta(ff("-i", tmp, "-af", "alimiter=limit=0.70:attack=3:release=60:level=false")); mix *= db(-14 - lufs(mix))
n = int(0.012 * SR); mix[-n:] *= np.linspace(1, 0, n)[:, None]; wf.write(OUT, SR, mix.astype(np.float32))
med |= {"LUFS": round(float(lufs(mix)), 2), "pico_dBTP": round(float(tpk(mix)), 2), "duracao_s": round(N / SR, 3)}; json.dump(med, open(f"{WK}/mix_medidas.json", "w"), indent=1); print(med)
