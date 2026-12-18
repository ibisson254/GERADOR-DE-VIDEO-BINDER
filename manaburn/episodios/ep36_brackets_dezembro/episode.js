// MB-EP36 · Seu deck mudou de bracket? (18/12/2026). Atualização dos Commander Brackets de 14/12/2026.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const GRIS = 'Griselbrand (Innistrad Remastered), nº 115. Arte: Igor Kieryluk.';
const SYL = 'Sylvan Primordial (Gatecrash), nº 136. Arte: Stephan Martiniere.';
const WOTC = 'Commander Brackets Beta Update (Wizards of the Coast, 14/12/2026).';
const C_GANCHO = 'Na TV: ' + GRIS + ' ' + WOTC + '<br>' + CR;
const C_COMBO = 'Na TV: ' + WOTC + '<br>' + CR;
const C_VOLTOU = 'Na TV: ' + GRIS + ' ' + SYL + ' Commander Banned and Restricted (14/12/2026).<br>' + CR;
const C_PERG = 'Na tela: pergunta do episódio. ' + WOTC + '<br>' + CR;
// linhas medidas nos PNG do Scryfall (inr/115 744x1040; gtc/136 745x1040), 18/12/2026
const HL_GRIS = [[0.075, 0.686, 0.66, 0.046]];   // «Pay 7 life: Draw seven cards.»
const HL_SYL = [[0.085, 0.675, 0.86, 0.222]];    // habilidade de entrada (texto impresso da Gatecrash)
const TXT = [0.06, 0.62, 0.88, 0.27];
// medidor sem Salt (EDHREC inacessível nesta sessão): teto de Game Changers por bracket, Wizards 14/12/2026
const GC = { title: 'GAME CHANGERS', value: 'ATÉ 3', fill: 0.5, calc: ['Clash: até 3', 'High-Power: até 6', 'Wizards · 14/12'],
             levels: [['CLASH', '#6FB487'], ['HIGH-POWER', '#F4B414'], ['UNLIMITED', '#FF5A4E']] };
const EP = {
  id: 'ep36_brackets_dezembro',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/t00_mudou.png', cred: C_GANCHO },
  abertura: { img: 'cards/griselbrand.png', ate: 0.30, hl: HL_GRIS, selo: { txt: 'DECK MUDOU DE BRACKET?', x: 0.05, y: 0.118, rot: -4, size: 30 } },
  legenda_paginas: 58,
  prova: { w: 690, top: 300, segs: [
    { fala: 1, de: 0, img: 'cards/t01_update.png', tipo: 'tela' },
    { fala: 3, de: 0, img: 'cards/t03_cinco.png', tipo: 'tela' },
    { fala: 5, de: 0, img: 'cards/t05_clash.png', tipo: 'tela' },
    { fala: 7, de: 0, img: 'cards/griselbrand.png', faixa: 'GAME CHANGER · 14/12' },
    { fala: 7, de: 0.5, img: 'cards/sylvan.png', faixa: 'GAME CHANGER · 14/12' },
    { fala: 9, de: 0, img: 'cards/griselbrand.png', hl: HL_GRIS, zoom: { de: 0.05, alvo: TXT, s: 1.35 } },
    { fala: 9, de: 0.4, img: 'cards/sylvan.png', hl: HL_SYL, zoom: { de: 0.45, alvo: TXT, s: 1.35 } },
    { fala: 11, de: 0, img: 'cards/t11_checklist.png', tipo: 'tela' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 0 B gancho (abertura → TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 1 M atualização de 14/12 (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 2 B três e meio (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M cinco faixas (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 4 B combo de duas (TV)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 5 M Clash → High-Power (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],         // 6 B Griselbrand voltou (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 7 M Game Changer (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 8 B sete e sete (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 9 M lê a carta (prova)
    ['point_cam', 'rest', 'cam', 'other', 'normal', 'flat', 'cuB'],  // 10 B o que conferir (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 11 M checklist (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 12 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 13 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'desconfiado', 'admirado', 'desconfiado',
           'indignado', 'admirado', 'desconfiado', 'admirado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 3, canal: 'MUDOU?', img: 'cards/t00_mudou.png', cred: C_GANCHO, meter: null, table: null },
    { de: 4, ch: 2, canal: 'COMBO', img: 'cards/t04_combo.png', cred: C_COMBO, meter: null, table: null },
    { de: 6, ch: 7, canal: 'VOLTOU', img: 'cards/t06_voltou.png', cred: C_VOLTOU, meter: null, table: null },
    { de: 12, ch: 45, canal: 'E VOCÊ?', img: 'cards/t12_ab.png', meio: { at: 0.5, img: 'cards/t12_ab_b.png' }, cred: C_PERG, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '07:07',
    meter: GC, table: null,
    news: [
      'PLANTÃO: jogador descobre que o deck «três» era quatro desde 2025',
      'Demônio volta do exílio e pede sete de vida na entrada',
      'Mesa de Commander marca reunião para decidir o que é «casual»',
      'Bracket «três e meio» não existe; jogadores pedem segunda opinião',
      'Floresta comemora: avatar verde voltou a procurar emprego para ela',
      'Plantão anterior: painel do Commander publica o calendário de 2027',
    ],
  },
};
