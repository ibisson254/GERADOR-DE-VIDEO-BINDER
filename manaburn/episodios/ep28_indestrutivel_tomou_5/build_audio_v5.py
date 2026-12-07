"""MB-EP28 v5 — áudio da MONTAGEM FINAL 10/10 (fundador 07/12/2026 19:28): 18–19 s, payoff até 7 s.
Reaproveita as faixas de 18:01 (sem créditos novos) cortando só silêncios reais medidos pela energia
(10 ms, < −45 dBFS); atempo Burn 1,50 / Mana 1,45 até à conta, 1,30 na conta e na regra, 1,35 na pergunta.
Fala do scanner: voz/scan.mp3 (geração nova) se existir; sem ela o bloco fica só com música.
Efeitos só no bloqueio (0,4 s), nas batidas da equação e na queda da vida. −14 LUFS, limitador −2,3 dBFS.
Escreve out/plano_v5.json e out/audio_v5.wav."""
import json, math, os, subprocess
import numpy as np, pyloudnorm as pyln, scipy.io.wavfile as wf
from scipy.ndimage import minimum_filter1d, uniform_filter1d
D = os.path.dirname(os.path.abspath(__file__)); REPO = os.environ.get("REPO", "/home/user/repo"); SR = 48000
W2 = json.load(open(f"{D}/voz/words_v2.json"))
SRC = {"b2": (f"{D}/voz/burn_v2.mp3", W2["burn_v2"]), "m2": (f"{D}/voz/mana_v2.mp3", W2["mana_v2"])}
if os.path.exists(f"{D}/voz/words_scan.json"): SRC["sc"] = (f"{D}/voz/scan.mp3", json.load(open(f"{D}/voz/words_scan.json")))
# (id, faixa, peças (s), atempo, pausa depois, texto)
SEGS = [("L1", "b2", [(0.15, 1.92), (2.08, 2.86)], 1.50, 0.05, "Ele bloqueou com um indestrutível. Quantos entram?"),
        ("L2", "m2", [(0.03, 1.36), (1.46, 2.90)], 1.45, 0.05, "Toski é um por um e indestrutível."),
        ("L3", "m2", [(4.34, 5.17), (5.27, 6.47), (6.54, 7.34)], 1.45, 0.05, "Mas a Bocarra é seis por seis e atropela."),
        ("L4", "m2", [(8.49, 9.28), (9.58, 10.47)], 1.30, 0.30, "Seis menos um: entram cinco."),
        ("L5", "m2", [(11.26, 12.26), (14.52, 16.03), (16.22, 17.80)], 1.30, 0.15, "Toski vive. Indestrutível sobrevive, mas não segura o excesso."),
        ("L7", "b2", [(4.05, 6.96), (7.04, 7.72)], 1.35, 0.15, "Na sua mesa, indestrutível devia segurar tudo: sim ou não?")]
