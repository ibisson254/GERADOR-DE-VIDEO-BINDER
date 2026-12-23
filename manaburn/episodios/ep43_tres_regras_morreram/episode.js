// MB-EP43 v2 · Quatro regras morreram (23/12/2026). Pacote do fundador + pedido de 09:53 UTC: carta grande com aura do MB-EP40 em todas as regras,
// dano na pilha como regra morta e cortes. Lendas (2013), ordem de dano (2009-2024), dano na pilha (2009) e mana burn (2009).
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Exceções só deste episódio (nucleo/DECISOES.md, 23/12/2026): sem carta grande no quadro 0, sem pergunta A/B, sem «Comenta aí» e, na versão A,
// sem fecho (loop). "de" entre aspas nos cartazes: o process.py não lhes põe som de canal.
// Cartas: EP.prova com as medidas do MB-EP40 (padrão do Sofá desde 23/12/2026). Títulos, carimbos e contas por cima, nos cartazes, sempre fora da carta.
// As telas usam só as chaves de cartaz do kit (data-entra, data-some, data-risca). Os instantes vêm de DATA.m (processar_vozes_cortes.py).
const EP = (() => {   // tudo dentro de uma função, para os nomes não chocarem com os do index.html
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_I = cr('Isamaru, Hound of Konda', 'Champions of Kamigawa, 2004', 19, 'Christopher Moeller');
const C_W = cr('Craw Wurm', 'Magic 2010, 2009', 173, 'Richard Sardinha');
const C_G = cr('Mogg Fanatic', '10ª Edição, 2007', 219, 'Brom');
const C_F = cr('Mana Flare', 'Wilds of Eldraine: Enchanting Tales, 2023', 46, 'Olena Richards');
document.getElementById('cartazes').style.zIndex = 2; document.getElementById('sub').style.zIndex = 3;   // títulos por cima do plano de prova, legenda por cima de tudo
document.getElementById('bug').style.zIndex = 5;   // a marca passa por cima das telas cheias
document.getElementById('sub').style.textWrap = 'balance';   // sem palavra sozinha na 2.ª linha
const L_ = DATA.lines, M = DATA.m;
const VERM = '#FF5A4E', VERDE = '#62D87E';
const fr = (k, t) => ((t - L_[k].start) / L_[k].dur).toFixed(5);
const FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
// ---------- peças ----------
const vis = (k, a, b, h) => `<div ${a == null ? '' : `data-risca="${fr(k, a)},0.00001"`} ${b == null ? '' : `data-some="${fr(k, b)}"`} style="position:absolute;left:0;top:0;width:1080px;height:1920px">${h}</div>`;
const anim = (k, t, s, fn) => { const n = Math.round(s * 30); return [...Array(n)].map((_, j) => vis(k, t + j / 30 - 0.004, t + (j + 1) / 30 - 0.004, fn((j + 1) / n))).join(''); };
const pop = (k, t, css, h) => `<div data-entra="${fr(k, t)}" style="position:absolute;${css}">${h}</div>`;
const cx = 'color:#fff;text-align:center;text-shadow:0 3px 0 rgba(0,0,0,.55);background:rgba(58,58,62,.90);' + FT;
const caixa = (top, size, h, extra = '') => `<div style="position:absolute;left:34px;right:34px;top:${top}px;padding:14px 16px 18px;font-size:${size}px;line-height:1.1;${cx}${extra}">${h}</div>`;
const FUNDO = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 48%,#1B2736 0%,#070C12 78%)"></div>`;
// título em dois níveis, no lugar do nome do comandante no MB-EP40: etiqueta pequena e frase grande, acima da carta
const tit = (rot, h, size = 70) => `<div style="position:absolute;left:34px;right:34px;top:296px;height:134px;box-sizing:border-box;padding-top:9px;white-space:nowrap;${cx}"><div style="font-size:38px;line-height:42px;letter-spacing:1px;color:${rot === 'HOJE' ? VERDE : '#C9CFD8'}">${rot}</div><div style="font-size:${size}px;line-height:${74}px">${h}</div></div>`;
const duas = (e, d) => [e, d].map((h, j) => `<div style="position:absolute;left:${34 + j * 512}px;width:500px;top:296px;height:134px;box-sizing:border-box;padding-top:8px;white-space:nowrap;${cx}">${h}</div>`).join('');
// carimbo das quatro mortes: sempre o mesmo desenho e o mesmo som
const carimbo = (k, t, ano, top, q = 1, g = -7) => `<div data-entra="${fr(k, t)}" style="position:absolute;left:270px;width:540px;top:${top}px"><div style="transform:rotate(${g}deg) scale(${q});border:14px solid ${VERM};border-radius:22px;padding:4px 0 14px;text-align:center;white-space:nowrap;color:${VERM};background:rgba(11,18,28,.93);${FT}font-size:138px;line-height:1.05;letter-spacing:0;box-shadow:0 0 0 6px rgba(11,18,28,.93)">† ${ano}</div></div>`;
const MORRE = (k, t, ano) => vis(k, t, null, '') + carimbo(k, t, ano, 270, .7, -3);   // no lugar do título: a carta fica livre
const casa = (j, n, on) => `<i style="display:inline-block;width:62px;height:62px;margin:0 5px;border-radius:9px;box-sizing:border-box;font-style:normal;font-size:46px;line-height:${on ? 60 : 50}px;vertical-align:top;${on ? `background:${VERM}` : 'border:5px solid #8D97A6'}">${on ? n : ''}</i>`;
const casas = (n, on) => `<div style="margin-top:4px;height:64px">${[0, 1, 2, 3].slice(0, n).map(j => casa(j, 1, j < on)).join('')}</div>`;
const rotulo = t => `<div style="font-size:38px;line-height:1.1">${t}</div>`;
// ---------- fala 1: obituário ----------
const linhaObito = (j, t) => pop(1, t, `left:90px;width:900px;top:${590 + j * 176}px;height:146px;background:rgba(255,255,255,.07);${FT}color:#fff`,
  `<span style="position:absolute;left:34px;top:20px;font-size:92px;line-height:1">†</span><i style="position:absolute;left:130px;top:40px;width:430px;height:66px;background:#04070B"></i><i style="position:absolute;left:600px;top:40px;width:250px;height:66px;background:#04070B"></i>`);
const OBITO = vis(1, M.quatro, null, FUNDO + caixa(306, 112, 'OBITUÁRIO', 'letter-spacing:4px;') + caixa(470, 46, '4 REGRAS DE MAGIC', 'background:none;') + [0, 1, 2, 3].map(j => linhaObito(j, M.quatro + .1 + j * .17)).join(''));
// ---------- duas cartas lado a lado, com a aura e a flutuação do plano de prova ----------
const CW = 500, CH = CW * 1040 / 745, X = [26, 554], YC = 560, Q = CW / 920;
const rot = (n, j) => `<div style="position:absolute;left:${X[j]}px;width:${CW}px;top:462px;text-align:center;color:#fff;font-size:54px;line-height:1.2;${FT}">${n}</div>`;
const NOMES = rot('VOCÊ', 0) + rot('OPONENTE', 1);
const um = (j, f, q = 0) => { const y = YC + 9 * Math.sin(2 * Math.PI * (f / 15 + j * 1.5) / 3) * (1 - q) + 70 * q;   // q: 0 em jogo, 1 morto (cinzento, tombado)
  return `<img src="cards/aura/branco_${String(f % 90).padStart(3, '0')}.webp" style="position:absolute;left:${X[j] - 210 * Q}px;top:${y - 210 * Q}px;width:${1340 * Q}px;height:${(920 * 1040 / 744 + 420) * Q}px;opacity:${(.85 * (1 - q)).toFixed(2)};-webkit-mask-image:linear-gradient(transparent 5%,#000 13%),linear-gradient(90deg,transparent 2%,#000 14%,#000 86%,transparent 98%);-webkit-mask-composite:source-in">`
    + `<img src="cards/isamaru.png" style="position:absolute;left:${X[j]}px;top:${y}px;width:${CW}px;border-radius:22px;transform:rotate(${(j ? 1 : -1) * 7 * q}deg) scale(${1 - .14 * q});filter:grayscale(${q}) brightness(${1 - .45 * q})">`; };
const flutua = (k, a, b, fn) => { const n = Math.ceil((b - a) * 15 - 1e-6); return [...Array(n)].map((_, i) => vis(k, a + i / 15 - .004, Math.min(b, a + (i + 1) / 15) - .004, fn(i))).join(''); };
// ---------- fala 3: lendas ----------
const LENDAS = vis(3, null, M.um, tit('1ª REGRA', 'LENDAS'))
  + vis(3, M.um, null, FUNDO) + vis(3, M.um, M.iam, tit('ANTES', 'UM DE CADA LADO?') + NOMES) + flutua(3, M.um, M.iam, i => um(0, i) + (M.um + i / 15 > M.um + .5 ? um(1, i) : ''))
  + vis(3, M.iam, M.treze, tit('ANTES', 'OS DOIS NO CEMITÉRIO', 66) + NOMES) + anim(3, M.iam, .3, q => um(0, 0, q) + um(1, 0, q)) + vis(3, M.iam + .3, M.hoje, um(0, 0, 1) + um(1, 0, 1))
  + vis(3, M.treze, M.hoje, MORRE(3, M.treze, 2013) + NOMES)
  + vis(3, M.hoje, null, tit('HOJE', 'CADA UM COM O SEU') + NOMES) + anim(3, M.hoje, .3, q => um(0, 0, 1 - q || 0) + um(1, 0, 1 - q || 0)) + flutua(3, M.hoje + .3, L_[4].start, i => um(0, i) + um(1, i));
// ---------- fala 5: cartas que ainda não existem (retângulo liso com «?») e ordem de dano ----------
const vazia = x => `<div style="position:absolute;left:${x}px;top:${YC}px;width:${CW}px;height:${CH}px;border-radius:22px;background:#161B24;border:10px solid #8D97A6;box-sizing:border-box;text-align:center;color:#C9CFD8;${FT}font-size:350px;line-height:${CH - 40}px">?</div>`;
const T1 = [0, 1, 2, 3].map(j => M.garantir + .1 + j * .12), T2 = [0, 1].map(j => M.bater + .02 + j * .14), TT = [M.tinha, ...T1, ...T2, M.nasceu];
const BLOQ = TT.slice(0, -1).map((t, i) => vis(5, t, TT[i + 1], duas(rotulo('1º BLOQUEADOR') + casas(4, Math.min(4, i)), rotulo('2º BLOQUEADOR') + casas(4, Math.max(0, i - 4))))).join('');
const faixa = q => `<div style="position:absolute;left:34px;right:34px;top:296px;height:134px;${cx}"></div><div style="position:absolute;left:210px;width:660px;top:324px;height:78px;border-radius:10px;background:#20262F"></div><div style="position:absolute;left:210px;width:${660 * q}px;top:324px;height:78px;border-radius:10px;overflow:hidden;background:${VERDE}"><div style="width:660px;text-align:center;color:#0B121C;font-size:50px;line-height:76px;white-space:nowrap;${FT}">ORDEM DE DANO</div></div>`
  + `<div style="position:absolute;left:46px;width:160px;top:324px;text-align:center;color:#fff;font-size:58px;line-height:76px;${FT}">2009</div><div style="position:absolute;left:874px;width:160px;top:324px;text-align:center;color:${q < 1 ? '#69707C' : '#fff'};font-size:58px;line-height:76px;${FT}">2024</div>`;
const DUR = M.vinte - M.nasceu;
const ORDEM = vis(5, null, M.segunda, FUNDO + tit('SE VIER…', 'E SE FOR LENDÁRIO') + NOMES + vazia(X[0]) + vazia(X[1])) + vis(5, M.segunda, M.tinha, tit('2ª REGRA · SERPENTE TERRESTRE DE CRAW', 'ORDEM DE DANO')) + BLOQ
  + anim(5, M.nasceu, DUR, q => faixa(q)) + vis(5, M.nasceu + Math.round(DUR * 30) / 30 - .004, M.quatro24, faixa(1)) + vis(5, M.quatro24, M.ele, MORRE(5, M.quatro24, 2024)) + vis(5, M.ele, null, tit('HOJE', 'DIVIDE COMO QUISER', 68));
// ---------- fala 7: dano na pilha ----------
const PILHA = vis(7, null, M.mogg, tit('3ª REGRA · MOGG FANÁTICO', 'DANO NA PILHA')) + vis(7, M.mogg, M.sac, tit('ANTES', 'DANO NA PILHA')) + vis(7, M.sac, M.nove2, duas(rotulo('SE SACRIFICOU') + casas(1, 1), M.batia ? `<div style="opacity:.35">${rotulo('E BATEU')}${casas(1, 0)}</div>` : ''))
  + vis(7, M.batia, M.nove2, duas(rotulo('SE SACRIFICOU') + casas(1, 1), rotulo('E BATEU') + casas(1, 1)).replace(/rgba\(58,58,62,.90\)/g, '#3A3A3E')) + vis(7, M.nove2, null, MORRE(7, M.nove2, 2009));
// ---------- fala 9: mana burn ----------
const bola = '<i style="display:inline-block;width:62px;height:62px;border-radius:50%;box-sizing:border-box;border:5px solid #FFD0B8;background:radial-gradient(circle at 40% 35%,#FF9A62,#C82A1C 75%)"></i>';
const vida = (n, c) => `<span style="font-size:52px;line-height:118px;vertical-align:top">VIDA </span><span style="font-size:112px;line-height:114px;color:${c}">${n}</span>`;
const LAPIDE = `<div style="position:absolute;left:150px;width:780px;top:500px;height:760px;border-radius:390px 390px 20px 20px;background:linear-gradient(160deg,#8D97A6,#566070);border:14px solid #04070B;box-sizing:border-box"></div>`;
const BURN = vis(9, null, M.voce, tit('4ª REGRA · FULGOR DE MANA', 'SOBROU MANA')) + vis(9, M.voce, M.vida, duas(rotulo('SOBROU') + `<div style="margin-top:4px">${bola}</div>`, vida(20, '#fff'))) + vis(9, M.vida, M.nove3, duas(rotulo('SOBROU') + `<div style="margin-top:4px">${bola}</div>`, vida(19, VERM)))
  + vis(9, M.nove3, M.chamava, MORRE(9, M.nove3, 2009))
  + vis(9, M.chamava, null, FUNDO + tit('HOJE', 'SOBROU? SOME.') + LAPIDE + pop(9, M.burn, `left:150px;width:780px;top:640px;text-align:center;color:#0A0E14;${FT}font-size:150px;line-height:1.02`, 'MANA<br>BURN') + carimbo(9, M.chamava - 1, 2009, 1012).replace(/data-entra="[^"]*"/, ''));
// ---------- fala 11: o título perde metade ----------
const TIT = 'font:400 176px/1 Bangers;letter-spacing:5px;';
const TITULO = `<div style="position:absolute;left:60px;top:306px;width:960px;height:330px;box-sizing:border-box;border:16px solid #3A2614;border-radius:44px;background:repeating-linear-gradient(0deg,rgba(0,0,0,.25) 0 3px,transparent 3px 8px),radial-gradient(circle at 50% 45%,#24344A 0%,#0B121C 85%)">
  <div style="position:absolute;left:0;right:0;top:34px;text-align:center;white-space:nowrap;${TIT}color:#F2EBDA">MANA<span style="color:#1F2B3B"> &amp; BURN</span></div><div style="position:absolute;left:0;right:0;top:34px;text-align:center;white-space:nowrap;${TIT}color:#F2EBDA" data-some="${fr(11, M.fim)}">MANA &amp; BURN</div>
  <div style="position:absolute;left:0;right:0;bottom:16px;height:66px;display:flex;align-items:center;justify-content:center;gap:16px;color:#fff;font-size:42px;${FT}"><img src="logo/logo_mark.png" style="height:60px">BINDER</div></div>`;
return {
  id: 'ep43_tres_regras_morreram',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/isamaru.png', cred: C_I },
  legenda_paginas: 58,
  // falas longas do Mana: uma página por frase, no instante em que é dita (nunca «mana burn» escrito antes de ser dito)
  legenda_em: {
    3: [[0, 'A das *lendas*.'], [M.um, 'Um Isamaru de cada lado?'], [M.os, 'Os dois iam pro *cemitério*.'], [M.ate, 'Até *2013*.'], [M.hoje, 'Hoje, cada um fica com o *seu*.']],
    5: [[0, 'Se vier, e vier *lendário*, dá.'], [M.segunda, 'Segunda: bloquearam com dois?'], [M.tinha, 'Tinha que garantir o *primeiro* antes de bater no outro.'], [M.nasceu, 'Nasceu em *2009*.'], [M.morreu, 'Morreu em *2024*.'], [M.ele, 'Ele *nem viu*.']],
    7: [[0, '*Dano na pilha*.'], [M.mogg, 'O Mogg Fanático se sacrificava e batia *mesmo assim*.'], [M.nove2 - .6, 'Até *2009*.']],
    9: [[0, 'Sobrou *mana*?'], [M.voce, 'Você perdia *vida*.'], [M.nove3 - .75, 'Acabou em *2009*.'], [M.chamava, 'Chamava *mana burn*.']],
  },
  // plano de prova: medidas do MB-EP40 (carta a 680 px, aura e flutuação da Vitrine)
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    { fala: 3, "de": 0, img: 'cards/isamaru.png', aura: 'branco' },
    { fala: 5, "de": 0, img: 'cards/craw.png', aura: 'verde' },
    { fala: 5, "de": Number(fr(5, M.segunda)), img: 'cards/craw.png', aura: 'verde' },
    { fala: 7, "de": 0, img: 'cards/mogg.png', aura: 'fanatico' },
    { fala: 9, "de": 0, img: 'cards/flare.png', aura: 'fulgor' },
  ] },
  cartazes: [
    { "de": 0, ate: 0, html: caixa(306, 68, 'Parou em 2008.<br>Volta só por STAR WARS.', 'padding:16px 20px 22px;line-height:1.14;') + vis(0, M.star, null, caixa(306, 68, 'Parou em 2008.<br>Volta só por <span style="color:#FFD84A">STAR WARS.</span>', 'padding:16px 20px 22px;line-height:1.14;background:#3A3A3E;')) + `<div data-entra="${fr(0, .6)}" style="position:absolute;left:34px;right:34px;top:508px;padding:10px 10px 18px;font-size:86px;line-height:1.1;white-space:nowrap;${cx}">4 REGRAS MORRERAM</div>` },
    { "de": 1, ate: 1, html: OBITO },
    { "de": 3, ate: 3, html: LENDAS },
    { "de": 5, ate: 5, html: ORDEM },
    { "de": 6, ate: 6, html: tit('HOJE', 'DIVIDE COMO QUISER', 68) },   // fica mais 0,8 s para dar tempo de ler
    { "de": 7, ate: 7, html: PILHA },
    { "de": 9, ate: 9, html: BURN },
    { "de": 11, ate: 11, html: TITULO },
  ],
  cams: {
    abre: { s: 1.3, cx: 590, cy: 650, tx: 540, ty: 1040 },
    mana: { s: 1.5, cx: 330, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 }, cuB2: { s: 1.88, cx: 485, cy: 650, tx: 540, ty: 985 },
    aponta: { s: 1.45, cx: 660, cy: 650, tx: 540, ty: 985 },
    encolhe: { s: 1.7, cx: 485, cy: 650, tx: 540, ty: 985 },
    fim: { s: 2.1, cx: 640, cy: 640, tx: 540, ty: 930 },
    seco: { s: 1.12, cx: 520, cy: 650, tx: 540, ty: 1030 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'abre'],        // 0 B eufórico para a câmera
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'mana'],        // 1 M avisa ele (depois, obituário em ecrã cheio)
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],        // 2 B quem morreu
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 3 M lendas (carta grande)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'aponta'],      // 4 B aponta para a TV
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 5 M se for lendário; ordem de dano (carta grande)
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'encolhe'],     // 6 B e a terceira
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 7 M dano na pilha (carta grande)
    ['point_tv', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],      // 8 B a jogada dele; TV: hoje, saiu, não bate
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 9 M mana burn (carta grande)
    ['rest', 'rest', 'cam', 'other', 'up', 'flat', 'fim'],            // 10 B peraí (TV: título)
    ['rest', 'rest', 'other', 'cam', 'up', 'flat', 'seco'],           // 11 M o Burn morreu (título perde BURN)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'desconfiado', 'neutro', 'neutro', 'neutro', 'neutro', 'neutro', 'indignado', 'neutro', 'desconfiado', 'admirado'],
  inserts: [],
  canais: [
    { de: 0, ch: 43, canal: '4 REGRAS', img: 'cards/isamaru.png', cred: C_I, meter: null, table: null },
    { de: 1, ch: 43, canal: 'OBITUÁRIO', img: 'cards/tv_obito.png', cred: CR, meter: null, table: null },
    { de: 3, ch: 1, canal: 'REGRA 1', img: 'cards/isamaru.png', cred: C_I, meter: null, table: null },
    { de: 4, ch: 1, canal: 'REGRA 1', img: 'cards/tv_vazias.png', cred: 'Star Wars em Magic: anunciado para 2027, sem cartas reveladas até 23/12/2026.<br>' + CR, meter: null, table: null },
    { de: 5, ch: 2, canal: 'REGRA 2', img: 'cards/craw.png', cred: C_W, meter: null, table: null },
    { de: 7, ch: 3, canal: 'REGRA 3', img: 'cards/mogg.png', cred: C_G, meter: null, table: null },
    { de: 8, ch: 3, canal: 'REGRA 3', img: 'cards/tv_pilha.png', cred: C_G, meter: null, table: null },
    { de: 9, ch: 4, canal: 'REGRA 4', img: 'cards/flare.png', cred: C_F, meter: null, table: null },
    { de: 10, ch: 43, canal: 'PERAÍ', img: 'cards/tv_titulo.png', cred: CR, meter: null, table: null },
    { de: 11, ch: 43, canal: 'BINDER', img: 'cards/tv_titulo.png', meio: { at: Number(fr(11, M.fim)), img: 'cards/tv_mana.png' }, cred: CR, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '20:09', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Regra antiga passa mal e não resiste',
      'Primo volta e pergunta quem é esse povo',
      'Caixa de 2008 é aberta; cheira a 2008',
      'Velório terá fila para lendários',
    ],
  },
};
})();
