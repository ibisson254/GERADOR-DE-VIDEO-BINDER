"""MB-VIT12 «Afinal, o que é cEDH?» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT09.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois). A F4 é uma só frase da tomada; só se alarga a pausa entre os itens, para cada carta se ver.
L = [("F1", "*cEDH* é Commander *competitivo.*", 0.0, 0),
     ("F2", "O EDH vem de *Elder* *Dragon* *Highlander;*", 0.35, 0),
     ("F2b", "o *C* é de *competitive.*", 0.20, 0),
     ("F3", "Quer entender onde ele se encaixa nos *cinco* *Brackets?*", 0.40, 0),
     ("F3b", "Assista ao *episódio* *anterior!*", 0.20, 0),
     ("F4", "Aqui, os decks são construídos para *competir* no mais *alto* *nível:*", 0.45, 0),
     ("F4b", "estratégias *eficientes,*", 0.25, 0),
     ("F4c", "*combos,*", 0.35, 0),
     ("F4d", "*interação*", 0.70, 0),
     ("F4e", "e decisões *precisas.*", 0.55, 0),
     ("F5", "Ele se encaixa no *Bracket* *5,* *Unlimited.*", 0.50, 0),
     ("F6", "Mas *atenção:* *nem* *todo* deck desse Bracket é *cEDH!*", 0.35, 0)]
DITO = {"cEDH": "cê é dê agá", "cEDH!": "cê é dê agá!", "EDH": "é dê agá", "C": "cê", "5,": "cinco,"}   # como se escreve no texto da voz, igual à MB-VIT11
dito = lambda w: DITO.get(w.replace("*", ""), w.replace("*", ""))
PAR = {"F2b": " ", "F3b": " ", "F4b": " ", "F4c": " ", "F4d": " ", "F4e": " "}   # continua a frase anterior; as outras falas abrem parágrafo
open(f"{WK}/voz_texto.txt", "w").write("".join((PAR.get(f, "\n\n") if i else "") + " ".join(dito(w) for w in t.split()) for i, (f, t, *_) in enumerate(L)) + "\n")
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
if tem_voz:   # «cê é dê agá» são quatro marcas: passam a uma palavra da legenda
    ori, Wd = Wd, []
    for w in " ".join(x[1] for x in L).split():
        n = len(dito(w).split()); m, ori = ori[:n], ori[n:]; Wd.append([" ".join(x[0] for x in m), m[0][1], m[-1][2]])
    assert not ori, ori
pos = 0; t = 0.12; falas = []; segs = []
def le(*a): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *a, "-i", f"{WK}/audio/{V}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32).copy()
FX = le() if tem_voz else None
def corta(a, b):
    x = FX[int(a * SR):int(b * SR)].copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def ataque(t0, limite):
    """início real da fala: recua da marca do ElevenLabs até ao último silêncio (< −45 dB) antes dela."""
    h = int(0.01 * SR); k = int(t0 * 100)
    while k / 100 > limite and np.sqrt(np.mean(FX[k * h:(k + 1) * h] ** 2)) > 10 ** (-45 / 20): k -= 1
    return max(limite, k / 100 - 0.02)
def cauda(b, limite):
    """fim real da fala: tira o silêncio (< −45 dB) que sobra no fim do corte (o vídeo tem teto de 35 s; a velocidade da voz não muda)."""
    h = int(0.01 * SR); k = int(b * 100) - 1
    while k / 100 > limite and np.sqrt(np.mean(FX[k * h:(k + 1) * h] ** 2)) < 10 ** (-45 / 20): k -= 1
    return min(b, k / 100 + 0.07)
def vale(b):
    """fim no ponto mais baixo dos últimos 160 ms, quando o corte já apanha o ataque da fala seguinte."""
    h = int(0.01 * SR); k = int(b * 100); q = [np.sqrt(np.mean(FX[j * h:(j + 1) * h] ** 2)) + 1e-6 for j in range(k - 16, k)]; m = int(np.argmin(q))
    return (k - 16 + m + 1) / 100 if q[-1] > 4 * q[m] else b
def nivela(x):
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
norm = lambda s: re.sub(r"\W", "", s).lower()
for fid, txt, antes, depois in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[pos:pos + len(ws)]; assert [norm(m[0]) for m in mk] == [norm(dito(w)) for w in ws], (fid, mk)
        ant = fim_ant if pos else 0.0; pos += len(ws)
        prox = Wd[pos][1] - 0.04 if pos < len(Wd) else len(FX) / SR
        a = ataque(mk[0][1], ant); b = min(mk[-1][2] + 0.14, prox); b = cauda(vale(b), mk[-1][1]); fim_ant = b; x = nivela(corta(a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(dito(p)) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 1.7, 3)   # tempo para ler as duas caixas do fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
ev = dict(competitivo=e("F1", "competitivo"), c_edh=c("F2"), elder=e("F2", "elder"), highlander=e("F2", "highlander"),
          c_letra=c("F2b"), competitive=e("F2b", "competitive"),
          c_quer=c("F3"), cinco=e("F3", "cinco"), c_ant=c("F3b"), anterior=e("F3b", "episódio"),
          c_aqui=c("F4"), competir=e("F4", "competir"), nivel=e("F4", "alto"),
          c_efic=c("F4b"), efic=e("F4b", "eficientes"), c_combo=c("F4c"), c_inter=c("F4d"), c_decis=c("F4e"), decis=e("F4e", "decisões"),
          c_cinco=c("F5"), b5=e("F5", "5"), unlimited=e("F5", "unlimited"),
          c_mas=c("F6"), nem=e("F6", "nem"), c_fim=e("F6", "desse", 0.10), cedh=e("F6", "cedh"), logo=e("F6", "cedh", -0.25))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
assert not tem_voz or 30 <= TOT <= 35, f"fora de 30 a 35 s: {TOT}"
print(V, len(open(f"{WK}/voz_texto.txt").read().strip()), "caracteres de voz"); print("TOTAL", TOT)
