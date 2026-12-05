"""MB-EP27 «Uma fetch. Treze.» — formato só narração (sem sala/TV SAL).
Áudio: corta as faixas, aplica atempo da série, junta, mistura a trilha com ducking.
Vídeo: carta real grande sobre fundo desfocado da arte, caixa cinza de informação,
legenda palavra a palavra, etiqueta de quem fala, contador de vida (EXEMPLO), CTA.
"""
import json, math, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from timing import SEG, JANELA

W, H, FPS = 1080, 1920, 30
SR = 48000
TEMPO = {"B": 1.06, "M": 1.12}
GAP_SAME, GAP_SWAP = 0.16, 0.10
REPO = "/home/claude/repo"
OUT = "/home/claude/ep27/out"; os.makedirs(OUT, exist_ok=True)

def sh(c): subprocess.run(c, shell=True, check=True)

# ---------- áudio ----------
def load(f, a, b, tempo):
    raw = subprocess.run(f"ffmpeg -v error -ss {a} -to {b} -i {f} -af atempo={tempo} -ac 1 -ar {SR} -f f32le -",
                         shell=True, check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()

t = 0.0; voz = []; plano = []; prev = None
for sid, f, words in SEG:
    who = sid[0]; tp = TEMPO[who]; a, b = JANELA[sid]
    if prev is not None: t += GAP_SAME if prev == who else GAP_SWAP
    x = load(f, a, b, tp)
    n = int(len(x)); fade = int(0.012 * SR); x[:fade] *= np.linspace(0, 1, fade); x[-fade:] *= np.linspace(1, 0, fade)
    ws = [(w, t + (s - a) / tp, t + (e - a) / tp) for w, s, e in words]
    plano.append({"id": sid, "who": who, "t0": t, "t1": t + n / SR, "src_a": a, "tempo": tp, "words": ws})
    voz.append((int(t * SR), x)); t += n / SR; prev = who
fim_voz = t
HOLD = 0.45
OUTRO = 3.866667
total = fim_voz + HOLD + OUTRO
N = int(math.ceil(total * SR))
v = np.zeros(N, np.float32)
for i, x in voz: v[i:i + len(x)] += x

# trilha midnight_throttle com ducking pela fala
mus = subprocess.run(f"ffmpeg -v error -i {REPO}/manaburn/musica.mp3 -ac 1 -ar {SR} -f f32le -", shell=True, check=True,
                     capture_output=True).stdout
mus = np.frombuffer(mus, np.float32).copy()
while len(mus) < N: mus = np.concatenate([mus, mus])
mus = mus[:N]
def rms(x): return float(np.sqrt(np.mean(x ** 2) + 1e-12))
speech_mask = np.zeros(N, np.float32)
for p in plano:
    for _, s, e in p["words"]:
        speech_mask[int(max(0, s - .05) * SR):int((e + .05) * SR)] = 1
# suavizar a máscara (ataque/release ~120 ms)
k = int(0.12 * SR); ker = np.ones(k) / k
speech_mask = np.clip(np.convolve(speech_mask, ker, "same") * 1.4, 0, 1)
voz_rms = rms(v[speech_mask > .5])
mus_rms = rms(mus)
g_fala = voz_rms / mus_rms * 10 ** (-21.5 / 20)
g_pausa = voz_rms / mus_rms * 10 ** (-11 / 20)
g = g_pausa + (g_fala - g_pausa) * speech_mask
# depois da voz: trilha sobe para o nível de pausa e faz fade no fecho
tt = np.arange(N) / SR
fo = np.clip((total - tt) / 1.6, 0, 1)
fi = np.clip(tt / 0.25, 0, 1)
musf = mus * g * fo * fi
mix = v + musf
import pyloudnorm as pyln
from scipy.ndimage import minimum_filter1d, uniform_filter1d
meter = pyln.Meter(SR)
LU = lambda x: meter.integrated_loudness(np.stack([x, x], 1).astype(np.float64))  # estéreo igual ao ficheiro final
lim = 10 ** (-2.3 / 20)
L0 = LU(mix[:int(fim_voz * SR)])
G = 10 ** ((-14 - L0) / 20)
for _ in range(15):
    req = np.minimum(1.0, lim / (np.abs(mix * G) + 1e-9))
    env = minimum_filter1d(req, int(0.008 * SR))
    env = uniform_filter1d(env, int(0.004 * SR))
    env = np.minimum(env, minimum_filter1d(req, int(0.002 * SR)))
    mixG = mix * G * env
    Lc = LU(mixG[:int(fim_voz * SR)])
    if abs(Lc + 14) < 0.2: break
    G *= 10 ** ((-14 - Lc) / 20)
L_final = LU(mixG[:int(fim_voz * SR)])
v_n = v * G * env; m_n = musf * G * env
mix = np.clip(mixG, -lim, lim)
fala = speech_mask > .9
medidas = {"lufs_integrado_ate_fim_voz": round(L_final, 2),
           "lufs_integrado_total": round(LU(mix), 2),
           "pico_dbfs": round(20 * math.log10(np.max(np.abs(mix))), 2),
           "voz_sobre_trilha_na_fala_db": round(20 * math.log10(rms(v_n[fala]) / rms(m_n[fala])), 1),
           "duracao_s": round(total, 3), "fim_voz_s": round(fim_voz, 3)}
print(medidas)
json.dump(medidas, open(f"{OUT}/mix_medidas.json", "w"), indent=1)
import scipy.io.wavfile as wf
wf.write(f"{OUT}/audio.wav", SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
json.dump(plano, open(f"{OUT}/plano.json", "w"), indent=1, ensure_ascii=False)
