// MB-EP39 · Seu namorado pelo deck dele (21/12/2026). Roteiro do fundador (21/12/2026 17:06 Lisboa), refinado; SHOWRUNNER §4.3.
// Pedido do fundador: a imagem oficial da cor sempre que ela é citada → terreno básico real e símbolo de mana oficial.
// v2 (fundador, 21/12/2026 17:36): terrenos de Unhinged (John Avon), com a aura na cor e a flutuação da Vitrine (MB-VIT04).
// Índices de fala a partir de 0. O Mana abre ("comeca": "M") e a 15.ª fala cai sobre o fecho do scanner ("fala_fecho").
// pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, num) => 'Na TV: ' + n + ' (Unhinged, 2004), nº ' + num + '. Arte: John Avon. Símbolo: Foundations (2024).<br>' + CR;
const C_U = cr('Island', 137), C_R = cr('Mountain', 139), C_G = cr('Forest', 140), C_B = cr('Swamp', 138), C_W = cr('Plains', 136);
const C_T = 'Símbolos de mana: terrenos básicos de Foundations (2024), nº 272, 275, 277, 279 e 280. Arte: Rebecca Guay.<br>' + CR;
const CX = [0.10, 0.35, 0.80, 0.30];   // aproximação ao centro da arte
const S5 = ['azul', 'vermelho', 'verde', 'preto', 'branco'];
const CAIXA = 'position:absolute;left:34px;right:34px;background:rgba(58,58,62,.88);text-align:center;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.55);font-family:Geist,Arial,sans-serif;font-weight:700;';
const tipo = (s, c, x) => `<img src="cards/simb_${s}.png" style="height:104px;vertical-align:middle;margin-right:22px"><span style="display:inline-block;vertical-align:middle;text-align:left;line-height:1.08"><span style="font-size:60px">${c}</span><br><span style="font-size:42px;font-weight:500">${x}</span></span>`;
const seg = (f, s, c, x, at) => [
  { fala: f, de: 0, img: `cards/${s}.png`, info: tipo(s, c, x), aura: s },
  { fala: f, de: at, img: `cards/${s}.png`, info: tipo(s, c, x), aura: s, zoom: { de: at, alvo: CX, s: 1.1 } }];
const EP = {
  id: 'ep39_seu_namorado',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/tv_todas.png', cred: C_T },
  legenda_paginas: 58,
  cartazes: [
    { de: 0, ate: 0, html: `<div style="${CAIXA}top:330px;padding:20px 20px 26px"><div style="font-size:70px;line-height:1.06">Seu namorado<br>pelo deck dele</div>
      <div style="display:flex;justify-content:center;gap:26px;margin-top:22px">${S5.map((s, k) => `<img data-pulsa="${k},5" src="cards/simb_${s}.png" style="width:132px;height:132px">`).join('')}</div></div>` },
    { de: 12, ate: 12, html: `<div style="${CAIXA}top:330px;padding:22px 20px 24px"><div style="font-size:62px;line-height:1.1">Acertei o seu?</div></div>
      <div data-entra="0.36" style="${CAIXA}top:462px;right:553px;padding:20px 10px;font-size:52px">A · Acertei</div>
      <div data-entra="0.66" style="${CAIXA}top:462px;left:553px;padding:20px 10px;font-size:52px">B · Errei feio</div>` },
  ],
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 72, fps: 15 }, w: 540, top: 566, infoTop: 350, infoSize: 44, segs: [
    ...seg(2, 'azul', 'AZUL', 'o que nunca decide', 0.55),
    ...seg(4, 'vermelho', 'VERMELHO', 'o apaixonado', 0.5),
    ...seg(6, 'verde', 'VERDE', 'o paciente', 0.5),
    ...seg(8, 'preto', 'PRETO', 'o negociador', 0.5),
    ...seg(10, 'branco', 'BRANCO', 'o certinho', 0.5),
  ] },
  cams: { calend: { s: 1.85, cx: 314, cy: 640, tx: 540, ty: 890 }, cartaz: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 } },
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],      // 0 M gancho para a câmera (título + cinco símbolos)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 1 B horóscopo
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 2 M azul (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 3 B anulou o filme (TV)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 4 M vermelho (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],         // 5 B promoção (é ele)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 6 M verde (prova)
    ['shrug', 'rest', 'left', 'other', 'angry', 'flat', 'calend'],    // 7 B 2019 (calendário velho da parede)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 8 M preto (prova)
    ['arms_up', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],        // 9 B lucro (TV)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 10 M branco (prova)
    ['point_cam', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],    // 11 B confere o seu (câmera)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],      // 12 M A/B
    ['point_cam', 'rest', 'cam', 'cam', 'angry', 'up', 'tv'],         // 13 B marca ele (TV: as cinco) → TV desliga
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'neutro', 'neutro', 'indignado', 'neutro', 'admirado',
           'neutro', 'neutro', 'neutro', 'indignado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 45, canal: 'HORÓSCOPO', img: 'cards/tv_todas.png', cred: C_T, table: null },
    { de: 2, ch: 1, canal: 'AZUL', lado: 0, img: 'cards/tv_azul.png', cred: C_U, table: null },
    { de: 4, ch: 2, canal: 'VERMELHO', lado: 1, img: 'cards/tv_vermelho.png', cred: C_R, table: null },
    { de: 6, ch: 3, canal: 'VERDE', lado: 2, img: 'cards/tv_verde.png', cred: C_G, table: null },
    { de: 8, ch: 4, canal: 'PRETO', lado: 3, img: 'cards/tv_preto.png', cred: C_B, table: null },
    { de: 10, ch: 5, canal: 'BRANCO', lado: 4, img: 'cards/tv_branco.png', cred: C_W, table: null },
    { de: 13, ch: 45, canal: 'E O SEU?', img: 'cards/tv_todas.png', cred: C_T, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '12:06', meter: null, table: null,
    lado: S5.map(s => `cards/simb_${s}.png`),
    news: [
      'Casal discute o filme há três horas; ele ainda tem resposta',
      'Conta de luz vence; coleção cresce',
      'Camiseta de 2019 segue firme no campo de batalha',
      'Amigo recompra a própria carta',
      'Lixo reciclável passa por auditoria em casa',
      'Defesa dos namorados pede mais um turno',
    ],
  },
};
