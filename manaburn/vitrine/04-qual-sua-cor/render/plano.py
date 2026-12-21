"""MB-VIT04 v4 (cartas do fundador, primeira impressão; F10 com a curiosidade da Alpha) «A cor que você mais gosta» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT02. Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/burn.mp3 e mana.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s, medido no MB-VIT01) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0
# (id, voz, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "burn", "A cor de Magic que você mais gosta diz *muito* sobre você. *Um:* vermelho, o *explosivo.*", 0.0, 0),
     ("F2", "mana", "Lightning Bolt. *Uma* mana, *três* de dano, agora. Ele não espera nem o *combate.*", 0.28, 0),
     ("F3", "burn", "*Dois:* azul, o *controlador.*", 0.45, 0),
     ("F4", "mana", "Counterspell. Anula a mágica alvo. Desde *1993,* a resposta dele é *não.*", 0.28, 0),
     ("F5", "burn", "*Três:* preto, o *ambicioso.*", 0.45, 0),
     ("F6", "mana", "Dark Ritual. Paga *uma,* ganha *três.* E quer gastar tudo *agora.*", 0.28, 0),
     ("F7", "burn", "*Quatro:* branco, o *justiceiro.*", 0.45, 0),
     ("F8", "mana", "Akroma. Proteção contra *preto* e *vermelho:* imune justamente a quem ele *julga.*", 0.28, 0),
     ("F9", "burn", "*Cinco:* verde, o *apressado.*", 0.45, 0),
     ("F10", "mana", "Birds of Paradise. Joga no turno *um,* e no dois já tem mana de qualquer cor. Na Alpha, o texto nem *dizia* isso.", 0.28, 0.1),
     ("F11", "burn", "*A:* me achei aqui. *B:* lembrei de um amigo e vou mandar pra ele.", 0.40, 0)]
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json")) if tem_voz else None
pos = {"burn": 0, "mana": 0}; t = 0.12; falas = []; segs = []
def corta(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{WK}/audio/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
_fx = {}
def ataque(voz, t0, limite):
    """início real da fala: recua da marca do ElevenLabs até ao último silêncio (< −45 dB) antes dela."""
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
        fon = {"láitinin": "lightning", "bôlt": "bolt", "cáunterspel": "counterspell", "dárk": "dark", "rítual": "ritual", "acrôma": "akroma", "bârds": "birds", "óv": "of", "páradais": "paradise", "mégic": "magic", "médjic": "magic", "álfa": "alpha", "á": "a", "bê": "b"}
        norm = lambda s: (lambda x: fon.get(x, x))(re.sub(r"\W", "", s).lower())
        assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = Wd[voz][pos[voz] - len(ws) - 1][2] + 0.12 if pos[voz] > len(ws) else 0.0
        a = ataque(voz, mk[0][1], ant); b = mk[-1][2] + 0.10; x = nivela(corta(voz, a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": voz, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 1.6, 3)   # logo BINDER fica ~1,5 s depois do A/B
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].startswith(w)][n][1]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
ev = dict(gancho_fim=pal("F1", "Um:") - 0.05,
          pi_bolt=pal("F2", "Uma") - 0.05, c_counter=c("F3"), pi_counter=pal("F4", "Anula") - 0.05, c_ritual=c("F5"), pi_ritual=pal("F6", "Paga") - 0.05,
          c_akroma=c("F7"), pi_akroma=pal("F8", "Proteção") - 0.05, c_birds=c("F9"), pi_birds=pal("F10", "Joga") - 0.05, pi_birds2=pal("F10", "Na") - 0.05,
          c_fim=c("F11"), ab_A=pal("F11", "A:"), ab_B=pal("F11", "B:"), logo=F["F11"]["fim"] + 0.1)
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["voz"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
for v in ("burn", "mana"): print(v, sum(len(x[2].replace("*", "")) for x in L if x[1] == v), "caracteres")
print("TOTAL", TOT)
