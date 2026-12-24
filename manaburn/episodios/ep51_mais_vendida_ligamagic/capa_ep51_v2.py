"""MB-EP51: capa pelo modelo fixo (capas/capa_mb.py). Uso, na pasta do kit:  python3 capa_ep51_v2.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
sys.argv = [str(p), '--carta', 'cards/src/snack.png', '--frase', 'A CARTA MAIS', '--foco', 'VENDIDA DE 2026', '--ep', '51', '--tag', 'SOFÁ', '--saida', 'MB_EP51_CAPA_v2.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
