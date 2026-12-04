"""MB-EP25: corte das duas faixas pelos tempos das palavras devolvidos pelo ElevenLabs (eleven_v4, 04/12/2026), em vez do
cortes.split: as pausas da geração são curtas em vários pontos (ex.: Mana 24,18 → 24,87 s). Margem de 0,05 s antes e
até 0,15 s depois de cada fala, sem invadir a seguinte.
Uso, na pasta do kit:  python3 processar_vozes_cortes.py burn.mp3 mana.mp3"""
import pathlib
FALAS_B = [(0.08, 4.48), (5.509, 8.88), (9.72, 12.72), (13.348, 15.04), (15.817, 17.724), (18.24, 21.307), (22.057, 25.04)]
FALAS_M = [(0.08, 5.547), (7.646, 12.32), (13.413, 18.56), (19.32, 24.18), (24.869, 29.909), (30.4, 34.71), (35.264, 37.44)]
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
