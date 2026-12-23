"""MB-EP41: corte das duas faixas pelos silêncios medidos no áudio (ffmpeg silencedetect, −38 dB; eleven_v4, 23/12/2026), em vez do
cortes.split. Margem de 0,05 s antes e
até 0,15 s depois de cada fala, sem invadir a seguinte.
Uso, na pasta do kit:  python3 processar_vozes_cortes.py burn.mp3 mana.mp3"""
import pathlib
FALAS_B = [(0.15, 2.294), (3.237, 6.004), (7.132, 9.964), (10.848, 13.402), (14.109, 16.282), (16.980, 19.919)]
FALAS_M = [(0.08, 2.555), (3.604, 9.338), (10.259, 14.836), (15.635, 19.708), (20.501, 25.506), (26.237, 29.110)]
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
