// MB-EP23 · React @magic_dequinta: «o Krenko do turno um» (28/11/2026). Personagens só nos blocos de reação; o Reel original
// (@magic_dequinta, 24/10/2026) entra entre blocos na montagem final (montar_react.py).
// Factos: Oracle PT/EN no Scryfall (28/11/2026). Conta da mana do vídeo: terreno + Anel Solar + Cofre de Mana + Pétala de Lótus + Mox de Cromo = 6;
// Krenko {2}{R}{R} + Grevas Faiscantes {2}, equipar {0}. X = Goblins que você controla → turno 1: 1 ficha.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const KRE = 'Na tela: Krenko, Chefe da Turba (Ravnica Remastered, 2024), nº 114. Arte: Karl Kopinski.<br>' + CR;
const GRE = 'Na tela: Grevas Faiscantes (Lost Caverns of Ixalan Commander, 2023), nº 114. Arte: Chris Seaman.<br>' + CR;
const CONTA = 'Na tela: Anel Solar (LCC 313, Mike Bierek) · Mana Vault (2X2 308, Christine Choi) · Lotus Petal (TPR 225, April Lee) · Chrome Mox (2XM 240, Volkan Baǵa) · Krenko (RVR 114, Karl Kopinski) · Grevas (LCC 114, Chris Seaman).<br>' + CR;
const GOB = 'Na tela: Krenko (RVR 114, arte Karl Kopinski) · ficha Goblin (FRC T9, arte Paolo Parente).<br>' + CR;
// medidor: Salt Score do Krenko no EDHREC (1,50, json.edhrec.com, 28/11/2026) ÷ 4 (putômetro, manaburn/PERFIL.md)
const PUT = { title: 'PUTÔMETRO', value: '38%', fill: 0.38, calc: ['Salt EDHREC 1,50', '÷ 4 = 0,38', 'Krenko · 28/11'],
              levels: [['DE BOA', '#6FB487'], ['PUTO', '#F4B414'], ['BANE!', '#FF5A4E']] };
const CRED_AB = 'Partida original: @magic_dequinta. Cartas © Wizards of the Coast. Conteúdo de fã não oficial.';
// linhas medidas no PNG do Scryfall (krenko rvr/114 PT; grevas lcc/114 PT; 745x1040), 28/11/2026
const HL_X = [[0.07, 0.676, 0.86, 0.066]];      // «sendo X o número de / Goblins que você controla.»
const HL_KRE = [[0.07, 0.642, 0.86, 0.10]];     // texto inteiro da habilidade
const HL_MANTO = [[0.07, 0.633, 0.86, 0.028]];  // «A criatura equipada tem ímpeto e manto.»
const TXT_K = [0.05, 0.62, 0.90, 0.16], TXT_G = [0.05, 0.61, 0.90, 0.12];
const EP = {
  id: 'ep23_react_dequinta',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/krenko.png', cred: KRE },
  abertura: { img: 'cards/krenko.png', ate: 0.4, hl: HL_KRE, selo: { txt: 'TURNO 1', x: 0.08, y: 0.12, rot: -6, size: 64 } },
  legenda_paginas: 58,
  prova: { w: 690, top: 300, segs: [
    { fala: 1, de: 0, img: 'cards/krenko.png', hl: HL_X, zoom: { de: 0.3, alvo: TXT_K, s: 1.45 }, faixa: 'X = GOBLINS QUE VOCÊ CONTROLA' },
    { fala: 3, de: 0, img: 'cards/t04_dobra.png', tipo: 'tela' },
    { fala: 5, de: 0, img: 'cards/grevas.png', hl: HL_MANTO, zoom: { de: 0.3, alvo: TXT_G, s: 1.45 }, faixa: 'MANTO: NINGUÉM MIRA' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 1 B gancho (abertura → TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 2 M lê a carta (prova Krenko)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],         // 3 B seis manas (TV: conta)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 4 M dobra (prova: tela)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],   // 5 B matar antes (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 6 M manto (prova Grevas)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 7 B A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 8 M próxima correção
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'desconfiado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 1, canal: 'TURNO 1', img: 'cards/krenko.png', cred: KRE, meter: null, table: null },
    { de: 2, ch: 6, canal: 'A CONTA', img: 'cards/t03_mana.png', meio: { at: 0.5, img: 'cards/t03_mana_b.png' }, cred: CONTA, meter: null, table: null },
    { de: 6, ch: 23, canal: 'E VOCÊ?', img: 'cards/t07_ab.png', meio: { at: 0.5, img: 'cards/t07_ab_b.png' }, cred: CRED_AB, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '06:01',
    meter: PUT, table: null,
    news: [
      'PLANTÃO: chefe da turba chega cedo e encontra a turba vazia',
      'Seis manas no turno um rendem um goblin; contador pede revisão',
      'Pétala de Lótus some depois de usada, confirma testemunha',
      'Botas com manto: oponentes procuram o alvo e não acham',
      'Goblins prometem dobrar a cada turno; mesa estuda limpar tudo',
      'Plantão anterior: fada desvira a amiga no turno quatro',
    ],
  },
};
