"""MB-EP44: capa pelo modelo fixo (capas/capa_mb.py), com o foco «COMA» por cima e «A FICHA» por baixo, para se ler «COMA A FICHA».
Uso, na pasta do kit:  python3 capa_ep44.py   (precisa de cards/src/cane.png)"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
assert s.count('1185') == 1 and s.count('1395') == 2, 'o capa_mb.py mudou: rever'
s = s.replace('1185', '1487').replace('1395', '1268').replace("fit(a.frase.upper(), 118, 980)", "fit(a.frase.upper(), 150, 980)").replace("290, 1000", "360, 1000")
sys.argv = [str(p), '--carta', 'cards/src/cane.png', '--frase', 'A FICHA', '--foco', 'COMA', '--ep', '44', '--tag', 'SOFÁ', '--saida', 'MB_EP44_CAPA.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
