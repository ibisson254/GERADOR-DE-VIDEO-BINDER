// MB-EP25 · Paga um? (04/12/2026). Rhystic Study antes do Commander Check-In de 14/12/2026.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const RS = 'Rhystic Study (Jumpstart 2022), nº 114. Arte: Tatiana Kirgetova.';
const DOCK = 'Dockside Extortionist (Double Masters 2022), nº 107. Arte: Lie Setiawan.';
const LOTUS = 'Jeweled Lotus (Commander Masters, 2023), nº 396. Arte: Alayna Danner.';
const EDH = 'EDHREC, consultado a 04/12/2026.';
const VERHEY = 'Gavin Verhey (Commander Format Panel), segundo a MTG Salvation (20/11 e 01/12/2026).';
const C_RS = 'Na TV: ' + RS + ' ' + EDH + '<br>' + CR;
const C_DIA = 'Na tela: ' + VERHEY + '<br>' + CR;
const C_GC = 'Na tela: ' + RS + ' Lista de Game Changers (Scryfall, 04/12/2026); brackets: Wizards.<br>' + CR;
const C_BOATO = 'Na tela: ' + DOCK + ' ' + LOTUS + ' Legalidade: Scryfall, 04/12/2026.<br>' + CR;
const C_PERG = 'Na tela: pergunta do episódio. ' + RS + '<br>' + CR;
// linha medida no PNG do Scryfall (j22/114, 744x1040), 04/12/2026
const HL_RS = [[0.075, 0.655, 0.85, 0.085]];   // «Whenever an opponent casts a spell, you may draw a card unless that player pays {1}.»
const TXT = [0.06, 0.62, 0.88, 0.27];
// medidor: Salt Score do Rhystic Study no EDHREC (2,82, json.edhrec.com, 04/12/2026) ÷ 4 (putômetro, manaburn/PERFIL.md)
const PUT = { title: 'PUTÔMETRO', value: '70%', fill: 0.70, calc: ['Salt EDHREC 2,82', '÷ 4 = 0,70', 'Rhystic · 04/12'],
              levels: [['DE BOA', '#6FB487'], ['PUTO', '#F4B414'], ['BANE!', '#FF5A4E']] };
const EP = {
  id: 'ep25_paga_um',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/t00_milhao.png', cred: C_RS },
  abertura: { img: 'cards/rhystic.png', ate: 0.30, hl: HL_RS, selo: { txt: '1 MILHÃO DE DECKS', x: 0.05, y: 0.118, rot: -4, size: 34 } },
  legenda_paginas: 58,
  prova: { w: 690, top: 300, segs: [
    { fala: 1, de: 0, img: 'cards/rhystic.png', hl: HL_RS, zoom: { de: 0.12, alvo: TXT, s: 1.35 }, faixa: 'CADA MÁGICA · PAGA 1 OU EU COMPRO' },
    { fala: 3, de: 0, img: 'cards/t04_quem.png', tipo: 'tela' },
    { fala: 3, de: 0.62, img: 'cards/t04_mana.png', tipo: 'tela' },
    { fala: 5, de: 0, img: 'cards/t06_checkin.png', tipo: 'tela' },
    { fala: 7, de: 0, img: 'cards/t08_olho.png', tipo: 'tela' },
    { fala: 9, de: 0, img: 'cards/rhystic.png', faixa: 'GAME CHANGER' },
    { fala: 9, de: 0.45, img: 'cards/t10_brackets.png', tipo: 'tela' },
    { fala: 11, de: 0, img: 'cards/t12_banidos.png', tipo: 'tela' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 0 B gancho (abertura → TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 1 M lê a carta (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 2 B ninguém paga (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M quem decide (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 4 B dia 14 (TV)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 5 M check-in (prova)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],   // 6 B na mira (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 7 M de olho (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 8 B a mesa feliz (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 9 M game changer (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],         // 10 B Dockside/Lotus (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 11 M boato (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 12 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 13 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'desconfiado', 'indignado', 'admirado',
           'indignado', 'admirado', 'desconfiado', 'admirado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 1, canal: 'PAGA UM?', img: 'cards/t00_milhao.png', cred: C_RS, meter: null, table: null },
    { de: 4, ch: 14, canal: 'DIA 14', img: 'cards/t05_dia14.png', cred: C_DIA, meter: null, table: null },
    { de: 10, ch: 2, canal: 'VOLTAM?', img: 'cards/t11_voltam.png', cred: C_BOATO, meter: null, table: null },
    { de: 12, ch: 45, canal: 'E VOCÊ?', img: 'cards/t13_ab.png', meio: { at: 0.5, img: 'cards/t13_ab_b.png' }, cred: C_PERG, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '14:12',
    meter: PUT, table: null,
    news: [
      'PLANTÃO: mesa de Commander gasta mais mana a pagar 1 do que a jogar',
      'Encantamento azul de 2000 continua a comprar cartas por conta dos outros',
      'Painel do Commander marca conversa para dia 14; mesa já ensaia o luto',
      'Lotus de joia e goblin pirata seguem presos; advogados falam em recurso',
      'Jogador guarda um mana desde 2019 e nunca mais lançou nada',
      'Plantão anterior: seis cartas caem no Modern e no Pioneer',
    ],
  },
};
