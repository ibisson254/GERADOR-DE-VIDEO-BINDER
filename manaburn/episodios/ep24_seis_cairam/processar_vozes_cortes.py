"""MB-EP24: como o processar_vozes.py (corte pelo tts), mas a faixa do Mana é cortada nos tempos conferidos por transcrição
(sherpa-onnx whisper-tiny, 30/11/2026): o cortes.split juntava o «Pegaram.» da fala 10 ao fim da fala 8 (duas pausas de 0,45 s
seguidas). Tempos = fim/início das pausas do silencedetect (-40 dB, 0,4 s) na mana.mp3 desta geração. A faixa do Burn usa o split normal.
Uso, na pasta do kit:  python3 processar_vozes_cortes.py burn.mp3 mana.mp3"""
import pathlib
CORTES_M = [(None, 5.498), (7.383, 12.503), (13.987, 21.352), (22.327, 28.291), (28.741, 35.040), (35.655, 41.524), (42.042, None)]
src = pathlib.Path('process.py').read_text(encoding='utf-8')
alvo = "burn = split(load(sys.argv[1]), TEXT['B'])\nmana = split(load(sys.argv[2]), TEXT['M'])"
novo = """_TTS = {q: [(f.get('tts') or f['legenda']) for f in EPI['falas'] if f['quem'] == q] for q in 'BM'}
burn = split(load(sys.argv[1]), _TTS['B'])
def _manual(x, cortes):
    import numpy as _np
    env = _np.abs(x); thr = max(0.012, _np.percentile(env, 95) * 0.06); v = _np.where(env > thr)[0]
    out = []
    for a, b in cortes:
        i = int(a * SR) if a is not None else int(v[0]); j = int(b * SR) if b is not None else int(v[-1]) + 1
        out.append(x[i:j].astype(_np.float32))
    return out
mana = _manual(load(sys.argv[2]), CORTES_M)"""
assert alvo in src, 'o process.py mudou: rever este script'
exec(compile(src.replace(alvo, novo), 'process.py (cortes manuais do Mana)', 'exec'))
