// MB-EP44 · A carta que manda comer a ficha (23/12/2026). Roteiro do fundador, falas sem alterações; SHOWRUNNER §4.3.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Padrão do Sofá: carta grande com aura (EP.prova, medidas do MB-EP40); telas cheias nos cartazes, como no MB-EP43 (data-entra, data-some, data-risca).
// Instantes: em(fala, 'palavra') usa DATA.m quando há vozes com tempos por palavra; na prévia, a posição da palavra no texto. sons_bengala.py usa a mesma conta.
const EP = (() => {
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_C = cr("Feldon's Candy Cane", 'Holiday 2026', 1, 'Chuck Lukacs');
const C_F = cr('ficha de Comida', 'Wilds of Eldraine, 2023', 11, 'Gaboleps');
const FOTO = 'Foto: «Candy», Michael Pedersen, CC BY 2.0, editada. ' + CR;
const C_D = 'Na TV: ficha de Comida (Wilds of Eldraine, 2023), nº 11. Arte: Gaboleps.<br>' + FOTO;
const C_X = 'Exemplo na tela: Feldon of the Third Path (Commander 2014), nº 35. Arte: Chase Stone.<br>' + CR;
const C_T = 'Ficha: WOE 11, Gaboleps. Exemplo: Feldon of the Third Path, C14 35, Chase Stone.<br>' + FOTO;
const $ = id => document.getElementById(id);
$('cartazes').style.zIndex = 2; $('sub').style.zIndex = 3; $('cred').style.zIndex = 5; $('sub').style.textWrap = 'balance';
new MutationObserver(() => { if ($('bug').style.zIndex !== '5') $('bug').style.zIndex = 5; }).observe($('bug'), { attributes: true }); $('bug').style.zIndex = 5;
const L_ = DATA.lines, VERM = '#FF5A4E', VERDE = '#62D87E', FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
const em = (k, w) => { const c = k + ':' + w; if (DATA.m && DATA.m[c] != null) return DATA.m[c];
  const s = L_[k].text.replace(/\*/g, ''), i = s.indexOf(w); if (i < 0) throw Error('palavra em falta: ' + c); return L_[k].start + L_[k].dur * i / s.length; };
const fr = (k, t) => Number(((t - L_[k].start) / L_[k].dur).toFixed(5));
// ---------- peças ----------
const vis = (k, a, b, h) => `<div ${a == null ? '' : `data-risca="${fr(k, a)},0.00001"`} ${b == null ? '' : `data-some="${fr(k, b)}"`} style="position:absolute;left:0;top:0;width:1080px;height:1920px">${h}</div>`;
const anim = (k, t, s, fn) => { const n = Math.round(s * 30); return [...Array(n)].map((_, j) => vis(k, t + j / 30 - .004, t + (j + 1) / 30 - .004, fn((j + 1) / n))).join(''); };
const pop = (k, t, css, h) => `<div data-entra="${fr(k, t)}" style="position:absolute;${css}">${h}</div>`;
const cx = 'color:#fff;text-align:center;text-shadow:0 3px 0 rgba(0,0,0,.55);background:rgba(58,58,62,.92);box-sizing:border-box;white-space:nowrap;' + FT;
const tit = (h, size = 74, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:314px;height:116px;font-size:${size}px;line-height:110px;${cx}color:${cor}">${h}</div>`;
const FUNDO = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 48%,#1B2736 0%,#070C12 78%)"></div>`;
// aproximação ao texto oficial: a própria carta a 1000 px de largura numa janela (nada redesenhado)
const lupa = (img, y = 560, w = 1000, x = 40) => FUNDO + `<div style="position:absolute;left:40px;top:470px;width:1000px;height:830px;overflow:hidden;border-radius:30px;box-shadow:0 0 70px rgba(255,120,80,.35)"><img src="cards/${img}.png" style="position:absolute;left:${x - 40}px;top:${-y}px;width:${w}px"></div>`;
const capa = (x, y, w, extra = '') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .06}px;background:linear-gradient(150deg,#2E8C8A,#134846);border:${Math.max(3, w * .035)}px solid #0B1A1C;box-sizing:border-box;box-shadow:0 6px 14px rgba(0,0,0,.45);${extra}"><img src="logo/logo_mark.png" style="position:absolute;left:30%;top:36%;width:40%"></div>`;
const carta = (img, x, y, w, extra = '') => `<img src="cards/${img}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1040 / 744}px;border-radius:${w * .045}px;${extra}">`;
const ease_ = q => 1 - Math.pow(1 - q, 3);
// ---------- fala 0: vinte cartas saem juntas do cemitério, uma Comida ----------
const lapide = (x, y, w, h, t = '') => `<g transform="translate(${x} ${y})"><path d="M0 ${h}V${w / 2}A${w / 2} ${w / 2} 0 0 1 ${w} ${w / 2}V${h}Z" fill="#5C6577" stroke="#0A0D16" stroke-width="9"/><path d="M${w * .16} ${h}V${w / 2}A${w * .34} ${w * .34} 0 0 1 ${w * .5} ${w * .16}" fill="none" stroke="#8791A5" stroke-width="7" opacity=".6"/>${t}</g>`;
const CEMIT = `<svg width="1080" height="1920" style="position:absolute;left:0;top:0"><defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0C0E22"/><stop offset=".7" stop-color="#34285A"/><stop offset="1" stop-color="#1A1430"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#ceu)"/>
  <circle cx="850" cy="610" r="135" fill="#F3E7B8"/><circle cx="800" cy="575" r="24" fill="#DCCB90"/><circle cx="890" cy="660" r="34" fill="#DCCB90"/>
  <path d="M0 1240Q280 1150 560 1220T1080 1190V1920H0Z" fill="#17212A"/>${lapide(60, 1010, 190, 260)}${lapide(830, 1000, 190, 260)}${lapide(300, 1080, 130, 170)}${lapide(660, 1080, 130, 170)}
  <path d="M0 1330Q300 1250 540 1290T1080 1280V1920H0Z" fill="#0E161D"/><ellipse cx="540" cy="1330" rx="330" ry="52" fill="#020305"/><path d="M190 1335Q540 1440 890 1335L920 1370Q540 1490 160 1370Z" fill="#3A2A20"/></svg>`;
const POS = [...Array(20)].map((_, j) => { const c = j % 5, r = Math.floor(j / 5); return [540 + (c - 2) * 176 - 66, 462 + r * 200 + Math.abs(c - 2) * 10, (c - 2) * 4]; });
const vinte = (q, op = 1) => POS.map(([x, y, g]) => { const e = ease_(q); return capa(474 + (x - 474) * e, 1290 + (y - 1290) * e, 132 * (.45 + .55 * e), `transform:rotate(${g * e}deg);opacity:${op};`); }).join('');
const T0 = L_[0].start + L_[0].dur * .2, TC = em(0, 'cria'), TE = em(0, 'E depois');
const ABRE = '<style>#sub{transform:translateY(96px)}</style>' + vis(0, null, T0, tit('VINTE CARTAS. UMA COMIDA.', 66))
  + vis(0, T0, TE, CEMIT + tit('VINTE CARTAS.', 92)) + anim(0, T0, .5, q => vinte(q)) + vis(0, T0 + .5, TC, vinte(1))
  + vis(0, TC, TE, vinte(1, .22) + tit('UMA COMIDA.', 92)) + `<div data-some="${fr(0, TE)}">${pop(0, TC, 'left:290px;top:520px;width:500px;height:699px', carta('food', 0, 0, 500, 'box-shadow:0 0 90px rgba(255,244,214,.55);'))}</div>`;
// ---------- fala 1: primeira habilidade ----------
const T1a = em(1, 'Uma ou'), T1b = em(1, 'no mesmo'), T1c = em(1, 'uma única');
const F1 = vis(1, null, T1a, tit('LÊ A CARTA')) + vis(1, T1a, T1c, lupa('cane_h1')) + vis(1, T1a, T1b, tit('UMA OU MAIS CARTAS')) + vis(1, T1b, T1c, tit('NO MESMO EVENTO')) + vis(1, T1c, null, tit('1 FICHA DE COMIDA'));
// ---------- fala 3: selo Acorn e legalidade ----------
const T3a = em(3, 'com selo'), T3b = em(3, 'Não é'), T3c = em(3, 'nem Comm');
const F3 = vis(3, null, T3a, tit('PROMO HOLIDAY 2026')) + vis(3, T3a, T3b, lupa('cane', 1546, 1700, -308) + tit('SELO ACORN')) + vis(3, T3b, T3c, tit('FORMATO OFICIAL: NÃO', 74, VERM)) + vis(3, T3c, null, tit('COMMANDER: NÃO', 74, VERM));
// ---------- fala 5: mesa ----------
const meia = (j, t, a, b, cor) => pop(5, t, `left:${34 + j * 512}px;width:500px;top:314px;height:180px;padding-top:18px;${cx}`, `<div style="font-size:44px;line-height:56px">${a}</div><div style="font-size:58px;line-height:76px;color:${cor}">${b}</div>`);
const F5 = meia(0, L_[5].start, 'JOGO OFICIAL', 'NÃO', VERM) + meia(1, em(5, 'Na mesa'), 'MESA CASUAL', 'SE TOPAREM', VERDE);
// ---------- fala 7: comer, exilar, jogar ----------
const T7a = em(7, 'uma Comida'), T7b = em(7, 'comendo-a'), T7c = em(7, 'exila'), T7d = em(7, 'e pode');
const rot = (x, w, y, t) => `<div style="position:absolute;left:${x}px;width:${w}px;top:${y}px;text-align:center;color:#fff;font-size:46px;line-height:1.2;${FT}">${t}</div>`;
const DOIS = FUNDO + carta('food', 34, 540, 498) + rot(34, 498, 466, 'FICHA DE COMIDA') + rot(548, 498, 466, 'DOCE DE VERDADE');
// dentadas: círculos retirados do canto da foto do doce, nunca da carta
const DENTES = [[92, 6, 24], [70, 0, 17], [100, 26, 18], [76, 20, 20], [52, 6, 17], [96, 46, 19], [58, 26, 19], [80, 44, 19]];
const doce = n => carta('doce', 548, 540, 498, n ? `-webkit-mask-image:${DENTES.slice(0, n).map(([x, y, r]) => `radial-gradient(circle at ${x}% ${y}%,transparent ${r * 4.6}px,#000 ${r * 4.6 + 1}px)`).join(',')};-webkit-mask-composite:source-in;mask-composite:intersect;` : '');
const PX = 70, EX = 560, PY = 560, PW = 440;
const PILHA = FUNDO + rot(PX, PW, 478, 'GRIMÓRIO') + rot(EX, PW, 478, 'EXÍLIO · EXEMPLO') + `<div style="position:absolute;left:${EX}px;top:${PY}px;width:${PW}px;height:${PW * 1.398}px;border:7px dashed #8D97A6;border-radius:24px;box-sizing:border-box"></div>` + [5, 4, 3, 2, 1].map(j => capa(PX + j * 5, PY + j * 7, PW - 10)).join('');
const voa = q => { const e = q < .5 ? 2 * q * q : 1 - Math.pow(-2 * q + 2, 2) / 2, x = PX + (EX - PX) * e, s = Math.abs(1 - 2 * e); return e < .5 ? capa(x, PY, PW, `transform:scaleX(${s.toFixed(3)});`) : carta('feldon', x, PY, PW, `transform:scaleX(${s.toFixed(3)});`); };
const F7 = vis(7, null, T7a, lupa('cane_h2') + tit('SEGUNDA HABILIDADE')) + vis(7, T7a, T7c, DOIS) + vis(7, T7a, T7b, tit('SACRIFICA UMA COMIDA')) + vis(7, T7a, T7b, doce(0)) + vis(7, T7b, T7b + .22, doce(3)) + vis(7, T7b + .22, T7b + .44, doce(6)) + vis(7, T7b + .44, T7c, doce(8)) + vis(7, T7b, T7c, tit('COMENDO-A'))
  + vis(7, T7c, null, PILHA) + vis(7, T7c, T7d, tit('EXILA O TOPO')) + vis(7, T7c, T7c + .2, capa(PX, PY, PW)) + anim(7, T7c + .2, .5, voa) + vis(7, T7c + .7, null, carta('feldon', EX, PY, PW, 'box-shadow:0 0 70px rgba(255,120,80,.6);')) + vis(7, T7d, null, tit('PODE JOGAR NESTE TURNO', 70, VERDE));
// ---------- fala 9: exilou, não comprou ----------
const T9a = em(9, 'Exilou'), T9b = em(9, 'e só');
const F9 = vis(9, null, T9a, tit('COMPROU? NÃO.', 74, VERM)) + vis(9, T9a, T9b, tit('EXILOU')) + vis(9, T9b, null, tit('SÓ NAQUELE TURNO'));
// ---------- fala 11: sem comer ----------
const T11a = em(11, 'não dispara'), T11b = em(11, 'O texto');
const F11 = vis(11, null, T11a, tit('SACRIFICOU SEM COMER', 70)) + vis(11, T11a, T11b, tit('NÃO DISPARA', 74, VERM)) + vis(11, T11b, null, lupa('cane_h2b') + tit('«BY EATING IT» = COMENDO-A', 60));
// ---------- fala 12: A/B ----------
const T12a = em(12, 'A:'), T12b = em(12, 'B:');
const F12 = pop(12, T12a, `left:34px;width:500px;top:314px;height:116px;font-size:41px;line-height:112px;${cx}`, 'A · FICHA') + pop(12, T12b, `left:546px;width:500px;top:314px;height:116px;font-size:41px;line-height:112px;${cx}`, 'B · DOCE DE VERDADE');
const seg = (f, t, img, aura) => ({ fala: f, "de": t == null ? 0 : fr(f, t), img: `cards/${img}.png`, aura });
return {
  id: 'ep44_come_a_ficha',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/cane.png', cred: C_C },
  abertura: { img: 'cards/cane_h1.png', ate: 0.2, w: 680, top: 444, fundoTop: 0 },
  legenda_paginas: 58,
  legenda_em: {
    0: [[0, '*Vinte cartas* saem juntas do cemitério…'], [em(0, 'e essa'), 'e essa bengala cria *UMA* comida!'], [TE, 'E depois manda você *comer*!']],
    1: [[0, 'Lê a carta.'], [T1a, '*Uma ou mais* cartas saindo do seu cemitério'], [T1b, 'no mesmo evento criam *uma única* ficha de Comida.']],
    3: [[0, 'E calma: isso é uma promo Holiday com *selo Acorn*.'], [T3b, 'Não é legal em *nenhum formato oficial*, nem Commander.']],
    7: [[0, 'Quando você sacrifica uma Comida *comendo-a*,'], [T7c, 'exila o topo do seu grimório'], [T7d, 'e *pode jogar* aquela carta neste turno.']],
    9: [[0, 'Não comprou. *Exilou*.'], [em(9, 'A carta'), 'A carta fica no exílio e só pode ser jogada *naquele turno*.']],
    12: [[0, 'Na sua mesa, isso seria'], [T12a, '*A*: uma ficha de Comida…'], [em(12, 'ou B'), 'ou *B*: doce de verdade?']],
    11: [[0, 'A segunda habilidade *não dispara*.'], [T11b, 'O texto exige que você sacrifique a ficha *comendo-a*.']],
  },
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    seg(1, null, 'cane_h1', 'bengala'), seg(1, T1c, 'food', 'incolor'),
    seg(3, null, 'cane', 'bengala'),
    seg(7, null, 'cane_h2', 'bengala'),
    seg(9, null, 'feldon', 'vermelho'),
    seg(11, null, 'food', 'incolor'),
  ] },
  cartazes: [
    { "de": 0, ate: 0, html: ABRE }, { "de": 1, ate: 1, html: F1 }, { "de": 3, ate: 3, html: F3 }, { "de": 5, ate: 5, html: F5 },
    { "de": 7, ate: 7, html: F7 }, { "de": 9, ate: 9, html: F9 }, { "de": 11, ate: 11, html: F11 }, { "de": 12, ate: 12, html: F12 },
  ],
  cams: {
    mana: { s: 1.5, cx: 330, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 },
    encolhe: { s: 1.7, cx: 485, cy: 650, tx: 540, ty: 985 },
    perto: { s: 2.05, cx: 440, cy: 645, tx: 540, ty: 985 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 0 B gancho (carta → cemitério → TV)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 1 M lê a carta (prova)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],      // 2 B racionamento
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 3 M selo Acorn (prova)
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'encolhe'],     // 4 B pra mesa
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'mana'],        // 5 M casual
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],          // 6 B decorar (TV: a ficha)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 7 M segunda habilidade (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],         // 8 B comprei
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 9 M exilou (prova)
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'encolhe'],     // 10 B sem comer
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 11 M não dispara (prova)
    ['point_tv', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],         // 12 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],        // 13 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'neutro', 'indignado', 'neutro', 'desconfiado', 'desconfiado', 'neutro', 'neutro', 'admirado', 'neutro', 'desconfiado', 'neutro', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 44, canal: 'COMA A FICHA', img: 'cards/cane_h2.png', cred: C_C, meter: null, table: null },
    { "de": 1, ch: 44, canal: 'LÊ A CARTA', img: 'cards/cane.png', cred: C_C + ' Ficha: WOE 11, Gaboleps.', meter: null, table: null },
    { "de": 3, ch: 44, canal: 'ACORN', img: 'cards/cane.png', cred: C_C, meter: null, table: null },
    { de: 6, ch: 11, canal: 'COMIDA', img: 'cards/food.png', cred: C_F, meter: null, table: null },
    { "de": 7, ch: 44, canal: 'COME E EXILA', img: 'cards/cane.png', cred: C_T, meter: null, table: null },
    { "de": 9, ch: 44, canal: 'EXÍLIO', img: 'cards/feldon.png', cred: C_X, meter: null, table: null },
    { "de": 11, ch: 11, canal: 'SEM COMER', img: 'cards/food.png', cred: C_F, meter: null, table: null },
    { de: 12, ch: 44, canal: 'A OU B?', img: 'cards/tv_a.png', meio: { at: fr(12, T12b), img: 'cards/tv_b.png' }, cred: C_D, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '20:01', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Vinte saem do cemitério e pedem uma sobremesa só',
      'Ficha some da mesa; suspeito tem hálito de menta',
      'Jogador declara fome na fase principal',
      'Mesa casual vota: pode bengala, não pode migalha',
      'Nutricionista libera uma ficha por turno',
    ],
  },
};
})();
