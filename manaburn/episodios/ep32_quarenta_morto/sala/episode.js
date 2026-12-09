// MB-EP32 · 40 de vida. Morto? (09/12/2026). Blightsteel Colossus: infect, 11 de veneno num ataque, 10 bastam (704.5c).
// Na sala (fundador 09/12/2026 16:42: «Não faça o modelo deles. Na sala»). Factos: ficha.md e fontes.md. Índices de fala a partir de 0.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const BS = 'Blightsteel Colossus (Double Masters, 2020), nº 235. Arte: Chris Rahn.';
const C_BS = 'Na TV: ' + BS + ' Partida de exemplo.<br>' + CR;
const C_REG = 'Na tela: ' + BS + ' Oracle e rulings (Scryfall, 09/12/2026); Regras Completas 704.5c.<br>' + CR;
const C_PERG = 'Na tela: pergunta do episódio. ' + BS + '<br>' + CR;
// linhas medidas no PNG do Scryfall (2xm/235, 745x1040), 09/12/2026
const HL_KW = [[0.075, 0.672, 0.68, 0.05]];    // «Trample, infect, indestructible»
const HL_SUB = [[0.075, 0.724, 0.86, 0.137]];  // «If Blightsteel Colossus would be put into a graveyard … library instead.»
const TXT = [0.06, 0.62, 0.88, 0.27];
// medidor: veneno do exemplo (11 marcadores; derrota com 10, 704.5c)
const VEN = { title: 'VENENÔMETRO', value: '11/10', fill: 1.0, calc: ['Blightsteel 11/11', 'infect: 11 veneno', '10 = derrota'],
              levels: [['LIMPO', '#6FB487'], ['ENVENENADO', '#F4B414'], ['PERDEU', '#FF5A4E']] };
const EP = {
  id: 'ep32_quarenta_morto',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/t00_quarenta.png', cred: C_BS },
  abertura: { img: 'cards/blightsteel.png', ate: 0.30, hl: HL_KW, selo: { txt: '40 DE VIDA. MORTO?', x: 0.05, y: 0.118, rot: -4, size: 50 } },
  legenda_paginas: 58,
  prova: { w: 690, top: 300, segs: [
    { fala: 1, de: 0, img: 'cards/blightsteel.png', hl: HL_KW, zoom: { de: 0.12, alvo: TXT, s: 1.35 }, faixa: 'INFECT · O DANO VIRA VENENO' },
    { fala: 3, de: 0, img: 'cards/t03_veneno.png', tipo: 'tela' },
    { fala: 5, de: 0, img: 'cards/blightsteel.png', hl: HL_SUB, zoom: { de: 0.12, alvo: TXT, s: 1.35 }, faixa: 'INDESTRUTÍVEL · VOLTA PRO DECK' },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 0 B gancho (abertura → TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 1 M lê a carta (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],        // 2 B a vida nem conta (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M 11 de veneno (prova)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],   // 4 B mato o colosso (rosto)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 5 M indestrutível (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 6 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],       // 7 M Comenta A ou B
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'admirado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 40, canal: '40 DE VIDA', img: 'cards/t00_quarenta.png', cred: C_BS, meter: null, table: null },
    { de: 6, ch: 11, canal: 'E VOCÊ?', img: 'cards/t06_ab.png', meio: { at: 0.5, img: 'cards/t06_ab_b.png' }, cred: C_PERG, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '16:42',
    meter: VEN, table: null,
    news: [
      'PLANTÃO: jogador com 40 de vida sai da mesa sem perder um ponto',
      'Colosso de 12 manas volta pro deck e ninguém sabe como se livrar',
      'Farmácia da esquina sem estoque de antídoto desde 2011',
      'Mesa de Commander adota contador de veneno ao lado do de vida',
      'Plantão anterior: anjo de platina segura jogador com menos dez',
    ],
  },
};
