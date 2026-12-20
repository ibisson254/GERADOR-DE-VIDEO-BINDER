// MB-EP37 · Qual é a sua cor? Isso explica muita coisa! (20/12/2026). Roteiro do fundador (v1, 20/12/2026), SHOWRUNNER §4.3.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio (Oracle no Scryfall, 20/12/2026). Índices de fala a partir de 0.
// Formato de 05/12/2026 (fundador): carta real grande + caixa cinza de informação acima; sem painéis, sem retângulos amarelos.
// 13 falas e o Burn fecha (DECISOES 20/12/2026); o motor aceita uma fala a mais do Burn desde este episódio.
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const ELE = 'Elesh Norn, Grand Cenobite (New Phyrexia, 2011), nº 9. Arte: Igor Kieryluk.';
const JIN = 'Jin-Gitaxias, Core Augur (New Phyrexia, 2011), nº 37. Arte: Eric Deschamps.';
const GRI = 'Griselbrand (Avacyn Restored, 2012), nº 106. Arte: Igor Kieryluk.';
const BAL = 'Ball Lightning (Magic 2010, 2009), nº 125. Arte: Trevor Claxton.';
const GHA = 'Ghalta, Primal Hunger (Rivals of Ixalan, 2018), nº 130. Arte: Chase Stone.';
const OR = 'Oracle: Scryfall, 20/12/2026.';
const C_ELE = 'Na TV: ' + ELE + ' ' + OR + '<br>' + CR;
const C_JIN = 'Na TV: ' + JIN + ' ' + OR + '<br>' + CR;
const C_GRI = 'Na TV: ' + GRI + ' ' + OR + '<br>' + CR;
const C_BAL = 'Na TV: ' + BAL + ' ' + OR + '<br>' + CR;
const C_GHA = 'Na TV: ' + GHA + ' ' + OR + '<br>' + CR;
const C_TODAS = 'Na TV: ' + ELE + ' ' + JIN + ' ' + GRI + ' ' + BAL + ' ' + GHA + '<br>' + CR;
const TXT = [0.06, 0.60, 0.88, 0.30];
// putômetro: Salt Score do EDHREC ÷ 4 (a votação vai de 0 a 4); json.edhrec.com, 20/12/2026. O mais alto dos cinco é o azul.
const SAL = { title: 'PUTÔMETRO', value: '63%', fill: 0.63, calc: ['Jin-Gitaxias: Salt 2,50', '2,50 ÷ 4 = 63%', 'EDHREC · 20/12/2026'],
              levels: [['DE BOA', '#6FB487'], ['CHATO', '#F4B414'], ['BANE!', '#FF5A4E']] };
