// MB-EP26 · Um vira cinco (04/12/2026). Torbran + Fiery Emancipation: quem leva o dano escolhe a ordem.
// Factos e fontes: ficha.md da pasta do episódio (Oracle e rulings no Scryfall, 04/12/2026). Índices de fala a partir de 0.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const TOR = 'Torbran, Thane of Red Fell (Throne of Eldraine, 2019), nº 147. Arte: Grzegorz Rutkowski.';
const ETF = 'End the Festivities (Innistrad: Crimson Vow, 2021), nº 155. Arte: Chris Rallis.';
const HID = 'Heartless Hidetsugu (Commander Masters, 2023), nº 231. Arte: Carl Critchlow.';
const FE = 'Fiery Emancipation (Core Set 2021, 2020), nº 143. Arte: Alexander Forssberg.';
const OR = 'Oracle e rulings: Scryfall, 04/12/2026.';
const C_TOR = 'Na TV: ' + TOR + ' ' + OR + '<br>' + CR;
const C_ETF = 'Na TV: ' + ETF + ' ' + OR + '<br>' + CR;
const C_HID = 'Na TV: ' + HID + ' ' + OR + '<br>' + CR;
const C_FE = 'Na TV: ' + FE + ' ' + OR + '<br>' + CR;
const C_PERG = 'Na tela: pergunta do episódio. ' + TOR + '<br>' + CR;
// linhas medidas no PNG do Scryfall (eld/147, 745x1040), 04/12/2026
const HL_PLUS = [[0.075, 0.742, 0.76, 0.04]];                               // «it deals that much damage plus 2»
const HL_QUEM = [[0.075, 0.636, 0.79, 0.034], [0.075, 0.672, 0.79, 0.072]]; // «red source you control» · «to an opponent or a permanent an opponent controls»
const TXT = [0.06, 0.62, 0.88, 0.22];
// medidor sem Salt verificado: conta real do episódio (1 de dano com Torbran + Fiery Emancipation, ordem escolhida pelo oponente; rulings Scryfall)
const DANO = { title: 'DANÔMETRO', value: '5', fill: 5 / 9, calc: ['1 de dano', '×3, depois +2', '= 5 (não 9)'],
               levels: [['PING', '#6FB487'], ['DÓI', '#F4B414'], ['BANE!', '#FF5A4E']] };
const EP = {
  id: 'ep26_um_vira_cinco',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/torbran.png', cred: C_TOR },
  abertura: { img: 'cards/torbran.png', ate: 0.60 },
  legenda_paginas: 58,
  // formato de 05/12/2026 (fundador): carta real grande + caixa cinza de informação acima; sem painéis de borda amarela, sem retângulos amarelos
  prova: { w: 580, top: 548, infoTop: 336, infoSize: 44, segs: [
    { fala: 1, de: 0, img: 'cards/torbran.png', info: 'Torbran: +2 em todo dano de fonte vermelha <b>sua</b> que acerta um <b>oponente</b> ou algo que é dele.' },
    { fala: 3, de: 0, img: 'cards/festa.png', info: 'End the Festivities dá 1 em cada oponente e em cada criatura deles. Com o Torbran: 1&nbsp;+&nbsp;2&nbsp;=&nbsp;3 em cada.' },
    { fala: 5, de: 0, img: 'cards/hidetsugu.png', info: 'Exemplo com 40 de vida: o oponente toma 20&nbsp;+&nbsp;2&nbsp;=&nbsp;22. Você toma só os 20.' },
    { fala: 7, de: 0, img: 'cards/torbran.png', info: 'Ruling do Torbran: quando dois efeitos mudam o mesmo dano, quem leva o dano escolhe a ordem.' },
    { fala: 9, de: 0, img: 'cards/emancipation.png', info: 'Triplica antes, soma depois: 1&nbsp;×&nbsp;3&nbsp;+&nbsp;2&nbsp;=&nbsp;5. Somando antes daria 9, mas quem escolhe é o oponente.' },
    { fala: 11, de: 0, img: 'cards/emancipation.png', info: 'Na criatura, quem escolhe a ordem é quem controla a criatura (ruling, 01/09/2023).' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 0 B gancho (abertura → TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 1 M lê a carta (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],         // 2 B End the Festivities (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M vira três (prova)
    ['arms_up', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 4 B Hidetsugu (TV)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 5 M metade seca (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 6 B nove (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 7 M ruling (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 8 B a vítima escolhe? (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 9 M um vira cinco (prova)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],   // 10 B ainda é crime (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 11 M na criatura (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 12 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 13 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'desconfiado', 'indignado', 'admirado',
           'indignado', 'admirado', 'indignado', 'admirado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 3, canal: 'UM VIRA TRÊS', img: 'cards/torbran.png', cred: C_TOR, meter: null, table: null },
    { de: 2, ch: 7, canal: 'FESTA', img: 'cards/festa.png', cred: C_ETF, meter: null, table: null },
    { de: 4, ch: 9, canal: 'METADE + 2', img: 'cards/hidetsugu.png', meio: { at: 0.5, img: 'cards/hidetsugu_arte.png' }, cred: C_HID, meter: null, table: null },
    { de: 6, ch: 13, canal: 'TRIPLICA', img: 'cards/emancipation.png', meio: { at: 0.55, img: 'cards/emancipation_arte.png' }, cred: C_FE, meter: null, table: null },
    { de: 12, ch: 45, canal: 'E VOCÊ?', img: 'cards/torbran.png', cred: C_PERG, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '15:05',
    meter: DANO, table: null,
    news: [
      'PLANTÃO: anão vermelho cobra taxa de dois em cada pancada',
      'Calculadora some da mesa de Commander na hora da conta',
      'Oponente descobre que pode escolher a ordem e sorri pela primeira vez',
      'Lobo de festa morde todo mundo, mas só os de lá',
      'Ogro tira metade da vida de todos e jura que é justo',
      'Plantão anterior: mesa inteira ouve «paga um?» até dia 14',
    ],
  },
};
