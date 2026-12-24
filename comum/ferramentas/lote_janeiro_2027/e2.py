from J import *
E={}
E[56]=dict(n=56,pasta='ep56_seu_ex',titulo='Seu ex pela carta favorita dele',cartas={'bolt':'vermelho','swords':'branco','reani':'preto'},falas=[
("M","[deadpan]","Seu ex pela *carta favorita* dele.",'BIG'),
("B","[nervous]","*Vai doer*.",'CB'),
("M","[deadpan]","*Lightning Bolt*. Terminou por mensagem. Em *três segundos*.",'TV2'),
("B","[hurt]","Três de *dano*.",'CB'),
("M","[deadpan]","*Swords to Plowshares*. Disse que era *pro seu bem*.",'TV2'),
("B","[sarcastic]","E eu ainda *ganhei vida*.",'CB2'),
("M","[deadpan]","*Reanimate*. Volta toda *sexta à noite*.",'TV2'),
("B","[shocked]","Do cemitério direto *pra minha DM*!",'CB2'),
("M","[deadpan]","A, *bloqueei*. B, *respondi*.",'AB'),
("B","[embarrassed]","Bloqueei. *Depois de responder*.",'CB'),
("M","[deadpan]","O ex vai. A coleção fica. *No BINDER*.",'')],
js=r"""
const LQ = [['bolt', 40, 'vermelho', -8], ['swords', 292, 'branco', 0], ['reani', 544, 'preto', 8]];
const F0 = BG(0, null, null, (t, j) => { const c = Math.floor(t / .8) % 3; return LQ.map(([i, x, k, a], n) => `<div style="${D}transform-origin:${x + 248}px 900px;transform:rotate(${(a + w_(t, 1.6, n / 3)).toFixed(1)}deg) scale(${n === c ? 1.05 : .97})">${aura(x, 540 + (n === 1 ? -30 : 0), 496, j, k)}${carta(i, x, 540 + (n === 1 ? -30 : 0), 496)}</div>`).join(''); }) + TT2('SEU EX PELA', 'CARTA FAVORITA DELE', 92, 84);
const F1 = nada;
const cel = (t, msgs) => `<div style="position:absolute;left:240px;top:350px;width:600px;height:1060px;border-radius:70px;background:#10151D;border:14px solid #D6DCE6;box-sizing:border-box"></div>` + msgs.map(([m, y, eu, t0]) => surge(t, 540, y + 60, `<div style="position:absolute;left:${eu ? 420 : 285}px;top:${y}px;width:${eu ? 370 : 440}px;padding:22px 10px 26px;border-radius:34px;background:${eu ? '#2F6FE0' : '#3A424F'};color:#fff;text-align:center;font-size:62px;line-height:1.1;${FT}">${m}</div>`, t0)).join('');
const t2 = em(2, 'Terminou'), t2b = em(2, 'três'), F2 = BC(2, null, t2, 'bolt', 'vermelho') + TV(2, t2, null, (t) => cel(t, [['oi', 460, 0, 0], ['acabou', 610, 0, .45], ['3 segundos', 800, 0, Math.max(.8, t2b - t2)], ['oi??', 1010, 1, Math.max(1.1, t2b - t2 + .35)]])) + vis(2, null, t2, TT('LIGHTNING BOLT', 98)) + vis(2, t2, null, TT('TERMINOU POR MENSAGEM', 68));
const F3 = vis(3, null, null, TT('−3', 118, { cor: VERM }));
const t4 = em(4, 'Disse'), F4 = BC(4, null, t4, 'swords', 'branco') + TV(4, t4, null, (t) => am('inocente', t, { w: 780, r: 3 * w_(t, 1.1) }) + surge(t, 540, 520, cxa('É PRO SEU BEM', 120, 400, 840, 170, 104, '#1B1410', '#FFF7E6'), .3) + surge(t, 540, 1200, tx('+ VIDA', 190, 1160, 700, 190, VD), .8), FU('fA')) + vis(4, null, t4, TT('SWORDS TO PLOWSHARES', 72)) + vis(4, t4, null, TT('“É PRO SEU BEM”', 100));
const F5 = nada;
const t6 = em(6, 'Volta'), F6 = BC(6, null, t6, 'reani', 'preto') + TV(6, t6, null, (t) => { const q = ease_(cl(t / .6)); return `<div style="${D}clip-path:inset(0 0 700px 0)">${im('malandro', 200, 560 + 640 * (1 - q), 690)}</div>` + `<div style="position:absolute;left:0;top:1215px;width:1080px;height:260px;background:#3B2A1C"></div><div style="position:absolute;left:60px;top:640px;width:210px;height:590px;border-radius:105px 105px 0 0;background:#8C93A0"></div>` + tx('EX', 60, 760, 210, 120, '#2A2F38') + surge(t, 700, 480, cxa('OI, SUMIDA', 420, 380, 620, 150, 96, '#fff', '#2F6FE0'), .5); }, FU('fN')) + vis(6, null, t6, TT('REANIMATE', 108)) + vis(6, t6, null, TT('SEXTA, 23:58', 108));
const F7 = nada;
const F8 = AB(8, 'A<br>BLOQUEEI', 'B<br>RESPONDI', 62);
const F9 = nada;
""",cred=[(0,'HORÓSCOPO DE MAGIC',cred('bolt','swords','reani')),(2,'HORÓSCOPO DE MAGIC',cred('bolt')),(4,'HORÓSCOPO DE MAGIC',cred('swords')),(6,'HORÓSCOPO DE MAGIC',cred('reani'))],
news=['Ex volta do cemitério outra vez','Mensagem causa três de dano','Bloqueio dura quatro minutos','Coleção fica com o dono'],
sons=[[0,0,-.12,"thump",1.2],[0,"carta",0,"flick",.9],[1,0,0,"pop",.6],[2,0,.02,"flick",1],[2,"Terminou",0,"pop",.9],[2,"três",0,"pop",.9],[3,0,0,"thump",1],[4,0,.02,"flick",1],[4,"Disse",0,"pop",.8],[6,0,.02,"flick",1],[6,"Volta",0,"thump",1],[6,"Volta",.5,"pop",.9],[8,"B,",0,"marker",.9]],
legenda_em="2: [[0, '*Lightning Bolt*.'], [t2, 'Terminou por mensagem. Em *três segundos*.']], 4: [[0, '*Swords to Plowshares*.'], [t4, 'Disse que era *pro seu bem*.']]",
fecho='O ex vai. A coleção fica.|*No BINDER*.',capa=('reani','SEU EX PELA','CARTA DELE','HORÓSCOPO'))
E[57]=dict(n=57,pasta='ep57_cinco_magicas',titulo='5 mágicas. 50 de dano.',cartas={'aeth':'incolor'},falas=[
("M","[deadpan]","Cinco mágicas. *Cinquenta* de dano.",'BIG'),
("B","[suspicious]","Que mágica faz *isso*?",'CB'),
("M","[deadpan]","Nenhuma. É o *Aetherflux Reservoir*.",'BIG'),
("B","[confused]","Parece um *aquário*.",'CB2'),
("M","[deadpan]","Mais um de vida. Mais dois. Na quinta, você tem *cinquenta e cinco*.",'TV2'),
("B","[happy]","Olha eu, *saudável*!",'CB2'),
("M","[deadpan]","Aí você paga *cinquenta*. E alguém *some*.",'TV2'),
("B","[amazed]","Eu fiquei com *cinco*!",'CB'),
("M","[deadpan]","E ele ficou com *menos dez*.",'TV2'),
("B","[proud]","O aquário *funciona*.",'CB'),
("M","[deadpan]","Escaneia a sua no BINDER. Vê *quanto vale*.",'')],
js=r"""
const t0 = em(0, 'Cinquenta'), F0 = BC(0, null, null, 'aeth', 'incolor') + vis(0, null, t0, TT('5 MÁGICAS =', 108)) + vis(0, t0, null, TT(`= <span style="color:${VERM}">50</span> DE DANO`, 104)) + quadros(0, t0, Z(0), (t) => surge(t, 540, 1230, cxa('40 + 1 + 2 + 3 + 4 + 5 = 55', 40, 1290, 1000, 120, 74, VD)));
const F1 = nada;
const t2 = em(2, 'Aetherflux'), F2 = BG(2, null, t2, (t) => brilho(540, 900, 600, '201,206,214', .3) + G(540, 900, 5 * w_(t, .8), 1, verso(290, 520, 500, false))) + BC(2, t2, null, 'aeth', 'incolor') + vis(2, null, t2, TT('NENHUMA', 108)) + vis(2, t2, null, TT('AETHERFLUX RESERVOIR', 80));
const F3 = nada;
const s4 = L_[4].start + .2, t4a = em(4, 'dois.'), t4b = em(4, 'quinta,'), VID = [40, 41, 43, 46, 50, 55];
const F4 = TV(4, null, null, (t) => { const T = t + s4, n = T < t4a ? 1 : T < t4b ? Math.min(4, 2 + Math.floor((T - t4a) / Math.max(.1, (t4b - t4a) / 3))) : 5; return `<div style="${D}transform-origin:300px 700px;transform:rotate(${(w_(t, 2)).toFixed(1)}deg)">${carta('aeth', 40, 370, 400)}</div>` + tx('VIDA', 470, 380, 570, 100) + tx('' + VID[n], 470, 480, 570, 400, VD) + tx(`+${n}`, 470, 880, 570, 170, AM) + [1, 2, 3, 4, 5].map(i => i <= n ? verso(60 + (i - 1) * 200, 1095, 160, i === n) + cxa('' + i, 90 + (i - 1) * 200, 1160, 100, 100, 88) : `<div style="position:absolute;left:${60 + (i - 1) * 200}px;top:1095px;width:160px;height:224px;border-radius:12px;border:5px dashed rgba(255,255,255,.35);box-sizing:border-box"></div>`).join(''); }) + TT('5 MÁGICAS NO TURNO', 90);
const F5 = nada;
const t6 = em(6, 'cinquenta'), t6b = em(6, 'alguém'), F6 = TV(6, null, null, (t) => { const T = t + L_[6].start + .2, p = T > t6, u = T - t6b; return tx('VOCÊ', 40, 370, 480, 100) + tx(p ? '5' : '55', 40, 480, 480, 330, p ? AM : VD) + tx('ELE', 560, 370, 480, 100) + (u < 0 ? tx('40', 560, 480, 480, 330) : '') + (u < 0 ? am('sorriso', t, { x: 800, w: 440, dy: 40 }) : u < .5 ? G(800, 1050, 200 * u, 1 - u * 1.9, am('inocente', t, { x: 800, w: 440, dy: 40 })) : '') + (p ? `<div style="position:absolute;left:230px;top:${1040 + 12 * w_(t, .1)}px;width:${Math.min(820, 2600 * Math.max(0, T - t6))}px;height:70px;border-radius:35px;background:linear-gradient(90deg,#BFE9FF,#fff);box-shadow:0 0 50px 20px rgba(110,190,255,.8)"></div>` : '') + carta('aeth', 60, 880, 260); }) + vis(6, null, t6, TT('55 DE VIDA', 104)) + vis(6, t6, null, TT('PAGA 50, DÁ 50', 104));
const F7 = nada;
const F8 = TV(8, null, null, (t) => tx('40 − 50 =', 40, 420, 1000, 190) + surge(t, 540, 900, tx('−10', 40, 640, 1000, 560, VERM), .35)) + TT('SOBROU MENOS DEZ', 96);
const F9 = nada;
""",cred=[(0,'A CONTA',cred('aeth')),(4,'A CONTA',cred('aeth')),(6,'A CONTA',cred('aeth')),(8,'A CONTA',WOTC)],
news=['Aquário dispara e vizinho reclama','Quinta mágica assusta oponente','Médico libera jogador com 55 de vida','Oponente some no meio do turno'],
sons=[[0,0,-.12,"thump",1.2],[0,"Cinquenta",0,"thump",1],[1,0,0,"pop",.6],[2,0,.02,"flick",.8],[2,"Aetherflux",0,"thump",1.2],[4,0,.1,"pop",.8],[4,"dois.",0,"pop",.85],[4,"quinta,",0,"thump",1],[6,"cinquenta",0,"flick",1.1],[6,"alguém",0,"thump",1.3],[8,.35,0,"thump",1]],
fecho='Escaneia a sua no BINDER.|Vê *quanto vale*.',capa=('aeth','5 MÁGICAS','50 DE DANO','A CONTA'))
E[58]=dict(n=58,pasta='ep58_a_bota',titulo='Essa bota protege seu comandante. De você.',cartas={'greav':'incolor'},falas=[
("M","[deadpan]","Essa bota protege seu comandante. Até *de você*.",'BIG'),
("B","[offended]","De mim? Eu sou *o dono*!",'CB2'),
("M","[deadpan]","*Lightning Greaves* dá manto. Ninguém pode dar alvo. *Nem você*.",'BIG'),
("B","[worried]","E a minha *espada*?",'CB'),
("M","[deadpan]","*Não equipa*.",'TV2'),
("B","[worried]","E o meu *encantamento*?",'CB'),
("M","[deadpan]","*Não encanta*.",'TV2'),
("B","[outraged]","Eu protegi ele *de ajuda*!",'CB2'),
("M","[deadpan]","Passa a bota pra outra criatura. Equipar custa *zero*.",'TV2'),
("B","[tender]","Meu comandante vai ficar *descalço*.",'CB'),
("M","[deadpan]","Escaneia seu deck no BINDER *antes da próxima mesa*.",'')],
js=r"""
const t0 = em(0, 'Até'), F0 = BC(0, null, null, 'greav', 'incolor') + vis(0, null, t0, TT('PROTEGE O COMANDANTE', 73)) + vis(0, t0, null, TT(`ATÉ <span style="color:${VERM}">DE VOCÊ</span>`, 112));
const F1 = nada;
const t2 = em(2, 'Ninguém'), t2b = em(2, 'Nem'), mira = (x, y, r, c) => `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;border:16px solid ${c};box-sizing:border-box"></div><div style="position:absolute;left:${x - 8}px;top:${y - r - 30}px;width:16px;height:${2 * r + 60}px;background:${c}"></div><div style="position:absolute;left:${x - r - 30}px;top:${y - 8}px;width:${2 * r + 60}px;height:16px;background:${c}"></div>`;
const F2 = BC(2, null, null, 'greav', 'incolor') + quadros(2, t2, Z(2), (t) => mira(540 + 220 * w_(t, 1.1), 860 + 150 * w_(t, .8), 130, VERM)) + vis(2, null, t2, TT('MANTO (SHROUD)', 100)) + vis(2, t2, t2b, TT('NINGUÉM DÁ ALVO', 100)) + vis(2, t2b, null, TT('NEM VOCÊ', 116, { cor: VERM }));
const F3 = nada;
// o comandante é o boneco da casa, de bota; o que chega bate no escudo e cai
const bota = (x, y, w) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:26px;overflow:hidden;border:10px solid #F2F4F8;box-sizing:border-box;box-shadow:0 0 40px 10px rgba(201,206,214,.7)"><img src="cards/greav.png" style="position:absolute;width:${w * 1.18}px;left:${-w * .1}px;top:${-w * .18}px"></div>`;
const escudo = (t) => `<div style="position:absolute;left:330px;top:400px;width:680px;height:800px;border-radius:50%;border:14px solid rgba(190,230,255,${(.65 + .3 * w_(t, .5)).toFixed(2)});box-sizing:border-box;background:rgba(150,210,255,.12)"></div>`;
const espada = `<div style="position:absolute;left:60px;top:760px;width:330px;height:46px;background:#DDE5EE;border-radius:4px 60px 60px 4px"></div><div style="position:absolute;left:40px;top:700px;width:34px;height:166px;background:#C9962E;border-radius:10px"></div><div style="position:absolute;left:-70px;top:764px;width:112px;height:38px;background:#6B4426;border-radius:12px"></div>`;
const perg = `<div style="position:absolute;left:70px;top:680px;width:250px;height:340px;border-radius:18px;background:#F1E3BE;border:10px solid #8A6A32;box-sizing:border-box"></div>` + [0, 1, 2, 3, 4].map(i => `<div style="position:absolute;left:110px;top:${740 + i * 48}px;width:${i === 4 ? 110 : 170}px;height:16px;background:#8A6A32"></div>`).join('');
const nega = (t, obj, h) => { const u = t - .3, x = u < 0 ? -420 * (1 - ease_(cl(t / .3))) : -240 * cl(u / .5), y = u < 0 ? 0 : 900 * u * u, r = u < 0 ? 0 : -160 * u; return am('sorriso', t, { x: 670, w: 560, dy: 40 }) + bota(690, 1010, 210) + escudo(t) + G(220, 830, r, 1, `<div style="${D}transform:translate(${x.toFixed(0)}px,${y.toFixed(0)}px)">${obj}</div>`) + surge(t, 540, 1290, cxa(h, 90, 1220, 900, 170, 118, '#fff', 'rgba(224,73,58,.95)'), .32); };
const F4 = TV(4, L_[4].start + .05, null, (t) => nega(t, espada, 'SEM ALVO'), FU('fA')) + TT('ESPADA: NÃO', 108);
const F5 = nada;
const F6 = TV(6, L_[6].start + .05, null, (t) => nega(t, perg, 'SEM ALVO'), FU('fA')) + TT('ENCANTAMENTO: NÃO', 92);
const F7 = nada;
const t8 = em(8, 'Equipar'), F8 = TV(8, null, null, (t) => { const q = ease_(cl((t - .5) / .5)); return am('sorriso', t, { x: 300, w: 500, dy: 30 }) + `<div style="${D}">${verso(690, 700, 270, false)}</div>` + bota(200 + 520 * q, 1010 - 260 * Math.sin(Math.PI * q), 200) + (t + L_[8].start + .2 > t8 ? surge(t + L_[8].start + .2 - t8, 540, 1290, cxa('EQUIPAR: 0 DE MANA', 60, 1220, 960, 170, 96, VD, 'rgba(20,24,30,.96)')) : ''); }, FU('fA')) + TT('PASSA A BOTA', 108);
const F9 = nada;
""",cred=[(0,'ERRO DE COMMANDER',cred('greav')),(4,'ERRO DE COMMANDER',cred('greav')),(6,'ERRO DE COMMANDER',cred('greav')),(8,'ERRO DE COMMANDER',cred('greav'))],
news=['Dono barrado pela própria bota','Espada volta para a caixa','Comandante anda descalço na mesa','Sapateiro nega qualquer alvo'],
sons=[[0,0,-.12,"thump",1.2],[0,"Até",0,"pop",.9],[2,0,.02,"flick",1],[2,"Ninguém",0,"marker",.8],[2,"Nem",0,"thump",1],[3,0,0,"pop",.6],[4,.3,0,"thump",1],[5,0,0,"pop",.6],[6,.3,0,"thump",1],[8,.25,0,"flick",.9],[8,"Equipar",0,"pop",1]],
fecho='Escaneia seu deck no BINDER|*antes da próxima mesa*.',capa=('greav','A BOTA PROTEGE','DE VOCÊ','ERRO DE COMMANDER'))
E[59]=dict(n=59,pasta='ep59_tres_sol_ring',titulo='Ele comprou o mesmo Sol Ring três vezes',cartas={'sol':'incolor'},falas=[
("M","[deadpan]","Ele comprou o mesmo Sol Ring *três vezes*.",'BIG'),
("B","[defensive]","Eu *precisava*!",'CB2'),
("M","[deadpan]","Um está no fichário. Um está na caixa. Um está *na sua mão*.",'TV2'),
("B","[offended]","E ninguém *me avisou*?",'CB2'),
("M","[deadpan]","O vendedor avisou. *Duas vezes*.",'TV2'),
("B","[embarrassed]","Achei que era *técnica de venda*.",'CB'),
("M","[deadpan]","Vai na sua loja. Só saiba *o que você já tem*.",'TV2'),
("B","[excited]","Então eu troco os três. Por um *quarto*!",'CB2'),
("M","[deadpan]","A, *nunca fiz isso*. B, *já tenho cinco*.",'AB'),
("B","[whispering]","Cinco é *reserva técnica*.",'CB'),
("M","[deadpan]","Escaneia antes de comprar. *BINDER Vision*.",'')],
js=r"""
const t0 = em(0, 'três'), F0 = BC(0, null, t0, 'sol', 'incolor') + BG(0, t0, null, (t, j) => [0, 1, 2].map(i => t < i * .16 ? '' : `<div style="${D}transform-origin:${290 + i * 250}px 900px;transform:rotate(${(-9 + i * 9 + w_(t, 1.4, i / 3)).toFixed(1)}deg)">${aura(42 + i * 250, 520, 496, j, 'incolor')}${carta('sol', 42 + i * 250, 520, 496)}</div>`).join('')) + vis(0, null, t0, TT('O MESMO SOL RING', 96)) + vis(0, t0, null, TT(`<span style="color:${VERM}">3</span> VEZES`, 116));
const F1 = nada;
const s2 = L_[2].start + .2, a2 = em(2, 'caixa.'), b2 = em(2, 'mão'), cx3 = (i, h, d, on) => `<div style="position:absolute;left:${40 + i * 340}px;top:360px;width:320px;height:1020px;border-radius:26px;background:rgba(255,255,255,${on ? .16 : .06});border:8px solid ${on ? AM : 'rgba(255,255,255,.2)'};box-sizing:border-box"></div>` + tx(h, 40 + i * 340, 408, 320, 50, on ? AM : '#fff') + d;
const F2 = TV(2, null, null, (t) => { const T = t + s2, u = [t, T - a2 + .15, T - b2 + .15]; const fich = `<div style="position:absolute;left:70px;top:560px;width:260px;height:560px;border-radius:16px;background:#26415E"></div>` + [0, 1, 2, 3, 4, 5].map(i => `<div style="position:absolute;left:${84 + (i % 2) * 120}px;top:${580 + Math.floor(i / 2) * 178}px;width:112px;height:160px;border-radius:8px;background:rgba(255,255,255,.16)"></div>`).join(''); return cx3(0, 'FICHÁRIO', fich + surge(u[0], 200, 780, carta('sol', 80, 640, 240)), 1) + cx3(1, 'CAIXA', im('caixa', 420, 800, 240) + surge(u[1], 540, 720, carta('sol', 430, 560, 220)), u[1] > 0) + cx3(2, 'NA MÃO', surge(u[2], 880, 820, carta('sol', 740, 640, 280)), u[2] > 0); }) + TT('ONDE ESTÃO OS 3', 100);
const F3 = nada;
const balc = `<div style="${D}background:#D9C08A"></div><div style="position:absolute;left:0;top:322px;width:1080px;height:120px;background:#8E2F26"></div>` + tx('LOJA DE CARTAS', 60, 332, 960, 90, '#FFF3D0') + [0, 1, 2, 3, 4, 5].map(i => verso(60 + i * 165, 465, 120, false)).join(''), t4 = em(4, 'Duas');
const F4 = TV(4, null, null, (t) => am('sorriso', t, { x: 400, w: 640, r: 2 * w_(t, .9) }) + surge(t, 720, 620, cxa('VOCÊ JÁ TEM', 440, 650, 600, 150, 76, '#1B1410', '#FFF7E6'), .15) + (t + L_[4].start + .2 > t4 ? surge(t + L_[4].start + .2 - t4, 720, 860, cxa('VOCÊ JÁ TEM!', 440, 840, 600, 150, 76, '#fff', VERM)) : '') + carta('sol', 800, 1050, 200), balc) + TT('O VENDEDOR AVISOU', 90);
const F5 = nada;
const t6 = em(6, 'Só'), F6 = TV(6, null, t6, (t) => am('sorriso', t, { x: 540, w: 640, r: 2 * w_(t, .9) }) + maos(t - .2, [['f1', 760, 820, 14], ['f2', 320, 920, 190]]), balc) + TV(6, t6, null, (t) => { const n = Math.min(3, 1 + Math.floor(t / .28)); return carta('sol', 60, 420, 470) + tx('NA COLEÇÃO', 540, 460, 480, 66) + surge(t % .28 + .2, 800, 800, tx('× ' + n, 550, 580, 500, 300, VD)) + cxa('JÁ TENHO', 550, 960, 460, 130, 80, VD); }) + vis(6, null, t6, TT('VAI NA SUA LOJA', 100)) + vis(6, t6, null, TT('MAS SAIBA O QUE TEM', 86));
const F7 = nada;
const F8 = AB(8, 'A<br>NUNCA FIZ ISSO', 'B<br>JÁ TENHO CINCO', 48);
const F9 = nada;
""",cred=[(0,'POV: NA LOJA',cred('sol')),(2,'POV: NA LOJA',cred('sol')),(4,'POV: NA LOJA',cred('sol')),(6,'POV: NA LOJA',cred('sol'))],
news=['Cliente compra o que já tinha','Vendedor avisa e ninguém ouve','Quarto anel entra em negociação','Fichário pede inventário'],
sons=[[0,0,-.12,"thump",1.2],[0,"três",0,"flick",.9],[0,"três",.16,"flick",.9],[0,"três",.32,"flick",.9],[2,0,.2,"pop",.8],[2,"caixa.",-.1,"pop",.85],[2,"mão",-.1,"thump",1],[4,0,.3,"pop",.8],[4,"Duas",0,"thump",.9],[6,0,.2,"thump",.7],[6,"Só",0,"flick",.8],[8,"B,",0,"marker",.9]],
fecho='Escaneia antes de comprar.|*BINDER Vision*.',capa=('sol','COMPROU O MESMO','3 VEZES','POV DE LOJA'))
E[60]=dict(n=60,pasta='ep60_uma_arvore',titulo='40 de vida. Uma árvore. Sobraram 13.',cartas={'tree':'preto'},falas=[
("M","[deadpan]","Quarenta de vida. Uma árvore. Sobraram *treze*.",'BIG'),
("B","[mocking]","Uma *árvore*?",'CB'),
("M","[deadpan]","*Tree of Perdition*. Ela troca a sua vida pela *resistência dela*.",'BIG'),
("B","[outraged]","E ela fica com os *meus quarenta*?",'CB2'),
("M","[deadpan]","Fica. Com *quarenta* de resistência.",'TV2'),
("B","[defeated]","Perdi vinte e sete pra uma *planta*.",'CB'),
("M","[deadpan]","Sem atacar. Sem *causar dano*.",'TV2'),
("B","[angry]","Vou cobrar *aluguel* dela.",'CB2'),
("M","[deadpan]","A, *corto a árvore*. B, *eu jogo com ela*.",'AB'),
("B","[mischievous]","Eu rego. *Com ácido*.",'CB'),
("M","[deadpan]","Essa está no seu fichário? Escaneia *no BINDER*.",'')],
js=r"""
const t0 = em(0, 'Uma'), t0b = em(0, 'treze'), F0 = BC(0, null, null, 'tree', 'preto', { mais: (t) => { const T = t - .4; return T < t0b ? '' : surge(T - t0b, 540, 1230, cxa('13', 700, 1120, 340, 250, 230, VERM, 'rgba(20,24,30,.96)')); } }) + vis(0, null, t0, TT('40 DE VIDA', 112)) + vis(0, t0, t0b, TT('UMA ÁRVORE', 112)) + vis(0, t0b, null, TT(`SOBRARAM <span style="color:${VERM}">13</span>`, 108));
const F1 = nada;
const t2 = em(2, 'Ela'), t2b = em(2, 'resistência'), placar = (a, b, t, m = 1) => cxa('SUA VIDA', 40, 380, 480, 120, 82) + tx('' + a, 40, 520, 480, 330, a < 40 ? VERM : VD) + cxa('RESISTÊNCIA', 560, 380, 480, 120, 70) + tx('' + b, 560, 520, 480, 330, b > 13 ? VD : '#fff') + G(300, 1140, 0, 1, carta('tree', 380, 900, 330)) + (m ? tx('⇄', 390, 590, 300, 190, AM) : '');
const F2 = BC(2, null, null, 'tree', 'preto', { mais: (t) => { const T = t + L_[2].start; return T > t2 && T < t2b ? tx('⇄', 340, 1080, 400, 320, AM) : T > t2b ? surge(T - t2b, 760, 1330, cxa('0 / 13', 620, 1230, 420, 170, 140, AM, 'rgba(20,24,30,.96)')) : ''; } }) + vis(2, null, t2, TT('TREE OF PERDITION', 92)) + vis(2, t2, t2b, TT('TROCA A SUA VIDA…', 94)) + vis(2, t2b, null, TT('…PELA RESISTÊNCIA', 92));
const F3 = nada;
const t4 = em(4, 'quarenta'), F4 = TV(4, null, null, (t) => { const T = t + L_[4].start + .2, q = cl((T - t4 + .35) / .35), a = Math.round(40 - 27 * q), b = Math.round(13 + 27 * q); return placar(a, b, t); }) + TT('TROCA FEITA', 108);
const F5 = TT('40 − 13 = 27', 112);
const F6 = TV(6, null, null, (t) => { const r = (h, y, t0) => surge(t, 540, y + 90, `<div style="position:absolute;left:60px;top:${y}px;width:960px;height:200px;border-radius:24px;background:rgba(58,58,62,.94)"></div>` + tx(h, 60, y + 42, 700, 108) + tx('0', 760, y + 18, 220, 164, VD), t0); return r('ATAQUES', 400, 0) + r('DANO', 640, .3) + r('PERDEU', 880, .6).replace('>0<', '>27<') + `<div style="${D}transform-origin:540px 1250px;transform:rotate(${(2 * w_(t, .8)).toFixed(1)}deg)">${carta('tree', 440, 1110, 200)}</div>`; }) + TT('SEM CAUSAR DANO', 100);
const F7 = nada;
const F8 = AB(8, 'A<br>CORTO A ÁRVORE', 'B<br>EU JOGO COM ELA', 46);
const F9 = nada;
""",cred=[(0,'A CONTA',cred('tree')),(4,'A CONTA',cred('tree')),(6,'A CONTA',cred('tree'))],
news=['Planta fica com a vida do vizinho','Jardineiro recusa o serviço','Árvore de quarenta assusta a mesa','Jogador perde 27 sem levar dano'],
sons=[[0,0,-.12,"thump",1.2],[0,"Uma",0,"pop",.8],[0,"treze",0,"thump",1.2],[1,0,0,"pop",.6],[2,0,.02,"flick",1],[2,"Ela",0,"marker",.8],[2,"resistência",0,"thump",.9],[4,"quarenta",-.3,"flick",1],[4,"quarenta",0,"thump",1],[6,0,.2,"pop",.8],[6,0,.5,"pop",.8],[6,0,.8,"thump",.9],[8,"B,",0,"marker",.9]],
fecho='Essa está no seu fichário?|Escaneia *no BINDER*.',capa=('tree','40 DE VIDA','VIROU 13','A CONTA'))
E[61]=dict(n=61,pasta='ep61_posso_ler',titulo='Ele pediu pra ler a carta',cartas={'chains':'preto'},falas=[
("M","[deadpan]","Ele pediu pra *ler a carta*.",'TV2'),
("B","[casual]","Rapidinho. *Deixa eu ver*.",'CB'),
("M","[deadpan]","Era *Chains of Mephistopheles*.",'BIG'),
("B","[confused]","Isso é carta ou *contrato*?",'CB2'),
("M","[deadpan]","Leu uma vez. Leu de novo. *Chamou o juiz*.",'TV2'),
("B","[nervous]","E o juiz pediu *pra ler*.",'CB'),
("M","[deadpan]","A mesa já está na *terceira pizza*.",'TV2'),
("B","[defeated]","Pode seguir. *Não entendi nada*.",'CB2'),
("M","[deadpan]","A, *eu leio tudo*. B, *eu finjo que li*.",'AB'),
("B","[mischievous]","Marca quem *finge*.",'CB'),
("M","[deadpan]","Escaneia no BINDER e lê *com calma*.",'')],
js=r"""
const t0 = em(0, 'ler'), F0 = BG(0, null, t0, (t) => brilho(540, 900, 640, '142,92,208', .4) + G(540, 900, 4 * w_(t, 1), 1, verso(270, 500, 540, false)) + maos(t - .15, [['f1', 800, 820, 14], ['f2', 250, 1000, 190]])) + TV(0, t0, null, (t) => am('inocente', t, { w: 720, r: 2 * w_(t, 1.1) }) + verso(440, 1070, 200, true), FU('fA')) + TT('“POSSO LER A CARTA?”', 82);
const F1 = nada;
const t2 = em(2, 'Chains'), F2 = BG(2, null, t2, (t) => brilho(540, 900, 640, '142,92,208', .4) + G(540, 900, 0, 1, `<div style="${D}transform-origin:540px 900px;transform:scaleX(${Math.max(.05, 1 - t * 2.2).toFixed(2)})">${verso(230, 460, 620, false)}</div>`)) + BC(2, t2, null, 'chains', 'preto') + vis(2, null, t2, TT('ERA…', 112)) + vis(2, t2, null, TT('CHAINS OF MEPHISTOPHELES', 64));
const F3 = nada;
// zoom na caixa de texto da imagem oficial, a correr como quem lê
const ZT = (t, v) => { const p = (t * v) % 1; return `<div style="position:absolute;left:17px;top:322px;width:1046px;height:1094px;overflow:hidden;background:#0B0E12"><img src="cards/chains.png" style="position:absolute;width:2300px;left:${-560 - 160 * p}px;top:${-1720 - 330 * p}px"></div>`; };
const t4 = em(4, 'Leu de'), t4b = em(4, 'Chamou'), F4 = TV(4, null, t4b, (t) => ZT(t, t + L_[4].start + .2 < t4 ? .9 : 1.4) + `<div style="position:absolute;left:${120 + 640 * ((t * 1.4) % 1)}px;top:${560 + 200 * w_(t, 1.7)}px;width:260px;height:260px;border-radius:50%;border:26px solid #DDE5EE;box-sizing:border-box;box-shadow:0 0 0 6px #24140D"></div>`) + TV(4, t4b, null, (t) => am('bravo', t, { w: 800, r: 3 * w_(t, .4) }) + surge(t, 540, 460, cxa('JUIZ!', 270, 380, 540, 200, 170, '#fff', VERM)), FU('fV')) + vis(4, null, t4, TT('LEU 1 VEZ', 108)) + vis(4, t4, t4b, TT('LEU 2 VEZES', 108)) + vis(4, t4b, null, TT('CHAMOU O JUIZ', 104));
const F5 = nada;
const pizza = (x, y, r, g) => `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;background:conic-gradient(rgba(0,0,0,0) 0 ${g}deg,#E8B04A ${g}deg 360deg);-webkit-mask:none"></div>` + [[-.4, -.3], [.35, -.35], [.05, .42], [-.45, .3], [.42, .22]].map(([a, b]) => Math.atan2(a, -b) * 180 / Math.PI < g && Math.atan2(a, -b) > 0 ? '' : `<div style="position:absolute;left:${x + a * r - r * .13}px;top:${y + b * r - r * .13}px;width:${r * .26}px;height:${r * .26}px;border-radius:50%;background:#B3261E"></div>`).join('');
const F6 = TV(6, null, null, (t) => { const n = Math.min(3, 1 + Math.floor(t / .35)); return am('sono', t, { x: 540, w: 600, dy: -20 }) + [0, 1, 2].slice(0, n).map(i => surge(t, 210 + i * 330, 1250, pizza(210 + i * 330, 1250, 145, 60 + i * 50), i * .35)).join('') + relogio(790, 380, 230, 21 + t * 1.5); }, FU('fN')) + TT('TERCEIRA PIZZA', 104);
const F7 = nada;
const F8 = AB(8, 'A<br>EU LEIO TUDO', 'B<br>EU FINJO QUE LI', 48);
const F9 = nada;
""",cred=[(0,'POV DE MESA',WOTC),(2,'POV DE MESA',cred('chains')),(4,'POV DE MESA',cred('chains')),(6,'POV DE MESA',WOTC)],
news=['Leitura de carta entra na segunda hora','Juiz pede um advogado','Pizza acaba antes do parágrafo','Mesa finge que entendeu'],
sons=[[0,0,-.12,"thump",1.2],[0,"ler",0,"flick",.8],[1,0,0,"pop",.6],[2,0,.02,"flick",.9],[2,"Chains",0,"thump",1.2],[4,0,.1,"marker",.8],[4,"Leu de",0,"marker",.8],[4,"Chamou",0,"thump",1.1],[6,0,.2,"pop",.8],[6,0,.55,"pop",.8],[6,0,.9,"pop",.9],[8,"B,",0,"marker",.9]],
fecho='Escaneia no BINDER e lê|*com calma*.',capa=('chains','ELE PEDIU PRA','LER A CARTA','POV DE MESA'))
if __name__=='__main__':
    import multiprocessing as mp
    ns=[int(x) for x in sys.argv[1:]] or list(E)
    with mp.Pool(4) as p: p.map(previa,[E[n] for n in ns],chunksize=1)
    subprocess.run('convert '+' '.join(f'/tmp/J{n}.jpg' for n in ns)+' -append /tmp/JJ.jpg',shell=True)