const EP = {
  id: 'ep37_qual_sua_cor',
  bug: 'TV SAL',
  poster: 'dragao',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/elesh.png', cred: C_ELE },
  abertura: { img: 'cards/cinco.png', ate: 0.38, selo: { txt: '5 CORES · 5 CHATOS', x: 0.08, y: 0.07, rot: -4, size: 52 } },
  legenda_paginas: 58,
  prova: { w: 580, top: 548, infoTop: 336, infoSize: 44, segs: [
    { fala: 1, de: 0, img: 'cards/elesh.png', info: 'Elesh Norn: as <b>outras</b> criaturas de quem a controla ganham +2/+2.' },
    { fala: 1, de: 0.5, img: 'cards/elesh.png', info: 'As dos oponentes ganham −2/−2. Só morre quem tem resistência 2 ou menos.', zoom: { de: 0.5, alvo: TXT, s: 1.3 } },
    { fala: 3, de: 0, img: 'cards/jin.png', info: 'No início da etapa final de quem a controla: compra <b>sete</b> cartas.' },
    { fala: 3, de: 0.5, img: 'cards/jin.png', info: 'Mão máxima de cada oponente: 7&nbsp;−&nbsp;7&nbsp;=&nbsp;<b>0</b>. No fim do turno dele, ele descarta o que sobrou.', zoom: { de: 0.5, alvo: TXT, s: 1.3 } },
    { fala: 5, de: 0, img: 'cards/gris.png', info: 'Pagar 7 de vida: comprar sete cartas.' },
    { fala: 5, de: 0.45, img: 'cards/gris.png', info: 'Voar e <b>vínculo com a vida</b>: 7 de dano causado = 7 de vida ganha.', zoom: { de: 0.45, alvo: TXT, s: 1.3 } },
    { fala: 7, de: 0, img: 'cards/ball.png', info: 'Ball Lightning: 6/1 com atropelar e ímpeto. Ataca no turno em que entra.' },
    { fala: 7, de: 0.45, img: 'cards/ball.png', info: 'No início da etapa final, é <b>sacrificado</b>. Uma rodada e acabou.', zoom: { de: 0.45, alvo: TXT, s: 1.3 } },
    { fala: 9, de: 0, img: 'cards/ghalta.png', info: 'Ghalta: 12/12 com atropelar. Custo cheio: 12 manas.' },
    { fala: 9, de: 0.45, img: 'cards/ghalta.png', info: 'Custa {X} a menos: X = poder total das <b>suas</b> criaturas. Nunca sai por menos de duas manas verdes.', zoom: { de: 0.45, alvo: TXT, s: 1.3 } },
  ] },
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 0 B gancho: cinco cores (abertura → TV, branco)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 1 M lê a carta: +2/+2 e −2/−2 (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],         // 2 B azul: dez manas (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M mão máxima zero (prova)
    ['arms_up', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 4 B preto: vai se matar (TV)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 5 M parcela (prova)
    ['arms_up', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],          // 6 B vermelho: meu povo (TV)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 7 M sacrifica (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],      // 8 B verde: doze manas (TV)
    ['rest', 'finger', 'other', 'x', 'up', 'x', 'tv'],               // 9 M bicho maior (prova)
    ['point_cam', 'rest', 'cam', 'other', 'normal', 'flat', 'tv'],   // 10 B qual é a sua? (TV: as cinco)
    ['rest', 'finger', 'other', 'cam', 'normal', 'up', 'cuM'],       // 11 M qual amigo? (rosto)
    ['point_cam', 'remote', 'cam', 'cam', 'angry', 'up', 'tv'],      // 12 B manda pra ele, azul (TV) · fecho do Burn
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'indignado', 'admirado', 'indignado', 'admirado', 'indignado', 'admirado',
           'indignado', 'admirado', 'desconfiado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 1, canal: 'BRANCO', img: 'cards/elesh.png', cred: C_ELE, meter: null, table: null },
    { de: 2, ch: 2, canal: 'AZUL', img: 'cards/jin.png', meio: { at: 0.55, img: 'cards/jin_arte.png' }, cred: C_JIN, meter: null, table: null },
    { de: 4, ch: 3, canal: 'PRETO', img: 'cards/gris.png', meio: { at: 0.55, img: 'cards/gris_arte.png' }, cred: C_GRI, meter: null, table: null },
    { de: 6, ch: 4, canal: 'VERMELHO', img: 'cards/ball.png', meio: { at: 0.55, img: 'cards/ball_arte.png' }, cred: C_BAL, meter: null, table: null },
    { de: 8, ch: 5, canal: 'VERDE', img: 'cards/ghalta.png', meio: { at: 0.55, img: 'cards/ghalta_arte.png' }, cred: C_GHA, meter: null, table: null },
    { de: 10, ch: 45, canal: 'E VOCÊ?', img: 'cards/cinco.png', cred: C_TODAS, meter: null, table: null },
    { de: 12, ch: 2, canal: 'AZUL!', img: 'cards/cinco_azul.png', cred: C_TODAS, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '07:10',
    meter: SAL, table: null,
    news: [
      'PLANTÃO: jogador de branco exige respeito às regras e depois muda as regras',
      'Mão de sete cartas some no fim do turno; azul nega envolvimento',
      'Demônio compra sete, ataca e devolve a vida em suaves prestações',
      'Bola de raio entra, bate seis e some antes do jantar',
      'Dinossauro de doze manas chega com desconto para quem já tem bicho',
      'Grupo de Commander discute qual cor é a mais chata; ninguém sai vivo',
      'Plantão anterior: deck muda de bracket sem trocar uma carta',
    ],
  },
};
