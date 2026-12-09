"""MB-ESP06 · faixa de voz a partir das duas gerações do ElevenLabs (09/12/2026 ~02:04 UTC; Burn 187 + Mana 260 = 447 créditos)
e plano.json. Cortes pelas marcas de palavra do ElevenLabs; sem atempo (homenagem, ritmo calmo); cada fala entra no tempo do roteiro do fundador."""
import json, subprocess, numpy as np, scipy.io.wavfile as wf
SR = 48000; WK = "/home/user/work"
# id, faixa, a, b (s na faixa), início no vídeo, texto no ecrã, estado
L = [("B1", "burn", 0.40, 1.68, 0.35, "Frank Miller morreu.", "burnfala"),
     ("M1", "mana", 0.08, 2.00, None, "E deixou uma carta no *Magic*.", "manafala"),
     ("M2", "mana", 2.37, 4.96, 4.00, "Ele quebrou o *Demolidor* para reconstruir o homem.", "manafala"),
     ("B2", "burn", 2.22, 4.72, 11.00, "Fez o *Batman* velho, brutal e humano.", "burnfala"),
     ("M3", "mana", 5.41, 7.76, 19.20, "Em *Sin City*, preto e branco bastavam.", "manafala"),
     ("B3", "burn", 5.09, 7.68, 27.80, "Em *300*, transformou espartanos em mito.", "burnfala"),
     ("M4", "mana", 8.00, 11.12, 36.00, "No Magic, assinou *Fight to the Death* com Klaus Janson.", "olha"),
     ("B4", "burn", 8.05, 11.04, 43.80, "Bloqueou ou foi bloqueado: *ninguém sai vivo*.", "aponta"),
     ("M5", "mana", 11.52, 14.64, 51.20, "Obrigado, Frank. A tua arte fica na *coleção*.", "olha")]
def load(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"{WK}/voz/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
falas, out, fim = [], [], 0.0
for sid, f, a, b, t0, txt, est in L:
    x = load(f, max(0, a - 0.04), b + 0.12); t = fim + 0.18 if t0 is None else t0
    falas.append([sid, "B" if f == "burn" else "M", round(t + 0.03, 3), round(t + len(x) / SR - 0.08, 3), txt, est]); out.append((t, x)); fim = t + len(x) / SR
F = {k[0]: k for k in falas}
ev = {"choque": round(F["B4"][2] + (9.88 - 8.05) - 0.05, 3), "scan": 50.0, "logo": round(max(56.6, F["M5"][3] + 1.2), 3)}
tot = ev["logo"] + (3.866667 - 1.5)
v = np.zeros(int((tot + 1) * SR), np.float32)
for s, x in out: v[int(s * SR): int(s * SR) + len(x)] += x
wf.write(f"{WK}/voz/voz.wav", SR, np.stack([v, v], 1)[: int(tot * SR)])
json.dump({"falas": falas, "eventos": dict(ev, dd=3.95), "total": round(tot, 3)}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f[0], f[2], f[3])
print(ev, round(tot, 2))
