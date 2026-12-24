from J import *
E={}
E[52]=dict(n=52,pasta='ep52_so_um_deckzinho',titulo='Ele disse que era só um deckzinho',cartas={'cradle':'verde'},falas=[
("M","[deadpan]","Ele disse que era só um *deckzinho*.",'TV2'),
("B","[excited]","Eu *adoro* deckzinho!",'CB2'),
("M","[deadpan]","Primeiro terreno: *Gaea's Cradle*.",'TV2'),
("B","[shocked]","Isso aí é a *entrada* do meu apartamento!",'CB2'),
("M","[deadpan]","Turno três. “Posso fazer só *uma coisinha*?”",'TV2'),
("B","[exhausted]","A coisinha durou *vinte minutos*.",'CB'),
("M","[deadpan]","No fim, ele olhou pra mesa e disse: “*dei sorte*”.",'TV2'),
("B","[sarcastic]","Sorte é sair do grupo *antes dele*.",'CB'),
("M","[deadpan]","A, *eu jogo contra ele*. B, *eu sou ele*.",'AB'),
("B","[mischievous]","Marca o *deckzinho* da sua mesa.",'TV'),
("M","[deadpan]","Escaneia o deckzinho no BINDER. Vê *o que tem lá*.",'')],
js=r"""
const t0 = em(0, 'deckzinho'), TA = TT('ERA SÓ UM DECKZINHO', 86);
const pacote = (t, w = 620) => brilho(540, 930, 640, '61,220,151', .42 + .07 * w_(t, 1.1)) + [-1, 0, 1].map(i => `<div style="${D}transform-origin:540px 1250px;transform:rotate(${(i * 15 + 2 * w_(t, 1.1, i / 3)).toFixed(1)}deg) translateY(${(-40 * cl(t / .5)).toFixed(0)}px)">${verso(540 - 120, 560, 240, false)}</div>`).join('') + G(540, 1000, 2.2 * w_(t, .9), 1 + .02 * w_(t, .6), im('caixa', 540 - w / 2, 700, w));
const F0 = BG(0, null, t0, (t) => pacote(t)) + TV(0, t0, null, (t) => am('inocente', t, { x: 540, w: 700, r: 2 * w_(t, 1.2) }) + im('caixa', 400 + 8 * w_(t, .7), 1030, 300), FU('fA')) + TA;
const F1 = nada;
const t2 = em(2, "Gaea's"), F2 = TV(2, null, t2, (t) => am('sorriso', t, { r: 1.5 * w_(t, 1.4) }) + surge(t, 540, 1200, verso(450, 1090, 180, true), .35), FU('fA')) + vis(2, null, t2, TT('PRIMEIRO TERRENO', 96)) + BC(2, t2, null, 'cradle', 'verde') + vis(2, t2, null, TT("GAEA'S CRADLE", 98));
const F3 = nada;
const t4 = em(4, 'coisinha'), F4 = TV(4, null, null, (t) => { const u = Math.max(0, t + L_[4].start + .2 - t4 + .4), n = Math.min(14, 2 + Math.floor(t * 5)); return am(u > 0 ? 'malandro' : 'inocente', t, { x: 400, w: 620, r: 3 * w_(t, u > 0 ? .7 : 1.3) }) + [...Array(n)].map((_, i) => `<div style="${D}transform-origin:${120 + (i % 7) * 140}px 1200px;transform:rotate(${((i * 37) % 17) - 8}deg)">${verso(60 + (i % 7) * 138, 1130 + Math.floor(i / 7) * 80, 120, i === n - 1)}</div>`).join('') + relogio(690, 420, 320, 10 + u * 1.6); }, FU('fA')) + TT('SÓ UMA COISINHA?', 96);
const F5 = TT('20 MINUTOS DEPOIS', 92);
const t6 = em(6, 'dei'), F6 = TV(6, null, t6, (t) => am('inocente', t, { w: 690, r: 2 * w_(t, 1.2) }) + cartas5(t, 1130, 170, 160), FU('fA')) + TV(6, t6, null, (t) => am('malandro', t, { w: 900, dy: 30, r: 2 * w_(t, .8), s: 1 + .06 * Math.exp(-4 * t) }), FU('fV')) + TT('“DEI SORTE”', 108);
const F7 = nada;
const F8 = AB(8, 'A<br>JOGO CONTRA ELE', 'B<br>EU SOU ELE', 48);
const F9 = TV(9, null, null, (t) => am('inocente', t, { w: 760, r: 2.5 * w_(t, .5) }) + im('caixa', 440, 1090, 220) + maos(t - .25), FU('fA')) + TT('MARCA O DECKZINHO', 88);
""",cred=[(0,'SÓ UM DECKZINHO',WOTC),(2,'SÓ UM DECKZINHO',cred('cradle')),(4,'SÓ UM DECKZINHO',WOTC),(6,'SÓ UM DECKZINHO',WOTC),(9,'SÓ UM DECKZINHO',WOTC)],
news=['Deckzinho chega com seguro próprio','Turno três entra na terceira pizza','Jogador jura que foi sorte','Mesa pede ajuda do síndico'],
sons=[[0,0,-.12,"thump",1.2],[0,"deckzinho",0,"pop",.9],[1,0,0,"pop",.7],[2,0,.02,"flick",.8],[2,"Gaea's",0,"thump",1.3],[4,0,.02,"shuffle",.9],[4,"coisinha",0,"marker",.8],[5,0,0,"pop",.7],[6,0,.02,"shuffle",.7],[6,"dei",0,"thump",1],[8,"B,",0,"marker",.9],[9,0,.2,"thump",.8]],
fecho='Escaneia o deckzinho no|BINDER. Vê *o que tem lá*.',capa=('cradle','ERA SÓ UM','DECKZINHO','POV DE MESA'))
E[53]=dict(n=53,pasta='ep53_mil_e_vinte_e_quatro',titulo='10 terrenos. 1.024 insetos.',cartas={'scute':'verde'},falas=[
("M","[deadpan]","Dez terrenos. *Mil e vinte e quatro* insetos.",'BIG'),
("B","[alarmed]","Isso é carta ou *infestação*?",'CB2'),
("M","[deadpan]","*Scute Swarm*. Com seis terrenos na mesa, cada terreno novo *dobra tudo*.",'BIG'),
("B","[nervous]","*Tudo* quanto?",'CB'),
("M","[deadpan]","Dois. Quatro. Oito. Dezesseis. No décimo, *mil e vinte e quatro*.",'TV2'),
("B","[shouting]","Não cabe *na mesa*!",'CB2'),
("M","[deadpan]","Não cabe nem *na casa*.",'TV2'),
("B","[defeated]","Eu só queria *baixar um terreno*.",'CB'),
("M","[deadpan]","A, *pago o inseticida*. B, *eu jogo com ela*.",'AB'),
("B","[mischievous]","Eu jogo. Com *o inseticida na mão*.",'CB'),
("M","[deadpan]","Tem uma dessas? Escaneia no *BINDER*.",'')],
js=r"""
// n cartas exatas numa grelha: azulejo da mesma imagem oficial
const gra = (n, cx0, y0, W, H) => { const k = Math.round(Math.log2(n)), c = 2 ** Math.ceil(k / 2), l = n / c, w = Math.min(W / c, H / l / 1.4), h = w * 1.4; return `<div style="position:absolute;left:${cx0 - c * w / 2}px;top:${y0 + (H - l * h) / 2}px;width:${c * w}px;height:${l * h}px;background:url(cards/scute.png) 0 0/${w}px ${h}px"></div>`; };
const NUM = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024], pt = n => n >= 1000 ? '1.024' : '' + n;
const t0 = em(0, 'Mil'), HX = (t, j) => { const i = Math.min(10, Math.floor(t * 9)); return brilho(540, 900, 700, '98,216,126', .4) + surge(t % .111 + .1, 540, 900, gra(NUM[i], 540, 446, 940, 860)); };
const F0 = BG(0, null, t0, (t, j) => grandeC('scute', 'verde', t, j)) + BG(0, t0, null, HX) + vis(0, null, t0, TT('10 TERRENOS =', 104)) + vis(0, t0, null, TT(`= <span style="color:${VD}">1.024</span> INSETOS`, 100)) + vis(0, t0 + 1.25, null, cxa('CONTA: 2 × 2 × 2… 10 VEZES', 120, 1330, 840, 84, 52));
const F1 = nada;
const t2 = em(2, 'cada'), t2b = em(2, 'dobra'), F2 = BC(2, null, t2, 'scute', 'verde') + BG(2, t2, null, (t, j) => { const n = t + t2 > t2b ? 2 : 1; return brilho(540, 900, 640, '98,216,126', .4) + (n === 1 ? G(540, 850, 0, 1, carta('scute', 290, 470, 500)) : surge(t + t2 - t2b, 540, 850, carta('scute', 44, 500, 480) + carta('scute', 556, 500, 480))); }) + vis(2, null, t2, TT('SCUTE SWARM', 104)) + vis(2, t2, t2b, TT('6 TERRENOS OU MAIS', 88)) + vis(2, t2b, null, TT('CADA TERRENO: DOBRA', 86)) + vis(2, t2b, null, cxa('+1 TERRENO = × 2', 190, 1290, 700, 110, 78, VD));
const F3 = nada;
const ms = [L_[4].start + .2, em(4, 'Quatro.'), em(4, 'Oito.'), em(4, 'Dezesseis.')], t4 = em(4, 'décimo,');
const pas = T => { let i = 0; ms.forEach((m, n) => { if (T >= m) i = n + 1; }); if (T > ms[3] + .35) i = Math.min(9, 4 + Math.floor((T - ms[3] - .35) / Math.max(.05, (t4 - ms[3] - .35) / 5.5))); if (T >= t4) i = 10; return i; };
const F4 = TV(4, null, null, (t) => { const i = pas(t + L_[4].start + .2); return gra(NUM[i], 540, 345, 1000, 820) + cxa(pt(NUM[i]), 240, 1185, 600, 215, 200, VD, 'rgba(20,24,30,.95)'); }) + [...Array(10)].map((_, i) => { const a = i < 4 ? ms[i] : i === 9 ? t4 : ms[3] + .35 + (i - 4 + .0) * (t4 - ms[3] - .35) / 5.5, z = i === 9 ? null : i < 3 ? ms[i + 1] : i === 8 ? t4 : ms[3] + .35 + (i - 3) * (t4 - ms[3] - .35) / 5.5; return vis(4, i ? a : null, z, TT(`${i + 1}º TERRENO`, 100)); }).join('');
const F5 = nada;
const F6 = TV(6, null, null, (t) => { const n = Math.min(60, Math.floor(t * 46) + 6); return [...Array(n)].map((_, i) => { const x = 40 + (i * 263) % 900, y = 1330 - Math.floor(i / 8) * 130 + 8 * w_(t, .5, i / 7); return `<div style="${D}transform-origin:${x + 80}px ${y}px;transform:rotate(${(i * 47) % 70 - 35}deg)">${carta('scute', x, y - 100, 160)}</div>`; }).join(''); }) + TT('NÃO CABE NEM NA CASA', 82);
const F7 = nada;
const F8 = AB(8, 'A<br>INSETICIDA', 'B<br>EU JOGO COM ELA', 46);
const F9 = nada;
""",cred=[(0,'A CONTA',cred('scute')),(4,'A CONTA',cred('scute')),(6,'A CONTA',cred('scute'))],
news=['Inseto dobra e pede mesa maior','Terreno novo assusta vizinhança','Calculadora abandona a partida','Loja estuda dedetização'],
sons=[[0,0,-.12,"thump",1.2],[0,"Mil",0,"shuffle",1.1],[1,0,0,"pop",.7],[2,0,.02,"flick",1],[2,"cada",0,"pop",.8],[2,"dobra",0,"thump",1.1],[4,0,.1,"pop",.8],[4,"Quatro.",0,"pop",.85],[4,"Oito.",0,"pop",.9],[4,"Dezesseis.",0,"pop",.95],[4,"décimo,",0,"thump",1.3],[6,0,.02,"shuffle",1.1],[8,"B,",0,"marker",.9]],
fecho='Tem uma dessas?|Escaneia no *BINDER*.',capa=('scute','10 TERRENOS','1.024 INSETOS','A CONTA'))
E[54]=dict(n=54,pasta='ep54_vinte_e_um_vivo',titulo='21 de dano de comandante. Você não morreu.',cartas={'gish':'vermelho+verde+branco','etali':'vermelho'},falas=[
("M","[deadpan]","Vinte e um de dano de comandante. E você *não morreu*.",'BIG'),
("B","[confused]","Morri sim. *Eu fiz a conta*.",'CB'),
("M","[deadpan]","Fez errado. Catorze *do Gishath*. Sete *do Etali*.",'BIG'),
("B","[confident]","Catorze mais sete: *vinte e um*!",'CB2'),
("M","[deadpan]","Só vale se for tudo do *mesmo comandante*.",'TV2'),
("B","[shocked]","Então eu saí da mesa *vivo*?",'CB2'),
("M","[deadpan]","Três partidas. Com *dezenove de vida*.",'TV2'),
("B","[defeated]","E ainda fui *buscar a pizza*.",'CB'),
("M","[deadpan]","A, *eu sabia*. B, *já morri assim*.",'AB'),
("B","[embarrassed]","Eu morri assim *ontem*.",'CB'),
("M","[deadpan]","Organiza seus comandantes no BINDER. *Esses somam*.",'')],
js=r"""
const t0 = em(0, 'você'), dupC = (t, j, s1, s2) => G(290, 800, -3 + w_(t, 2), 1, aura(44, 560, 490, j, 'vermelho+verde+branco') + carta('gish', 44, 560, 490)) + G(790, 800, 3 + w_(t, 2, .5), 1, aura(546, 560, 490, j, 'vermelho') + carta('etali', 546, 560, 490)) + s1 + s2;
const F0 = BG(0, null, t0, (t, j) => dupC(t, j, '', '')) + BG(0, t0, null, (t, j) => dupC(t, j, '', '') + surge(t, 540, 860, cxa('VIVO', 240, 800, 600, 230, 200, VD, 'rgba(20,24,30,.96)'))) + TT2('21 DE DANO', 'DE COMANDANTE', 92, 92);
const F1 = nada;
const t2 = em(2, 'Catorze'), t2b = em(2, 'Sete'), F2 = BC(2, null, t2b, 'gish', 'vermelho+verde+branco', { y: 452, w: 640, x: 220 }) + BC(2, t2b, null, 'etali', 'vermelho', { y: 452, w: 640, x: 220 }) + vis(2, null, t2, TT('FEZ ERRADO', 104, { cor: VERM })) + vis(2, t2, t2b, TT('GISHATH: 7 + 7 = 14', 88)) + vis(2, t2b, null, TT('ETALI: 7', 104)) + vis(2, t2, t2b, chama(2, t2, cxa('14', 640, 1150, 380, 220, 200, AM, 'rgba(20,24,30,.96)'), 1100) + cxa('14', 640, 1150, 380, 220, 200, AM, 'rgba(20,24,30,.96)')) + vis(2, t2b, null, cxa('7', 640, 1150, 380, 220, 200, AM, 'rgba(20,24,30,.96)'));
const F3 = TT('14 + 7 = 21?', 108);
const t4 = em(4, 'mesmo'), pl = (y, n, v, cor, u) => cxa(n, 40, y, 560, 150, 92) + `<div style="position:absolute;left:40px;top:${y + 165}px;width:1000px;height:120px;border-radius:14px;background:rgba(255,255,255,.14);overflow:hidden"><div style="width:${(100 * v / 21 * u).toFixed(1)}%;height:100%;background:${cor}"></div></div>` + tx(`${Math.round(v * u)}/21`, 610, y + 18, 440, 124, cor);
const F4 = TV(4, null, null, (t) => { const u = ease_(cl(t / .7)); return pl(400, 'GISHATH', 14, AM, u) + pl(750, 'ETALI', 7, AM, u) + (t + L_[4].start + .2 > t4 ? surge(t + L_[4].start + .2 - t4, 540, 1210, cxa('NENHUM CHEGOU A 21', 40, 1110, 1000, 190, 84, VD, 'rgba(20,24,30,.96)')) : ''); }) + TT('SÓ DO MESMO COMANDANTE', 66);
const F5 = nada;
const t6 = em(6, 'dezenove'), F6 = TV(6, null, t6, (t) => { const n = Math.min(3, 1 + Math.floor(t / .3)); return [0, 1, 2].slice(0, n).map(i => surge(t, 540, 560 + i * 270, cxa(`PARTIDA ${i + 1}: SAIU VIVO`, 60, 460 + i * 270, 960, 200, 92, '#fff', 'rgba(224,73,58,.92)'), i * .3)).join(''); }) + TV(6, t6, null, (t) => surge(t, 540, 800, tx('19', 40, 440, 1000, 640, VD)) + tx('40 − 21 = 19 DE VIDA', 40, 1190, 1000, 100)) + TT('3 PARTIDAS', 104);
const F7 = nada;
const F8 = AB(8, 'A<br>EU SABIA', 'B<br>JÁ MORRI ASSIM', 50);
const F9 = nada;
""",cred=[(0,'ERRO DE COMMANDER',cred('gish','etali')),(4,'ERRO DE COMMANDER',cred('gish','etali')),(6,'ERRO DE COMMANDER',WOTC)],
news=['Morto volta e pede revanche','Mesa refaz a conta de cabeça','Jogador vivo busca a pizza','Dinossauros negam sociedade'],
sons=[[0,0,-.12,"thump",1.2],[0,"você",0,"pop",1],[1,0,0,"pop",.6],[2,0,.02,"marker",.9],[2,"Catorze",0,"thump",1.1],[2,"Sete",0,"thump",1],[3,.5,0,"marker",.7],[4,0,.1,"flick",.8],[4,"mesmo",0,"thump",1],[6,0,.1,"pop",.8],[6,.35,0,"pop",.8],[6,"dezenove",0,"thump",1.1],[8,"B,",0,"marker",.9]],
fecho='Organiza seus comandantes no|BINDER. *Esses somam*.',capa=('gish','21 DE DANO','E VIVO','ERRO DE COMMANDER'))
E[55]=dict(n=55,pasta='ep55_a_loja_fecha',titulo='A loja fecha em cinco minutos',cartas={'fare':'branco'},falas=[
("M","[deadpan]","A loja fecha em *cinco minutos*.",'TV2'),
("B","[confident]","Relaxa. É o meu *último turno*.",'CB'),
("M","[deadpan]","E ele desceu um *Farewell*.",'BIG'),
("B","[triumphant]","Limpei a mesa! Agora *recomeça*!",'CB2'),
("M","[deadpan]","O dono apagou *metade da luz*.",'TV2'),
("B","[amused]","Isso é *clima*.",'CB'),
("M","[deadpan]","Empilhou as cadeiras. *Com a gente em cima*.",'TV2'),
("B","[pleading]","Falta só *a revanche*!",'CB2'),
("M","[deadpan]","A, *o dono tem razão*. B, *deixa ele jogar*.",'AB'),
("B","[proud]","Eu *moro* aqui agora.",'CB2'),
("M","[deadpan]","Vai pra sua loja com tudo organizado *no BINDER*.",'')],
js=r"""
const rl = (t, h0, v) => relogio(330, 560, 420, h0 + t * v), porta = (o, h) => `<div style="${D}background:#D9C08A"></div><div style="position:absolute;left:0;top:322px;width:1080px;height:150px;background:#8E2F26"></div>` + tx('LOJA DE CARTAS', 60, 345, 960, 104, '#FFF3D0') + h + `<div style="${D}background:rgba(6,8,20,${o})"></div>`;
const mesaL = `<div style="position:absolute;left:0;top:1160px;width:1080px;height:300px;background:#5A3622"></div>`, est = [0, 1, 2, 3, 4, 5].map(i => verso(60 + i * 165, 505, 130, false)).join('');
const t0 = em(0, 'cinco'), placa = (a, b, t) => G(540, 820, 2 * w_(t, 1.1), 1, `<div style="position:absolute;left:190px;top:600px;width:700px;height:430px;border-radius:40px;background:#B3261E;border:14px solid #FFF3D0;box-sizing:border-box"></div>` + tx(a, 190, 655, 700, 130, '#FFF3D0') + tx(b, 190, 800, 700, 170, AM));
const F0 = BG(0, null, t0, (t) => brilho(540, 900, 640, '255,216,74', .34) + [-1, 0, 1].map(i => `<div style="${D}transform-origin:540px 1500px;transform:rotate(${(i * 20 + 2 * w_(t, 1, i / 3)).toFixed(1)}deg)">${verso(400, 500, 280, false)}</div>`).join('') + G(540, 1010, 0, 1, relogio(300, 780, 480, 21.6 + t * .06))) + TV(0, t0, null, (t) => porta(.1, est + mesaL + surge(t, 540, 820, placa('FECHA EM', '5 MIN', t)))) + TT('A LOJA VAI FECHAR', 96);
const F1 = TT('“É O MEU ÚLTIMO TURNO”', 76);
const t2 = em(2, 'Farewell'), F2 = BG(2, null, t2, (t) => brilho(540, 900, 600, '255,244,214', .35) + G(540, 900, 5 * w_(t, .9), 1, verso(290, 520, 500, false))) + BC(2, t2, null, 'fare', 'branco') + vis(2, null, t2, TT('E ELE DESCEU…', 100)) + vis(2, t2, null, TT('FAREWELL', 112));
const F3 = nada;
const t4 = em(4, 'metade'), F4 = TV(4, null, null, (t) => { const u = t + L_[4].start + .2 - t4; return porta(u < 0 ? .1 : (u < .25 && Math.floor(u * 24) % 2 ? .2 : .72), est + mesaL + am('sorriso', t, { x: 300, w: 470 }) + [0, 1, 2, 3].map(i => verso(560 + i * 120, 1180, 100, false)).join('')) + (u > .2 ? `<div style="${D}background:radial-gradient(circle at 300px 860px,rgba(255,220,130,.34),transparent 320px)"></div>` : ''); }) + TT('APAGOU A LUZ', 104);
const F5 = nada;
const cad = (x, y, c = '#8B5A2B') => `<div style="position:absolute;left:${x}px;top:${y}px;width:22px;height:250px;background:${c};border-radius:8px"></div><div style="position:absolute;left:${x}px;top:${y + 120}px;width:230px;height:30px;background:${c};border-radius:8px"></div><div style="position:absolute;left:${x + 208}px;top:${y + 120}px;width:22px;height:130px;background:${c};border-radius:8px"></div><div style="position:absolute;left:${x}px;top:${y + 20}px;width:60px;height:20px;background:${c}"></div>`;
const t6 = em(6, 'Com'), F6 = TV(6, null, null, (t) => { const u = t + L_[6].start + .2 - t6, n = Math.min(4, 1 + Math.floor(t / .22)); return porta(.5, mesaL) + G(500, 1400, u > 0 ? 3 * w_(u, .6) : 0, 1, [...Array(n)].map((_, i) => cad(410 + (i % 2) * 24, 1140 - i * 118, i % 2 ? '#A66A33' : '#8B5A2B')).join('') + (u > 0 ? surge(u, 540, 700, im('dupla', 330, 420, 440)) : '')); }) + TT('EMPILHOU AS CADEIRAS', 82);
const F7 = nada;
const F8 = AB(8, 'A<br>O DONO TEM RAZÃO', 'B<br>DEIXA ELE JOGAR', 45);
const F9 = nada;
""",cred=[(0,'POV: LOJA FECHANDO',WOTC),(2,'POV: LOJA FECHANDO',cred('fare')),(4,'POV: LOJA FECHANDO',WOTC),(6,'POV: LOJA FECHANDO',WOTC)],
news=['Último turno entra na segunda hora','Dono da loja já guardou a vassoura','Cliente confunde blecaute com clima','Cadeira empilhada pede desempate'],
sons=[[0,0,-.12,"thump",1],[0,"cinco",0,"pop",.9],[1,0,0,"pop",.6],[2,0,.02,"flick",.8],[2,"Farewell",0,"thump",1.3],[4,"metade",0,"thump",.9],[6,0,.05,"thump",.6],[6,.25,0,"thump",.6],[6,"Com",0,"pop",.9],[8,"B,",0,"marker",.9]],
fecho='Vai pra sua loja com tudo|organizado *no BINDER*.',capa=('fare','A LOJA FECHA','EM 5 MINUTOS','POV DE LOJA'))
if __name__=='__main__':
    import multiprocessing as mp
    ns=[int(x) for x in sys.argv[1:]] or list(E)
    
    with mp.Pool(4) as p: p.map(previa,[E[n] for n in ns],chunksize=1)
    subprocess.run('convert '+' '.join(f'/tmp/J{n}.jpg' for n in ns)+' -append /tmp/JJ.jpg',shell=True)
