"""MB-VIT05: episode.js = funções de cena do design v2/v3 (as do MB-EP69) + cenas deste episódio (cenas.js)."""
import re
s=open('/home/claude/repo/manaburn/episodios/ep69_o_comandante_que_mata_o_dono/episode.js').read(); base=s[s.index('const $ = id'):s.index("const t0 = em(0, 'perdeu')")]
base='\n'.join(l for l in base.split('\n') if not re.match(r'const (loja|balcao|maos|relogio|im|FU|am|mostra|gira|dado|cartas5|orb|mao|verso) =|// (o amigo|mão do dono)',l))
base=re.sub(r"const gira =.*?;",'',base)
# MIN_B: o último quadro de cada cena não passa do corte
base=base.replace('a + (j + 1) * p - .004, fn(j * p, j)','Math.min(b, a + (j + 1) * p) - .004, fn(j * p, j)'); assert 'Math.min(b, a +' in base
# sn: cada corte cai a meio de dois quadros; sem isto o arredondamento de data-risca deixava quadros soltos encolhidos
base=base.replace("const vis = (k, a, b, h) => `","const sn = t => (Math.round(t * 30) - .5) / 30;\nconst vis = (k, a, b, h) => `").replace("fr(k, a)},0.00001","fr(k, sn(a))},0.00001").replace("fr(k, b)}","fr(k, sn(b))}"); assert base.count('sn(')==2
h='''// MB-VIT05 · 1 comandante. 2 verbos. Vitrine da coleção no design das v2/v3 de 24/12/2026 (ordem de trabalho de 26/12/2026).
const EP = (() => {
const COR = 'preto', CR = "Vito, Thorn of the Dusk Rose (Core Set 2021), nº 127. Arte: Lie Setiawan.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
const CRA = "Vito, Thorn of the Dusk Rose (Core Set 2021), nº 127. Arte: Lie Setiawan. © Wizards of the Coast.<br>Telas reais do BINDER Vision; cartas na tela © Wizards, Marvel, CBS. Conteúdo de fã não oficial.";
'''
open('episode.js','w').write(h+base+open('/home/claude/w/cenas.js').read())
