"""MB-EP28 v2 — áudio do corte de retenção: novas faixas de 07/12 18:01 (431 créditos) + frase do scanner da faixa de 17:19.
Corta silêncios internos, atempo Burn 1,15 / Mana 1,18, junta com 0,06 s entre falas, trilha com ducking ≥20 dB,
efeitos só nas batidas da conta e na queda da vida; −14 LUFS, limitador −2,3 dBFS. Escreve out/plano_v2.json e out/audio_v2.wav."""
import json, math, os, subprocess, sys
import numpy as np, pyloudnorm as pyln, scipy.io.wavfile as wf
from scipy.ndimage import minimum_filter1d, uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.environ.get("REPO", "/home/user/repo"); SR = 48000
W1 = json.load(open(f"{D}/voz/words.json")); W2 = json.load(open(f"{D}/voz/words_v2.json"))
SRC = {"b2": (f"{D}/voz/burn_v2.mp3", W2["burn_v2"], 1.15), "m2": (f"{D}/voz/mana_v2.mp3", W2["mana_v2"], 1.18),
       "m1": (f"{D}/voz/mana.mp3", W1["mana"], 1.18)}
# (id, faixa, peças da origem (s), legenda com *palavras-chave*)
SEGS = [("L1", "b2", [(0.15, 1.92), (2.08, 2.86)], "Ele bloqueou com um indestrutível. Quantos *entram?*"),
        ("L2", "m2", [(0.03, 1.36), (1.48, 2.90)], "Toski é *um* por *um* e *indestrutível.*"),
        ("L3", "m2", [(4.34, 7.34)], "Mas a Bocarra é *seis* por *seis* e *atropela.*"),
        ("L4", "m2", [(8.49, 10.47)], "*Seis* menos *um:* entram *cinco.*"),
        ("L5", "m2", [(11.26, 12.26), (12.50, 13.88)], "Toski *vive.* O jogador toma *cinco.*"),
        ("L6", "m2", [(14.52, 17.80)], "Indestrutível *sobrevive,* mas não segura o *excesso.*"),
        ("L7", "b2", [(4.05, 7.72)], "Na sua mesa, indestrutível devia segurar tudo: *sim* ou *não?*"),
        ("L8", "m1", [(17.55, 21.786)], "Escaneei os dois no *BINDER.* A mesa esquece; a coleção, *não.*")]
if os.environ.get("SEM_SCANNER") == "1": SEGS = SEGS[:-1]
GAP = 0.06
def load(f, a, b, tp):
    raw = subprocess.run(f"ffmpeg -v error -ss {a} -to {b} -i {f} -af atempo={tp} -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); fd = int(0.01 * SR); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd); return x
t = 0.0; voz = []; plano = []
for sid, src, pecas, txt in SEGS:
    f, words, tp = SRC[src]; disp = txt.split(); t0 = t
    # palavras da origem que caem nas peças (pela ordem), alinhadas com a legenda
    cand = [w for w in words if any(a - 0.1 <= w[1] <= b for a, b in pecas)]
    assert len(cand) == len(disp), (sid, [c[0] for c in cand], disp)
    ws = []; k = 0; cursor = t
    for a, b in pecas:
        x = load(f, a, b, tp); voz.append((int(cursor * SR), x))
        while k < len(cand) and cand[k][1] <= b:
            s, e = max(cand[k][1], a), min(cand[k][2], b); ws.append((disp[k], cursor + (s - a) / tp, cursor + (e - a) / tp)); k += 1
        cursor += len(x) / SR
    plano.append({"id": sid, "t0": t0, "t1": cursor, "words": ws}); t = cursor + GAP
fim = plano[-1]["t1"]; LOOP = 0.0 if os.environ.get("SEM_LOOP") == "1" else 1.5
FECHO = 0.15 + 3.866667 if os.environ.get("FECHO_PADRAO") == "1" else 0.25
total = fim + FECHO + LOOP; N = int(math.ceil(total * SR))
v = np.zeros(N, np.float32)
for i, x in voz: v[i:i + len(x)] += x
mus = np.frombuffer(subprocess.run(f"ffmpeg -v error -i {REPO}/manaburn/musica.mp3 -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout, np.float32).copy()
while len(mus) < N: mus = np.concatenate([mus, mus])
mus = mus[:N]; rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12))
mask = np.zeros(N, np.float32)
for p in plano:
    for _, s, e in p["words"]: mask[int(max(0, s - .05) * SR):int((e + .05) * SR)] = 1
k = int(0.12 * SR); mask = np.clip(np.convolve(mask, np.ones(k) / k, "same") * 1.4, 0, 1)
vr, mr = rms(v[mask > .5]), rms(mus)
g = vr / mr * (10 ** (-12 / 20) + (10 ** (-23 / 20) - 10 ** (-12 / 20)) * mask)
tt = np.arange(N) / SR; m = mus * g * np.clip(tt / 0.15, 0, 1) * np.clip((total - tt) / 0.5, 0, 1)
json.dump(plano, open(f"{D}/out/plano_v2.json", "w"), indent=1, ensure_ascii=False)
# efeitos: batidas da conta e queda da vida
sys.argv = ["x"]; sys.path.insert(0, D); import render_v2 as R
fx = np.zeros(N, np.float32)
def clique(d=0.07): x = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * 1300 * x) * np.exp(-x * 60)).astype(np.float32)
def thump(d=0.4, f0=65):
    x = np.arange(int(SR * d)) / SR; f = f0 * (1 + 1.5 * np.exp(-x * 18)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)).astype(np.float32)
def put(sig, t, db):
    sig = sig * vr * 10 ** (db / 20) / (rms(sig) + 1e-9); i = int(max(0, t) * SR); j = min(N, i + len(sig)); fx[i:j] += sig[:j - i]
put(clique(), R.T("L4", "seis"), -15); put(clique(), R.T("L4", "menos"), -15); put(thump(), R.T("L4", "cinco"), -10)
put(thump(0.45, 55), R.T("L5") + 0.9, -12)
mix = v + m + fx; meter = pyln.Meter(SR); LU = lambda x: meter.integrated_loudness(np.stack([x, x], 1).astype(np.float64))
lim = 10 ** (-2.3 / 20); G = 10 ** ((-14 - LU(mix[:int(fim * SR)])) / 20)
for _ in range(15):
    req = np.minimum(1.0, lim / (np.abs(mix * G) + 1e-9))
    env = np.minimum(uniform_filter1d(minimum_filter1d(req, int(0.008 * SR)), int(0.004 * SR)), minimum_filter1d(req, int(0.002 * SR)))
    mg = mix * G * env; Lc = LU(mg[:int(fim * SR)])
    if abs(Lc + 14) < 0.2: break
    G *= 10 ** ((-14 - Lc) / 20)
out = np.clip(mg, -lim, lim); fala = mask > .9
med = {"fim_voz_s": round(fim, 3), "duracao_s": round(total, 3), "lufs_ate_fim_voz": round(float(Lc), 2),
       "pico_dbfs": round(20 * math.log10(float(np.max(np.abs(out)))), 2), "voz_sobre_trilha_db": round(20 * math.log10(rms(v[fala]) / rms(m[fala])), 1),
       "cinco_s": round(R.T("L4", "cinco"), 2)}
json.dump(med, open(f"{D}/out/mix_v2.json", "w"), indent=1); print(med)
wf.write(f"{D}/out/audio_v2.wav", SR, (np.stack([out, out], 1) * 32767).astype(np.int16))
