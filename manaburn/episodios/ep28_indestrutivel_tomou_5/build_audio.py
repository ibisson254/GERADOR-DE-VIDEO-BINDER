"""MB-EP28 — áudio: corta as faixas pelas janelas, atempo da série, junta, trilha midnight_throttle com ducking ≥20 dB na fala.
Escreve out/plano.json (tempos por palavra na linha do tempo do vídeo), out/voz_musica.wav e out/mix_medidas.json."""
import json, math, subprocess, os
import numpy as np
from roteiro import FALAS
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.environ.get("REPO", "/home/user/repo")
SR = 48000; TEMPO = {"B": 1.06, "M": 1.08}; GAP_SAME, GAP_SWAP = 0.16, 0.10
WD = json.load(open(f"{D}/voz/words.json"))
SRC = {"B": (f"{D}/voz/burn.mp3", WD["burn"]), "M": (f"{D}/voz/mana.mp3", WD["mana"])}
JANELA = {"B1": (0.15, 3.44, 0, 8), "B2": (4.20, 6.16, 8, 12), "B3": (7.15, 10.76, 12, 22),
          "M1": (0.03, 3.96, 0, 10), "M2": (5.50, 9.22, 10, 18), "M3": (10.33, 16.83, 18, 37), "M4": (17.55, 21.786, 37, 49)}
PAUSA_EXTRA = {"M3": 0.25, "M4": 0.15}   # respiro depois do «Sobram cinco» e antes do scanner
def load(f, a, b, tp):
    raw = subprocess.run(f"ffmpeg -v error -ss {a} -to {b} -i {f} -af atempo={tp} -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
t = 0.0; voz = []; plano = []; prev = None
for sid, txt in FALAS:
    who = sid[0]; tp = TEMPO[who]; a, b, i0, i1 = JANELA[sid]; f, words = SRC[who]
    if prev is not None: t += (GAP_SAME if prev == who else GAP_SWAP) + PAUSA_EXTRA.get(sid, 0)
    x = load(f, a, b, tp); fd = int(0.012 * SR); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
    disp = txt.split(); src = words[i0:i1]; assert len(disp) == len(src), (sid, disp, src)
    ws = [(d, t + (s - a) / tp, t + (e - a) / tp) for d, (_, s, e) in zip(disp, src)]
    plano.append({"id": sid, "who": who, "t0": t, "t1": t + len(x) / SR, "src_a": a, "tempo": tp, "words": ws})
    voz.append((int(t * SR), x)); t += len(x) / SR; prev = who
fim_voz = t; HOLD = 0.45; OUTRO = 3.866667; total = fim_voz + HOLD + OUTRO; N = int(math.ceil(total * SR))
v = np.zeros(N, np.float32)
for i, x in voz: v[i:i + len(x)] += x
mus = np.frombuffer(subprocess.run(f"ffmpeg -v error -i {REPO}/manaburn/musica.mp3 -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout, np.float32).copy()
while len(mus) < N: mus = np.concatenate([mus, mus])
mus = mus[:N]
rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12))
mask = np.zeros(N, np.float32)
for p in plano:
    for _, s, e in p["words"]: mask[int(max(0, s - .05) * SR):int((e + .05) * SR)] = 1
k = int(0.12 * SR); mask = np.clip(np.convolve(mask, np.ones(k) / k, "same") * 1.4, 0, 1)
vr, mr = rms(v[mask > .5]), rms(mus)
g = vr / mr * 10 ** (-11 / 20) + (vr / mr * 10 ** (-22 / 20) - vr / mr * 10 ** (-11 / 20)) * mask
tt = np.arange(N) / SR
musf = mus * g * np.clip((total - tt) / 1.6, 0, 1) * np.clip(tt / 0.25, 0, 1)
np.save(f"{D}/out/voz.npy", v); np.save(f"{D}/out/mus.npy", musf); np.save(f"{D}/out/mask.npy", mask)
json.dump(plano, open(f"{D}/out/plano.json", "w"), indent=1, ensure_ascii=False)
json.dump({"fim_voz_s": round(fim_voz, 3), "duracao_s": round(total, 3)}, open(f"{D}/out/mix_medidas.json", "w"), indent=1)
print("fim da voz", round(fim_voz, 2), "total", round(total, 2))
