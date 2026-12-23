"""MB-EP43: corte das duas faixas pelos silêncios medidos no áudio (ffmpeg silencedetect, −38 dB; eleven_v4, 23/12/2026), em vez do
cortes.split. Na v2 os cortes e as margens de cada fala vêm prontos do compor_vozes.py (cortes_falas.json).
Novo em relação ao MB-EP42: grava no data.js as marcas do episódio (DATA.m = instante no vídeo de cada palavra-chave de "marcas" no
episode.json, a partir dos tempos por palavra do ElevenLabs em palavras.json). O episode.js e o montar_ab.py leem as mesmas marcas.
Uso, na pasta do kit:  python3 compor_vozes.py ; python3 processar_vozes_cortes.py burn_v2.wav mana_v2.wav"""
import pathlib, json
_C = json.load(open('cortes_falas.json')); FALAS_B, FALAS_M = _C['B'], _C['M']   # escritos pelo compor_vozes.py
CORTES_B, CORTES_M = FALAS_B, FALAS_M   # as margens já vêm do compor_vozes.py
src = pathlib.Path('process.py').read_text(encoding='utf-8')
def troca(alvo, novo):
    global src
    assert alvo in src, 'o process.py mudou: rever este script'
    src = src.replace(alvo, novo)
troca("burn = split(load(sys.argv[1]), TEXT['B'])\nmana = split(load(sys.argv[2]), TEXT['M'])", """def _manual(x, cortes):
    import numpy as _np
    out = []
    for a, b in cortes:
        i = int(a * SR); j = int(b * SR) if b is not None else len(x)
        out.append(x[i:j].astype(_np.float32))
    return out
burn = _manual(load(sys.argv[1]), CORTES_B)
mana = _manual(load(sys.argv[2]), CORTES_M)
_CUT = []""")
troca("    idx = np.where(v)[0]\n", "    idx = np.where(v)[0]; _CUT.append([])\n")
troca("pos = b + xf; cortado += (b - a)", "pos = b + xf; cortado += (b - a); _CUT[-1].append((a / SR, b / SR))")
# a música cai na penúltima fala e corta (silêncio) antes da última
troca("tt = np.arange(n) / SR\n", """tt = np.arange(n) / SR
_l = lines[EPI['musica_cai_na_fala']]; m = m * np.where(tt < T_SLAM - 0.05, np.interp(tt, [_l['start'] - 0.1, _l['start'] + 0.25, _l['start'] + _l['dur'] - 0.35, _l['start'] + _l['dur'] - 0.05], [1, 0.45, 0.3, 0]), 1)[:, None]
""")
exec(compile(src, 'process.py (cortes pelos tempos das palavras)', 'exec'))
# ---------- marcas ----------
P = json.load(open('palavras.json')); INI = dict(B=CORTES_B, M=CORTES_M); CUT = dict(B=_CUT[:len(burn)], M=_CUT[len(burn):])
D = json.loads(pathlib.Path('data.js').read_text()[11:-1]); D['m'] = {}
for nome, (f, pal, *n) in EPI['marcas'].items():
    q, k = D['lines'][f]['who'], f // 2
    s = [t for w, t in P[q][k] if w == pal][(n[0] if n else 1) - 1 if len([1 for w, _ in P[q][k] if w == pal]) > 1 else 0] - INI[q][k][0]
    s -= sum(max(0, min(s, b) - a) for a, b in CUT[q][k])
    D['m'][nome] = round(D['lines'][f]['start'] + s / TEMPO.get(q, 1), 3)
pathlib.Path('data.js').write_text('const DATA=' + json.dumps(D, ensure_ascii=False) + ';')
print(D['m'])
