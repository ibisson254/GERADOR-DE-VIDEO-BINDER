"""Baixa do Scryfall as cartas do LL-R04 (PNG inteiro) e grava creditos.json. Confere a legalidade em Commander."""
import json, os, re, time, urllib.parse, urllib.request
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cartas')
N = ["Atraxa, Praetors' Voice", "Edgar Markov", "Yuriko, the Tiger's Shadow", "Korvold, Fae-Cursed King", "Miirym, Sentinel Wyrm",
     "Giada, Font of Hope", "Talrand, Sky Summoner", "K'rrik, Son of Yawgmoth", "Etali, Primal Storm", "Ghalta, Primal Hunger",
     "Meren of Clan Nel Toth", "Isshin, Two Heavens as One", "Sythis, Harvest's Hand", "Gishath, Sun's Avatar",
     "Wilhelt, the Rotcleaver", "The Gitrog Monster", "Breya, Etherium Shaper", "The Locust God"]
def get(u):
    time.sleep(.15)
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'BINDER-estudio/1.0', 'Accept': '*/*'})).read()
out = []
for n in N:
    q = f'!"{n}" game:paper lang:en -is:promo -is:digital frame:2015 -frame:showcase -frame:extendedart -is:borderless -is:textless border:black -is:etched -set:mul'
    try: r = json.loads(get('https://api.scryfall.com/cards/search?unique=prints&order=released&q=' + urllib.parse.quote(q)))['data']
    except Exception as e: print('FALHOU', n, e); continue
    r = [c for c in r if c.get('highres_image') and 'image_uris' in c] or r
    c = r[0]; f = re.sub(r'[^a-z0-9]+', '_', n.lower()).strip('_') + '.png'
    open(os.path.join(A, f), 'wb').write(get(c['image_uris']['png']))
    out.append(dict(ficheiro=f, nome=c['name'], set=c['set'].upper(), numero=c['collector_number'], colecao=c['set_name'], artista=c['artist'], data=c['released_at'],
                    commander=c['legalities']['commander'], tipo=c['type_line'], cores=c['color_identity'], url=c['scryfall_uri'].split('?')[0]))
    print(c['name'], c['set'], c['collector_number'], c['artist'], c['legalities']['commander'], c['type_line'], c['highres_image'])
json.dump(out, open(os.path.join(A, 'creditos.json'), 'w'), ensure_ascii=False, indent=1)
