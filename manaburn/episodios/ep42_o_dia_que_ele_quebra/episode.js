// MB-EP42 · O dia que ele quebra (23/12/2026). Pacote do fundador: quatro promessas de Ano Novo e a data real em que a última cai.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Exceções só deste episódio (nucleo/DECISOES.md, 23/12/2026): o Mana abre, sem carta grande no quadro 0, sem pergunta A/B,
// sem «Comenta aí» e, na versão A, sem fecho (loop). "de" entre aspas nos cartazes: o process.py não lhes põe som de canal.
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_D = cr('Divinação', 'Magic 2012', 50, 'Howard Lyon'), C_T = cr('Distorção Temporal', 'Magic 2010', 75, 'Jon Foster');
const C_M = cr('Temporada da Multiplicação', 'Ravnica', 158, 'Wayne Reynolds'), C_E = cr('Testemunha Eterna', 'Midnight Hunt Commander, 2021', 138, 'Chris Rahn');
document.head.insertAdjacentHTML('beforeend', '<style>#prova > div:nth-child(2){clip-path:inset(0 -200px -600px -200px)}</style>');   // a carta ampliada não passa por cima da caixa da promessa
const CAIXA = 'position:absolute;left:34px;right:34px;background:rgba(58,58,62,.88);text-align:center;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.55);font-family:Geist,Arial,sans-serif;font-weight:700;';
const VERM = '#FF5A4E';
const tipo = n => `<span style="display:block;font-size:80px;line-height:1;letter-spacing:1px;margin:-8px 0 -10px">${n}</span>`;
const P1 = 'SÓ UMA PARTIDA', P2 = 'UM DECK SÓ', P3 = 'VOU VENDER', P4 = 'NÃO COMPRO CARTA';
// mesma caixa do plano de prova (top 306, 80 px), com a frase riscada no tempo r (fração da fala); r = null: por riscar
const promessa = (p, r, some) => `<div ${some ? `data-some="${some}"` : ''} style="${CAIXA}background:rgba(58,58,62,.86);top:306px;padding:16px 26px 18px;font-size:44px;line-height:1.2">
  <span style="display:block;font-size:80px;line-height:1;letter-spacing:1px;margin:-8px 0 -10px"><span style="position:relative;display:inline-block">${p}${r == null ? '' :
  `<i data-risca="${r}" style="position:absolute;left:-14px;right:-14px;top:44%;height:12px;border-radius:6px;background:${VERM};box-shadow:0 3px 0 rgba(0,0,0,.5)"></i>`}</span></span></div>`;
const seg = (f, s, n, at, alvo, z) => [
  { fala: f, de: 0, img: `cards/${s}.png`, info: tipo(n), aura: s },
  { fala: f, de: at, img: `cards/${s}.png`, info: tipo(n), aura: s, zoom: { de: at, alvo, s: z } }];
const BASE = [0, 1, 1, 0], ESQ = [0, 1, 0, 0];   // ponto fixo da aproximação: base da carta (ao centro ou à esquerda)
// ---------- calendário (fala 11): janeiro de 2027 começa numa sexta; tempos iguais aos dos sons ("calendario" no episode.json) ----------
const CAL = { de: 0.05, ate: 0.17, circulo: 0.185, pre: 0.296, dias: 0.74 };
const CX = d => 40 + ((d + 4) % 7) * 143, CY = d => 606 + Math.floor((d + 4) / 7) * 119;
const dia = d => `<div style="position:absolute;left:${CX(d)}px;top:${CY(d)}px;width:142px;height:117px;line-height:117px;text-align:center;font-size:66px;background:${d === 29 ? 'rgba(255,255,255,.16)' : 'rgba(255,255,255,.06)'};color:${d > 29 ? '#7D8796' : '#fff'}">${d}${d < 29 ?
  `<i data-risca="${(CAL.de + (CAL.ate - CAL.de) * (d - 1) / 27).toFixed(4)},0.07" style="position:absolute;left:18px;right:18px;top:53px;height:10px;border-radius:5px;background:${VERM};rotate:-24deg"></i>` : ''}</div>`;
