"""MB-EP42: corte das duas faixas pelos silêncios medidos no áudio (ffmpeg silencedetect, −38 dB; eleven_v4, 23/12/2026), em vez do
cortes.split. Margem de 0,05 s antes e até 0,15 s depois de cada fala, sem invadir a seguinte.
Grava também cortes_fala.json (trechos de silêncio retirados dentro de cada fala), que o tempos.py usa para achar as palavras no vídeo.
Uso, na pasta do kit:  python3 processar_vozes_cortes.py burn.mp3 mana.mp3"""
import pathlib
FALAS_B = [(0.10, 1.991), (3.251, 5.837), (6.548, 9.776), (10.421, 13.138), (13.703, 15.522), (16.045, 17.963), (18.626, 20.75)]
FALAS_M = [(0.08, 5.401), (7.145, 10.284), (11.518, 16.247), (17.236, 20.383), (21.066, 24.798), (25.778, 30.566), (31.219, 32.55)]
def _margens(f):
    out = []
    for k, (a, b) in enumerate(f):
        nxt = f[k + 1][0] - 0.05 if k + 1 < len(f) else None
        out.append((max(0.0, a - 0.05), min(b + 0.15, nxt) if nxt else None))
    return out
CORTES_B, CORTES_M = _margens(FALAS_B), _margens(FALAS_M)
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
troca("# ritmo: ", "json.dump(dict(B=[dict(ini=c[0], cortes=k) for c, k in zip(CORTES_B, _CUT[:len(burn)])], M=[dict(ini=c[0], cortes=k) for c, k in zip(CORTES_M, _CUT[len(burn):])]), open('cortes_fala.json', 'w'))\n# ritmo: ")
troca("tt = np.arange(n) / SR\n", "tt = np.arange(n) / SR\n_s = lines[EPI['musica_sai_na_fala']]['start']; m = m * np.where(tt < T_SLAM - 0.05, np.clip((_s + 0.35 - tt) / 0.55, 0, 1), 1)[:, None]   # a música sai na fala 13\n")
exec(compile(src, 'process.py (cortes pelos tempos das palavras)', 'exec'))
