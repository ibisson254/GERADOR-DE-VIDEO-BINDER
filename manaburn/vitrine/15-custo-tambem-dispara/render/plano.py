"""MB-VIT15 «O custo também dispara habilidades?» · plano: põe as falas na linha do tempo. Base: plano.py da MB-VIT14.
Uma só voz (Ibisson, regra permanente da Vitrine de 29/12/2026). Uso: python3 plano.py <trabalho> [integral|reel|korvold]
Com <trabalho>/words.json + audio/ibisson.mp3 (ElevenLabs) corta as falas pelas marcas de palavra e grava voz.wav.
Sem words.json (prévia sem voz) estima o tempo de cada palavra (17,0 caracteres/s, pela voz da MB-VIT14) e não grava voz."""
import json, os, re, subprocess, sys
import numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000; CPS = 17.0; V = "ibisson"
# (id, texto com *destaque*, pausa antes, pausa extra depois). As falas com PAR continuam a frase anterior da tomada.
INTEGRAL = [("F1", "Você sabia que *sacrificar* uma carta como *custo* pode *disparar* outra habilidade?", 0.0, 0.70),
     ("F2", "Imagine que você conjura *Fanatical* *Offering*", 0.25, 0),
     ("F2b", "e *sacrifica* seu *Lembas* como *custo* *adicional.*", 0.10, 0),
     ("F3", "O Lembas vai para o *cemitério.*", 0.30, 0),
     ("F3b", "E sua habilidade *desencadeada* *dispara:*", 0.20, 0),
     ("F3c", "quando ele vai do campo de batalha para o *cemitério,*", 0.15, 0),
     ("F3d", "seu dono o *embaralha* no próprio *grimório.*", 0.10, 0),
     ("F4", "Mas *atenção:* a habilidade *não* *interrompe* o pagamento do custo.", 0.35, 0),
     ("F4b", "Primeiro, você *termina* de *conjurar* a mágica.", 0.25, 0),
     ("F4c", "Depois, o *gatilho* entra na *pilha,* acima da Fanatical Offering.", 0.25, 0),
     ("F5", "Resultado: o gatilho do Lembas *resolve* *primeiro,*", 0.35, 0),
     ("F5b", "embaralhando a carta no *grimório.*", 0.10, 0),
     ("F5c", "Depois, a Fanatical Offering *resolve*", 0.30, 0),
     ("F5d", "e você compra *duas* *cartas* e cria um *Mapa.*", 0.10, 0),
     ("F6", "É por isso que pagar um *custo* pode gerar *outras* *habilidades.*", 0.35, 0),
     ("F6b", "A *pilha* tem mais *história* do que parece!", 0.25, 0)]
REEL = [("F1", "*Sacrificar* uma carta como *custo* pode *disparar* outra habilidade?", 0.0, 0.60),
     ("F2", "Você conjura *Fanatical* *Offering*", 0.20, 0),
     ("F2b", "e *sacrifica* o *Lembas* como *custo* *adicional.*", 0.08, 0),
     ("F3", "Ele vai para o *cemitério,*", 0.22, 0),
     ("F3b", "e a habilidade dele *dispara!*", 0.08, 0),
     ("F4", "Mas ela *espera* você terminar de *conjurar.*", 0.22, 0),
     ("F4c", "Depois, o *gatilho* entra na *pilha,* *por* *cima.*", 0.18, 0.15),
     ("F5", "O gatilho *resolve* *primeiro:*", 0.25, 0),
     ("F5b", "Lembas *embaralhado* no *grimório.*", 0.10, 0),
     ("F5c", "Depois, a Fanatical Offering *resolve:*", 0.22, 0.35),
     ("F5d", "*duas* *cartas* e um *Mapa.*", 0.10, 0.80),
     ("F6b", "A *pilha* tem mais *história* do que parece!", 0.30, 0)]
