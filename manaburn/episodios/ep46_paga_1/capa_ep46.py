"""MB-EP46: capa pelo modelo fixo (capas/capa_mb.py), com «1?» no azul da carta, como pede o pacote.
Uso, na pasta do kit:  python3 capa_ep46.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
alvo = "txt((W / 2, 1395), a.foco.upper(), fs, YEL, stroke=14)"; assert s.count(alvo) == 1 and s.count('YEL + (190,)') == 1
s = s.replace("txt((W / 2, 1185), a.frase.upper(), fit(a.frase.upper(), 118, 980), WHITE)", """x0 = (W - d.textlength('PAGA 1?', font=F(210))) / 2
for parte, cor in (('PAGA ', WHITE), ('1?', (92, 180, 255))): txt((x0, 1140), parte, 210, cor, anchor='lm', stroke=14); x0 += d.textlength(parte, font=F(210))""")
s = s.replace("fit(a.frase.upper(), 118, 980)", "fit(a.frase.upper(), 200, 980)").replace('1185', '1170').replace('YEL + (190,)', '(92, 180, 255, 190)')
s = s.replace(alvo, """x0 = (W - d.textlength(a.foco.upper(), font=F(fs))) / 2
for parte, cor in (('NINGUÉM ', WHITE), ('PAGA', WHITE)): txt((x0, 1395), parte, fs, cor, anchor='lm', stroke=14); x0 += d.textlength(parte, font=F(fs))""")
sys.argv = [str(p), '--carta', 'cards/src/rhy.png', '--frase', 'PAGA 1?', '--foco', 'NINGUÉM PAGA', '--ep', '46', '--tag', 'POV DE MESA', '--saida', 'MB_EP46_CAPA.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
