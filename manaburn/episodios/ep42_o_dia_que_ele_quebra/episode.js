// MB-EP42 v2 · «Não compro carta. Até quando?» (23/12/2026). Uma só pauta, a pedido do fundador: três promessas de Ano-Novo e a carta que as desmente.
// Saíram da v1: a data de Nauctis, «E você, jurou? / Jurei», e a promessa do deck (falas 5 e 6, as dispensáveis do pacote).
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Exceções só deste episódio (nucleo/DECISOES.md, 23/12/2026): o Mana abre, sem carta grande no quadro 0, sem pergunta A/B,
// sem «Comenta aí» e, na versão A, sem fecho (loop). "de" entre aspas (cartazes e canais 2 e 8): sem som de canal, para não tapar o início da fala.
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_D = cr('Divinação', 'Magic 2012', 50, 'Howard Lyon'), C_T = cr('Distorção Temporal', 'Magic 2010', 75, 'Jon Foster');
const C_E = cr('Testemunha Eterna', 'Midnight Hunt Commander, 2021', 138, 'Chris Rahn');
document.head.insertAdjacentHTML('beforeend', '<style>#prova > div:nth-child(2){clip-path:inset(0 -200px -600px -200px)}</style>');   // a carta ampliada não passa por cima da caixa da promessa
const CAIXA = 'position:absolute;left:34px;right:34px;background:rgba(58,58,62,.88);text-align:center;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.55);font-family:Geist,Arial,sans-serif;font-weight:700;';
const VERM = '#FF5A4E';
const tipo = n => `<span style="display:block;font-size:80px;line-height:1;letter-spacing:1px;margin:-8px 0 -10px">${n}</span>`;
const P1 = 'SÓ UMA PARTIDA', P3 = 'VOU VENDER', P4 = 'NÃO COMPRO CARTA';
// mesma caixa do plano de prova (top 306, 80 px), com a frase riscada no tempo r (fração da fala); r = null: por riscar
const promessa = (p, r, some) => `<div ${some ? `data-some="${some}"` : ''} style="${CAIXA}background:rgba(58,58,62,.86);top:306px;padding:16px 26px 18px;font-size:44px;line-height:1.2">
  <span style="display:block;font-size:80px;line-height:1;letter-spacing:1px;margin:-8px 0 -10px"><span style="position:relative;display:inline-block">${p}${r == null ? '' :
  `<i data-risca="${r}" style="position:absolute;left:-14px;right:-14px;top:44%;height:12px;border-radius:6px;background:${VERM};box-shadow:0 3px 0 rgba(0,0,0,.5)"></i>`}</span></span></div>`;
const seg = (f, s, n, at, alvo, z) => [
  { fala: f, de: 0, img: `cards/${s}.png`, info: tipo(n), aura: s },
  { fala: f, de: at, img: `cards/${s}.png`, info: tipo(n), aura: s, zoom: { de: at, alvo, s: z } }];
const BASE = [0, 1, 1, 0], ESQ = [0, 1, 0, 0];   // ponto fixo da aproximação: base da carta (ao centro ou à esquerda)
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
      <div data-entra="0.09" style="${CAIXA}top:506px;padding:12px 20px 18px;font-size:112px;line-height:1">ATÉ QUANDO?</div>` },
    { "de": 3, ate: 3, html: promessa(P1, 0.52) },
    { "de": 5, ate: 5, html: promessa(P3, 0.56) },
    { "de": 7, ate: 7, html: promessa(P4, 0.45) },
  ],
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    ...seg(2, 'tempo', P1, 0.70, BASE, 1.4),
    ...seg(4, 'testemunha', P3, 0.55, BASE, 1.4),
    ...seg(6, 'divinacao', P4, 0.42, ESQ, 1.95),
  ] },
  cams: {
    abre: { s: 1.04, cx: 545, cy: 650, tx: 540, ty: 1010 },
    aponta: { s: 1.12, cx: 640, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 985 }, cuB2: { s: 2.15, cx: 420, cy: 650, tx: 540, ty: 985 },
    cuB3: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 },
    fim: { s: 2.0, cx: 650, cy: 640, tx: 540, ty: 930 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['rest', 'finger', 'other', 'cam', 'up', 'x', 'abre'],            // 0 M pergunta para a câmera
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],        // 1 B ele mudou (rosto)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 2 M Distorção Temporal (prova)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB3'],     // 3 B duas da manhã (braços no ar)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 4 M Testemunha Eterna (prova)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 5 B comprou de volta (rosto)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 6 M Divinação (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'aponta'],   // 7 B é a regra (aponta para a TV)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'fim'],    // 8 B marca ele (aponta para a câmera; TV: BINDER)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'neutro', 'neutro', 'desconfiado', 'neutro', 'indignado', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 27, canal: 'PROMESSAS', img: 'cards/divinacao.png', cred: C_D, meter: null, table: null },
    { "de": 2, ch: 1, canal: 'PROMESSA 1', img: 'cards/tempo.png', cred: C_T, meter: null, table: null },
    { de: 4, ch: 2, canal: 'PROMESSA 2', img: 'cards/testemunha.png', cred: C_E, meter: null, table: null },
    { de: 6, ch: 3, canal: 'PROMESSA 3', img: 'cards/divinacao.png', cred: C_D, meter: null, table: null },
    { "de": 8, ch: 27, canal: 'BINDER', img: 'cards/tv_logo.png', cred: CR, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '02:00', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Lista de Ano Novo dura menos que o panetone',
      'Namorado diz que é a última; mesa ri',
    ],
  },
};
