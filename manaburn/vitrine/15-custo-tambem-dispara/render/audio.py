"""MB-VIT15 · mistura (base: MB-VIT14). Voz Ibisson + trilha manaburn/musica.mp3 (regra da Vitrine de 29/12/2026), boom nos cortes, um tom no disparo, na pilha e em cada resolução, −14 LUFS, pico < −1 dBTP.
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
def tom(t0, f, g=0.5):  # disparo, pilha, ganho de vida
    tt = np.arange(int(0.5 * SR)) / SR; poe((np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 9) * g, t0)
e = EV
if P["versao"] == "integral":
    boom(0.0, 1.0); boom(0.40, 0.8); estalo(0.40, 240, 0.6); sopro(e["c_com"] - 0.05, 0.32, 0.7); tom(e["c_com"] + 0.12, 659, 0.5); estalo(e["disparar"], 880, 0.45)
    boom(e["c_off"], 0.8); estalo(e["fanatical"], 700, 0.4); estalo(e["c_custo"] + 0.1, 700, 0.5); boom(e["c_sac"], 1.0); estalo(e["c_sac"] + 0.05, 240, 0.6); estalo(e["adicional"], 700, 0.4)
    sopro(e["c_cem"], 0.45, 0.7); boom(e["cemiterio"], 0.9); boom(e["c_disp"], 0.5); tom(e["dispara"], 659, 0.6); estalo(e["dispara"], 880, 0.5)
    if e["c_cond"]: boom(e["c_cond"], 0.5); estalo(e["c_cond"] + 0.15, 700, 0.5)
    boom(e["c_efe"], 0.5); estalo(e["embaralha"], 784, 0.5)
    boom(e["c_nao"], 0.6); boom(e["nao"], 0.8); estalo(e["nao"], 240, 0.6); boom(e["c_term"], 0.5); boom(e["c_pilha"], 0.5); tom(e["conjurar"], 440, 0.5); boom(e["conjurar"], 0.6); sopro(e["pilha"] - 0.05, 0.32, 0.7); boom(e["pilha"] + 0.27, 0.8); tom(e["pilha"] + 0.27, 659, 0.6)
    boom(e["c_res"], 0.6); tom(e["resolve"], 784, 0.6); sopro(e["c_grim"], 0.30, 0.6); [sopro(e["c_grim"] + 0.35 + 0.28 * k, 0.24, 0.5) for k in range(4)]; tom(e["grimorio"], 988, 0.4)
    boom(e["c_dep"], 0.7); tom(e["depois"], 587, 0.6); sopro(e["c_mapa"] - 0.05, 0.26, 0.6); boom(e["duas"] + 0.1, 0.7); sopro(e["mapa"] - 0.10, 0.28, 0.6); boom(e["mapa"] + 0.1, 0.8); tom(e["mapa"] + 0.1, 880, 0.5)
    if e["c_porque"]: boom(e["c_porque"], 0.6); [estalo(e["c_porque"] + 0.5 + 0.8 * k, 600 + 120 * k, 0.45) for k in range(3)]
    sopro(e["c_fim"] - 0.05, 0.35, 0.6); boom(e["c_fim"], 0.6); [estalo(e["c_fim"] + 0.35 + 0.28 * k, 600 + 90 * k, 0.4) for k in range(4)]; estalo(e["historia"], 880, 0.45); estalo(e["logo"] + 0.15, 980, 0.4)
elif P["versao"] == "reel":   # Reel com a pilha inclinada
    boom(0.0, 1.0); boom(0.35, 0.8); tom(0.35, 659, 0.5); sopro(e["c_com"] - 0.05, 0.32, 0.7); tom(e["c_com"] + 0.12, 659, 0.5); estalo(e["disparar"], 880, 0.45)
    boom(e["c_off"], 0.8); sopro(e["deita"], 0.34, 0.8); boom(e["deita"] + 0.33, 0.9); sopro(e["c_custo"], 0.26, 0.6); boom(e["sacrifica"], 1.0); estalo(e["sacrifica"] + 0.05, 240, 0.6); estalo(e["adicional"], 700, 0.4)
    sopro(e["c_cem"], 0.45, 0.7); boom(e["cemiterio"], 0.9); boom(e["c_disp"], 0.5); tom(e["dispara"], 659, 0.6); estalo(e["dispara"], 880, 0.5)
    boom(e["c_esp"], 0.6); estalo(e["espera"], 240, 0.5); tom(e["conjurar"], 440, 0.5); boom(e["conjurar"], 0.7); sopro(e["c_pilha"], 0.24, 0.6); sopro(e["pilha"] - 0.02, 0.34, 0.8); boom(e["pilha"] + 0.33, 1.0); tom(e["pilha"] + 0.33, 659, 0.6)
    boom(e["c_res"], 0.5); sopro(e["resolve"] - 0.05, 0.26, 0.7); tom(e["resolve"] + 0.1, 784, 0.6); sopro(e["c_grim"], 0.30, 0.6); [sopro(e["c_grim"] + 0.35 + 0.28 * k, 0.24, 0.5) for k in range(4)]; tom(e["grimorio"], 988, 0.4)
    boom(e["c_dep"], 0.6); sopro(e["depois"] - 0.05, 0.26, 0.7); tom(e["depois"] + 0.1, 587, 0.6); sopro(e["c_mapa"] - 0.05, 0.26, 0.6); boom(e["duas"] + 0.1, 0.7); sopro(e["mapa"] - 0.10, 0.28, 0.6); boom(e["mapa"] + 0.1, 0.8); tom(e["mapa"] + 0.1, 880, 0.5)
    sopro(e["c_fim"] - 0.05, 0.35, 0.6); boom(e["c_fim"], 0.7); estalo(e["historia"], 880, 0.45); estalo(e["logo"] + 0.15, 980, 0.4)
else:   # korvold
    boom(0.0, 1.0)
    for k in ("sac0", "disp0", "sacrificar", "dispara", "cresce2", "dano"): boom(e[k], 1.0); estalo(e[k] + 0.03, 240, 0.6)
    for k in ("disp0", "dispara"): tom(e[k], 659, 0.6); estalo(e[k] + 0.06, 880, 0.5)
    for k in ("c_quiz", "c_com", "c_kor", "c_txt", "c_har", "c_sac", "c_esp", "c_pilha", "c_res", "c_cre", "c_dep", "c_ter", "c_dev", "c_reg", "c_fim"): boom(e[k], 0.5); sopro(e[k] - 0.05, 0.28, 0.6)
    for k in ("resolve0", "obrigado", "cresce", "compra", "espera", "embaixo", "antes", "pagou", "disparou", "seu", "logo"): estalo(e[k], 800, 0.45)
    tom(e["obrigado"], 784, 0.5); tom(e["conjurar"], 440, 0.5); boom(e["conjurar"], 0.7); sopro(e["deita"], 0.34, 0.8); boom(e["deita"] + 0.33, 0.9); sopro(e["cima"], 0.34, 0.8); boom(e["cima"] + 0.33, 1.0); tom(e["cima"] + 0.33, 659, 0.6)
    tom(e["resolve"] + 0.1, 784, 0.7); tom(e["cresce2"], 880, 0.5); sopro(e["compra2"] - 0.08, 0.26, 0.6); boom(e["dois"], 0.8); tom(e["dois"], 988, 0.5); sopro(e["vai"], 0.32, 0.7); boom(e["vai"] + 0.30, 0.9)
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
