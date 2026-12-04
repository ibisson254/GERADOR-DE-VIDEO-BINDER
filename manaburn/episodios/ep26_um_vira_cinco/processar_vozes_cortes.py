"""MB-EP26: corte das duas faixas pelos tempos das palavras devolvidos pelo ElevenLabs (eleven_v4, 04/12/2026), cópia do script do MB-EP25.
Uso, na pasta do kit:  python3 processar_vozes_cortes.py burn.mp3 mana.mp3"""
import pathlib
FALAS_B = [(0.08, 4.12), (4.96, 8.52), (9.28, 13.08), (13.76, 18.013), (18.267, 20.333), (20.56, 23.212), (23.36, 27.68)]
FALAS_M = [(0.08, 5.12), (6.867, 10.088), (11.32, 14.18), (15.36, 18.0), (18.88, 23.06), (24.08, 27.427), (28.432, 29.36)]
def _margens(f):
    out = []
    for k, (a, b) in enumerate(f):
        nxt = f[k + 1][0] - 0.05 if k + 1 < len(f) else None
        out.append((max(0.0, a - 0.05), min(b + 0.15, nxt) if nxt else None))
    return out
CORTES_B, CORTES_M = _margens(FALAS_B), _margens(FALAS_M)
src = pathlib.Path('process.py').read_text(encoding='utf-8')
alvo = "burn = split(load(sys.argv[1]), TEXT['B'])\nmana = split(load(sys.argv[2]), TEXT['M'])"
novo = """def _manual(x, cortes):
    import numpy as _np
    out = []
    for a, b in cortes:
        i = int(a * SR); j = int(b * SR) if b is not None else len(x)
        out.append(x[i:j].astype(_np.float32))
    return out
burn = _manual(load(sys.argv[1]), CORTES_B)
mana = _manual(load(sys.argv[2]), CORTES_M)"""
assert alvo in src, 'o process.py mudou: rever este script'
exec(compile(src.replace(alvo, novo), 'process.py (cortes pelos tempos das palavras)', 'exec'))
