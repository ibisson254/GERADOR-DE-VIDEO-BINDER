"""MB-VIT10 · mistura (base: MB-VIT09). Voz Ibisson + trilha manaburn/musica.mp3 (regra da Vitrine de 29/12/2026), boom nos cortes, um tom por jogador (sobe ao colocar, desce ao resolver), −14 LUFS, pico < −1 dBTP.
Os efeitos descem 8 dB enquanto há fala. Com voz.wav: trilha ≥ 20 dB abaixo da voz na fala. Sem voz (prévia): só trilha + efeitos. Uso: audio.py <trabalho> <musica.mp3> <inicio_s> <saida.wav>"""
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
def desce(t0, d=0.55, g=0.5):  # encolher
    n = int(d * SR); u = np.arange(n) / n; poe(np.sin(2 * np.pi * np.cumsum(520 - 380 * u) / SR) * np.sin(np.pi * u) ** 0.7 * g, t0)
e = EV
def nota_(t0, f, g=0.5):  # colocar na pilha: sobe de tom de A para C; resolver: desce
    tt = np.arange(int(0.5 * SR)) / SR; poe((np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 8) * g, t0)
boom(0.0, 0.8); sopro(e["c_com"] - 0.1, 0.28, 0.5); estalo(e["c_com"] + 0.05, 880, 0.45); estalo(e["perfil"], 1180, 0.4); boom(e["c_zoom"], 0.5); estalo(e["falta"], 700, 0.45); boom(e["razao"], 0.9); nota_(e["razao"], 660, 0.4); estalo(e["obrig"], 880, 0.5)
boom(e["c_ap"], 0.9); estalo(e["ativo"], 700, 0.45); estalo(e["nao"], 560, 0.45); boom(e["c_turno"], 0.5); boom(e["turno"], 0.7); boom(e["c_prio"], 0.5); estalo(e["ele"], 700, 0.4); estalo(e["outra"], 880, 0.45); estalo(e["simult"], 240, 0.6)
boom(e["c_mesa"], 0.5)
for k, f in (("a", 392), ("b", 494), ("c", 587)): nota_(e[k], f, 0.4)
boom(e["c_morre"], 0.4); boom(e["morre"] + 0.15, 1.2); desce(e["morre"] + 0.15, 0.6, 0.4); boom(e["c_tres"], 0.6)
for f in (392, 494, 587): nota_(e["junto"], f, 0.3)
for i, (a, b, f) in enumerate((("c_p", "pa", 392), ("pb0", "pb", 494), ("pc0", "pc", 587))): sopro(e[a] - 0.05, 0.26, 0.45); sopro(e[b] + 0.35, 0.33, 0.5); boom(e[b] + 0.68, 0.8); nota_(e[b] + 0.68, f, 0.4)
estalo(e["topo"], 980, 0.5); boom(e["c_res"], 0.4); sopro(e["seta"], 0.4, 0.5)
for r_, v_, f in (("r1", "v1", 587), ("r2", "v2", 494), ("r3", "v3", 392)): sopro(e[r_], 0.25, 0.5); boom(e[r_] + 0.28, 0.7); nota_(e[r_] + 0.28, f, 0.4); sopro(e[v_], 0.28, 0.4)
boom(e["c_conf"], 0.6); sopro(e["coloca"], 0.4, 0.45); estalo(e["coloca"], 700, 0.4); sopro(e["baixo"], 0.4, 0.45); estalo(e["baixo"], 560, 0.4); boom(e["c_sabe"], 0.6); boom(e["quem"] + 0.35, 1.0); nota_(e["quem"] + 0.35, 660, 0.4)
boom(e["c_fim"], 0.6); estalo(e["coment"], 880, 0.5); estalo(e["prox"], 700, 0.45); estalo(e["logo"] + 0.15, 880, 0.35)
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
