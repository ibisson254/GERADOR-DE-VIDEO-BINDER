"""MB-VIT03 · plano: põe as falas na linha do tempo. Uso: python3 plano.py <trabalho>
Base: plano da MB-VIT02. Com <trabalho>/words.json + audio/burn.mp3 e mana.mp3 corta pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima 16 caracteres/s (medido no MB-VIT01)."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0
# Roteiro do fundador (19/12/2026 09:50 UTC), sem mudanças de texto. Falas 4 e 5 sem voz no roteiro: Burn pergunta, Mana fecha.
L = [("F1", "mana", "Liberaram ele dia *catorze.* O preço *disparou.*", 0.0, 0),
     ("F2", "burn", "*Dois* dólares. *Quatorze* agora. Por *quê?*", 0.30, 0),
     ("F3", "mana", "*Sete* de mana. Entra, e para *cada* oponente *destrói* um permanente que não seja criatura.", 0.30, 0),
     ("F4", "burn", "Na sua mesa: A *entra,* ou B *banido* de novo?", 0.35, 0.15),
     ("F5", "mana", "Todo dia um número *absurdo* de Magic. Segue o *BINDER.*", 0.25, 0)]
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json")) if tem_voz else None
pos = {"burn": 0, "mana": 0}; t = 0.12; falas = []; segs = []
def corta(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{WK}/audio/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
_fx = {}
def ataque(voz, t0, limite):
    if voz not in _fx: _fx[voz] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{WK}/audio/{voz}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32)
    x = _fx[voz]; h = int(0.01 * SR); k = int(t0 * 100)
    while k / 100 > limite and np.sqrt(np.mean(x[k * h:(k + 1) * h] ** 2)) > 10 ** (-45 / 20): k -= 1
    return max(limite, k / 100 - 0.02)
def nivela(x):
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
for fid, voz, txt, antes, depois in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[voz][pos[voz]:pos[voz] + len(ws)]; pos[voz] += len(ws)
        fon = {"báinder": "binder", "á": "a", "bê": "b", "májic": "magic"}
        norm = lambda s: (lambda x: fon.get(x, x))(re.sub(r"\W", "", s).lower())
        assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = Wd[voz][pos[voz] - len(ws) - 1][2] + 0.12 if pos[voz] > len(ws) else 0.0
        a = ataque(voz, mk[0][1], ant); b = mk[-1][2] + 0.10; x = nivela(corta(voz, a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": voz, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].startswith(w)][n][1]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
OUTRO = 3.867  # comum/outro/outro_binder_916.mp4, inteiro, a partir da fala 5 (roteiro: «FOLLOW + scanner real»)
ev = dict(selo=0.0, c_preco=c("F2"), p_antes=pal("F2", "Dois"), p_depois=pal("F2", "Quatorze"), p_porque=pal("F2", "Por"),
          c_mesa=c("F3"), custo=pal("F3", "Sete") - 0.05, entra=pal("F3", "Entra") - 0.05, destroi=pal("F3", "destrói"),
          c_ab=c("F4"), ab_A=pal("F4", "A"), ab_B=pal("F4", "B"), c_outro=c("F5"))
TOT = round(max(F["F5"]["fim"] + 0.2, ev["c_outro"] + OUTRO), 3)
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["voz"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
for v in ("burn", "mana"): print(v, sum(len(x[2].replace("*", "")) for x in L if x[1] == v), "caracteres")
print("eventos", ev); print("TOTAL", TOT)
