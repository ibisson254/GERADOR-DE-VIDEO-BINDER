"""MB-ESP07 · linha do tempo: corta as falas pelas marcas de palavra (ElevenLabs Scribe) e monta a sequência."""
import json, subprocess, pathlib
W = pathlib.Path(__file__).parent
ATEMPO = {'tubo': 1.10, 'burn': 1.0, 'mana': 1.0}

def words(n):
    w = json.load(open(W / f'voz/{n}_words.json')); w = w['words'] if isinstance(w, dict) else w
    segs, cur = [], []
    for x in w:
        if x.get('type') != 'word': continue
        t = x['text']
        if t.startswith('[') and not t.endswith(']'):  # "[long" de "[long pause]"
            continue
        if t.endswith('pause]'):
            if cur: segs.append(cur); cur = []
            continue
        if t.startswith('['): continue
        cur.append({'w': t, 's': x['start'], 'e': x['end']})
    if cur: segs.append(cur)
    return segs

SEG = {n: words(n) for n in ATEMPO}
for n, s in SEG.items(): print(n, len(s), [' '.join(x['w'] for x in seg)[:28] for seg in s])

# ordem das falas: (quem, índice do segmento, cena, pausa antes)
ORDEM = [   # v3: o 1.º campo é o índice da fala na v2 (0–32); C1–C6 aplicados
    (0, 'tubo', 0, 'gancho', 0.35), (1, 'burn', 0, 'gancho', 0.20), (2, 'tubo', 1, 'gancho', 0.25),
    (3, 'tubo', 2, 'mapa', 0.45, 'localizado'),                                   # C1: corta «Referência local registrada: antigo Cinema Center.»
    # C2 (fala 4) e C3 (fala 5) saem
    (6, 'tubo', 4, 'dados', 0.45), (7, 'burn', 2, 'palco', 0.45), (8, 'tubo', 5, 'palco', 0.20),
    (9, 'burn', 3, 'burn_ataque', 0.55), (10, 'tubo', 6, 'erro', 0.35), (11, 'burn', 4, 'palco', 0.15), (12, 'tubo', 7, 'palco', 0.25),
    (13, 'mana', 0, 'mana', 0.70), (14, 'burn', 5, 'palco', 0.25), (15, 'mana', 1, 'palco', 0.20), (16, 'tubo', 8, 'palco', 0.25),
    (17, 'mana', 2, 'historia', 0.60, 'doze'),                                    # C4: corta «Card game … Riftbound…»
    (18, 'burn', 6, 'historia', 0.30),
    (19, 'mana', 3, 'moana', 0.55), (20, 'tubo', 9, 'moana', 0.40),
    (21, 'mana', 4, 'binder', 0.80), (22, 'burn', 7, 'binder', 0.30), (23, 'mana', 5, 'binder', 0.30),
    # C5 (fala 24) e C6 (fala 25) saem
    (26, 'mana', 6, 'reconc', 0.80), (27, 'tubo', 11, 'reconc', 0.30), (28, 'mana', 7, 'reconc', 0.45), (29, 'burn', 9, 'reconc', 0.30),
    (30, 'mana', 8, 'frase', 0.55), (31, 'mana', 9, 'frase', 0.55),
    (32, 'burn', 10, 'fecho', 2.60),
]
(W / 'seg').mkdir(exist_ok=True)
t = 0.0; linhas = []
JUNCOES = []
for ent in ORDEM:
    i, n, k, cena, gap = ent[:5]; ate = ent[5] if len(ent) > 5 else None
    seg = SEG[n][k]
    if ate:   # corte numa pausa: ≥ 60 ms depois da última palavra mantida, crossfade de 10 ms
        j = [q for q, x in enumerate(seg) if x['w'].lower().strip('.,!?…').startswith(ate)][0]
        assert seg[j + 1]['s'] - seg[j]['e'] > 0.07, (i, seg[j + 1]['s'] - seg[j]['e'])
        seg = seg[:j + 1]
    a = max(0, seg[0]['s'] - 0.06); b = seg[-1]['e'] + (0.07 if ate else 0.12)
    f = W / f'seg/v3_{i:02d}_{n}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', str(W / f'voz/{n}.mp3'),
                    '-af', f'atempo={ATEMPO[n]},afade=t=in:d=0.02,areverse,afade=t=in:d={0.01 if ate else 0.04},areverse', '-ar', '48000', '-ac', '1', str(f)], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)
    t += gap
    ws = [{'w': x['w'], 's': round(t + (x['s'] - a) / ATEMPO[n], 3), 'e': round(t + (x['e'] - a) / ATEMPO[n], 3)} for x in seg]
    linhas.append({'i': i, 'quem': n, 'cena': cena, 't0': round(t, 3), 't1': round(t + d, 3), 'arq': str(f), 'palavras': ws,
                   'texto': ' '.join(x['w'] for x in seg)})
    t += d
FIM_FALAS = t
json.dump({'linhas': linhas, 'fim_falas': round(t, 3)}, open(W / 'timeline.json', 'w'), ensure_ascii=False, indent=1)
for l in linhas: print(f"{l['t0']:7.2f} {l['t1']:7.2f} {l['quem']:5s} {l['cena']:12s} {l['texto'][:60]}")
print('fim falas', round(t, 2))
