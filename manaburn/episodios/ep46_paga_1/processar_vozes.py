"""MB-EP46: cinco vozes (Burn, Mana e três jogadores fora de cena: J dono do Rhystic, O e P oponentes). Corta as faixas pelos silêncios medidos (cortes_falas.json) e grava em DATA.m o instante no vídeo de cada
expressão usada em em(fala, 'expressão') no episode.js, a partir dos tempos por palavra do ElevenLabs (palavras.json).
Uso, na pasta do kit:  python3 processar_vozes.py burn.mp3 mana.mp3 jogador.mp3 opon1.mp3 opon2.mp3 ; python3 sons.py"""
import json, pathlib, re
_C = json.load(open('cortes_falas.json')); CORTES = _C; CORTES_B, CORTES_M = _C['B'], _C['M']
src = pathlib.Path('process.py').read_text(encoding='utf-8')


def troca(alvo, novo):
    global src
    assert alvo in src, 'o process.py mudou: rever este script'
    src = src.replace(alvo, novo)


troca("burn = split(load(sys.argv[1]), TEXT['B'])\nmana = split(load(sys.argv[2]), TEXT['M'])", """def _manual(x, cortes):
    return [x[int(a * SR):int(b * SR)].astype(np.float32) for a, b in cortes]
burn = _manual(load(sys.argv[1]), CORTES_B)
mana = _manual(load(sys.argv[2]), CORTES_M)
_CUT = []
EXTRA = {q: _manual(load(sys.argv[k]), CORTES[q]) for q, k in (('J', 3), ('O', 4), ('P', 5))}
for q in EXTRA: TEXT[q] = [roteiro.marca(f['legenda']) for f in EPI['falas'] if f['quem'] == q]""")
troca("order = []; _it = {", "EXTRA = {q: [level(x, 0.10) for x in v] for q, v in EXTRA.items()}\norder = []; _it = {**{q: iter(zip(v, TEXT[q])) for q, v in EXTRA.items()}, ")
troca("    idx = np.where(v)[0]\n", "    idx = np.where(v)[0]; _CUT.append([])\n")
troca("pos = b + xf; cortado += (b - a)", "pos = b + xf; cortado += (b - a); _CUT[-1].append((a / SR, b / SR))")
import parada; src = parada.aplica(src)
exec(compile(src, 'process.py (cortes pelos silêncios medidos)', 'exec'))
# ---------- marcas ----------
P = json.load(open('palavras.json')); INI = CORTES; CUT = dict(B=_CUT[:len(burn)], M=_CUT[len(burn):], **{q: [[]] * len(v) for q, v in EXTRA.items()})
D = json.loads(pathlib.Path('data.js').read_text()[11:-1]); D['m'] = {}
fontes = pathlib.Path('episode.js').read_text(encoding='utf-8') + pathlib.Path('sons.py').read_text(encoding='utf-8')
pares = set(re.findall(r"em\((\d+), '([^']+)'\)", fontes))
for f, exp in sorted(pares, key=lambda x: (int(x[0]), x[1])):
    f = int(f); q = D['lines'][f]['who']; k = sum(l['who'] == q for l in D['lines'][:f]); txt = D['lines'][f]['text'].replace('*', '')
    assert len(txt.split()) == len(P[q][k]), f'fala {f}: a legenda e a voz não têm as mesmas palavras'
    s = P[q][k][len(txt[:txt.index(exp)].split())][1] - INI[q][k][0]
    s -= sum(max(0, min(s, b) - a) for a, b in CUT[q][k])
    D['m'][f'{f}:{exp}'] = round(D['lines'][f]['start'] + s / TEMPO.get(q, 1), 3)
pathlib.Path('data.js').write_text('const DATA=' + json.dumps(D, ensure_ascii=False) + ';')
print(D['m'])
