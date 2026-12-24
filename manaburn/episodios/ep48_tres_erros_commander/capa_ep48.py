"""MB-EP48: capa pelo modelo fixo (capas/capa_mb.py). Uso, na pasta do kit:  python3 capa_ep48.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
sys.argv = [str(p), '--carta', 'cards/src/wog.png', '--frase', 'TODO COMMANDER VOCÊ COMETE', '--foco', '3 ERROS', '--ep', '48', '--tag', 'SOFÁ', '--saida', 'MB_EP48_CAPA.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
