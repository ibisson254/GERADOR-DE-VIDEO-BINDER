"""MB-ESP06 v2 · mesmas gerações do ElevenLabs da v1 (0 créditos novos), cortadas pelas marcas de palavra e postas nos tempos do roteiro v2 (40 s)."""
import json, subprocess, numpy as np, scipy.io.wavfile as wf
SR = 48000; WK = "/home/user/work"
L = [("B1", "burn", 0.40, 1.68, 0.15, "Frank Miller morreu.", "burnfala"),
     ("M1", "mana", 0.08, 2.00, 1.72, "E deixou uma carta no *Magic*.", "manafala"),
     ("M2", "mana", 2.37, 4.96, 4.15, "Ele quebrou o *Demolidor* para reconstruir o homem.", "manafala"),
     ("B2", "burn", 2.22, 4.72, 9.45, "Fez o *Batman* velho, brutal e humano.", "burnfala"),
     ("M3", "mana", 5.41, 7.76, 15.35, "Em *Sin City*, preto e branco bastavam.", "manafala"),
     ("B3", "burn", 5.09, 7.68, 21.35, "Em *300*, transformou espartanos em mito.", "burnfala"),
     ("M4", "mana", 8.00, 11.12, 26.50, "No Magic, assinou *Fight to the Death* com Klaus Janson.", "manafala"),
     ("B4", "burn", 8.05, 11.04, 32.40, "Bloqueou ou foi bloqueado: *ninguém sai vivo*.", "aponta"),
     ("M5", "mana", 11.52, 12.62, 37.60, "Obrigado, Frank.", "manafala")]
def load(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"{WK}/voz/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.012 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
TOT = 40.0; v = np.zeros(int(TOT * SR), np.float32); falas = []
for sid, f, a, b, t, txt, est in L:
    x = load(f, max(0, a - 0.04), b + 0.12); i = int(t * SR); v[i:i + len(x)] += x[:len(v) - i]
    falas.append([sid, "B" if f == "burn" else "M", round(t + 0.03, 3), round(t + len(x) / SR - 0.08, 3), txt, est])
F = {k[0]: k for k in falas}
ev = {"dd": 3.75, "dkr": 9.0, "y1": 12.0, "sin": 15.0, "s300": 21.0, "carta": 26.0, "credito": round(F["M4"][2] + (10.32 - 8.0) - 0.25, 3),
      "combate": 32.0, "choque": round(F["B4"][2] + (9.88 - 8.05) - 0.05, 3), "fim": 37.0}
wf.write(f"{WK}/voz/voz2.wav", SR, np.stack([v, v], 1))
json.dump({"falas": falas, "eventos": ev, "total": TOT}, open(f"{WK}/plano2.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f[0], f[2], f[3])
print(ev)
