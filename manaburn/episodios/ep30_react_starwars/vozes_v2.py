"""MB-EP30 v2 · monta a faixa de voz a partir das duas gerações do ElevenLabs (08/12/2026, 290 + 284 créditos) e escreve plano.json
(início/fim de cada fala no vídeo + eventos visuais). Cortes pelas marcas de palavra do ElevenLabs; atempo ATEMPO; pausa GAP entre falas."""
import json, subprocess, numpy as np, scipy.io.wavfile as wf, os
SR = 48000; WK = "/home/user/work"; ATEMPO = float(os.environ.get("ATEMPO", 1.15)); GAP = 0.10
# id, faixa, a, b (s na faixa), texto no ecrã (*x* = amarelo), estado das personagens
L = [("B1", "burn", 0.137, 1.88, "Isso é Magic ou Star Wars?!", "choque"),
     ("M1", "mana", 0.08, 2.16, "Os dois. E é *oficial*.", "manafala"),
     ("B2", "burn", 2.067, 5.44, "*2027*?! Eu já quero um Vader comandante!", "quer"),
     ("M2", "mana", 2.512, 5.08, "Calma. Ainda não mostraram *nenhuma carta*.", "calma"),
     ("B3", "burn", 5.67, 11.76, "Tá, mas dá pra chutar: Vader *preto e vermelho*, sacrificando as próprias criaturas pra ficar mais forte.", "quer"),
     ("M3", "mana", 5.36, 10.8, "Então o meu chute: Yoda *verde e branco*, pequenininho, protegendo o time todo.", "manafala"),
     ("M4", "mana", 10.96, 15.68, "Mas, por agora, é só o anúncio: a jornada começa em *2027*.", "manafala"),
     ("B4", "burn", 11.84, 13.28, "Eu voto *GENIAL*!", "genial"),
     ("M5", "mana", 15.76, 17.84, "Eu desconfio... e *você*?", "desconf"),
     ("B5", "burn", 13.333, 15.04, "Quando sair, escaneia no *BINDER*.", "olha")]
def load(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", f"{WK}/voz/{f}.mp3", "-af", f"atempo={ATEMPO}",
                          "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
t = 0.0; out = []; falas = []
for sid, f, a, b, txt, est in L:
    x = load(f, max(0, a - 0.04), b + 0.10)
    if sid == "B5": t += 0.25                                         # respiro antes do scanner
    falas.append([sid, "B" if f == "burn" else "M", round(t + 0.03, 3), round(t + len(x) / SR - 0.06, 3), txt, est])
    out.append((t, x)); t += len(x) / SR + GAP
N = int((t + 3) * SR); v = np.zeros(N, np.float32)
for s, x in out: v[int(s * SR): int(s * SR) + len(x)] += x
F = {k[0]: k for k in falas}
b2 = F["B2"]; sete = b2[2] + (3.04 - 2.067 + 0.04) / ATEMPO          # «…sete» dito → zoom no 2027
ev = {"pausa": F["M1"][2] - 0.05, "zoom": sete - 0.35, "zoom_fim": sete + 0.05, "palpite_b": F["B3"][2] - 0.05, "palpite_m": F["M3"][2] - 0.05,
      "replay": F["M4"][2] - 0.05, "ab": F["B4"][2] - 0.1, "voto_b": F["B4"][2] + (12.4 - 11.84 + 0.04) / ATEMPO,
      "voto_m": F["M5"][2] + 0.1, "scan": F["B5"][2] - 0.25}
ev["logo"] = max(F["B5"][3] + 0.35, ev["scan"] + 2.4)
tot = ev["logo"] + (3.866667 - 1.5)
wf.write(f"{WK}/voz/voz.wav", SR, np.stack([v, v], 1)[: int(tot * SR)])
json.dump({"falas": falas, "eventos": {k: round(x, 3) for k, x in ev.items()}, "total": round(tot, 3), "atempo": ATEMPO}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f[0], f[2], f[3])
print(json.dumps(ev), "total", round(tot, 2))
