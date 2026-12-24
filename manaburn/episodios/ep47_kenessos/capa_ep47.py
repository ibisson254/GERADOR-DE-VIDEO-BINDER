"""MB-EP47: capa pelo modelo fixo (capas/capa_mb.py). Uso, na pasta do kit:  python3 capa_ep47.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
sys.argv = [str(p), '--carta', 'cards/src/ken.png', '--frase', 'FICOU FORA DO PRECON?', '--foco', 'US$ 37,94', '--selo', 'PRECON: RUMOR', '--ep', '47', '--tag', 'SOFÁ', '--saida', 'MB_EP47_CAPA.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
