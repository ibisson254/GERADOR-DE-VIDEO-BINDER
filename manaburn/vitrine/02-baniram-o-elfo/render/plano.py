"""MB-VIT02 · plano: põe as falas na linha do tempo. Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/burn.mp3 e mana.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s, medido no MB-VIT01) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0
# (id, voz, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "burn", "Baniram o *elfo.* E esse arco ainda faz dano *infinito?!*", 0.0, 0),
     ("F2", "mana", "Lê a carta. A criatura virou, um de dano em *cada* oponente.", 0.28, 0),
     ("F3", "burn", "E o elfo desvirava *sozinho!*", 0.45, 0),
     ("F4", "mana", "Por isso o Pauper baniu ele *três* *dias* depois do arco sair.", 0.28, 0),
     ("F5", "burn", "Aí entra esse *robô?*", 0.45, 0),
     ("F6", "mana", "Silver Myr. Vira e dá uma mana *azul.*", 0.28, 0),
     ("F7", "mana", "Freed from the Real. Uma azul, e ele *desvira.*", 0.40, 0),
     ("F8", "burn", "Vira, dano. Desvira. Vira, dano. Desvira. Isso não *acaba!*", 0.45, 1.5),
     ("F9", "mana", "Acaba se matarem o Myr em *resposta.*", 0.25, 0),
     ("F10", "burn", "E fecha no turno *três?*", 0.45, 0),
     ("F11", "mana", "No três são quatro manas. O combo pede *cinco.* Sem acelerar, é turno *quatro.*", 0.28, 0.2),
     ("F12", "mana", "Em junho a Wizards avisou: se o arco aprontar, pode *trocar* o banimento.", 0.45, 0),
     ("F13", "mana", "A: fica o *arco.* B: volta o *elfo.*", 0.32, 0.1),
     ("F14", "burn", "Coitado do *elfo...*", 0.30, 0)]
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json")) if tem_voz else None
pos = {"burn": 0, "mana": 0}; t = 0.12; falas = []; segs = []
def corta(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{WK}/audio/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
_fx = {}
def ataque(voz, t0, limite):
    """início real da fala: recua da marca do ElevenLabs até ao último silêncio (< −45 dB) antes dela (as marcas podem vir atrasadas)."""
    if voz not in _fx: _fx[voz] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{WK}/audio/{voz}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32)
    x = _fx[voz]; h = int(0.01 * SR); k = int(t0 * 100)
    while k / 100 > limite and np.sqrt(np.mean(x[k * h:(k + 1) * h] ** 2)) > 10 ** (-45 / 20): k -= 1
    return max(limite, k / 100 - 0.02)
def nivela(x):
    """aproxima as falas de −21 dB RMS (80 % da diferença, entre −5 e +14 dB)"""
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
for fid, voz, txt, antes, depois in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[voz][pos[voz]:pos[voz] + len(ws)]; pos[voz] += len(ws)
        fon = {"páuper": "pauper", "sílver": "silver", "mír": "myr", "frid": "freed", "dê": "the", "ríal": "real", "uízards": "wizards", "á": "a", "bê": "b"}  # grafia fonética da voz → legenda
        norm = lambda s: (lambda x: fon.get(x, x))(re.sub(r"\W", "", s).lower())
        assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = Wd[voz][pos[voz] - len(ws) - 1][2] + 0.12 if pos[voz] > len(ws) else 0.0
        a = ataque(voz, mk[0][1], ant); b = mk[-1][2] + 0.10; x = nivela(corta(voz, a, b)); print(f"{fid} ataque {mk[0][1] - a:+.2f} s antes da marca"); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": voz, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 0.25, 3)
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].startswith(w)][n][1]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
# ciclo do combo: 2 voltas presas às palavras, depois acelera até zerar 20 de vida (EXEMPLO)
vira = [pal("F8", "Vira", 0), pal("F8", "Vira", 1)]; desv = [pal("F8", "Desvira", 0), pal("F8", "Desvira", 1)]
t0 = pal("F8", "Isso"); t1 = F["F9"]["ini"] - 0.45; n = 18
tiques = [t0 + (t1 - t0) * (1 - (1 - k / (n - 1)) ** 1.35) for k in range(n)]
ev = dict(gancho_fim=3.0, ins_ini=pal("F1", "elfo"), ins_fim=pal("F1", "esse"), bow_txt=pal("F2", "A") - 0.05, bow_out=F["F2"]["fim"],
          c_seeker=c("F3"), seeker_txt=pal("F3", "desvirava") - 0.05, seeker_out=F["F4"]["ini"], ban=pal("F4", "três"),
          c_myr=c("F5"), myr_txt=pal("F6", "Vira") - 0.05, c_freed=c("F7"), freed_txt=pal("F7", "Uma") - 0.05,
          c_loop=c("F8"), vira=vira, desvira=desv, tiques=tiques, resposta=pal("F9", "matarem"),
          c_conta=c("F10"), conta4=pal("F11", "quatro"), conta5=pal("F11", "O"), conta_t4=pal("F11", "quatro", 1),
          c_fim=c("F12"), troca=pal("F12", "trocar"), ab_A=pal("F13", "A:"), ab_B=pal("F13", "B:"), logo=F["F14"]["ini"])
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["voz"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
for v in ("burn", "mana"): print(v, sum(len(x[2].replace("*", "")) for x in L if x[1] == v), "caracteres")
print("TOTAL", TOT)
