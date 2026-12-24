"""MB-EP45: capa pelo modelo fixo (capas/capa_mb.py), com «+64» no verde da carta e «DE DANO» a branco, como pede o pacote.
Uso, na pasta do kit:  python3 capa_ep45.py"""
import pathlib, sys
p = pathlib.Path('capas/capa_mb.py').resolve(); s = p.read_text(encoding='utf-8')
alvo = "txt((W / 2, 1395), a.foco.upper(), fs, YEL, stroke=14)"; assert s.count(alvo) == 1 and s.count('YEL + (190,)') == 1
s = s.replace("fit(a.frase.upper(), 118, 980)", "fit(a.frase.upper(), 200, 980)").replace('1185', '1170').replace('YEL + (190,)', '(98, 216, 126, 190)')
s = s.replace(alvo, """x0 = (W - d.textlength(a.foco.upper(), font=F(fs))) / 2
for parte, cor in (('+64', (98, 216, 126)), (' DE DANO', WHITE)): txt((x0, 1395), parte, fs, cor, anchor='lm', stroke=14); x0 += d.textlength(parte, font=F(fs))""")
sys.argv = [str(p), '--carta', 'cards/src/hoof.png', '--frase', '7 ELFOS.', '--foco', '+64 DE DANO', '--ep', '45', '--tag', 'SOFÁ', '--saida', 'MB_EP45_CAPA.png']
exec(compile(s, str(p), 'exec'), {'__file__': str(p), '__name__': '__main__'})
