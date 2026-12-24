"""MB-EP49: capa pelo modelo fixo (capas/capa_mb.py). Uso, na pasta do kit:  python3 capa_ep49_v2.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
sys.argv = [str(p), '--carta', 'cards/src/iron.png', '--frase', 'SEU TIO PEGOU', '--foco', 'SUA CARTA', '--ep', '49', '--tag', 'POV DE CEIA', '--saida', 'MB_EP49_CAPA_v2.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
