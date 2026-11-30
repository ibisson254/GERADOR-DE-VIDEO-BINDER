// MB-EP24 · Seis caíram, dois escaparam (30/11/2026). Anúncio de banidas e restritas da Wizards de 30/11/2026, Pioneer e Modern.
// Missão do fundador (30/11/2026, 19:07 UTC): seis banidas (Pioneer 4 + Modern 2), Amalia liberada; Kozilek's Command e Emrakul,
// apontados pela comunidade, continuam legais sob observação. Factos e fontes: ficha.md e fontes.md da pasta do episódio.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const BR = 'Anúncio de banidas e restritas da Wizards (30/11/2026).';
const EMRA = 'Emrakul, the Promised End (Innistrad Remastered, 2025), nº 5. Arte: Jaime Jones.';
const BROOD = 'Basking Broodscale (Modern Horizons 3, 2024), nº 145. Arte: Caio Monteiro.';
const KCMD = "Kozilek's Command (MH3, 2024), nº 11. Arte: Yeong-Hao Han.";
const PLACAR = 'Na tela: ' + BR + ' Cartas: Wildgrowth Walker, Badgermole Cub, Academic Dispute, Monstrous Rage, Basking Broodscale, Malevolent Rumble, Kozilek\'s Command, Emrakul (Scryfall).<br>' + CR;
const PIO = 'Na tela: Monstrous Rage (WOE 142, arte Borja Pindado), Academic Dispute (STX 91, arte Manuel Castañón), Badgermole Cub (TLA 167, arte Nathaniel Himawan).<br>' + CR;
const PIO2 = 'Na tela: ' + BR + '<br>' + CR;
const MOD = 'Na tela: ' + BROOD + ' Metagame: Quiet Speculation (10/11/2026).<br>' + CR;
const APOSTA = 'Na tela: ' + KCMD + ' ' + EMRA + '<br>' + CR;
const PERG = 'Na tela: pergunta do episódio. ' + BR + '<br>' + CR;
// linhas medidas no PNG do Scryfall (744x1040), 30/11/2026
const HL_EMRA = [[0.075, 0.71, 0.85, 0.085]];   // «When you cast this spell, you gain control of target opponent during that player's next turn…»
const HL_BROOD = [[0.075, 0.755, 0.85, 0.125]]; // «Whenever one or more +1/+1 counters are put on Basking Broodscale, you may create a 0/1 … Eldrazi Spawn…»
const TXT = [0.06, 0.62, 0.88, 0.27];
// medidor com dado real (não é putômetro: sem Salt Score para estas cartas): Broodscale Combo = 259 de 1.460 decks em papel,
// outubro de 2026 (Quiet Speculation, David Ernenwein, 10/11/2026). Escala de 0 a 20 %.
const META = { title: 'BROODSCALE', value: '17,7%', fill: 0.885, calc: ['decks em papel', 'outubro de 2026', 'Quiet Speculation'],
               levels: [['20%', '#FF5A4E'], ['10%', '#F4B414'], ['0%', '#6FB487']] };
const EP = {
  id: 'ep24_seis_cairam',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/t00_placar.png', cred: PLACAR },
  abertura: { img: 'cards/emrakul.png', ate: 0.62, hl: HL_EMRA, selo: { txt: '6 BANIDAS · ESTA ESCAPOU', x: 0.05, y: 0.118, rot: -4, size: 30 } },
  legenda_paginas: 58,
  prova: { w: 690, top: 300, segs: [
    { fala: 1, de: 0, img: 'cards/walker.png', faixa: 'WILDGROWTH WALKER · BANIDO' },
    { fala: 1, de: 0.5, img: 'cards/t02_troca.png', tipo: 'tela' },
    { fala: 3, de: 0, img: 'cards/t04_walker.png', tipo: 'tela' },
    { fala: 3, de: 0.55, img: 'cards/amalia.png', faixa: 'AMALIA · LIBERADA' },
    { fala: 5, de: 0, img: 'cards/rage.png', faixa: 'MONSTROUS RAGE · BANIDA' },
    { fala: 5, de: 0.33, img: 'cards/dispute.png', faixa: 'ACADEMIC DISPUTE · BANIDA' },
    { fala: 5, de: 0.66, img: 'cards/cub.png', faixa: 'BADGERMOLE CUB · BANIDO' },
    { fala: 7, de: 0, img: 'cards/t08_ferramentas.png', tipo: 'tela' },
    { fala: 7, de: 0.42, img: 'cards/t08_2027.png', tipo: 'tela' },
    { fala: 9, de: 0, img: 'cards/brood.png', hl: HL_BROOD, zoom: { de: 0.12, alvo: TXT, s: 1.35 }, faixa: 'MARCADOR → SPAWN' },
    { fala: 9, de: 0.34, img: 'cards/t10_loop.png', tipo: 'tela' },
    { fala: 9, de: 0.76, img: 'cards/rumble.png', faixa: 'MALEVOLENT RUMBLE · BANIDO' },
    { fala: 11, de: 0, img: 'cards/t12_painel.png', tipo: 'tela' },
    { fala: 11, de: 0.6, img: 'cards/t12_eldrazi.png', tipo: 'tela' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 1 B gancho (abertura → TV placar)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 2 M Walker/Amalia (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 3 B soltaram a Amalia (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 4 M lê o anúncio (prova)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],   // 5 B bateram no vermelho (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 6 M três cartas (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 7 B no caixão (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 8 M perderam peças (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],         // 9 B o lagarto (TV Modern)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 10 M Broodscale + Blade + Rumble (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 11 B a galera apostou (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 12 M sob observação (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 13 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 14 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'desconfiado', 'indignado', 'admirado',
           'desconfiado', 'admirado', 'indignado', 'admirado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 6, canal: 'SEIS CAÍRAM', img: 'cards/t00_placar.png', cred: PLACAR, meter: null, table: null },
    { de: 1, ch: 30, canal: 'PIONEER', img: 'cards/t02_troca.png', cred: PIO2, meter: null, table: null },
    { de: 6, ch: 4, canal: 'NO CAIXÃO?', img: 'cards/t07_caixao.png', cred: PIO, meter: null, table: null },
    { de: 8, ch: 2, canal: 'MODERN', img: 'cards/t09_modern.png', cred: MOD, meter: null, table: null },
    { de: 10, ch: 13, canal: 'ESCAPARAM', img: 'cards/t11_aposta.png', cred: APOSTA, meter: null, table: null },
    { de: 12, ch: 45, canal: 'E VOCÊ?', img: 'cards/t13_ab.png', meio: { at: 0.5, img: 'cards/t13_ab_b.png' }, cred: PERG, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '06:02',
    meter: META, table: null,
    news: [
      'PLANTÃO: lagarto de duas manas é preso no Modern; Eldrazi gigante sai pela porta da frente',
      'Amalia deixa a cadeia; o parceiro assume a cela',
      'Comando de Kozilek continua solto, mas com tornozeleira',
      'Pioneer promete partidas mais lentas em 2027; Mono-Red pede recurso',
      'Texugo banido de novo: agora no Pioneer',
      'Plantão anterior: fada de 2010 volta ao Modern e mesa não dorme',
    ],
  },
};
