"""MB-VIT13 «Habilidade ativada» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT11 (pipeline da MB-VIT06).
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "Você sabe quando uma habilidade é *ativada?*", 0.0, 0),
     ("F2", "Olha essa carta: *Viscera* *Seer.*", 0.14, 0),
     ("F3", "Você pode *sacrificar* uma *criatura* para *usar* sua habilidade e fazer *vidência* *1.*", 0.20, 0),
     ("F4", "Percebeu? Você *escolhe* quando ativar, *anuncia* a habilidade e *paga* o *custo.*", 0.30, 0),
     ("F5", "Dica visual: procure os *dois* *pontos!*", 0.22, 0),
     ("F5b", "Antes deles está o *custo;* depois, o *efeito.*", 0.12, 0),
     ("F6", "Mas e quando você *não* escolhe ativar nada?", 0.26, 0),
     ("F7", "Quando a própria *partida* *dispara* uma habilidade?", 0.10, 0),
     ("F8", "É isso que vamos explicar no *próximo* *episódio!*", 0.20, 0)]
VOZ = {"1": "um"}   # só no texto da voz; a legenda mostra a grafia certa
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
def falado(w):
    b = re.sub(r"[^\w-]", "", w); return w.replace("*", "").replace(b, VOZ[b]) if b in VOZ else w.replace("*", "")
open(f"{WK}/texto_voz.txt", "w").write("\n\n".join(" ".join(falado(w) for w in f[1].split()) for f in L) + "\n")
if tem_voz:   # grafias só da voz voltam à palavra da legenda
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
TOT = round(falas[-1]["fim"] + 1.2, 3)   # logo BINDER: entra com o fecho e fica até ao fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
ev = dict(ativ=e("F1", "ativada"), c_nome=c("F2"), nome=e("F2", "viscera"), c_corpo=c("F3"), sac=e("F3", "sacrificar"), c_usar=e("F3", "usar", 0.10), vid=e("F3", "vidência", 0.08),
          c_esc=c("F4"), esc=e("F4", "escolhe"), anun=e("F4", "anuncia"), paga=e("F4", "paga"), c_dica=c("F5"), dois=e("F5", "dois"), custo=e("F5b", "custo"), efeito=e("F5b", "efeito"),
          c_mas=c("F6"), nao=e("F6", "não"), c_part=c("F7"), disp=e("F7", "dispara"), c_fim=c("F8"), prox=e("F8", "próximo"), logo=e("F8", "explicar"))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
assert not tem_voz or 30 <= TOT <= 35, f"fora de 30 a 35 s: {TOT}"
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
