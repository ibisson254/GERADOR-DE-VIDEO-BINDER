// MB-EP40 · Seu amigo pelo comandante dele (22/12/2026). Roteiro do fundador, falas sem alterações; SHOWRUNNER §4.3.
// Episódio 2 do horóscopo de Magic (o 1.º é o MB-EP39): mesma estrutura, com a carta real de cada comandante no plano de prova.
// Cartas na primeira impressão em papel (preferência do fundador, 20/12/2026). Aura = as cores da própria carta (kit/vitrine, multicolor).
// Índices de fala a partir de 0. O Mana abre ("comeca": "M") e a 13.ª fala cai sobre o fecho do scanner ("fala_fecho").
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_Y = cr("Y'shtola, Night's Blessed", 'Final Fantasy Commander, 2025', 7, 'Magali Villeneuve').replace('© W', '© Square Enix · © W');
const C_E = cr('Edgar Markov', 'Commander 2017', 36, 'Volkan Baǵa'), C_D = cr('The Ur-Dragon', 'Commander 2017', 48, 'Jaime Jones');
const C_A = cr("Atraxa, Praetors' Voice", 'Commander 2016', 28, 'Victor Adame Minguez');
const C_S = 'Símbolos de mana: terrenos básicos de Foundations (2024). Arte: Rebecca Guay.<br>' + CR;
const C_4 = 'Artes: M. Villeneuve, V. Baǵa, J. Jones, V. A. Minguez.<br>© Square Enix · ' + CR;
const CX = [0.10, 0.12, 0.80, 0.42];   // aproximação à arte e ao nome
const S5 = ['branco', 'azul', 'preto', 'vermelho', 'verde'];
const CAIXA = 'position:absolute;left:34px;right:34px;background:rgba(58,58,62,.88);text-align:center;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.55);font-family:Geist,Arial,sans-serif;font-weight:700;';
const tipo = (n, x) => `<span style="display:block;font-size:84px;line-height:1.02;letter-spacing:1px">${n}</span><span style="display:block;font-size:42px;font-weight:500;line-height:1.15;margin-top:4px">${x}</span>`;
const seg = (f, s, n, x, at) => [
  { fala: f, de: 0, img: `cards/${s}.png`, info: tipo(n, x), aura: s },
  { fala: f, de: at, img: `cards/${s}.png`, info: tipo(n, x), aura: s, zoom: { de: at, alvo: CX, s: 1.08 } }];
const EP = {
  id: 'ep40_seu_amigo_comandante',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/tv_quatro.png', cred: C_4 },
  legenda_paginas: 58,
  cartazes: [
    { de: 0, ate: 0, html: `<div style="${CAIXA}top:330px;padding:20px 20px 26px"><div style="font-size:78px;line-height:1.04">Seu amigo<br>pelo comandante dele</div>
      <div style="display:flex;justify-content:center;gap:26px;margin-top:20px">${S5.map((s, k) => `<img data-pulsa="${k},5" src="cards/simb_${s}.png" style="width:112px;height:112px">`).join('')}</div></div>` },
    { de: 10, ate: 10, html: `<div style="${CAIXA}top:330px;padding:22px 20px 24px"><div style="font-size:62px;line-height:1.1">Acertou o seu amigo?</div></div>
      <div data-entra="0.36" style="${CAIXA}top:462px;right:553px;padding:20px 10px;font-size:52px">A · Acertou</div>
      <div data-entra="0.66" style="${CAIXA}top:462px;left:553px;padding:20px 10px;font-size:52px">B · Errou feio</div>` },
  ],
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 540, top: 554, infoTop: 336, infoSize: 44, segs: [
    ...seg(2, 'yshtola', "Y'SHTOLA", 'o que some e volta', 0.55),
    ...seg(4, 'edgar', 'EDGAR MARKOV', 'o da família inteira', 0.5),
    ...seg(6, 'urdragon', 'THE UR-DRAGON', 'o do maior plano', 0.5),
    ...seg(8, 'atraxa', 'ATRAXA', 'o que faz tudo', 0.5),
  ] },
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cartaz: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 } },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],      // 0 M gancho para a câmera (título, sem carta)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 1 B horóscopo de novo
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 2 M Y'shtola (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 3 B manual (TV: a carta)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 4 M Edgar (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],         // 5 B aparecem doze
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 6 M Ur-Dragon (prova)
    ['arms_up', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],        // 7 B churrasco (TV: a carta)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 8 M Atraxa (prova)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 9 B três empregos
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],      // 10 M A/B
    ['point_cam', 'rest', 'cam', 'cam', 'angry', 'up', 'tv'],         // 11 B marca ele (TV: os quatro) → TV desliga
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'neutro', 'neutro', 'admirado', 'neutro', 'neutro', 'neutro', 'desconfiado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 45, canal: 'HORÓSCOPO', img: 'cards/tv_vazia.png', cred: C_S, table: null },
    { de: 2, ch: 1, canal: "Y'SHTOLA", lado: 0, img: 'cards/tv_yshtola.png', cred: C_Y, table: null },
    { de: 4, ch: 2, canal: 'EDGAR', lado: 1, img: 'cards/tv_edgar.png', cred: C_E, table: null },
    { de: 6, ch: 3, canal: 'UR-DRAGON', lado: 2, img: 'cards/tv_urdragon.png', cred: C_D, table: null },
    { de: 8, ch: 4, canal: 'ATRAXA', lado: 3, img: 'cards/tv_atraxa.png', cred: C_A, table: null },
    { de: 10, ch: 45, canal: 'E O SEU?', img: 'cards/tv_quatro.png', cred: C_4, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '20:07', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    lado: ['yshtola', 'edgar', 'urdragon', 'atraxa'].map(s => `cards/rosto_${s}.png`),
    news: [
      'Ele melhorou o seu plano sem pedir',
      'Amigo some da mesa e volta com a regra impressa',
      'Defesa dos amigos pede mais um turno',
      'Um convidado confirma; chegam doze',
      'Churrasco de sábado agora tem palco',
      'Ele melhorou o seu plano sem pedir',
      'Defesa dos amigos pede mais um turno',
    ],
  },
};