SCAN_DUR = float(os.environ.get("SCAN_DUR", 3.6)); LOGO = os.environ.get("LOGO") == "1"
LOOP_DUR = (3.866667 - 1.5) if LOGO else 1.6   # v6: parte da logo do fecho padrão (1,5–3,87 s) no lugar do loop
def load(f, a, b, tp):
    raw = subprocess.run(f"ffmpeg -v error -ss {a} -to {b} -i {f} -af atempo={tp} -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); fd = int(0.008 * SR); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd); return x
voz = []; plano = []
def falar(sid, src, pecas, tp, t, txt):
    f, words = SRC[src]; disp = txt.split()
    cand = [w for w in words if any(a - 0.1 <= w[1] <= b for a, b in pecas)]
    assert len(cand) == len(disp), (sid, [c[0] for c in cand], disp)
    ws = []; k = 0; cur = t
    for a, b in pecas:
        x = load(f, a, b, tp); voz.append((int(cur * SR), x))
        while k < len(cand) and cand[k][1] <= b:
            s, e = max(cand[k][1], a), min(cand[k][2], b); ws.append((disp[k], cur + (s - a) / tp, cur + (e - a) / tp)); k += 1
        cur += len(x) / SR
    plano.append({"id": sid, "t0": t, "t1": cur, "words": ws}); return cur
t = 0.06
for sid, src, pecas, tp, gap, txt in SEGS: t = falar(sid, src, pecas, tp, t, txt) + gap
SCAN_T = t; LOOP_T = SCAN_T + SCAN_DUR; total = LOOP_T + LOOP_DUR
if "sc" in SRC:
    ws = SRC["sc"][1]; a, b = ws[0][1] - 0.05, ws[-1][2] + 0.08; tp = max(1.0, (b - a) / (2.75 if LOGO else 2.9))
    falar("L8", "sc", [(a, b)], round(tp, 3), SCAN_T + (0.12 if LOGO else 0.35), "Escaneia as suas cartas no Binder e organiza a coleção.")
N = int(math.ceil(total * SR)); v = np.zeros(N, np.float32)
for i, x in voz: v[i:i + len(x)] += x[:N - i]
mus = np.frombuffer(subprocess.run(f"ffmpeg -v error -i {REPO}/manaburn/musica.mp3 -ac 1 -ar {SR} -f f32le -", shell=True, check=True, capture_output=True).stdout, np.float32).copy()
while len(mus) < N: mus = np.concatenate([mus, mus])
mus = mus[:N]; rms = lambda x: float(np.sqrt(np.mean(x ** 2) + 1e-12))
mask = np.zeros(N, np.float32)
for p in plano:
    for _, s, e in p["words"]: mask[int(max(0, s - .05) * SR):int((e + .05) * SR)] = 1
k = int(0.12 * SR); mask = np.clip(np.convolve(mask, np.ones(k) / k, "same") * 1.4, 0, 1)
vr, mr = rms(v[mask > .5]), rms(mus)
g = vr / mr * (10 ** (-12 / 20) + (10 ** (-23 / 20) - 10 ** (-12 / 20)) * mask)
tt = np.arange(N) / SR; m = mus * g * np.clip(tt / 0.05, 0, 1)
fim_voz = max(p["t1"] for p in plano)
def T(sid, w=None):
    p = next(q for q in plano if q["id"] == sid)
    if w is None: return p["t0"]
    return next(s for x, s, e in p["words"] if x.lower().startswith(w.lower()))
fx = np.zeros(N, np.float32)
def clique(d=0.07): x = np.arange(int(SR * d)) / SR; return (np.sin(2 * np.pi * 1300 * x) * np.exp(-x * 60)).astype(np.float32)
def thump(d=0.4, f0=65):
    x = np.arange(int(SR * d)) / SR; f = f0 * (1 + 1.5 * np.exp(-x * 18)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 7)).astype(np.float32)
def put(sig, t, db):
    sig = sig * vr * 10 ** (db / 20) / (rms(sig) + 1e-9); i = int(max(0, t) * SR); j = min(N, i + len(sig)); fx[i:j] += sig[:j - i]
EV = {"bloqueio": 0.40, "seis": T("L4", "seis"), "menos": T("L4", "menos"), "igual5": T("L4", "entram"), "vida": T("L4", "cinco") + 0.12}
put(thump(0.45, 55), EV["bloqueio"], -9); put(clique(), EV["seis"], -15); put(clique(), EV["menos"], -15)
put(thump(), EV["igual5"], -10); put(thump(0.35, 48), EV["vida"], -13)
mix = v + m + fx; meter = pyln.Meter(SR); LU = lambda x: meter.integrated_loudness(np.stack([x, x], 1).astype(np.float64))
lim = 10 ** (-2.3 / 20); G = 10 ** ((-14 - LU(mix)) / 20)
for _ in range(15):
    req = np.minimum(1.0, lim / (np.abs(mix * G) + 1e-9))
    env = np.minimum(uniform_filter1d(minimum_filter1d(req, int(0.008 * SR)), int(0.004 * SR)), minimum_filter1d(req, int(0.002 * SR)))
    mg = mix * G * env; Lc = LU(mg)
    if abs(Lc + 14) < 0.2: break
    G *= 10 ** ((-14 - Lc) / 20)
out = np.clip(mg, -lim, lim)
# fecho em loop: últimos 0,25 s em fade para o nível do quadro 0 (a pancada volta no início)
fl = int((0.6 if LOGO else 0.25) * SR); out[-fl:] *= np.linspace(1, 0.0 if LOGO else 0.35, fl)
fala = mask > .9
med = {"duracao_s": round(total, 3), "scanner_t0": round(SCAN_T, 3), "loop_t0": round(LOOP_T, 3), "fim_voz_s": round(fim_voz, 3),
       "igual5_s": round(EV["igual5"], 2), "cinco_s": round(T("L4", "cinco"), 2), "lufs": round(float(Lc), 2),
       "pico_dbfs": round(20 * math.log10(float(np.max(np.abs(out)))), 2), "voz_sobre_trilha_db": round(20 * math.log10(rms(v[fala]) / rms(m[fala])), 1),
       "voz_scanner": "sc" in SRC, "eventos": {k: round(x, 3) for k, x in EV.items()}}
med["logo"] = LOGO; med["scan_dur"] = SCAN_DUR
json.dump({"falas": plano, **med}, open(f"{D}/out/plano_v5.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(med, ensure_ascii=False))
wf.write(f"{D}/out/audio_v5.wav", SR, (np.stack([out, out], 1) * 32767).astype(np.int16))
