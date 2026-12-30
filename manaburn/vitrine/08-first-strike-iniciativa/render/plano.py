"""MB-VIT08 «First Strike: bate primeiro!» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT07.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "Como uma criatura *destrói* outra *antes* mesmo de receber *dano?*", 0.0, 0),
     ("F2", "Isso é *First* *Strike,* ou *iniciativa!* A criatura causa dano *primeiro,* numa etapa *especial.*", 0.17, 0),
     ("F3", "Olha só: uma *2/2* com *iniciativa* enfrenta outra *2/2.* Ela causa *2* de dano *primeiro* e *destrói* a outra *antes* que ela revide!", 0.17, 0),
     ("F4", "Depois vem o dano *normal,* mas a criatura destruída já *saiu* do combate!", 0.17, 0),
     ("F5", "Quem tem *iniciativa* bate *primeiro!* Você usa no *seu* *deck?*", 0.17, 0)]
FON = {"doisdois": "22", "dois": "2"}   # grafia só da voz → palavra da legenda
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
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
    """fim real da fala: tira o silêncio (< −45 dB) que sobra no fim do corte (o vídeo tem teto de 30 s; a velocidade da voz não muda)."""
    h = int(0.01 * SR); k = int(b * 100) - 1
    while k / 100 > limite and np.sqrt(np.mean(FX[k * h:(k + 1) * h] ** 2)) < 10 ** (-45 / 20): k -= 1
    return min(b, k / 100 + 0.07)
def nivela(x):
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
norm = lambda s: (lambda x: FON.get(x, x))(re.sub(r"\W", "", s).lower())
for fid, txt, antes, depois in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[pos:pos + len(ws)]; assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = Wd[pos - 1][2] + 0.12 if pos else 0.0; pos += len(ws)
        prox = Wd[pos][1] - 0.04 if pos < len(Wd) else len(FX) / SR
        a = ataque(mk[0][1], ant); b = min(mk[-1][2] + 0.14, prox); b = cauda(b, mk[-1][1]); x = nivela(corta(a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 0.8, 3)   # logo BINDER: entra com a pergunta e fica até ao fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
ev = dict(destroi=e("F1", "destrói"), outra=e("F1", "outra"), antes=e("F1", "antes"), dano0=e("F1", "dano"),
          c_exp=c("F2"), first=e("F2", "first"), inic=e("F2", "iniciativa"), c_etapa=e("F2", "a", 0.10), prim=e("F2", "primeiro"), espec=e("F2", "etapa"),
          c_duelo=c("F3"), uma=e("F3", "uma"), ini3=e("F3", "iniciativa"), outra3=e("F3", "outra"), causa=e("F3", "causa"), dois=e("F3", "2", 0.05, 2), destr=e("F3", "destrói"), revide=e("F3", "revide"),
          c_normal=c("F4"), normal=e("F4", "normal"), destruida=e("F4", "criatura"), saiu=e("F4", "saiu"),
          c_fim=c("F5"), bate=e("F5", "bate"), usa=e("F5", "você"), deck=e("F5", "seu"), logo=e("F5", "você"))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
assert TOT <= 30, f"passa dos 30 s: {TOT}"
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
