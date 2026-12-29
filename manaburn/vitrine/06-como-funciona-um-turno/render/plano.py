"""MB-VIT06 «Magic sem mistério: como funciona um turno?» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT04.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "Começou a jogar *Magic* e ainda fica *perdido* na hora do seu turno? Então presta *atenção!*", 0.0, 0),
     ("F2", "Primeiro, você *desvira* suas cartas, resolve os efeitos de *manutenção* e *compra* uma carta.", 0.30, 0.55),
     ("F3", "Agora é hora de jogar um *terreno,* baixar *criaturas* e preparar sua estratégia!", 0.30, 0),
     ("F4", "Chegou a *pancadaria!* Você declara seus *atacantes,* seu oponente escolhe os *bloqueadores* e depois vem o *dano!*", 0.35, 0.75),
     ("F5", "*Sobreviveu?* Ainda pode jogar mágicas e preparar sua *defesa!*", 0.30, 0),
     ("F6", "Resolve os efeitos *finais* e, se estiver acima do *limite* de mão, *descarta* até chegar ao máximo permitido. Depois *passa* a vez!", 0.35, 0.25),
     ("F7", "Pronto! Agora você já conhece a *ordem* do seu turno. *Salva* e *manda* para aquele amigo que está começando!", 0.30, 0)]
FON = {"médjic": "magic", "mégic": "magic"}   # grafia só da voz → palavra da legenda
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
def nivela(x):
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
norm = lambda s: (lambda x: FON.get(x, x))(re.sub(r"\W", "", s).lower())
for fid, txt, antes, depois in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[pos:pos + len(ws)]; assert [norm(m[0]) for m in mk] == [norm(w) for w in ws], (fid, mk)
        ant = Wd[pos - 1][2] + 0.12 if pos else 0.0; pos += len(ws)
        prox = Wd[pos][1] - 0.04 if pos < len(Wd) else len(FX) / SR
        a = ataque(mk[0][1], ant); b = min(mk[-1][2] + 0.14, prox); x = nivela(corta(a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([w.replace("*", ""), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = w.replace("*", ""); d = (len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w])
            c += d + (0.20 if p[-1] in ".?!:…" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur + depois
TOT = round(falas[-1]["fim"] + 1.5, 3)   # logo BINDER fica ~1,4 s depois da fala
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n][1]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05: round(pal(fid, w) - d, 3)
ev = dict(perdido=e("F1", "perdido"), atencao=e("F1", "então"),
          c_untap=c("F2"), desvira=e("F2", "desvira"), c_upkeep=e("F2", "resolve", 0.08), manut=e("F2", "manuten"), c_draw=e("F2", "compra", 0.16), compra=e("F2", "compra", -0.05),
          c_main1=c("F3"), terreno=e("F3", "terreno"), c_swab=e("F3", "baixar", 0.08), criaturas=e("F3", "criaturas"), estrategia=e("F3", "estrat"),
          c_combate=c("F4"), declara=e("F4", "declara"), atacantes=e("F4", "atacantes"), escolhe=e("F4", "escolhe"), bloq=e("F4", "bloqueadores"), dano=e("F4", "dano"),
          c_main2=c("F5"), c_barreira=e("F5", "ainda", 0.08), defesa=e("F5", "preparar"),
          c_final=c("F6"), finais=e("F6", "finais"), c_limpeza=e("F6", "se", 0.08), descarta=e("F6", "descarta"), passa=e("F6", "depois", 0.02),
          c_recap=c("F7"), recap=e("F7", "agora"), c_fim=e("F7", "salva", 0.10), manda=e("F7", "manda"), logo=round(F["F7"]["fim"] - 0.25, 3))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
