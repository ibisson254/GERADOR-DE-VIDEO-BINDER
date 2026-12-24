// MB-ESP08 · O melhor presente de Natal de Magic (24/12/2026). Stocking Tiger, promo Happy Holidays 2013.
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0. Peças vindas do MB-EP44 (cartazes, em(), lupa).
// Instantes: em(fala, 'palavra') usa DATA.m quando há vozes com tempos por palavra; na prévia, a posição da palavra no texto. sons_tigre.py usa a mesma conta.
const EP = (() => {
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const C_T = 'Na TV: Stocking Tiger (Happy Holidays, 2013), nº 13. Arte: Terese Nielsen.<br>Promo de borda prateada: fora dos formatos oficiais. ' + CR;
const C_G = 'Stocking Tiger (Happy Holidays, 2013), nº 13. Arte: Terese Nielsen.<br>Coal Golem (The Dark, 1994), nº 99. Arte: Christopher Rush. ' + CR;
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
const FUNDO = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 48%,#2A2030 0%,#070C12 78%)"></div>`;
const lupa = (img, y, w = 1000, x = 40) => FUNDO + `<div style="position:absolute;left:40px;top:470px;width:1000px;height:830px;overflow:hidden;border-radius:30px;box-shadow:0 0 70px rgba(220,235,245,.35)"><img src="cards/${img}.png" style="position:absolute;left:${x - 40}px;top:${-y}px;width:${w}px"></div>`;
const carta = (img, x, y, w, extra = '') => `<img src="cards/${img}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1040 / 744}px;border-radius:${w * .045}px;${extra}">`;
const ease_ = q => 1 - Math.pow(1 - q, 3), K = '#221C17';
// booster genérico, desenho próprio no traço da sala (as caixas BOOSTER do cenário): 300×440; parte 0 inteiro, 1 topo rasgado, 2 corpo aberto
const dente = (y, s) => [...Array(16)].map((_, i) => `L${10 + (i + .5) * 17.5} ${y + (i % 2 ? 0 : s)}`).join(' ');
const packG = (p = 0) => { const corpo = `<path d="M10 60 ${dente(60, p ? -14 : 0)} L290 60 V425 ${[...Array(16)].map((_, i) => `L${290 - (i + .5) * 17.5} ${425 + (i % 2 ? 0 : 12)}`).join(' ')} L10 425Z" fill="#B3262E" stroke="${K}" stroke-width="8" stroke-linejoin="round"/>
    <path d="M30 70V415" stroke="#E8646A" stroke-width="9" opacity=".7"/><path d="M12 392H288" stroke="#7C151B" stroke-width="5" stroke-dasharray="9 7"/>
    <path d="M150 118l24 49 54 8-39 38 9 54-48-26-48 26 9-54-39-38 54-8Z" fill="#FFD84A" stroke="${K}" stroke-width="7" stroke-linejoin="round"/>
    <text x="150" y="345" text-anchor="middle" font-family="Bangers" font-size="72" letter-spacing="3" fill="#FFF4DA" stroke="${K}" stroke-width="10" paint-order="stroke">BOOSTER</text>`;
  const topo = `<path d="M10 60V14 ${dente(14, -10)} L290 14V60 ${p ? [...Array(16)].map((_, i) => `L${290 - (i + .5) * 17.5} ${60 + (i % 2 ? 0 : -14)}`).join(' ') : ''}Z" fill="#8E1B22" stroke="${K}" stroke-width="8" stroke-linejoin="round"/><path d="M14 38H286" stroke="#E8646A" stroke-width="4" stroke-dasharray="9 7"/>`;
  return p === 1 ? topo : p === 2 ? corpo : corpo + topo; };
const pack = (x, y, w, g = 0, p = 0, extra = '') => `<svg viewBox="-10 -10 320 460" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 460 / 320}px;overflow:visible;transform:rotate(${g}deg);filter:drop-shadow(0 14px 18px rgba(0,0,0,.6));${extra}">${packG(p)}</svg>`;
// a meia que o Burn ganhou: cinzenta, com remendo
const MEIA = `<svg viewBox="0 0 200 190" style="position:absolute;left:24px;top:-28px;width:178px;height:170px;overflow:visible"><path d="M62 12H134V98L176 128Q198 150 172 170Q150 184 116 172L70 146Q56 136 60 112Z" fill="#8D8F92" stroke="${K}" stroke-width="8" stroke-linejoin="round"/><path d="M62 12H134V40H62Z" fill="#6A6C70" stroke="${K}" stroke-width="8"/><path d="M84 96l30 -4 4 28 -30 4Z" fill="#A98B5B" stroke="${K}" stroke-width="5"/><path d="M148 172Q150 146 176 130" fill="none" stroke="${K}" stroke-width="5"/></svg>`;
const verso = (x, y, w, g) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .06}px;background:linear-gradient(150deg,#2E8C8A,#134846);border:${w * .035}px solid #0B1A1C;box-sizing:border-box;box-shadow:0 6px 14px rgba(0,0,0,.45);transform:rotate(${g}deg)"><img src="logo/logo_mark.png" style="position:absolute;left:30%;top:36%;width:40%"></div>`;
// ---------- fala 0: o tigre em cima do booster, desde o quadro 0; depois a meia do Burn ----------
const TB = em(0, 'booster'), TE = em(0, 'E eu'), TM = em(0, 'meia');
const CY = 446, CW = 560, CX = (1080 - CW) / 2;                                  // carta inteira em cima do booster, que sai por baixo
const embaixo = (q, img = 'tiger', dy = 0) => pack(370, 885 + 100 * q + dy, 340, -4) + carta(img, CX, CY + dy, CW, 'box-shadow:0 0 80px rgba(220,235,245,.4);');
const cena0 = (q, z = 1, dy = 0) => FUNDO + `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 900px;transform:scale(${z}) translateY(${dy}px)">${embaixo(q)}</div>` + tit('UM TIGRE COM UM BOOSTER!', 64);
const ABRE = '<style>#sub{transform:translateY(110px)}</style>'
  + vis(0, null, .034, cena0(1, 1.05)) + anim(0, .034, .2, q => cena0(1, 1.05 - .05 * q, 16 * Math.sin(q * 12) * (1 - q))) + vis(0, .23, TB, cena0(1))
  + anim(0, TB, .3, q => cena0(1 + .9 * Math.sin(Math.PI * q) * .5)) + vis(0, TB + .296, TE, cena0(1));
const GANHOU = pop(0, TE, `left:34px;right:34px;top:330px;height:128px;font-size:64px;line-height:122px;padding-left:180px;${cx}`, MEIA + 'GANHEI: MEIA');
// ---------- fala 1: stocking = meia ----------
const T1 = em(1, 'Esse tigre'), T1b = em(1, 'uma meia');
const F1 = vis(1, null, T1, tit('LÊ A CARTA')) + vis(1, T1, T1b, lupa('tiger', 60, 1000, 40) + tit('STOCKING = MEIA DE NATAL', 66)) + vis(1, T1b, null, lupa('tiger', 330, 1560, 0) + tit('É UMA MEIA. COM DENTE.', 68));
// ---------- fala 3: embaixo e lacrado ----------
const T3 = em(3, 'E ele');
const cadeado = '<svg viewBox="0 0 60 70" style="position:static;display:inline-block;width:58px;height:68px;vertical-align:-10px;margin-right:18px"><path d="M14 32V22a16 16 0 0 1 32 0v10" fill="none" stroke="#fff" stroke-width="8"/><rect x="6" y="30" width="48" height="36" rx="6" fill="#FFD84A"/></svg>';
const F3 = '<style>#sub{transform:translateY(80px)}</style>' + vis(3, null, T3, FUNDO + embaixo(1, 'tiger_h1') + tit('EMBAIXO')) + vis(3, T3, null, FUNDO + tit(cadeado + 'LACRADO', 80)) + pop(3, T3, 'left:290px;top:530px;width:500px;height:720px', pack(0, 0, 500, -5));
// ---------- fala 5: atacar não basta ----------
const T5 = em(5, 'Tem que'), F5 = vis(5, null, T5, tit('SÓ ATACAR: NÃO ABRE', 74, VERM)) + vis(5, T5, null, lupa('tiger_h2a', 560) + tit('TEM QUE CAUSAR DANO', 74));
// ---------- fala 6: o golem bloqueia ----------
const T6 = em(6, 'No golem'), T6c = em(6, 'Cadê');
const duelo = (dx, gx = 0) => FUNDO + carta('golem', 556 + gx, 560, 500, `transform:rotate(${gx / 9}deg);`) + carta('tiger', 24 + dx, 560, 500, `transform:rotate(${dx / 14}deg);box-shadow:0 0 60px rgba(220,235,245,.4);`);
const F6 = vis(6, null, T6, duelo(0) + tit('TIGRE ATACA…')) + anim(6, T6, .36, q => duelo(95 * Math.sin(Math.PI * q), q > .4 ? 26 * Math.sin(Math.PI * (q - .4) / .6) : 0) + tit('BLOQUEADO', 80, VERM)) + vis(6, T6 + .356, T6c, duelo(0) + tit('BLOQUEADO', 80, VERM));
// ---------- fala 7: tem de ser jogador ----------
const T7 = em(7, 'Tem que'), F7 = vis(7, null, T7, tit('DANO EM CRIATURA: NÃO', 70, VERM)) + vis(7, T7, null, lupa('tiger_h2b', 560) + tit('«TO A PLAYER» = NUM JOGADOR', 60));
// ---------- fala 8: a condição ----------
const F8 = pop(8, em(8, 'eu preciso'), `left:34px;right:34px;top:314px;height:116px;font-size:58px;line-height:110px;${cx}`, 'PRESENTE = BATER NUM AMIGO');
// ---------- fala 9: desembrulha ----------
const T9 = em(9, 'desembrulha'), T9c = em(9, 'e põe');
const MAO = q => [...Array(5)].map((_, j) => { const c = j - 2, e = ease_(q); return verso(420 + c * 175 * e, 900 - (330 - Math.abs(c) * 34) * e, 240, c * 9 * e); }).join('');
const rasga = q => FUNDO + MAO(Math.max(0, q * 2 - 1) * .35) + pack(330, 640, 420, 0, 2) + pack(330 + 330 * ease_(q), 640 - 150 * Math.sin(q * 2), 420, 70 * ease_(q), 1, `opacity:${q > .85 ? 0 : 1};`);
const F9 = vis(9, null, T9, tit('3 DE DANO NUM JOGADOR', 68, VERDE)) + vis(9, T9, T9 + .1, FUNDO + pack(330, 640, 420)) + anim(9, T9 + .1, .5, rasga) + vis(9, T9 + .596, T9c, rasga(1)) + vis(9, T9, T9c, tit('DESEMBRULHA', 80))
  + anim(9, T9c, .34, q => FUNDO + MAO(.35 + .65 * q) + pack(330 + 60 * q, 640 + 300 * q, 420 - 120 * q, 0, 2) + tit('E PÕE NA MÃO', 80)) + vis(9, T9c + .336, null, FUNDO + MAO(1) + pack(390, 940, 300, 0, 2) + tit('E PÕE NA MÃO', 80));
// ---------- fala 10: a procura da vítima ----------
const alvo = (n, b, cor) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:150px;padding-top:10px;${cx}"><div style="font-size:62px;line-height:68px">${n}</div><div style="font-size:46px;line-height:56px;color:${cor}">${b}</div></div>`;
const TA = [em(10, 'Beto'), em(10, 'Lu,'), em(10, 'A minha')];
const F10 = vis(10, null, TA[0], tit('PROCURA-SE UM ALVO…', 66)) + vis(10, TA[0], TA[1], alvo('BETO', '2 BLOQUEADORES', VERM)) + vis(10, TA[1], TA[2], alvo('LU', '3 BLOQUEADORES', VERM)) + vis(10, TA[2], null, alvo('VÓ', '0 BLOQUEADORES', VERDE));
// ---------- fala 12: A/B ----------
const T12a = em(12, 'A:'), T12b = em(12, 'B:');
const meia = (j, t, h) => pop(12, t, `left:${34 + j * 512}px;width:500px;top:314px;height:116px;font-size:42px;line-height:112px;${cx}`, h);
const F12 = vis(12, null, T12a, tit('PLANTÃO: VÓ PASSA BEM', 70)) + meia(0, T12a, 'A · ATACA GERAL') + meia(1, T12b, 'B · BLOQUEIA');
const seg = (f, img) => ({ fala: f, "de": 0, img: `cards/${img}.png`, aura: 'incolor' });
return {
  id: 'esp08_stocking_tiger',
  bug: 'TV SAL',
  poster: 'artefato',
  calendario: { loja: 'MERCADINHO SAL', frase: 'BOAS FESTAS', rodape: 'troca só com nota', mes: 'DEZ', ano: '2026', dia: '25', semana: 'SEXTA' },
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/tiger.png', cred: C_T },
  abertura: { img: 'cards/tiger.png', ate: 0.5, w: 560, top: 446, fundoTop: 0 },
  legenda_paginas: 58,
  legenda_em: {
    0: [[0, 'Um tigre com um *booster*'], [em(0, 'de Natal'), 'de Natal embaixo?!'], [TE, 'E eu ganhei *meia*!']],
    6: [[0, 'Causei! No golem que *bloqueou*!'], [T6c, 'Cadê meu *booster*?!']],
    8: [[0, 'Peraí.'], [em(8, 'Pra abrir'), 'Pra abrir o *meu* presente…'], [em(8, 'eu preciso'), 'eu preciso *bater num amigo*?']],
    10: [[0, 'Quem tá *sem bloqueador*?'], [TA[0], 'Beto, não…'], [TA[1], 'Lu, não…'], [TA[2], 'A minha *VÓ*!']],
    12: [[0, 'Seu amigo faz o quê?'], [T12a, '*A*: ataca todo mundo por um booster.'], [T12b, '*B*: bloqueia só de *maldade*.']],
  },
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    seg(1, 'tiger'), seg(3, 'tiger_h1'), seg(5, 'tiger_h2'), seg(7, 'tiger_h2'), seg(9, 'tiger_h2') ] },
  cartazes: [
    { "de": 0, ate: 0, html: ABRE + GANHOU }, { "de": 1, ate: 1, html: F1 }, { "de": 3, ate: 3, html: F3 }, { "de": 5, ate: 5, html: F5 }, { "de": 6, ate: 6, html: F6 },
    { "de": 7, ate: 7, html: F7 }, { "de": 8, ate: 8, html: F8 }, { "de": 9, ate: 9, html: F9 }, { "de": 10, ate: 10, html: F10 }, { "de": 12, ate: 12, html: F12 },
  ],
  cams: {
    mana: { s: 1.5, cx: 330, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 },
    encolhe: { s: 1.7, cx: 485, cy: 650, tx: 540, ty: 985 },
    perto: { s: 2.05, cx: 440, cy: 645, tx: 540, ty: 985 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'encolhe'],    // 0 B o tigre e a meia
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 1 M também é meia (prova)
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],         // 2 B baixa e abre
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 3 M lacrado (prova)
    ['point_tv', 'rest', 'tv', 'other', 'angry', 'flat', 'tv'],       // 4 B ataco (TV: a carta)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 5 M dano de combate (prova)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],      // 6 B golem, cadê
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 7 M jogador (prova)
    ['rest', 'rest', 'other', 'other', 'up', 'up', 'perto'],          // 8 B vira-se para o Mana
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 9 M desembrulha (prova)
    ['rest', 'rest', 'cam', 'other', 'angry', 'up', 'cuB'],           // 10 B procura a vítima
    ['rest', 'rest', 'other', 'other', 'up', 'flat', 'mana'],         // 11 M a vó nem tá jogando
    ['point_tv', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],         // 12 B pergunta A/B (TV)
    ['rest', 'remote', 'other', 'cam', 'normal', 'up', 'cuM'],        // 13 M Comenta aí
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'neutro', 'admirado', 'neutro', 'neutro', 'neutro', 'indignado', 'neutro', 'desconfiado', 'neutro', 'indignado', 'indignado', 'neutro', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 25, canal: 'O PRESENTE', img: 'cards/tiger.png', cred: C_T, meter: null, table: null },
    { "de": 1, ch: 25, canal: 'LÊ A CARTA', img: 'cards/tiger.png', cred: C_T, meter: null, table: null },
    { de: 4, ch: 25, canal: 'ATACA!', img: 'cards/tiger_h2.png', cred: C_T, meter: null, table: null },
    { "de": 5, ch: 25, canal: 'LÊ A CARTA', img: 'cards/tiger.png', cred: C_T, meter: null, table: null },
    { "de": 6, ch: 25, canal: 'BLOQUEADO', img: 'cards/golem.png', cred: C_G, meter: null, table: null },
    { "de": 7, ch: 25, canal: 'O PRESENTE', img: 'cards/tiger.png', cred: C_T, meter: null, table: null },
    { de: 12, ch: 13, canal: 'VÓ PASSA BEM', img: 'cards/tv_a.png', meio: { at: fr(12, T12b), img: 'cards/tv_b.png' }, cred: C_G, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '20:13', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Vó passa bem e pede para comprar uma carta',
      'Tigre de meia é visto com pacote suspeito',
      'Golem de carvão nega ter comido o presente',
      'Amigo secreto termina na fase de combate',
      'Vó baixa três bloqueadores por precaução',
    ],
  },
};
})();
