"""MB-VIT10 «Quem começa? APNAP!» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT09.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho>
v2 (31/12/2026): abertura regravada («O @…» e «Valeu»); o resto é a primeira tomada.
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (16 caracteres/s) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 16.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes)
L = [("F1", "O *@minhascartinhasmtg* percebeu uma coisa que ficou *faltando* no nosso episódio sobre *prioridade* e *pilha.*", 0.0),
     ("F1b", "E tem *razão!* *Valeu* por *apontar!*", 0.20),
     ("F2", "*APNAP:* jogador *ativo* *primeiro,* jogadores *não* *ativos* *depois.*", 0.30),
     ("F2b", "O jogador ativo é quem está no próprio *turno.*", 0.22),
     ("F3", "A *prioridade* também começa com ele.", 0.28),
     ("F3b", "Mas *APNAP* é a *ordem* das escolhas e ações *simultâneas.*", 0.22),
     ("F4", "Mesa de *Commander:* turno do jogador *A.* Depois vem o *B,* e depois o *C.*", 0.32),
     ("F5", "Uma criatura *morre,* e *três* habilidades desencadeiam *ao* *mesmo* *tempo!*", 0.95),
     ("F6", "O *A* coloca *primeiro* a dele na pilha.", 0.34),
     ("F6b", "O *B* coloca a dele *depois.*", 0.40),
     ("F6c", "E o *C* coloca a dele por *último,* no *topo!*", 0.40),
     ("F7", "A pilha resolve de *cima* para *baixo:*", 0.50),
     ("F7b", "a do *C* resolve *primeiro,*", 0.22),
     ("F7c", "depois a do *B,*", 0.40),
     ("F7d", "e a do *A,* por *último.*", 0.40),
     ("F8", "Então *não* *confunda:* *APNAP* define quem *coloca* primeiro.", 0.55),
     ("F8b", "A *pilha* resolve de *cima* para *baixo.*", 0.22),
     ("F8c", "E agora você sabe *quem* *começa!*", 0.25),
     ("F9", "Tem alguma *dúvida* ou *dica* de Magic? Deixe aqui nos *comentários.*", 0.35),
     ("F9b", "Sua *pergunta* pode virar o *próximo* episódio!", 0.20)]
# palavra da legenda → quantas palavras tem na voz (o perfil diz-se «Minhas Cartinhas, eme tê gê»)
NVOZ = {"@minhascartinhasmtg": 5}
FON = {"apnap": ("apnap", "ápnap", "apináp", "ápinap"), "magic": ("magic", "médjic")}
tem_voz = os.path.exists(f"{WK}/words.json")
norm = lambda s: re.sub(r"\W", "", s).lower()
limpa = lambda w: w.replace("*", "")
def junta(Wd):
    out = []; i = 0
    for w in (w for _, tx, _ in L for w in tx.split()):
        p = limpa(w); n = NVOZ.get(p, 1); mk = Wd[i:i + n]; i += n
        if n == 1: assert norm(mk[0][0]) in FON.get(norm(p), (norm(p),)), (p, mk)
        out.append([p, mk[0][1], mk[-1][2]])
    assert i == len(Wd), (i, len(Wd)); return out
Wd = junta(json.load(open(f"{WK}/words.json"))[V]) if tem_voz else None
pos = 0; t = 0.12; falas = []; segs = []; fim_ant = 0.0
FX = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{WK}/audio/{V}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout, np.float32).copy() if tem_voz else None
def corta(a, b):
    x = FX[int(a * SR):int(b * SR)].copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
H = int(0.01 * SR); nivel = lambda k: np.sqrt(np.mean(FX[k * H:(k + 1) * H] ** 2)) + 1e-6
def ataque(t0, limite):
    """início real da fala: recua da marca do ElevenLabs até ao último silêncio (< −45 dB) antes dela."""
    k = int(t0 * 100)
    while k / 100 > limite and nivel(k) > 10 ** (-45 / 20): k -= 1
    return max(limite, k / 100 - 0.02)
def cauda(b, limite):
    k = int(b * 100) - 1
    while k / 100 > limite and nivel(k) < 10 ** (-45 / 20): k -= 1
    return min(b, k / 100 + 0.07)
def vale(b):
    """fim no ponto mais baixo dos últimos 160 ms, quando o corte já apanha o ataque da fala seguinte."""
    k = int(b * 100); q = [nivel(j) for j in range(k - 16, k)]; m = int(np.argmin(q)); return (k - 16 + m + 1) / 100 if q[-1] > 4 * q[m] else b
def nivela(x):
    a = x[np.abs(x) > 0.004]; g = np.clip(0.8 * (-21 - 20 * np.log10(np.sqrt(np.mean(a ** 2)))), -5, 14); return x * 10 ** (g / 20)
for fid, txt, antes in L:
    ws = txt.split(); t += antes; pal = []
    if tem_voz:
        mk = Wd[pos:pos + len(ws)]; ant = fim_ant; pos += len(ws); prox = Wd[pos][1] - 0.04 if pos < len(Wd) else len(FX) / SR
        a = ataque(mk[0][1], ant); b = cauda(vale(min(mk[-1][2] + 0.14, prox)), mk[-1][1]); fim_ant = b; x = nivela(corta(a, b)); segs.append((t, x)); dur = len(x) / SR
        for w, m in zip(ws, mk): pal.append([limpa(w), round(t + m[1] - a, 3), round(t + m[2] - a, 3), "*" in w])
    else:
        c = t + 0.05
        for w in ws:
            p = limpa(w); d = (28 if p in NVOZ else len(p) + 1) / CPS; pal.append([p, round(c, 3), round(c + d, 3), "*" in w]); c += d + (0.20 if p[-1] in ".?!:" else 0.10 if p[-1] == "," else 0)
        dur = pal[-1][2] - t + 0.1
    falas.append({"id": fid, "voz": V, "ini": round(t, 3), "fim": round(t + dur, 3), "palavras": pal}); t += dur
TOT = round(falas[-1]["fim"] + 1.0, 3)
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
G = {f["id"]: f for f in falas}
def e(fid, w, d=0.05, n=0): return round([p for p in G[fid]["palavras"] if p[0].lower().startswith(w)][n][1] - d, 3)
c = lambda fid: round(G[fid]["ini"] - 0.12, 3)
fim = lambda fid: G[fid]["fim"]
ev = dict(c_com=0.8, perfil=1.05, c_zoom=e("F1", "faltando", 0.45), falta=e("F1", "faltando"), c_razao=c("F1b"), razao=e("F1b", "razão"), obrig=e("F1b", "valeu"),
          c_ap=c("F2"), ativo=e("F2", "ativo"), nao=e("F2", "não"), depois=e("F2", "depois"), c_turno=c("F2b"), turno=e("F2b", "turno", 0.15),
          c_prio=c("F3"), ele=e("F3", "com", 0.05), outra=e("F3b", "apnap"), ordem=e("F3b", "ordem"), simult=e("F3b", "simultâneas"),
          c_mesa=c("F4"), a=e("F4", "turno"), b=e("F4", "b"), c=e("F4", "c,", 0.05) if any(p[0] == "C," for p in G["F4"]["palavras"]) else e("F4", "c.", 0.05),
          c_morre=c("F5"), morre=e("F5", "morre"), c_tres=e("F5", "três", 0.12), junto=e("F5", "ao"),
          c_p=c("F6"), pa=e("F6", "coloca"), pb0=c("F6b"), pb=e("F6b", "coloca"), pc0=c("F6c"), pc=e("F6c", "coloca"), topo=e("F6c", "topo"),
          c_res=c("F7"), seta=e("F7", "cima"), r1=e("F7b", "c"), s1=e("F7b", "primeiro"), v1=round(fim("F7b") + 0.05, 3), r2=e("F7c", "depois", 0.02), v2=round(fim("F7c") + 0.05, 3), r3=e("F7d", "a", 0.0), v3=round(fim("F7d") + 0.12, 3),
          c_conf=c("F8"), coloca=e("F8", "apnap"), baixo=e("F8b", "pilha"), c_sabe=c("F8c"), quem=e("F8c", "quem"),
          c_fim=c("F9"), coment=e("F9", "deixe"), prox=e("F9b", "próximo"), logo=c("F9b"))
json.dump({"total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
print(sum(len(limpa(x[1])) for x in L), "caracteres"); print("TOTAL", TOT)
