"""Plano com tempos estimados (prévia sem voz): ~0,068 s por letra + pausas de pontuação."""
import json, os
from roteiro import FALAS
GAP_SAME, GAP_SWAP = 0.16, 0.10
t = 0.0; plano = []; prev = None
for sid, txt in FALAS:
    if prev is not None: t += GAP_SAME if prev == sid[0] else GAP_SWAP
    t0 = t; ws = []
    for w in txt.split():
        d = 0.10 + 0.062 * len(w.replace("*", ""))
        ws.append((w, t, t + d)); t += d + 0.06
        if w.rstrip("*")[-1] in ".!?:;…,": t += 0.18
    plano.append({"id": sid, "who": sid[0], "t0": t0, "t1": t, "words": ws}); prev = sid[0]
os.makedirs("out", exist_ok=True)
json.dump(plano, open("out/plano.json", "w"), indent=1, ensure_ascii=False)
json.dump({"fim_voz_s": t}, open("out/mix_medidas.json", "w"))
print("fim da voz estimado", round(t, 2))
