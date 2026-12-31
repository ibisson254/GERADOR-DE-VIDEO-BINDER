"""MB-VIT09 «Hexproof não é imortal!» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT08.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "*Hexproof* significa que seus oponentes *não* podem escolher essa permanente como *alvo* de mágicas ou habilidades.", 0.0, 0),
     ("F2", "Mas *atenção:* isso *não* a torna *imortal!*", 0.22, 0),
     ("F3", "Ela ainda pode *morrer* por *dano* *global,* se o dano for *suficiente,*", 0.25, 0),
     ("F3b", "por um efeito global de *−X/−X,*", 0.22, 0),      # as quatro formas são uma só frase da tomada; só se alarga a pausa entre elas
     ("F3c", "por ter que ser *sacrificada,*", 0.36, 0),
     ("F3d", "ou até pela *Cólera* *de* *Deus,* que destrói *todas* as criaturas!", 0.50, 0),
     ("F4", "*Nenhum* deles escolhe a criatura como *alvo.*", 0.40, 0),
     ("F5", "Resumindo: *Hexproof* impede ser *alvo.* *Não* impede *todos* os *efeitos!*", 1.0, 0)]
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
if tem_voz:   # na voz, «−X/−X» diz-se «menos xis, menos xis»: quatro marcas passam a uma palavra da legenda
    n = next(i for i, m in enumerate(Wd) if m[0].lower().startswith("xis")) - 1; Wd = Wd[:n] + [["−X/−X,", Wd[n][1], Wd[n + 3][2]]] + Wd[n + 4:]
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
            p = w.replace("*", ""); d = (20 if "X/" in p else len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 1.0, 3)   # logo BINDER: entra com a pergunta e fica até ao fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
xx = pal("F3b", "−x"); meio = round(xx[1] + 0.45 * (xx[2] - xx[1]), 3); meio = max(xx[1] + 0.3, min(meio, c("F3c") - 1.35))   # a meio de «menos xis, menos xis», com ≥ 1,35 s de plano
ev = dict(signif=e("F1", "significa"), escolher=e("F1", "não", 0.12), alvo=e("F1", "alvo"), magicas=e("F1", "mágicas"),
          c_mas=c("F2"), nao2=e("F2", "não"), imortal=e("F2", "imortal"),
          c_formas=c("F3"), c_dano=e("F3", "dano", 0.10), c_dano2=e("F3", "se", 0.10), sufic=e("F3", "suficiente"),
          c_menos=c("F3b"), c_menos2=meio, zero=round(meio + 0.42, 3),
          c_sac=c("F3c"), c_sac2=e("F3c", "sacrificada", -0.30), sac=e("F3c", "sacrificada", -0.62),
          c_col=c("F3d"), colera=e("F3d", "cólera"), destroi=e("F3d", "destrói"), c_col2=e("F3d", "todas", 0.05), explode=e("F3d", "todas", -0.25),
          c_nenhum=c("F4"), alvo4=round(pal("F4", "alvo")[1] + 0.33, 3), afeta=round(pal("F4", "alvo")[1] + 0.78, 3),
          c_res=c("F5"), alvo5=round(pal("F5", "alvo")[1] + 0.33, 3), c_fim=e("F5", "não", 0.10), todos=e("F5", "todos"), logo=e("F5", "todos"))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
assert not tem_voz or 30 <= TOT <= 35, f"fora de 30 a 35 s: {TOT}"
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
