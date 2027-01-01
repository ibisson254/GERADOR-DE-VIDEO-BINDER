"""MB-VIT11 «O que são Brackets?» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT09 (pipeline da MB-VIT06).
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "Brackets *não* são uma *nota:* são um *guia* para *combinar* o tipo de *partida.*", 0.0, 0),
     ("F2", "São *cinco:* *Exhibition,* *Battlecruiser,* *Clash,* *High-Power* e *Unlimited.*", 0.14, 0),
     ("F3", "Quer entender o *cEDH,* que se relaciona com esse *último* Bracket? Assista ao nosso *próximo* *episódio!*", 0.18, 0),
     ("F4", "*Exhibition* é *experimental;*", 0.22, 0),      # F4 a F4e são uma só frase da tomada; só se ajusta a pausa entre elas
     ("F4b", "*Battlecruiser* é mais *tranquilo;*", 0.07, 0),
     ("F4c", "*Clash* traz mais *interação;*", 0.07, 0),
     ("F4d", "*High-Power* é mais *explosivo;*", 0.07, 0),
     ("F4e", "e *Unlimited* não tem *restrições* *adicionais* de *construção.*", 0.07, 0),
     ("F5", "Mas *atenção:* *nem* *todo* deck do *Bracket* *5* é *cEDH!*", 0.32, 0)]
VOZ = {"cEDH": "cê é dê agá", "5": "cinco"}   # só no texto da voz; a legenda mostra a grafia certa
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
def falado(w):
    b = re.sub(r"[^\w-]", "", w); return w.replace("*", "").replace(b, VOZ[b]) if b in VOZ else w.replace("*", "")
open(f"{WK}/texto_voz.txt", "w").write("\n\n".join(" ".join(falado(w) for w in f[1].split()) for f in L).replace(";\n\n", "; ") + "\n")
if tem_voz:   # «cê é dê agá» (quatro marcas) volta a ser uma só palavra da legenda
    novo, k = [], 0
    for f in L:
        for w in f[1].split():
            n = len(falado(w).split()); novo.append([w.replace("*", ""), Wd[k][1], Wd[k + n - 1][2]]); assert re.sub(r"\W", "", "".join(m[0] for m in Wd[k:k + n])).lower() == re.sub(r"\W", "", falado(w)).lower(), (w, Wd[k:k + n]); k += n
    Wd = novo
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
        mk = Wd[pos:pos + len(ws)]; assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = fim_ant if pos else 0.0; pos += len(ws)
        prox = Wd[pos][1] - 0.04 if pos < len(Wd) else len(FX) / SR
        a = ataque(mk[0][1], ant); b = min(mk[-1][2] + 0.14, prox); b = cauda(vale(b), mk[-1][1]); fim_ant = b; x = nivela(corta(a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(falado(w)) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] in ",;" else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 1.2, 3)   # logo BINDER: entra com a pergunta e fica até ao fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
ev = dict(nao=e("F1", "não"), nota=e("F1", "nota"), c_guia=e("F1", "são", 0.10, 1), combinar=e("F1", "combinar"), c_cinco=c("F2"),
          **{f"n{i}": e("F2", w, 0.08) for i, w in enumerate(("exhibition", "battlecruiser", "clash", "high", "unlimited"), 1)},
          c_cedh=c("F3"), cedh=e("F3", "cedh"), c_ult=e("F3", "último", 0.10), c_prox=e("F3", "assista", 0.10), prox=e("F3", "próximo"),
          **{f"d{i}": c(f) for i, f in enumerate(("F4", "F4b", "F4c", "F4d", "F4e"), 1)},
          a1=e("F4", "experimental"), a2=e("F4b", "tranquilo"), a3=e("F4c", "interação"), a4=e("F4d", "explosivo"), a5=e("F4e", "não"), constr=e("F4e", "restrições"),
          c_mas=c("F5"), c_fim=e("F5", "nem", 0.10), cedh2=e("F5", "cedh"), logo=e("F5", "bracket"))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
assert not tem_voz or 30 <= TOT <= 35, f"fora de 30 a 35 s: {TOT}"
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
