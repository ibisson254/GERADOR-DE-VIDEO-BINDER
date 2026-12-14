"""MB-VIT01 · plano: corta as falas das duas faixas do ElevenLabs pelas marcas de palavra e põe-nas na linha do tempo.
Saída: plano.json (falas com palavras em tempo de vídeo, eventos) e voz.wav. Uso: python3 plano.py <pasta_trabalho>"""
import json, sys, subprocess, numpy as np, scipy.io.wavfile as wf
WK = sys.argv[1]; SR = 48000
Wd = json.load(open(f"{WK}/words.json"))
# (id, voz, 1.ª palavra, última, palavras destacadas, carta, pausa antes)
L = [("F1", "burn", 0, 14, ["esquilo?"], "necro", 0.0),
     ("F2", "mana", 0, 6, ["Necropotence."], "necro", 0.30),
     ("F3", "burn", 15, 20, ["vida?"], "necro", 0.28),
     ("F4", "mana", 7, 14, ["Quantas"], "necro", 0.28),
     ("F5", "burn", 21, 23, ["heróis?"], "wrath", 0.55),
     ("F6", "mana", 15, 21, ["Thor"], "wrath", 0.28),
     ("F7", "mana", 22, 36, ["vilão."], "decree", 0.55),
     ("F8", "burn", 24, 37, ["Sol", "Ring."], "solring", 0.55),
     ("F9", "mana", 37, 52, ["Garota", "Esquilo."], "solring", 0.32),
     ("F10", "mana", 53, 66, ["Destino."], "solring", 0.32),
     ("F11", "burn", 38, 42, ["de", "novo."], "solring", 0.30)]
L = [(a, b, c, d, e, f, g) for a, b, c, d, e, f, g in L]
def load(f, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", f"{WK}/audio/{f}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = int(0.01 * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
t = 0.12; falas = []; segs = []
for i, (fid, voz, w0, w1, hl, carta, gap) in enumerate(L):
    ws = Wd[voz][w0:w1 + 1]
    a = ws[0][1] - 0.05; b = ws[-1][2] + (0.10 if fid != "F11" else 0.06)
    t += gap
    x = load(voz, a, b)
    segs.append((t, x))
    palavras = [[w, round(t + s - a, 3), round(t + e - a, 3), w in hl] for w, s, e in ws]
    falas.append({"id": fid, "voz": voz, "carta": carta, "ini": round(t, 3), "fim": round(t + len(x) / SR, 3), "palavras": palavras})
    t += len(x) / SR
TOT = round(falas[-1]["palavras"][-1][2] + 0.08, 3)
v = np.zeros(int(TOT * SR) + SR, np.float32)
for t0, x in segs:
    i = int(t0 * SR); v[i:i + len(x)] += x
v = v[:int(TOT * SR)]
wf.write(f"{WK}/voz.wav", SR, v)
F = {f["id"]: f for f in falas}
def pal(fid, w):
    for p in F[fid]["palavras"]:
        if p[0].startswith(w): return p
    raise KeyError(w)
ev = {
 "gancho_fim": 3.0,
 "corte_wrath": round(F["F5"]["ini"] - 0.12, 3),
 "corte_decree": round(F["F7"]["ini"] - 0.12, 3),
 "corte_sol": round(F["F8"]["ini"] - 0.12, 3),
 "pi_necro_nome": round(pal("F2", "Necropotence")[1] - 0.05, 3),
 "pi_necro_pay": round(pal("F3", "Necro")[1], 3),
 "necro_out": round(F["F4"]["ini"], 3),
 "pulso_necro": round(pal("F4", "Quantas")[1], 3),
 "pi_wrath_txt": round(pal("F6", "Wrath")[1] - 0.05, 3),
 "pi_decree_nome": round(pal("F7", "Decree")[1] - 0.05, 3),
 "pi_decree_txt": round(pal("F7", "varre")[1] - 0.05, 3),
 "sheen": round(pal("F8", "Ring?")[1] - 0.1, 3),
 "aura_sol_sobe": round(pal("F9", "Garota")[1], 3),
 "pi_sol_arte": round(pal("F9", "Garota")[1] - 0.05, 3),
 "sol_out": round(F["F10"]["ini"], 3),
 "ab_A": round(pal("F10", "A:")[1], 3),
 "ab_B": round(pal("F10", "B:")[1], 3),
 "logo": round(F["F11"]["ini"], 3),
 # v2 (revisão R3, 14/12/2026): insert do Sol Ring na fala 1, de «mais» até 0,12 s antes da fala 2
 "ins_sol_ini": round(pal("F1", "mais")[1], 3),
 "ins_sol_fim": round(F["F2"]["ini"] - 0.12, 3),
}
json.dump({"total": TOT, "falas": falas, "eventos": ev}, open(f"{WK}/plano.json", "w"), ensure_ascii=False, indent=1)
for f in falas: print(f["id"], f["voz"], f["ini"], f["fim"], " ".join(p[0] for p in f["palavras"]))
print("TOTAL", TOT); print(ev)