KORVOLD = [("F1", "Você *sacrifica* um terreno e o *Korvold* *dispara!*", 0.0, 0),
     ("F1b", "Quem *resolve* *primeiro?*", 0.15, 0.45),
     ("F2", "Essa ideia veio do *Minhas* *Cartinhas* MTG, aqui nos comentários. *Muito* *obrigado!*", 0.25, 0.35),
     ("F3", "O *Korvold* já está na mesa.", 0.25, 0),
     ("F3b", "Toda vez que você *sacrifica* algo, ele *cresce* e você *compra* uma carta.", 0.15, 0.20),
     ("F4", "Aí você conjura *Harrow.*", 0.25, 0.15),
     ("F4b", "Para pagar, precisa *sacrificar* um *terreno.*", 0.12, 0.25),
     ("F5", "Sacrificou? O Korvold *dispara!*", 0.20, 0.20),
     ("F5b", "Mas ele *espera* você terminar de *conjurar.*", 0.15, 0.25),
     ("F6", "Agora olha a *pilha:*", 0.20, 0),
     ("F6b", "Harrow *embaixo,* Korvold em *cima.*", 0.15, 0.35),
     ("F7", "Quem está em cima *resolve* *primeiro!*", 0.20, 0.15),
     ("F7b", "Korvold *cresce* e você *compra* uma carta.", 0.15, 0.25),
     ("F8", "Só depois, *Harrow* *busca* *dois* *terrenos.*", 0.25, 0.30),
     ("F9", "Com *Mayhem* *Devil* é igual: o *dano* vem *antes* da mágica.", 0.25, 0.25),
     ("F10", "Guarde assim: *pagou,* *disparou,* vai por *cima.*", 0.25, 0.25),
     ("F10b", "*Qual* carta faz isso no *seu* deck?", 0.20, 0)]
VERSAO = sys.argv[2] if len(sys.argv) > 2 else "integral"
L = dict(integral=INTEGRAL, reel=REEL, korvold=KORVOLD)[VERSAO]
DITO = {}
dito = lambda w: DITO.get(w.replace("*", ""), w.replace("*", ""))
PAR = {k: " " for k in ("F1b", "F3b", "F4b", "F5b", "F6b", "F7b", "F10b") if VERSAO == "korvold"} or {k: " " for k in ("F2b", "F3b", "F3c", "F3d", "F4b", "F4c", "F5b", "F5c", "F5d", "F6b") + (("F4",) if VERSAO == "reel" else ())}   # continua o parágrafo anterior; as outras falas abrem parágrafo
open(f"{WK}/voz_texto.txt", "w").write("".join((PAR.get(f, "\n\n") if i else "") + " ".join(dito(w) for w in t.split()) for i, (f, t, *_) in enumerate(L)) + "\n")
tem_voz = os.path.exists(f"{WK}/words.json")
Wd = json.load(open(f"{WK}/words.json"))[V] if tem_voz else None
if tem_voz:   # palavra escrita de outra forma na voz: volta a uma palavra da legenda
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
TOT = round(falas[-1]["fim"] + (1.5 if VERSAO == "reel" else 1.7), 3)   # tempo para ler as duas caixas do fim
if tem_voz:
    v = np.zeros(int(TOT * SR) + SR, np.float32)
    for t0, x in segs: i = int(t0 * SR); v[i:i + len(x)] += x
    wf.write(f"{WK}/voz.wav", SR, v[:int(TOT * SR)])