const CALENDARIO = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 3px,transparent 3px 8px),radial-gradient(circle at 50% 48%,#2C3E54 0%,#0B121C 78%)"></div>
  ${promessa(P4, 0.0, CAL.circulo)}
  <div data-entra="${CAL.circulo}" style="${CAIXA}background:rgba(58,58,62,.86);top:306px;padding:16px 10px 18px;font-size:69px;line-height:1.1;white-space:nowrap">29 JAN · PRÉ-LANÇAMENTO</div>
  <div style="position:absolute;left:0;right:0;top:446px;text-align:center;color:#fff;font:700 80px/1 Geist,Arial,sans-serif;letter-spacing:2px">JANEIRO DE 2027</div>
  <div style="font-family:Geist,Arial,sans-serif;font-weight:700">${[...'DSTQQSS'].map((x, k) => `<div style="position:absolute;left:${40 + k * 143}px;top:542px;width:142px;text-align:center;font-size:44px;color:#C9CFD8">${x}</div>`).join('')}
  ${[...Array(31)].map((_, k) => dia(k + 1)).join('')}</div>
  <div data-entra="${CAL.circulo}" style="position:absolute;left:${CX(29) - 22}px;top:${CY(29) - 24}px;width:158px;height:137px;border:14px solid #fff;border-radius:50%;box-shadow:0 0 34px rgba(255,255,255,.65)"></div>
  <div data-entra="${CAL.dias}" style="${CAIXA}left:290px;top:1214px;padding:8px 10px 14px;font-size:76px;line-height:1.05">28 DIAS</div>`;
const EP = {
  id: 'ep42_o_dia_que_ele_quebra',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/divinacao.png', cred: C_D },
  legenda_paginas: 58,
  cartazes: [
    { "de": 0, ate: 0, html: `<div style="${CAIXA}top:306px;padding:16px 20px 22px;font-size:66px;line-height:1.12">Ele prometeu não<br>comprar carta em 2027</div>
      <div data-entra="0.056" style="${CAIXA}top:506px;padding:12px 20px 18px;font-size:112px;line-height:1"><span data-pulsa="4,6" style="display:inline-block">ATÉ QUANDO?</span></div>` },
    { "de": 3, ate: 3, html: promessa(P1, 0.52) },
    { "de": 5, ate: 5, html: promessa(P2, 0.24) + '<img data-entra="0.42" id="d3" src="cards/tv_deck3.png" style="position:absolute;left:267px;top:721px;width:349px">' },
    { "de": 7, ate: 7, html: promessa(P3, 0.56) },
    { "de": 9, ate: 9, html: promessa(P4, null) },
    { "de": 10, ate: 10, html: CALENDARIO },
  ],
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    ...seg(2, 'tempo', P1, 0.70, BASE, 1.4),
    ...seg(4, 'temporada', P2, 0.43, BASE, 1.4),
    ...seg(6, 'testemunha', P3, 0.55, BASE, 1.4),
    ...seg(8, 'divinacao', P4, 0.42, ESQ, 1.95),
  ] },
  cams: {
    abre: { s: 1.04, cx: 545, cy: 650, tx: 540, ty: 1010 },
    aponta: { s: 1.12, cx: 640, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 985 }, cuB2: { s: 2.15, cx: 420, cy: 650, tx: 540, ty: 985 },
    cuB3: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 },
    vira: { s: 1.6, cx: 300, cy: 650, tx: 540, ty: 960 },
    fim: { s: 2.0, cx: 650, cy: 640, tx: 540, ty: 930 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['rest', 'finger', 'other', 'cam', 'up', 'x', 'abre'],            // 0 M pergunta para a câmera
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],        // 1 B ele mudou (rosto)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 2 M Distorção Temporal (prova)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB3'],     // 3 B duas da manhã (braços no ar)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 4 M Temporada da Multiplicação (prova)
    ['rest', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],          // 5 B reserva (TV: as caixas)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 6 M Testemunha Eterna (prova)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 7 B comprou de volta (rosto)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 8 M Divinação (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'aponta'],   // 9 B é a regra (aponta para a TV)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 10 M calendário em ecrã cheio
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB2'],   // 11 B marca ele (aponta para a câmera)
    ['rest', 'rest', 'cam', 'other', 'up', 'x', 'vira'],              // 12 M e você, jurou?
    ['rest', 'rest', 'up', 'other', 'up', 'flat', 'fim'],             // 13 B jurei (olhar a fugir; TV: BINDER)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'neutro', 'neutro', 'neutro', 'neutro', 'desconfiado', 'neutro', 'indignado', 'admirado', 'neutro', 'desconfiado', 'desconfiado'],
  inserts: [],
  canais: [
    { de: 0, ch: 27, canal: 'PROMESSAS', img: 'cards/divinacao.png', meio: { at: 0.68, img: 'cards/tv_dia.png' }, cred: C_D, meter: null, table: null },
    { de: 2, ch: 1, canal: 'PROMESSA 1', img: 'cards/tempo.png', cred: C_T, meter: null, table: null },
    { de: 4, ch: 2, canal: 'PROMESSA 2', img: 'cards/temporada.png', cred: C_M, meter: null, table: null },
    { de: 5, ch: 3, canal: 'UM DECK SÓ', img: 'cards/tv_deck1.png', meio: { at: 0.24, img: 'cards/tv_deck2.png' }, cred: C_M, meter: null, table: null },
    { de: 6, ch: 4, canal: 'PROMESSA 3', img: 'cards/testemunha.png', cred: C_E, meter: null, table: null },
    { de: 8, ch: 5, canal: 'PROMESSA 4', img: 'cards/divinacao.png', cred: C_D, meter: null, table: null },
    { de: 10, ch: 27, canal: 'O DIA', img: 'cards/divinacao.png', cred: 'Data oficial do pré-lançamento de Nauctis: The Sunken Realm (wpn.wizards.com).<br>' + CR, meter: null, table: null },
    { de: 13, ch: 27, canal: 'BINDER', img: 'cards/tv_logo.png', cred: CR, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '00:28', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Lista de Ano Novo dura menos que o panetone',
      'Segundo deck jura que é só visita',
      'Caixa de reserva pede uma reserva',
      'Namorado diz que é a última; mesa ri',
    ],
  },
};
