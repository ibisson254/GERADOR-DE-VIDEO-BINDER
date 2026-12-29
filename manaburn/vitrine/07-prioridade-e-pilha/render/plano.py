"""MB-VIT07 «Magic sem mistério: prioridade e pilha» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT06.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois)
L = [("F1", "Você joga uma *mágica,* seu oponente *responde,* você responde de *novo...* e agora? Quem resolve *primeiro?*", 0.0, 0.10),
     ("F2", "*Prioridade* é simplesmente o *direito* de agir. Quem tem prioridade pode jogar uma mágica *instantânea,* ativar uma *habilidade* ou *passar* a prioridade.", 0.30, 0.10),
     ("F3", "Vamos imaginar uma partida. Eu jogo *Opt.* Ela entra na *pilha.*", 0.30, 0.40),
     ("F4", "Meu oponente tem *prioridade* e responde com *Consider.* Ela entra por *cima!*", 0.30, 0.30),
     ("F5", "Eu recebo *prioridade* e respondo com *Impulse.* Mais uma por *cima!*", 0.30, 0.30),
     ("F6", "E meu oponente responde com *Think* *Twice!* Agora temos *quatro* mágicas na pilha!", 0.30, 0.30),
     ("F7", "Agora os jogadores *passam* a prioridade. Os *dois* passaram em sequência? Então a mágica do *topo* resolve *primeiro!*", 0.30, 0.50),
     ("F8", "Depois de Think Twice, resolve *Impulse.*", 0.25, 0.70),
     ("F8b", "Depois *Consider.*", 0.15, 0.65),
     ("F8c", "E por último, lá embaixo, *Opt!*", 0.15, 1.40),
     ("F9", "E atenção: depois que uma mágica resolve, os jogadores recebem prioridade *novamente.* Ainda dá para *responder* antes da próxima!", 0.25, 0.25),
     ("F10", "É como uma pilha de *pratos:* você coloca um em cima do outro e tira primeiro o que está no *topo!* Agora você entendeu a *pilha!*", 0.25, 0),
     ("F11", "Qual dessas quatro *você* jogaria *primeiro?* Conta aí!", 0.30, 0)]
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
TOT = round(falas[-1]["fim"] + 1.4, 3)   # logo BINDER fica ~1,4 s depois da fala
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
ev = dict(g1=e("F1", "mágica"), g2=e("F1", "responde"), g3=e("F1", "novo"), g4=e("F1", "e", 0.05), quem=e("F1", "quem"),
          c_prio=c("F2"), direito=e("F2", "direito"), c_inst=e("F2", "quem", 0.08), inst=e("F2", "instant"), habil=e("F2", "habilidade"), c_passa=e("F2", "passar", 0.12),
          c_opt=c("F3"), jogo=e("F3", "jogo"), opt=e("F3", "opt"), opt_cai=e("F3", "ela"), terreno=e("F3", "pilha", -0.30),
          c4=c("F4"), con=e("F4", "consider"), con_cai=e("F4", "ela"), c5=c("F5"), imp=e("F5", "impulse"), imp_cai=e("F5", "mais"), c6=c("F6"), thi=e("F6", "think"), thi_cai=e("F6", "agora"), quatro=e("F6", "quatro"),
          c7=c("F7"), p7a=e("F7", "passam"), p7b=e("F7", "dois"), p7c=e("F7", "passaram"), r1=e("F7", "topo"), sel1=e("F7", "resolve"),
          r2=e("F8", "resolve"), r3=e("F8b", "consider", 0.12), r4=e("F8c", "opt", 0.12), c_lista=round(pal("F8c", "opt")[2] + 0.45, 3),
          c9=c("F9"), res9=e("F9", "resolve"), prio9=e("F9", "jogadores"), nov9=e("F9", "novamente"), resp9=e("F9", "ainda"),
          c10=c("F10"), q1=e("F10", "coloca"), q2=e("F10", "um", 0.05, 1), q3=e("F10", "cima"), q4=e("F10", "outro"), tira=e("F10", "tira"), volta=e("F10", "agora"),
          c_fim=c("F11"), conta=e("F11", "conta"), logo=round(F["F11"]["fim"] - 0.25, 3))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
print(V, sum(len(x[1].replace("*", "")) for x in L), "caracteres"); print("TOTAL", TOT)