F = {f["id"]: f for f in falas}
def pal(fid, w, n=0): return [p for p in F[fid]["palavras"] if p[0].lower().startswith(w)][n]
c = lambda fid: round(F[fid]["ini"] - 0.12, 3)
e = lambda fid, w, d=0.05, n=0: round(pal(fid, w, n)[1] - d, 3)
fim = lambda fid: F[fid]["fim"]
if VERSAO == "integral": ev = dict(c_com=1.15, disparar=e("F1", "disparar"), c_off=c("F2"), fanatical=e("F2", "fanatical"), c_custo=c("F2b"), adicional=e("F2b", "adicional"), c_sac=e("F2b", "lembas", 0.10),
          c_cem=c("F3"), cemiterio=e("F3", "cemitério"), c_disp=c("F3b"), dispara=e("F3b", "dispara"), c_cond=c("F3c") if "F3c" in F else None, c_efe=c("F3d"), embaralha=e("F3d", "embaralha"),
          c_nao=c("F4"), nao=e("F4", "não"), c_term=c("F4b"), conjurar=e("F4b", "conjurar"), c_pilha=c("F4c"), gatilho=e("F4c", "gatilho"), pilha=e("F4c", "pilha", 0.20),
          c_res=c("F5"), resolve=e("F5", "resolve"), c_grim=c("F5b"), grimorio=e("F5b", "grimório"), c_dep=c("F5c"), depois=e("F5c", "resolve"), c_mapa=c("F5d"), duas=e("F5d", "duas"), mapa=e("F5d", "mapa"),
          c_porque=c("F6") if "F6" in F else None, c_fim=c("F6b"), historia=e("F6b", "história"), logo=e("F6b", "parece", -0.10))
elif VERSAO == "reel": ev = dict(c_com=1.30, disparar=e("F1", "disparar"), c_off=c("F2"), fanatical=e("F2", "fanatical"), deita=round(fim("F2") - 0.38, 3), c_custo=c("F2b"), sacrifica=e("F2b", "sacrifica", -0.15), adicional=e("F2b", "adicional"),
          c_cem=c("F3"), cemiterio=e("F3", "cemitério"), c_disp=c("F3b"), dispara=e("F3b", "dispara"), c_esp=c("F4"), espera=e("F4", "espera"), conjurar=e("F4", "conjurar"),
          c_pilha=c("F4c"), pilha=e("F4c", "pilha", 0.25), cima=e("F4c", "por"), c_res=c("F5"), resolve=e("F5", "resolve"), c_grim=c("F5b"), grimorio=e("F5b", "embaralhado"),
          c_dep=c("F5c"), depois=e("F5c", "resolve"), c_mapa=c("F5d"), duas=e("F5d", "duas"), mapa=e("F5d", "mapa"), c_fim=c("F6b"), historia=e("F6b", "história"), logo=e("F6b", "parece", -0.10))
else: ev = dict(sac0=e("F1", "sacrifica", -0.10), disp0=e("F1", "dispara"), c_quiz=c("F1b"), resolve0=e("F1b", "resolve"), c_com=c("F2"), obrigado=e("F2", "muito"), c_kor=c("F3"), c_txt=c("F3b"), sac1=e("F3b", "sacrifica"), cresce=e("F3b", "cresce"), compra=e("F3b", "compra"),
          c_har=c("F4"), deita=round(fim("F4") - 0.20, 3), c_sac=c("F4b"), sacrificar=e("F4b", "sacrificar", -0.15), c_disp=c("F5"), dispara=e("F5", "dispara"), c_esp=c("F5b"), espera=e("F5b", "espera"), conjurar=e("F5b", "conjurar"),
          c_pilha=c("F6"), embaixo=e("F6b", "embaixo"), cima=e("F6b", "korvold", 0.10), c_res=c("F7"), resolve=e("F7", "resolve"), c_cre=c("F7b"), cresce2=e("F7b", "cresce"), compra2=e("F7b", "compra"),
          c_dep=c("F8"), harrow=e("F8", "harrow"), c_ter=e("F8", "busca"), dois=e("F8", "dois"), c_dev=c("F9"), dano=e("F9", "dano"), antes=e("F9", "antes"), c_reg=c("F10"), pagou=e("F10", "pagou"), disparou=e("F10", "disparou"), vai=e("F10", "vai"),
          c_fim=c("F10b"), seu=e("F10b", "seu"), logo=e("F10b", "deck", -0.10))
json.dump({"versao": VERSAO, "total": TOT, "com_voz": tem_voz, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
if VERSAO == "reel" and not 30 <= TOT <= 35: print(f"AVISO: fora do alvo de 30 a 35 s: {TOT}")
print(V, len(open(f"{WK}/voz_texto.txt").read().strip()), "caracteres de voz"); print("TOTAL", TOT)
