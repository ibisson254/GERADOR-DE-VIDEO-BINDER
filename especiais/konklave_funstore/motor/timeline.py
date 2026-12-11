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
ORDEM = [
    ('tubo', 0, 'gancho', 0.35), ('burn', 0, 'gancho', 0.20), ('tubo', 1, 'gancho', 0.25),
    ('tubo', 2, 'mapa', 0.45), ('burn', 1, 'mapa_saida', 1.10), ('tubo', 3, 'palco', 0.25),
    ('tubo', 4, 'dados', 0.45), ('burn', 2, 'palco', 0.45), ('tubo', 5, 'palco', 0.20),
    ('burn', 3, 'burn_ataque', 0.55), ('tubo', 6, 'erro', 0.35), ('burn', 4, 'palco', 0.15), ('tubo', 7, 'palco', 0.25),
    ('mana', 0, 'mana', 0.70), ('burn', 5, 'palco', 0.25), ('mana', 1, 'palco', 0.20), ('tubo', 8, 'palco', 0.25),
    ('mana', 2, 'historia', 0.60), ('burn', 6, 'historia', 0.30),
    ('mana', 3, 'moana', 0.55), ('tubo', 9, 'moana', 0.40),
    ('mana', 4, 'binder', 0.80), ('burn', 7, 'binder', 0.30), ('mana', 5, 'binder', 0.30), ('burn', 8, 'binder', 0.35), ('tubo', 10, 'binder', 0.35),
    ('mana', 6, 'reconc', 0.80), ('tubo', 11, 'reconc', 0.30), ('mana', 7, 'reconc', 0.45), ('burn', 9, 'reconc', 0.30), ('mana', 8, 'frase', 0.55), ('mana', 9, 'frase', 0.55),
    ('burn', 10, 'fecho', 2.60),
]
(W / 'seg').mkdir(exist_ok=True)
t = 0.0; linhas = []
for i, (n, k, cena, gap) in enumerate(ORDEM):
    seg = SEG[n][k]; a = max(0, seg[0]['s'] - 0.06); b = seg[-1]['e'] + 0.12
    f = W / f'seg/{i:02d}_{n}.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', str(W / f'voz/{n}.mp3'),
                    '-af', f'atempo={ATEMPO[n]},afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse', '-ar', '48000', '-ac', '1', str(f)], check=True)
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
