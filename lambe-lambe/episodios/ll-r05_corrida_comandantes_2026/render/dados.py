"""Junta os JSON do EDHREC (json.edhrec.com/pages/commanders/<slug>.json, campo savedate_counts) em dados.json.
Uso: python3 -I dados.py <pasta_json> <dados.json>   · só guarda quem esteve no top 12 acumulado em algum dia de 2026"""
import json, glob, os, sys, datetime as D
P, O = sys.argv[1:3]
dias = [(D.date(2026, 1, 1) + D.timedelta(i)).isoformat() for i in range(365)]
T = {}
for f in glob.glob(P + '/*.json'):
    d = json.load(open(f)); s = d.get('savedate_counts') or {}; a = 0; v = []
    for k in dias: a += s.get(k, 0); v.append(a)
    T[os.path.basename(f)[:-5]] = v
ficam = set()
for i in range(365): ficam |= set(sorted(T, key=lambda n: -T[n][i])[:12])
lid, ant = [], None
for i, k in enumerate(dias):
    n = max(T, key=lambda n: T[n][i])
    if n != ant: lid.append((k, n)); ant = n
json.dump(dict(fonte='json.edhrec.com savedate_counts, lido a 01/01/2027', comandantes_lidos=len(T), dias=dias, acumulado={n: T[n] for n in sorted(ficam)}, lideres=lid), open(O, 'w'))
print(len(ficam), sorted(ficam)); print('líderes:', lid)
for i, t in ((30, 'jan'), (364, 'dez')): print(t, [(n, T[n][i]) for n in sorted(T, key=lambda n: -T[n][i])[:10]])
y = "yshtola-nights-blessed"; r = None
for i in range(30, 365):
    q = sorted(T, key=lambda n: -T[n][i]).index(y) + 1
    if q != r: print(dias[i], q, end=' | '); r = q
