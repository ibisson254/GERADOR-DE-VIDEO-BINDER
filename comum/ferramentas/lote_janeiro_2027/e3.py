"""Terceiro lote (24/12/2026): MB-EP62 a EP70."""
from J import *
E={}
K_=r"""
const loja = (h, o = .06) => `<div style="${D}background:#D9C08A"></div><div style="position:absolute;left:0;top:322px;width:1080px;height:130px;background:#8E2F26"></div>` + tx('LOJA DE CARTAS', 60, 338, 960, 96, '#FFF3D0') + h + `<div style="${D}background:rgba(6,8,20,${o})"></div>`;
const balcao = `<div style="position:absolute;left:0;top:1160px;width:1080px;height:300px;background:#5A3622"></div><div style="position:absolute;left:0;top:1160px;width:1080px;height:26px;background:#7A4B2E"></div>`;
const gira = (t, x, y, a, h) => G(x, y, a * w_(t, 1.3), 1, h);
const mostra = (k, m, img, cor, tit, s = 104, antes = '…', sa = 104) => BG(k, null, m, (t) => brilho(540, 900, 600, '216,220,230', .32) + G(540, 900, 5 * w_(t, .9), 1, verso(290, 520, 500, false))) + BC(k, m, null, img, cor) + vis(k, null, m, TT(antes, sa)) + vis(k, m, null, TT(tit, s));
"""
E[62]=dict(n=62,pasta='ep62_sol_ring_de_graca',titulo='A loja está dando um Sol Ring',cartas={'solp':'incolor'},falas=[
("M","[deadpan]","A loja está dando *um Sol Ring*.",'BIG'),
("B","[excited]","De graça? *Fui*!",'CB2'),
("M","[deadpan]","De graça. Se você gastar *cinquenta dólares* em produto selado.",'TV2'),
("B","[proud]","Olha quanto eu *economizei*!",'CB2'),
("M","[deadpan]","*Um por pessoa*. Enquanto durar o estoque.",'BIG'),
("B","[sneaky]","E se eu voltar *de bigode*?",'CB'),
("M","[deadpan]","O vendedor *conhece você*.",'TV2'),
("B","[mischievous]","Então eu levo *você*.",'CB'),
("M","[deadpan]","A, *compro e pego*. B, *levo um amigo*.",'AB'),
("B","[excited]","Dois amigos. *Dois anéis*!",'CB2'),
("M","[deadpan]","Abriu os boosters? Escaneia tudo *no BINDER*.",'')],
js=K_+r"""
const t0 = em(0, 'um'), F0 = BC(0, null, null, 'solp', 'incolor') + vis(0, null, t0, TT('A LOJA ESTÁ DANDO', 96)) + vis(0, t0, null, TT(`<span style="color:${VD}">SOL RING</span>`, 116)) + vis(0, t0, null, cxa('LOVE YOUR LOCAL GAME STORE', 90, 1320, 900, 92, 54));
const F1 = nada;
const t2 = em(2, 'Se'), t2b = em(2, 'cinquenta'), t2c = em(2, 'produto');
const F2 = TV(2, null, null, (t) => { const T = t + L_[2].start + .2; return loja(balcao + am('sorriso', t, { x: 270, w: 470, r: 2 * w_(t, .9) }) + gira(t, 780, 760, 2, carta('solp', 600, 480, 380)) + (T > t2b ? surge(T - t2b, 540, 1290, cxa('GASTOU US$ 50', 90, 1200, 900, 180, 98, '#fff', VERM)) : surge(t, 540, 1290, cxa('GRÁTIS', 240, 1200, 600, 180, 140, '#fff', VD)))); }) + vis(2, null, t2b, TT('DE GRAÇA…', 108)) + vis(2, t2b, t2c, TT('US$ 50 NUMA COMPRA', 80)) + vis(2, t2c, null, TT('EM PRODUTO SELADO', 90));
const F3 = nada;
const t4 = em(4, 'Enquanto'), F4 = BG(4, null, t4, (t, j) => grandeC('solp', 'incolor', t, j, { x: 90, y: 470, w: 560 }) + surge(t, 850, 860, tx('1', 680, 560, 360, 460, AM) + tx('POR', 680, 1000, 360, 90) + tx('PESSOA', 680, 1090, 360, 90))) + BG(4, t4, null, (t, j) => [0, 1, 2, 3, 4].map(i => { const u = t - .12 - i * .14, q = i === 4 ? 0 : cl(u / .2); return q >= 1 ? '' : `<div style="${D}opacity:${(1 - q).toFixed(2)};transform:translateY(${(-300 * q).toFixed(0)}px)">${carta('solp', 60 + i * 135, 560 + (i % 2) * 30, 420)}</div>`; }).join('')) + vis(4, null, t4, TT('1 POR PESSOA', 108)) + vis(4, t4, null, TT('ENQUANTO DURAR', 104)) + vis(4, t4, null, cxa('PARTICIPANTES: PERGUNTE NA SUA LOJA', 60, 1328, 960, 78, 44));
const F5 = nada;
const bigode = (x, y, s) => G(x, y, 0, s, `<div style="position:absolute;left:${x - 110}px;top:${y}px;width:110px;height:54px;border-radius:0 0 0 90px;background:#24140D;transform:rotate(-12deg)"></div><div style="position:absolute;left:${x}px;top:${y}px;width:110px;height:54px;border-radius:0 0 90px 0;background:#24140D;transform:rotate(12deg)"></div>`);
const F6 = TV(6, null, null, (t) => loja(im('dupla', 60, 520, 960) + balcao + surge(t, 730, 950, `<div style="${D}transform:translateY(${t > 1 ? (600 * (t - 1) * (t - 1)).toFixed(0) : 0}px)">${bigode(752, 910, 1.15)}</div>`, .1) + (t > .75 ? surge(t - .75, 540, 1290, cxa('OI DE NOVO', 200, 1200, 680, 180, 100, '#1B1410', '#FFF7E6')) : ''))) + TT('ELE CONHECE VOCÊ', 100);
const F7 = nada;
const F8 = AB(8, 'A<br>COMPRO E PEGO', 'B<br>LEVO UM AMIGO', 50);
const F9 = nada;
""",cred=[(0,'POV: NA LOJA','Sol Ring, promo Love Your Local Game Store. Arte: Volkan Baga.<br>'+WOTC),(2,'POV: NA LOJA','Fonte: magic.wizards.com. US$ 50 ou o equivalente na sua moeda. Lojas participantes.<br>'+WOTC),(6,'POV: NA LOJA',WOTC)],
news=['Cliente economiza gastando cinquenta','Bigode falso é barrado no balcão','Anel grátis movimenta a loja','Amigo é levado como cupom'],
sons=[[0,0,-.12,"thump",1.2],[0,"um",0,"pop",.9],[1,0,0,"pop",.6],[2,0,.2,"pop",.8],[2,"cinquenta",0,"thump",1.2],[2,"produto",0,"marker",.7],[4,0,.02,"thump",1],[4,"Enquanto",0,"shuffle",1],[6,.1,.1,"flick",.8],[6,.75,.2,"pop",.9],[8,"B,",0,"marker",.9]],
fecho='Abriu os boosters?|Escaneia tudo *no BINDER*.',capa=('solp','A LOJA DÁ UM','SOL RING','POV DE LOJA'))
E[63]=dict(n=63,pasta='ep63_quarenta_cavalos',titulo='40 cavalos. 1.600 de dano.',cartas={'herd':'branco','coat':'incolor'},falas=[
("M","[deadpan]","Quarenta cavalos. *Mil e seiscentos* de dano.",'BIG'),
("B","[alarmed]","Que *fazenda* é essa?",'CB2'),
("M","[deadpan]","*Storm Herd*. Um cavalo voador para cada ponto *de vida*.",'BIG'),
("B","[excited]","Eu tenho *quarenta*!",'CB2'),
("M","[deadpan]","Aí entra *Coat of Arms*. Cada cavalo cresce *por cada irmão*.",'BIG'),
("B","[confused]","Trinta e nove *irmãos*?",'CB'),
("M","[deadpan]","Quarenta de força. *Quarenta vezes*.",'TV2'),
("B","[worried]","E quem *limpa* isso?",'CB'),
("M","[deadpan]","A, *eu fujo*. B, *eu monto*.",'AB'),
("B","[mischievous]","Eu monto. *Sem sela*.",'CB2'),
("M","[deadpan]","Tem um desses parado? Escaneia *no BINDER*.",'')],
js=K_+r"""
// a tropa: 40 recortes exatos da arte oficial, em 8 × 5
const cav = (i, x, y, w, h) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;overflow:hidden;border-radius:12px;border:4px solid #FFF3D0;box-sizing:border-box"><img src="cards/herd.png" style="position:absolute;width:${w * 2.1}px;left:${-w * (.2 + .5 * (i % 3) / 2)}px;top:${-w * .42}px"></div>`;
const tropa = (t, n, x0, y0, W, H, f) => { const w = W / 8 - 8, h = H / 5 - 8; return [...Array(40)].map((_, i) => i >= n ? '' : (() => { const x = x0 + (i % 8) * (w + 8), y = y0 + Math.floor(i / 8) * (h + 8) + 5 * w_(t, .5, i / 7); return cav(i, x, y, w, h) + (f ? tx(f, x, y + h - 46, w, f.length > 3 ? 38 : 44, AM) : ''); })()).join(''); };
const t0 = em(0, 'Mil'), F0 = BG(0, null, null, (t) => brilho(540, 900, 760, '255,226,150', .4) + tropa(t, 40, 50, 460, 980, 800, '')) + vis(0, null, t0, TT('40 CAVALOS =', 108)) + vis(0, t0, null, TT(`= <span style="color:${VERM}">1.600</span> DE DANO`, 100)) + quadros(0, t0, Z(0), (t) => surge(t, 540, 1340, cxa('40 × 40 = 1.600', 140, 1285, 800, 120, 96, VD)));
const F1 = nada;
const t2 = em(2, 'Um'), t2b = em(2, 'de'), F2 = BC(2, null, t2b, 'herd', 'branco') + BG(2, t2b, null, (t, j) => tropa(t, Math.min(40, 4 + Math.floor(t * 50)), 50, 460, 980, 800, '1/1')) + vis(2, null, t2, TT('STORM HERD', 112)) + vis(2, t2, t2b, TT('1 VIDA = 1 CAVALO', 100)) + vis(2, t2b, null, TT('40 DE VIDA = 40', 104));
const F3 = nada;
const t4 = em(4, 'Coat'), t4b = em(4, 'Cada'), F4 = mostra(4, t4, 'coat', 'incolor', 'COAT OF ARMS', 104, 'AÍ ENTRA…', 108) + quadros(4, t4b, Z(4), (t) => surge(t, 540, 1330, cxa('1 + 39 IRMÃOS = 40/40', 60, 1270, 960, 130, 74, AM, 'rgba(20,24,30,.96)')));
const F5 = nada;
const t6 = em(6, 'Quarenta'), t6b = em(6, 'vezes'), F6 = TV(6, null, null, (t) => { const T = t + L_[6].start + .2, u = T - t6b + .45; return tropa(t, 40, 40, 350, 1000, 700, '40/40') + (u > 0 ? surge(u, 540, 1230, cxa('1.600', 200, 1090, 680, 260, 230, VERM, 'rgba(20,24,30,.96)')) : cxa('40/40 CADA', 200, 1110, 680, 200, 110, AM)); }) + vis(6, null, t6b, TT('40 DE FORÇA CADA', 96)) + vis(6, t6b, null, TT('A MESA TEM 120', 104));
const F7 = nada;
const F8 = AB(8, 'A<br>EU FUJO', 'B<br>EU MONTO', 66);
const F9 = nada;
""",cred=[(0,'A CONTA',cred('herd')),(4,'A CONTA',cred('coat')),(6,'A CONTA',cred('herd','coat'))],
news=['Quarenta cavalos pousam na mesa','Vizinho reclama do barulho de asa','Fazendeiro nega ser o dono','Oponente pede capacete emprestado'],
sons=[[0,0,-.12,"thump",1.2],[0,"Mil",0,"thump",1.1],[1,0,0,"pop",.6],[2,0,.02,"flick",1],[2,"Um",0,"pop",.8],[2,"de",0,"shuffle",1.1],[4,0,.02,"flick",.8],[4,"Coat",0,"thump",1.2],[4,"Cada",0,"pop",.9],[6,0,.1,"shuffle",.9],[6,"vezes",-.45,"thump",1.3],[8,"B,",0,"marker",.9]],
fecho='Tem um desses parado?|Escaneia *no BINDER*.',capa=('herd','40 CAVALOS','1.600 DE DANO','A CONTA'))
E[64]=dict(n=64,pasta='ep64_nao_sou_a_ameaca',titulo='Ele disse: eu não sou a ameaça',cartas={'tithe':'branco'},falas=[
("M","[deadpan]","Ele disse: *eu não sou a ameaça*.",'TV2'),
("B","[innocent]","Eu tô *quietinho*.",'CB'),
("M","[deadpan]","Com um *Smothering Tithe* na mesa.",'BIG'),
("B","[defensive]","É *decoração*!",'CB2'),
("M","[deadpan]","Um tesouro. Quatro. *Onze tesouros*.",'TV2'),
("B","[nervous]","É a minha *poupança*.",'CB'),
("M","[deadpan]","A mesa inteira *virou pra ele*.",'TV2'),
("B","[offended]","Por que sempre *eu*?",'CB2'),
("M","[deadpan]","A, *ataco ele*. B, *acredito nele*.",'AB'),
("B","[whispering]","Acredita em mim. *Eu divido*.",'CB'),
("M","[deadpan]","Põe o seu deck no BINDER. *Ele não mente*.",'')],
js=K_+r"""
const t0 = em(0, 'eu'), F0 = BG(0, null, t0, (t) => brilho(540, 900, 640, '255,216,74', .34) + cartas5(t, 560, 330, 165)) + TV(0, t0, null, (t) => am('inocente', t, { w: 720, r: 2 * w_(t, 1.1) }) + cartas5(t, 1120, 150, 120), FU('fA')) + TT('“EU NÃO SOU A AMEAÇA”', 78);
const F1 = nada;
const t2 = em(2, 'Smothering'), F2 = mostra(2, t2, 'tithe', 'branco', 'SMOTHERING TITHE', 90, 'NA MESA DELE:', 104);
const F3 = nada;
const moeda = (x, y, w) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:50%;background:#F2B632;border:9px solid #24140D;box-sizing:border-box"></div><div style="position:absolute;left:${x + w * .22}px;top:${y + w * .22}px;width:${w * .56}px;height:${w * .56}px;border-radius:50%;border:8px solid #A8701A;box-sizing:border-box"></div>`;
const s4 = L_[4].start + .2, t4a = em(4, 'Quatro.'), t4b = em(4, 'Onze'), pos4 = i => i < 5 ? [70 + i * 190, 1150] : i < 9 ? [165 + (i - 5) * 190, 980] : [355 + (i - 9) * 190, 810];
const F4 = TV(4, null, null, (t) => { const T = t + s4, n = T < t4a ? 1 : T < t4b ? 4 : 11; return carta('tithe', 40, 350, 300) + tx('' + n, 400, 350, 620, n > 9 ? 400 : 420, AM) + [...Array(n)].map((_, i) => { const [x, y] = pos4(i), u = T - (i < 1 ? s4 : i < 4 ? t4a + (i - 1) * .06 : t4b + (i - 4) * .05); return u < 0 ? '' : `<div style="${D}transform:translateY(${(-700 * Math.pow(1 - cl(u / .22), 2)).toFixed(0)}px)">${moeda(x, y, 178)}</div>`; }).join(''); }) + vis(4, null, t4a, TT('1 TESOURO', 108)) + vis(4, t4a, t4b, TT('4 TESOUROS', 108)) + vis(4, t4b, null, TT('11 TESOUROS', 112));
const F5 = nada;
const t6 = em(6, 'virou'), F6 = TV(6, null, null, (t) => { const v = t + L_[6].start + .2 - t6 + .3; return am(v > .3 ? 'inocente' : 'malandro', t, { x: 540, w: 560, dx: v > .3 ? 7 * w_(t, .12) : 0 }) + [0, 1, 2, 3, 4].map(i => moeda(290 + i * 100, 1160, 96)).join('') + maos(v, [['f1', 690, 640, 14], ['f2', 390, 760, 190], ['f3', 700, 930, -10]]); }, FU('fV')) + TT('A MESA VIROU PRA ELE', 84);
const F7 = nada;
const F8 = AB(8, 'A<br>ATACO ELE', 'B<br>ACREDITO NELE', 52);
const F9 = nada;
""",cred=[(0,'POV DE MESA',WOTC),(2,'POV DE MESA',cred('tithe')),(4,'POV DE MESA',cred('tithe')),(6,'POV DE MESA',WOTC)],
news=['Jogador quietinho junta onze tesouros','Mesa pede extrato da poupança','Decoração cobra dois de mana','Três dedos apontam para o mesmo lado'],
sons=[[0,0,-.12,"thump",1.2],[0,"eu",0,"flick",.8],[1,0,0,"pop",.6],[2,0,.02,"flick",.8],[2,"Smothering",0,"thump",1.3],[4,0,.2,"pop",.8],[4,"Quatro.",0,"pop",.95],[4,"Onze",0,"shuffle",1.1],[4,"Onze",.4,"thump",1.1],[6,"virou",-.3,"thump",.9],[6,"virou",-.1,"thump",.9],[6,"virou",.06,"thump",1],[8,"B,",0,"marker",.9]],
fecho='Põe o seu deck no BINDER.|*Ele não mente*.',capa=('tithe','ELE DISSE: EU NÃO','SOU A AMEAÇA','POV DE MESA'))
E[65]=dict(n=65,pasta='ep65_quatro_ou_oito',titulo='O mesmo comandante: 4 ou 8 de mana?',cartas={'kaalia':'vermelho+branco+preto','rift':'azul'},falas=[
("M","[deadpan]","O mesmo comandante. *Quatro ou oito* de mana?",'BIG'),
("B","[confident]","Oito. Eu *sempre* pago.",'CB'),
("M","[deadpan]","*Cyclonic Rift* mandou ele pra mão. E você devolveu *pra zona de comando*.",'BIG'),
("B","[defensive]","É a *casinha* dele!",'CB2'),
("M","[deadpan]","A casinha cobra. Terceira vez que ele sai, *oito*.",'TV2'),
("B","[worried]","E se sair *da mão*?",'CB'),
("M","[deadpan]","Da mão, *quatro*. Sem taxa.",'BIG'),
("B","[outraged]","Paguei pedágio *à toa*!",'CB2'),
("M","[deadpan]","A, *eu sabia*. B, *já paguei a mais*.",'AB'),
("B","[demanding]","Quero *reembolso*.",'CB'),
("M","[deadpan]","Escaneia o seu comandante *no BINDER*.",'')],
js=K_+r"""
const KC = 'vermelho+branco+preto', bola = (n, x, y, cor, s = 300) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${s}px;height:${s}px;border-radius:50%;background:rgba(20,24,30,.96);border:12px solid ${cor};box-sizing:border-box"></div>` + tx(n, x, y + s * .12, s, s * .72, cor);
const t0 = em(0, 'Quatro'), t0b = em(0, 'oito'), F0 = BC(0, null, null, 'kaalia', KC, { mais: (t) => { const T = t - .4; return (T > t0 ? surge(T - t0, 190, 1240, bola('4', 40, 1090, VD)) : '') + (T > t0b ? surge(T - t0b, 890, 1240, bola('8', 740, 1090, VERM)) : ''); } }) + vis(0, null, t0, TT('O MESMO COMANDANTE', 78)) + vis(0, t0, null, TT(`<span style="color:${VD}">4</span> OU <span style="color:${VERM}">8</span> DE MANA?`, 104));
const F1 = nada;
const t2 = em(2, 'E'), t2b = em(2, 'zona'), zona = (x, y, w, h, cor = AM) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:26px;border:10px dashed ${cor};background:rgba(255,216,74,.12);box-sizing:border-box"></div>`;
const F2 = BC(2, null, t2, 'rift', 'azul') + BG(2, t2, null, (t) => { const q = ease_(cl((t - .5) / .45)); return zona(600, 600, 430, 600) + tx('ZONA DE', 600, 480, 430, 62, AM) + tx('COMANDO', 600, 540, 430, 62, AM) + tx('MÃO', 50, 540, 430, 62) + carta('kaalia', 75 + 545 * q, 640 - 200 * Math.sin(Math.PI * q), 380); }) + vis(2, null, t2, TT('CYCLONIC RIFT', 104)) + vis(2, t2, t2b, TT('VOLTOU PRA MÃO…', 100)) + vis(2, t2b, null, TT('…E VOCÊ DEVOLVEU', 96));
const F3 = nada;
const t4 = em(4, 'Terceira'), t4b = em(4, 'oito'), F4 = TV(4, null, null, (t) => { const T = t + L_[4].start + .2, l = (i, a, b, c, t1) => T < t1 ? '' : surge(T - t1, 700, 480 + i * 230, `<div style="position:absolute;left:400px;top:${380 + i * 230}px;width:640px;height:200px;border-radius:22px;background:rgba(58,58,62,.94)"></div>` + tx(a, 415, 440 + i * 230, 250, 84) + tx(b, 690, 398 + i * 230, 330, 160, c)); return gira(t, 210, 700, 2, carta('kaalia', 40, 440, 330)) + l(0, '1ª VEZ', '4', '#fff', 0) + l(1, '2ª VEZ', '6', AM, t4 - .3) + l(2, '3ª VEZ', '8', VERM, t4b - .1) + cxa('+2 A CADA VEZ', 60, 1130, 960, 170, 118, AM); }) + TT('SAINDO DA ZONA', 104);
const F5 = nada;
const t6 = em(6, 'quatro'), F6 = BC(6, null, null, 'kaalia', KC, { mais: (t) => { const T = t + L_[6].start; return T > t6 ? surge(T - t6, 850, 1190, bola('4', 680, 1000, VD, 380)) : ''; } }) + vis(6, null, t6, TT('SAINDO DA MÃO', 104)) + vis(6, t6, null, TT('4. SEM TAXA', 112));
const F7 = nada;
const F8 = AB(8, 'A<br>EU SABIA', 'B<br>JÁ PAGUEI A MAIS', 48);
const F9 = nada;
""",cred=[(0,'ERRO DE COMMANDER',cred('kaalia')),(2,'ERRO DE COMMANDER',cred('rift','kaalia')),(4,'ERRO DE COMMANDER','Regra 903.8, Comprehensive Rules. '+cred('kaalia')),(8,'ERRO DE COMMANDER',cred('kaalia'))],
news=['Comandante paga pedágio na saída','Casinha reajusta em dois por viagem','Jogador pede recibo da mana','Mão cheia oferece hospedagem grátis'],
sons=[[0,0,-.12,"thump",1.2],[0,"Quatro",0,"pop",1],[0,"oito",0,"thump",1.1],[2,0,.02,"flick",1.1],[2,"E",0,"flick",.8],[2,"zona",0,"thump",.8],[4,0,.2,"pop",.8],[4,"Terceira",-.3,"pop",.9],[4,"oito",-.1,"thump",1.2],[6,0,.02,"flick",.9],[6,"quatro",0,"thump",1.2],[8,"B,",0,"marker",.9]],
fecho='Escaneia o seu comandante|*no BINDER*.',capa=('kaalia','O MESMO COMANDANTE','4 OU 8 DE MANA?','ERRO DE COMMANDER'))
E[66]=dict(n=66,pasta='ep66_seu_chefe',titulo='Seu chefe pela carta favorita dele',cartas={'warp':'azul','slaver':'incolor','teferi':'branco'},falas=[
("M","[deadpan]","Seu chefe pela *carta favorita* dele.",'BIG'),
("B","[whispering]","Fala baixo. *Ele segue a gente*.",'CB'),
("M","[deadpan]","*Time Warp*. Pede um turno extra. *Não paga*.",'BIG'),
("B","[tired]","Esse mês foram *quatro*.",'CB'),
("M","[deadpan]","*Mindslaver*. Controla o seu *próximo turno*.",'BIG'),
("B","[outraged]","E o meu *sábado*!",'CB2'),
("M","[deadpan]","*Teferi's Protection*. Deu problema, *ele some*.",'BIG'),
("B","[sarcastic]","E volta *no elogio*!",'CB2'),
("M","[deadpan]","A, *é o meu chefe*. B, *eu sou o chefe*.",'AB'),
("B","[nervous]","Chefe, isso é *pesquisa*.",'CB'),
("M","[deadpan]","Escaneia a sua no BINDER. *No intervalo*.",'')],
js=K_+r"""
const TR = [['warp', 'azul'], ['slaver', 'incolor'], ['teferi', 'branco']];
const t0 = em(0, 'carta'), F0 = BG(0, null, null, (t, j) => TR.map(([k, c], i) => `<div style="${D}transform-origin:${290 + i * 250}px 900px;transform:rotate(${(-9 + i * 9 + w_(t, 1.4, i / 3)).toFixed(1)}deg)">${aura(42 + i * 250, 520, 496, j, c)}${carta(k, 42 + i * 250, 520, 496)}</div>`).join('')) + vis(0, null, null, TT2('SEU CHEFE PELA', 'CARTA FAVORITA DELE', 92, 78));
const F1 = nada;
// a carta grande e a etiqueta do que ele faz
const signo = (k, w, img, cor, tit, s, t1, frase, fs) => BC(k, null, null, img, cor) + TT(tit, s) + quadros(k, t1, Z(k), (t) => surge(t, 540, 1330, cxa(frase, 60, 1265, 960, 140, fs, AM, 'rgba(20,24,30,.96)')));
const F2 = signo(2, 0, 'warp', 'azul', 'TIME WARP', 112, em(2, 'Pede'), 'TURNO EXTRA', 116) + quadros(2, em(2, 'Não'), Z(2), (t) => surge(t, 540, 1330, cxa('SEM PAGAR', 60, 1265, 960, 140, 116, '#fff', VERM)));
const F3 = nada;
const F4 = signo(4, 0, 'slaver', 'incolor', 'MINDSLAVER', 108, em(4, 'Controla'), 'CONTROLA O SEU TURNO', 78);
const F5 = nada;
const t6 = em(6, 'ele'), F6 = BG(6, null, t6 + .15, (t, j) => grandeC('teferi', 'branco', t, j)) + BG(6, t6 + .15, null, (t, j) => { const q = cl(t / .3); return `<div style="${D}opacity:${(1 - .82 * q).toFixed(2)};filter:blur(${(9 * q).toFixed(1)}px)">${grandeC('teferi', 'branco', t + 1, j)}</div>`; }) + TT("TEFERI'S PROTECTION", 84) + quadros(6, em(6, 'Deu'), t6, (t) => surge(t, 540, 1330, cxa('DEU PROBLEMA?', 60, 1265, 960, 140, 104, AM, 'rgba(20,24,30,.96)'))) + quadros(6, t6, Z(6), (t) => surge(t, 540, 1330, cxa('ELE SUMIU', 60, 1265, 960, 140, 116, '#fff', VERM)));
const F7 = nada;
const F8 = AB(8, 'A<br>É O MEU CHEFE', 'B<br>EU SOU O CHEFE', 52);
const F9 = nada;
""",cred=[(0,'HORÓSCOPO DE MAGIC',cred('warp','slaver','teferi')),(2,'HORÓSCOPO DE MAGIC',cred('warp')),(4,'HORÓSCOPO DE MAGIC',cred('slaver')),(6,'HORÓSCOPO DE MAGIC',cred('teferi')),(8,'HORÓSCOPO DE MAGIC',WOTC)],
news=['Chefe pede turno extra na sexta','Funcionário controlado até segunda','Gerente some e volta no elogio','Intervalo vira partida de Commander'],
sons=[[0,0,-.12,"thump",1.2],[0,"carta",0,"shuffle",.9],[1,0,0,"pop",.6],[2,0,.02,"thump",1.1],[2,"Pede",0,"pop",.8],[2,"Não",0,"thump",1],[4,0,.02,"thump",1.1],[4,"Controla",0,"pop",.9],[6,0,.02,"thump",1.1],[6,"Deu",0,"pop",.8],[6,"ele",0,"flick",1.2],[8,"B,",0,"marker",.9]],
fecho='Escaneia a sua no BINDER.|*No intervalo*.',capa=('slaver','SEU CHEFE PELA','CARTA FAVORITA','HORÓSCOPO'))
E[67]=dict(n=67,pasta='ep67_treze_cartas',titulo='13 cartas na mão. Ele ganhou.',cartas={'trisk':'azul'},falas=[
("M","[deadpan]","Treze cartas na mão. *Ele ganhou o jogo*.",'BIG'),
("B","[shocked]","Sem *atacar*?",'CB2'),
("M","[deadpan]","*Triskaidekaphile*. Começou o turno com *treze exatas*, ganhou.",'BIG'),
("B","[proud]","Até treze eu *sei contar*!",'CB'),
("M","[deadpan]","Doze, não. *Treze*, sim. Catorze, *não*.",'TV2'),
("B","[sneaky]","Então eu te dou *uma carta*.",'CB'),
("M","[deadpan]","Ele deu a décima quarta. E *salvou a mesa*.",'TV2'),
("B","[proud]","Presente *de inimigo*.",'CB2'),
("M","[deadpan]","A, *eu conto a mão dele*. B, *eu nem olhei*.",'AB'),
("B","[confused]","Eu tenho sete. *Eu acho*.",'CB'),
("M","[deadpan]","Perdeu a conta das suas? Escaneia *no BINDER*.",'')],
js=K_+r"""
// n versos oficiais em leque
const leque = (t, n, cx0, y, w, ab, novo) => [...Array(n)].map((_, i) => { const a = (i - (n - 1) / 2) * ab / Math.max(1, n - 1); return `<div style="${D}transform-origin:${cx0}px ${y + w * 3.1}px;transform:rotate(${(a + .8 * w_(t, 1.2, i / n)).toFixed(2)}deg)">${verso(cx0 - w / 2, y, w, novo && i === n - 1)}</div>`; }).join('');
const t0 = em(0, 'Ele'), F0 = BG(0, null, null, (t, j) => brilho(540, 900, 700, '92,180,255', .42) + leque(t, 13, 540, 560, 250, 84) + surge(t, 540, 1100, tx('13', 240, 900, 600, 420, AM))) + vis(0, null, t0, TT('13 CARTAS NA MÃO', 96)) + vis(0, t0, null, TT(`ELE <span style="color:${VD}">GANHOU</span>`, 112));
const F1 = nada;
const t2 = em(2, 'Começou'), t2b = em(2, 'treze'), F2 = BC(2, null, null, 'trisk', 'azul') + vis(2, null, t2, TT('TRISKAIDEKAPHILE', 92)) + vis(2, t2, t2b, TT('NO SEU TURNO…', 104)) + vis(2, t2b, null, TT('…13 EXATAS', 112)) + quadros(2, t2b, Z(2), (t) => surge(t, 540, 1330, cxa('VOCÊ GANHA O JOGO', 60, 1265, 960, 140, 82, VD, 'rgba(20,24,30,.96)')));
const F3 = nada;
const t4a = em(4, 'Treze'), t4b = em(4, 'Catorze'), placarM = (t, n, ok) => leque(t, n, 540, 420, 170, 80, n === 14) + tx('' + n, 190, 720, 700, 400, ok ? VD : VERM) + cxa(ok ? 'GANHA' : 'NÃO GANHA', 190, 1170, 700, 190, 100, '#fff', ok ? VD : VERM);
const F4 = TV(4, null, null, (t) => { const T = t + L_[4].start + .2; return T < t4a ? placarM(t, 12, 0) : T < t4b ? surge(T - t4a, 540, 900, placarM(t, 13, 1)) : placarM(t, 14, 0); }) + TT('TEM QUE SER 13', 104);
const F5 = nada;
const t6 = em(6, 'décima'), t6b = em(6, 'salvou'), F6 = TV(6, null, null, (t) => { const T = t + L_[6].start + .2, q = ease_(cl((T - t6 + .2) / .35)); return T < t6b ? am('malandro', t, { x: 320, w: 560 }) + leque(t, 13, 320, 1010, 120, 70) + `<div style="${D}transform-origin:800px 700px;transform:translate(${(-200 * q).toFixed(0)}px,${(330 * q).toFixed(0)}px) rotate(${(30 * q).toFixed(1)}deg)">${verso(720, 480, 230, true)}</div>` : am('bravo', t, { x: 320, w: 600, r: 3 * w_(t, .4) }) + surge(T - t6b, 800, 620, tx('14', 580, 420, 460, 380, VERM)) + surge(T - t6b, 540, 1290, cxa('MESA SALVA', 140, 1200, 800, 180, 112, '#fff', VD)); }, FU('fA')) + vis(6, null, t6b, TT('TOMA MAIS UMA', 104)) + vis(6, t6b, null, TT('14: NÃO GANHA', 104));
const F7 = nada;
const F8 = AB(8, 'A<br>EU CONTO', 'B<br>EU NEM OLHEI', 56);
const F9 = nada;
""",cred=[(0,'A CONTA',WOTC),(2,'A CONTA',cred('trisk')),(4,'A CONTA',cred('trisk')),(6,'A CONTA',WOTC)],
news=['Mão com treze encerra a partida','Décima quarta carta vira heroína','Oponente generoso é suspeito','Calculadora pede para comprar'],
sons=[[0,0,-.12,"thump",1.2],[0,"Ele",0,"pop",1],[1,0,0,"pop",.6],[2,0,.02,"flick",1],[2,"Começou",0,"marker",.7],[2,"treze",0,"thump",1.1],[4,0,.2,"pop",.8],[4,"Treze",0,"thump",1.1],[4,"Catorze",0,"pop",.9],[6,"décima",-.2,"flick",1.1],[6,"salvou",0,"thump",1.2],[8,"B,",0,"marker",.9]],
fecho='Perdeu a conta das suas?|Escaneia *no BINDER*.',capa=('trisk','13 CARTAS NA MÃO','ELE GANHOU','A CONTA'))
E[68]=dict(n=68,pasta='ep68_a_ultima_da_vitrine',titulo='Uma carta na vitrine. Dois clientes.',cartas={'dseason':'verde','thumb':'incolor'},falas=[
("M","[deadpan]","Uma *Doubling Season* na vitrine. *Dois clientes*.",'TV2'),
("B","[shouting]","Eu vi *primeiro*!",'CB2'),
("M","[deadpan]","Cara ou coroa. Ele puxou um *Krark's Thumb*.",'BIG'),
("B","[sneaky]","Com ele eu jogo *duas moedas*.",'CB'),
("M","[deadpan]","Vinte minutos de *discussão de regra*.",'TV2'),
("B","[insistent]","Vale na mesa, vale *na loja*!",'CB2'),
("M","[deadpan]","Entrou outro cliente. *Pagou*. E foi embora.",'TV2'),
("B","[shocked]","Ele nem *discutiu*!",'CB2'),
("M","[deadpan]","A, *cedo pro amigo*. B, *eu vi primeiro*.",'AB'),
("B","[stubborn]","Eu vi. *De longe*, mas vi.",'CB'),
("M","[deadpan]","Escaneia no BINDER. Vê *o que falta*.",'')],
js=K_+r"""
const vitrine = (h, br) => `<div style="position:absolute;left:300px;top:470px;width:480px;height:640px;border-radius:20px;background:rgba(210,235,255,.35);border:14px solid #5A3622;box-sizing:border-box"></div>` + h + `<div style="position:absolute;left:330px;top:500px;width:60px;height:560px;background:rgba(255,255,255,.28);transform:skewX(-14deg)"></div>`;
const t0 = em(0, 'Dois'), F0 = BC(0, null, t0, 'dseason', 'verde') + TV(0, t0, null, (t) => loja(vitrine(carta('dseason', 350, 510, 380)) + balcao + maos(t + .1, [['f1', 700, 690, 10], ['f2', 380, 800, 188]]))) + vis(0, null, t0, TT('A ÚLTIMA DA VITRINE', 86)) + vis(0, t0, null, TT('2 CLIENTES', 112));
const F1 = nada;
const moeda = (x, y, w, sx = 1, l = '?') => `<div style="${D}transform-origin:${x + w / 2}px ${y + w / 2}px;transform:scaleX(${Math.max(.06, Math.abs(sx)).toFixed(2)})"><div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:50%;background:#F2B632;border:12px solid #24140D;box-sizing:border-box"></div>${tx(l, x, y + w * .16, w, w * .64, '#7A4B12')}</div>`;
const t2 = em(2, 'Ele'), t2b = em(2, "Krark's"), F2 = BG(2, null, t2b, (t) => brilho(540, 900, 620, '255,216,74', .4) + moeda(330, 640 - 160 * Math.abs(w_(t, 1.1)), 420, w_(t, .35), Math.floor(t * 5.7) % 2 ? 'C' : 'K')) + BC(2, t2b, null, 'thumb', 'incolor') + vis(2, null, t2, TT('CARA OU COROA', 104)) + vis(2, t2, t2b, TT('AÍ ELE PUXOU…', 104)) + vis(2, t2b, null, TT("KRARK'S THUMB", 104)) + quadros(2, t2b + .5, Math.max(t2b + .6, Z(2)), (t) => surge(t, 540, 1330, cxa('2 MOEDAS, IGNORA UMA', 60, 1265, 960, 140, 70, AM, 'rgba(20,24,30,.96)')));
const F3 = nada;
const F4 = TV(4, null, null, (t) => loja(vitrine(carta('dseason', 350, 510, 380)) + balcao + relogio(370, 560, 340, 14 + t * .4) + am('sono', t, { x: 170, w: 380, dy: 40 }) + `<div style="${D}transform-origin:890px 900px;transform:scaleX(-1) translateX(${-(890 - 540) * 2 + 0}px)">${''}</div>` + im('dupla', 720, 760, 340) + surge(t, 250, 600, cxa('BLÁ', 40, 480, 250, 130, 96, '#1B1410', '#FFF7E6'), .2) + surge(t, 900, 600, cxa('BLÁ BLÁ', 730, 560, 330, 130, 66, '#1B1410', '#FFF7E6'), .6) + surge(t, 540, 1290, cxa('+20 MINUTOS', 140, 1220, 800, 160, 100, '#fff', VERM), .35))) + TT('DISCUSSÃO DE REGRA', 88);
const F5 = nada;
const t6 = em(6, 'Pagou'), t6b = em(6, 'foi'), F6 = TV(6, null, null, (t) => { const T = t + L_[6].start + .2, vai = Math.max(0, T - t6b), pg_ = T > t6; return loja(vitrine(pg_ ? '' : carta('dseason', 350, 510, 380)) + balcao + (pg_ ? tx('VENDIDA', 320, 720, 440, 92, '#8E2F26') : '') + `<div style="${D}transform:translateX(${(900 * vai * vai + 700 * (1 - ease_(cl(t / .35)))).toFixed(0)}px)">${am('sorriso', t, { x: 820, w: 480 }) + (pg_ ? carta('dseason', 640, 940, 170) : '')}</div>` + (pg_ ? surge(T - t6, 300, 1290, cxa('PAGO', 60, 1210, 460, 170, 130, '#fff', VD)) : '')); }) + vis(6, null, t6, TT('ENTROU OUTRO', 108)) + vis(6, t6, null, TT('PAGOU E SAIU', 108));
const F7 = nada;
const F8 = AB(8, 'A<br>CEDO PRO AMIGO', 'B<br>EU VI PRIMEIRO', 50);
const F9 = nada;
""",cred=[(0,'POV: NA LOJA',cred('dseason')),(2,'POV: NA LOJA',cred('thumb')),(4,'POV: NA LOJA',cred('dseason')),(6,'POV: NA LOJA',cred('dseason'))],
news=['Dois clientes, uma carta, zero vendas','Moeda pede para sair da discussão','Terceiro cliente resolve em segundos','Vitrine vazia pede silêncio'],
sons=[[0,0,-.12,"thump",1.2],[0,"Dois",0,"thump",1],[0,"Dois",.2,"pop",.8],[1,0,0,"pop",.6],[2,0,.05,"pop",.9],[2,"Ele",0,"flick",.8],[2,"Krark's",0,"thump",1.2],[4,0,.4,"pop",.7],[4,0,.55,"thump",.9],[4,0,.8,"pop",.8],[6,0,.1,"flick",.8],[6,"Pagou",0,"thump",1.1],[6,"foi",0,"shuffle",.8],[8,"B,",0,"marker",.9]],
fecho='Escaneia no BINDER.|Vê *o que falta*.',baixa=[0,2],capa=('dseason','A ÚLTIMA DA VITRINE','2 CLIENTES','POV DE LOJA'))
E[69]=dict(n=69,pasta='ep69_o_comandante_que_mata_o_dono',titulo='Ele conjurou o comandante. E perdeu o jogo.',cartas={'phage':'preto'},falas=[
("M","[deadpan]","Ele conjurou o comandante. E *perdeu o jogo*.",'BIG'),
("B","[shocked]","Quem *matou* ele?",'CB2'),
("M","[deadpan]","O comandante. *Phage the Untouchable*.",'BIG'),
("B","[confused]","Mas ela é *dele*!",'CB'),
("M","[deadpan]","Se ela não vier *da mão*, o dono perde. E comandante sai *da zona de comando*.",'TV2'),
("B","[outraged]","Ninguém *leu a carta*?",'CB2'),
("M","[deadpan]","Sete de mana. Zero ataques. *Uma derrota*.",'TV2'),
("B","[impressed]","Turno *eficiente*.",'CB'),
("M","[deadpan]","A, *eu avisava*. B, *eu deixava*.",'AB'),
("B","[mischievous]","Eu deixava. *E filmava*.",'CB'),
("M","[deadpan]","Lê antes. Escaneia *no BINDER*.",'')],
js=K_+r"""
const t0 = em(0, 'perdeu'), F0 = BC(0, null, null, 'phage', 'preto') + vis(0, null, t0, TT('CONJUROU O COMANDANTE', 66)) + vis(0, t0, null, TT(`E <span style="color:${VERM}">PERDEU O JOGO</span>`, 96)) + quadros(0, t0, Z(0), (t) => surge(t, 540, 1330, cxa('40 → 0', 240, 1265, 600, 140, 116, '#fff', VERM)));
const F1 = nada;
const t2 = em(2, 'Phage'), F2 = mostra(2, t2, 'phage', 'preto', 'PHAGE THE UNTOUCHABLE', 76, 'O COMANDANTE', 104);
const F3 = nada;
const t4 = em(4, 'dono'), t4b = em(4, 'E'), caminho = (y, a, b, c, on) => `<div style="position:absolute;left:400px;top:${y}px;width:640px;height:330px;border-radius:24px;background:rgba(58,58,62,.94);border:8px solid ${on ? c : 'transparent'};box-sizing:border-box"></div>` + tx(a, 400, y + 50, 640, 70) + tx(b, 400, y + 166, 640, 108, c);
const F4 = TV(4, null, null, (t) => { const T = t + L_[4].start + .2; return gira(t, 210, 800, 2, carta('phage', 35, 560, 350)) + surge(t, 720, 520, caminho(370, 'DA MÃO', 'TUDO BEM', VD, T < t4)) + (T > t4 ? surge(T - t4, 720, 900, caminho(740, T > t4b ? 'DA ZONA' : 'DE OUTRO LUGAR', 'PERDE', VERM, true)) : '') + (T > t4b ? surge(T - t4b, 540, 1240, cxa('COMANDANTE SAI DAQUI', 60, 1120, 960, 160, 70, '#fff', VERM)) : ''); }) + vis(4, null, t4b, TT('DE ONDE ELA VEIO?', 96)) + vis(4, t4b, null, TT('ZONA DE COMANDO', 96));
const F5 = nada;
const t6a = em(6, 'Zero'), t6b = em(6, 'Uma'), F6 = TV(6, null, null, (t) => { const T = t + L_[6].start + .2, r = (h, v, y, t1, cor) => T < t1 ? '' : surge(T - t1, 540, y + 110, `<div style="position:absolute;left:60px;top:${y}px;width:960px;height:230px;border-radius:24px;background:rgba(58,58,62,.94)"></div>` + tx(h, 80, y + 62, 620, 104) + tx(v, 720, y + 22, 280, 184, cor)); return r('MANA', '7', 380, 0, '#fff') + r('ATAQUES', '0', 660, t6a, '#fff') + r('DERROTAS', '1', 940, t6b, VERM); }) + TT('RESUMO DO TURNO', 98);
const F7 = nada;
const F8 = AB(8, 'A<br>EU AVISAVA', 'B<br>EU DEIXAVA', 60);
const F9 = nada;
""",cred=[(0,'ERRO DE COMMANDER',cred('phage')),(4,'ERRO DE COMMANDER',cred('phage')),(6,'ERRO DE COMMANDER',cred('phage'))],
news=['Comandante derrota o próprio dono','Mesa comemora sem levantar a mão','Jogador perde em turno impecável','Texto da carta pede para ser lido'],
sons=[[0,0,-.12,"thump",1.2],[0,"perdeu",0,"thump",1.2],[1,0,0,"pop",.6],[2,0,.02,"flick",.8],[2,"Phage",0,"thump",1.2],[4,0,.2,"pop",.8],[4,"dono",0,"thump",.9],[4,"E",0,"marker",.9],[6,0,.2,"pop",.8],[6,"Zero",0,"pop",.85],[6,"Uma",0,"thump",1.2],[8,"B,",0,"marker",.9]],
fecho='Lê antes.|Escaneia *no BINDER*.',capa=('phage','O COMANDANTE QUE','MATA O DONO','ERRO DE COMMANDER'))
E[70]=dict(n=70,pasta='ep70_leilao_na_mesa',titulo='Ele leiloou a mesa inteira',cartas={'auction':'vermelho','kaalia':'vermelho+branco+preto','forest':'verde'},falas=[
("M","[deadpan]","Sete de mana. E a mesa virou *leilão*.",'BIG'),
("B","[auctioneer]","Quem dá *mais*?",'CB2'),
("M","[deadpan]","*Thieves' Auction*. Tudo que está na mesa *vai pro meio*.",'BIG'),
("B","[worried]","O meu comandante *também*?",'CB'),
("M","[deadpan]","Ele escolheu primeiro. Pegou *o seu comandante*.",'TV2'),
("B","[defeated]","E eu peguei *uma floresta*.",'CB'),
("M","[deadpan]","*Virada*.",'TV2'),
("B","[angry]","Eu quero *a minha mesa* de volta!",'CB2'),
("M","[deadpan]","A, *eu saio da mesa*. B, *eu jogo essa carta*.",'AB'),
("B","[mischievous]","Eu jogo. *E escolho rindo*.",'CB'),
("M","[deadpan]","Sabe o que é seu? Escaneia *no BINDER*.",'')],
js=K_+r"""
const KC = 'vermelho+branco+preto';
const martelo = (t, x, y) => { const a = -38 + 38 * Math.abs(w_(t, .9)); return `<div style="${D}transform-origin:${x + 260}px ${y + 200}px;transform:rotate(${a.toFixed(1)}deg)"><div style="position:absolute;left:${x + 60}px;top:${y + 86}px;width:260px;height:32px;border-radius:16px;background:#8B5A2B;border:6px solid #24140D;box-sizing:border-box"></div><div style="position:absolute;left:${x}px;top:${y}px;width:96px;height:204px;border-radius:18px;background:#A66A33;border:8px solid #24140D;box-sizing:border-box"></div></div>`; };
const t0 = em(0, 'E'), F0 = BC(0, null, null, 'auction', 'vermelho', { mais: (t) => martelo(t, 720, 1080) }) + vis(0, null, t0, TT('7 DE MANA', 112)) + vis(0, t0, null, TT(`A MESA VIROU <span style="color:${AM}">LEILÃO</span>`, 84));
const F1 = nada;
const MONTE = [['kaalia', -330, -120, -14], ['forest', 300, -190, 11], [null, -120, 210, 6], [null, 250, 170, -9], ['forest', -10, -60, 3], [null, -330, 230, 18]];
const t2 = em(2, 'Tudo'), F2 = BC(2, null, t2, 'auction', 'vermelho') + BG(2, t2, null, (t) => brilho(540, 900, 620, '255,140,60', .36) + MONTE.map(([k, x, y, r], i) => { const q = 1 - ease_(cl((t - i * .06) / .4)), X = 540 + x * (.55 + 1.9 * q), Y = 880 + y * (.6 + 1.9 * q); return G(X, Y, r + 60 * q, 1, k ? carta(k, X - 150, Y - 210, 300) : verso(X - 150, Y - 210, 300, false)); }).join('')) + vis(2, null, t2, TT("THIEVES' AUCTION", 96)) + vis(2, t2, null, TT('TUDO VAI PRO MEIO', 94));
const F3 = nada;
const t4 = em(4, 'Pegou'), F4 = TV(4, null, null, (t) => { const u = t + L_[4].start + .2 - t4; return am('malandro', t, { x: 330, w: 640, r: 2 * w_(t, .9) }) + (u > 0 ? surge(u, 780, 830, G(780, 830, 5 * w_(t, 1), 1, carta('kaalia', 600, 560, 400))) : martelo(t, 640, 760)) + (u > .3 ? surge(u - .3, 540, 1300, cxa('VENDIDA!', 190, 1215, 700, 170, 128, '#fff', VERM)) : ''); }, FU('fV')) + vis(4, null, t4, TT('ELE ESCOLHE PRIMEIRO', 82)) + vis(4, t4, null, TT('O SEU COMANDANTE', 94));
const F5 = nada;
const F6 = TV(6, null, null, (t) => { const q = ease_(cl(t / .3)); return brilho(540, 850, 560, '98,216,126', .4) + G(540, 850, 90 * q, 1, carta('forest', 305, 520, 470)) + ''; }) + TT('VIRADA', 116);
const F7 = nada;
const F8 = AB(8, 'A<br>EU SAIO', 'B<br>EU JOGO ESSA', 56);
const F9 = nada;
""",cred=[(0,'POV DE MESA',cred('auction')),(2,'POV DE MESA',cred('auction','kaalia','forest')),(4,'POV DE MESA',cred('kaalia')),(6,'POV DE MESA',cred('forest'))],
news=['Comandante arrematado em um lance','Floresta entra virada no pregão','Dono da mesa perde a mesa','Leiloeiro ri antes de escolher'],
sons=[[0,0,-.12,"thump",1.2],[0,"E",0,"thump",1],[1,0,0,"thump",.8],[2,0,.02,"flick",1],[2,"Tudo",0,"shuffle",1.2],[4,0,.2,"pop",.8],[4,"Pegou",0,"flick",1],[4,"Pegou",.3,"thump",1.2],[6,0,.1,"thump",1.2],[8,"B,",0,"marker",.9]],
fecho='Sabe o que é seu?|Escaneia *no BINDER*.',capa=('auction','ELE LEILOOU','A MESA INTEIRA','POV DE MESA'))
if __name__=='__main__':
    import multiprocessing as mp
    ns=[int(x) for x in sys.argv[1:]] or list(E)
    for n in ns:
        for c in set(E[n]['cartas'].values()):
            if not (H/f'jan/aura/{c}_089.webp').exists(): aura(c,next(iter(E[n]['cartas'])))
    with mp.Pool(4) as p: p.map(previa,[E[n] for n in ns],chunksize=1)
