// MB-EP43 · Três regras morreram (23/12/2026). Pacote do fundador: lendas (2013), ordem de dano entre bloqueadores (2009-2024) e mana burn (2009).
// Factos e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Exceções só deste episódio (nucleo/DECISOES.md, 23/12/2026): sem carta grande no quadro 0, sem pergunta A/B, sem «Comenta aí» e, na versão A,
// sem fecho (loop). "de" entre aspas nos cartazes: o process.py não lhes põe som de canal.
// As telas usam só as chaves de cartaz do kit (data-entra, data-some, data-risca). Os instantes vêm de DATA.m (processar_vozes_cortes.py).
const EP = (() => {   // tudo dentro de uma função, para os nomes não chocarem com os do index.html
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_I = cr('Isamaru, Hound of Konda', 'Champions of Kamigawa, 2004', 19, 'Christopher Moeller');
const C_W = cr('Serpente Terrestre de Craw', 'Magic 2010, 2009', 173, 'Richard Sardinha');
const C_F = cr('Fulgor de Mana', 'Wilds of Eldraine: Enchanting Tales, 2023', 46, 'Olena Richards');
document.getElementById('bug').style.zIndex = 5;   // a marca passa por cima das telas cheias
document.getElementById('sub').style.textWrap = 'balance';   // sem palavra sozinha na 2.ª linha
const L_ = DATA.lines, M = DATA.m;
const VERM = '#FF5A4E', VERDE = '#62D87E';
const fr = (k, t) => ((t - L_[k].start) / L_[k].dur).toFixed(5);
const FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
// ---------- peças ----------
const vis = (k, a, b, h) => `<div ${a == null ? '' : `data-risca="${fr(k, a)},0.001"`} ${b == null ? '' : `data-some="${fr(k, b)}"`} style="position:absolute;left:0;top:0;width:1080px;height:1920px">${h}</div>`;
const anim = (k, t, s, fn) => { const n = Math.round(s * 30); return [...Array(n)].map((_, j) => vis(k, t + j / 30 - 0.004, t + (j + 1) / 30 - 0.004, fn((j + 1) / n))).join(''); };
const pop = (k, t, css, h) => `<div data-entra="${fr(k, t)}" style="position:absolute;${css}">${h}</div>`;
const cx = 'color:#fff;text-align:center;text-shadow:0 3px 0 rgba(0,0,0,.55);background:rgba(58,58,62,.90);' + FT;
const caixa = (top, size, h, extra = '') => `<div style="position:absolute;left:34px;right:34px;top:${top}px;padding:14px 16px 18px;font-size:${size}px;line-height:1.1;${cx}${extra}">${h}</div>`;
const cab = (rot, h, size = 72) => caixa(306, size, `<span style="color:${rot.startsWith('HOJE') ? VERDE : '#C9CFD8'}">${rot}</span> ${h}`, 'white-space:nowrap;');
const FUNDO = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:repeating-linear-gradient(0deg,rgba(0,0,0,.18) 0 3px,transparent 3px 8px),radial-gradient(circle at 50% 48%,#2C3E54 0%,#0B121C 78%)"></div>`;
// carimbo das três mortes: sempre o mesmo desenho e o mesmo som
const carimbo = (k, t, ano, top) => `<div data-entra="${fr(k, t)}" style="position:absolute;left:270px;width:540px;top:${top}px"><div style="transform:rotate(-7deg);border:14px solid ${VERM};border-radius:22px;padding:4px 0 14px;text-align:center;white-space:nowrap;color:${VERM};background:rgba(11,18,28,.93);${FT}font-size:138px;line-height:1.05;letter-spacing:0;box-shadow:0 0 0 6px rgba(11,18,28,.93)">† ${ano}</div></div>`;
const img = (src, w, css) => `<img src="cards/${src}.png" style="position:absolute;width:${w}px;border-radius:${w * .045}px;${css}">`;
// carta sozinha a 680 px, com a aura da Vitrine (mesmas medidas do plano de prova)
const K = 680 / 920, sozinha = (k, src, aura, a, b) => vis(k, a, b, [...Array(24)].map((_, j) => { const t = a + j / 15; return t < b ? vis(k, t - 0.004, j === 23 ? null : t + 1 / 15 - 0.004,
  `<img src="cards/aura/${aura}_${String(j).padStart(3, '0')}.webp" style="position:absolute;left:${200 - 210 * K}px;top:${416 - 210 * K}px;width:${1340 * K}px;height:${(920 * 1040 / 744 + 420) * K}px">`) : ''; }).join('') + img(src, 680, 'left:200px;top:416px'));
// ---------- fala 1: obituário ----------
const linhaObito = (j, t) => pop(1, t, `left:90px;width:900px;top:${600 + j * 190}px;height:150px;background:rgba(255,255,255,.07);${FT}color:#fff`,
  `<span style="position:absolute;left:34px;top:22px;font-size:92px;line-height:1">†</span><i style="position:absolute;left:130px;top:42px;width:430px;height:66px;background:#0A0E14"></i><i style="position:absolute;left:600px;top:42px;width:250px;height:66px;background:#0A0E14"></i>`);
const OBITO = vis(1, M.tres, null, FUNDO + caixa(306, 112, 'OBITUÁRIO', 'letter-spacing:4px;') + caixa(474, 46, '3 REGRAS DE MAGIC', 'background:none;') + [0, 1, 2].map(j => linhaObito(j, M.tres + .12 + j * .34)).join(''));
// ---------- falas 3, 5 e 7: lendas ----------
const CW = 460, CH = CW * 1040 / 745, X = [50, 570], YC = 512;
const rot = (n, x, w = CW, top = 436) => `<div style="position:absolute;left:${x}px;width:${w}px;top:${top}px;text-align:center;color:#fff;font-size:50px;line-height:1.2;${FT}">${n}</div>`;
const NOMES = rot('VOCÊ', X[0]) + rot('OPONENTE', X[1]);
const lado = (j, q) => { const y = 760 * q * q; return img('isamaru', CW, `left:${X[j]}px;top:${YC + y}px;transform:rotate(${(j ? 1 : -1) * 26 * q}deg);filter:grayscale(${q.toFixed(2)})`); };
const poco = h => `<div style="position:absolute;left:0;top:0;width:1080px;height:1212px;overflow:hidden">${h}</div>`;
const cemit = n => caixa(1212, 62, n ? `CEMITÉRIO: ${n}` : 'CEMITÉRIO', 'padding:10px 16px 14px;');
const LENDAS_ANTES = FUNDO + cab('ANTES:', 'LENDÁRIOS IGUAIS') + rot('VOCÊ', X[0]) + vis(3, M.um, null, rot('OPONENTE', X[1]))
  + vis(3, null, M.iam, lado(0, 0) + vis(3, M.um, null, '') ) + pop(3, M.um, 'left:0;top:0;width:1080px;height:1920px;transform-origin:800px 830px', vis(3, null, M.iam, lado(1, 0)))
  + anim(3, M.iam, .42, q => poco(lado(0, q) + lado(1, q))) + pop(3, M.os, 'left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1250px', vis(3, null, M.iam + .40, cemit(0)))
  + vis(3, M.iam + .40, null, cemit(2));
const LENDAS_HOJE = FUNDO + vis(5, null, M.hoje, cab('ANTES:', 'LENDÁRIOS IGUAIS') + NOMES + cemit(2) + carimbo(5, M.treze, 2013, 780))
  + vis(5, M.hoje, null, cab('HOJE:', 'UM DE CADA LADO') + NOMES) + anim(5, M.hoje, .34, q => poco(lado(0, 1 - q) + lado(1, 1 - q))) + vis(5, M.hoje + .336, null, lado(0, 0) + lado(1, 0));
// carta que ainda não existe: retângulo liso com «?», sem silhueta de personagem
const vazia = x => `<div style="position:absolute;left:${x}px;top:${YC}px;width:${CW}px;height:${CH}px;border-radius:22px;background:#161B24;border:10px solid #8D97A6;box-sizing:border-box;text-align:center;color:#C9CFD8;${FT}font-size:330px;line-height:${CH - 40}px">?</div>`;
const SE = FUNDO + caixa(306, 80, 'SE FOR LENDÁRIO') + NOMES + vazia(X[0]) + vazia(X[1]);
// ---------- fala 7: ordem de dano ----------
const bloco = (n, top, tit) => `<div style="position:absolute;left:530px;top:${top}px;width:516px;height:300px;${cx}"><div style="font-size:46px;line-height:1.1;margin-top:18px">${tit}</div><div style="font-size:40px;line-height:1.2;color:#C9CFD8">resistência 4</div>
  ${[0, 1, 2, 3].map(j => `<i style="position:absolute;left:${42 + j * 112}px;top:158px;width:92px;height:104px;border:6px solid #8D97A6;box-sizing:border-box;border-radius:12px"></i>`).join('')}</div>`;
const golpe = (k, t, j, top) => pop(k, t, `left:${530 + 42 + j * 112}px;top:${top + 158}px;width:92px;height:104px;border-radius:12px;background:${VERM};color:#fff;text-align:center;${FT}font-size:74px;line-height:100px`, '1');
const B1 = 446, B2 = 776, T1 = [0, 1, 2, 3].map(j => M.garantir + .12 + j * .13), T2 = [0, 1].map(j => M.bater + .02 + j * .14);
const DANO = vis(7, M.bloq, null, FUNDO + img('craw', 460, 'left:40px;top:446px') + rot('6 DE DANO', 40, 460, 1098) + bloco(1, B1, '1º BLOQUEADOR') + bloco(2, B2, '2º BLOQUEADOR')
  + vis(7, null, M.tinha, caixa(306, 76, 'BLOQUEARAM COM DOIS')) + vis(7, M.tinha, null, cab('ANTES:', 'NA ORDEM', 80)) + T1.map((t, j) => golpe(7, t, j, B1)).join('') + T2.map((t, j) => golpe(7, t, j, B2)).join('')
  + pop(7, M.bater + .3, `left:34px;right:34px;top:1176px;padding:10px 16px 16px;font-size:66px;line-height:1.1;${cx}`, '4 NO 1º, 2 NO 2º'));
const F7 = vis(7, null, M.segunda, SE) + vis(7, M.segunda, M.bloq, FUNDO + caixa(306, 64, '2ª REGRA: ORDEM DE DANO', 'white-space:nowrap;') + sozinha(7, 'craw', 'verde', M.segunda, M.bloq)) + DANO;
// ---------- fala 9: linha do tempo ----------
const px = a => 118 + (a - 2008) * 47, marco = (a, dy = 0, c = '#fff') => `<i style="position:absolute;left:${px(a) - 4}px;top:860px;width:8px;height:44px;background:${c}"></i><div style="position:absolute;left:${px(a) - 100}px;width:200px;top:${908 + dy}px;text-align:center;font-size:58px;color:${c};${FT}">${a}</div>`;
const faixa = (c, tx) => `<div style="position:absolute;left:${px(2009)}px;top:690px;width:${px(2024) - px(2009)}px;height:150px;background:${c};border-radius:12px"></div>${tx}`;
const nomeF = c => `<div style="position:absolute;left:${px(2009)}px;top:690px;width:${px(2024) - px(2009)}px;text-align:center;line-height:150px;font-size:72px;color:${c};${FT}">ORDEM DE DANO</div>`;
const TEMPO = FUNDO + caixa(306, 64, '2ª REGRA: ORDEM DE DANO', 'white-space:nowrap;') + `<div style="position:absolute;left:50px;right:50px;top:856px;height:12px;border-radius:6px;background:#8D97A6"></div>` + marco(2008) + vis(9, M.nasceu, null, marco(2009, 66)) + vis(9, M.morreu24, null, marco(2024, 0)) + marco(2026, 66)
  + `<div style="position:absolute;left:50px;top:520px;padding:10px 26px 16px;font-size:62px;line-height:1.1;${cx}">2008: ELE SAIU</div><i style="position:absolute;left:${px(2008) - 4}px;top:612px;width:8px;height:250px;background:#fff"></i>`
  + anim(9, M.nasceu, M.quatro - M.nasceu, q => `<div style="position:absolute;inset:0;clip-path:inset(0 ${1080 - px(2009) - (px(2024) - px(2009)) * Math.min(1, q * (M.quatro - M.nasceu) / (M.morreu24 - M.nasceu))}px 0 0)">${faixa(VERDE, nomeF('#0B121C'))}</div>`)
  + vis(9, M.quatro, null, faixa('#262D38', nomeF('#7D8796'))) + carimbo(9, M.quatro, 2024, 1120)
  + vis(9, null, null, '') + pop(9, M.quatro + .2, `left:34px;right:34px;top:306px;padding:14px 16px 18px;font-size:64px;line-height:1.1;white-space:nowrap;background:#3A3A3E;color:#fff;text-align:center;${FT}`, `<span style="color:${VERDE}">HOJE:</span> DIVIDE COMO QUISER`);
// ---------- fala 11: a terceira regra ----------
const bola = (x, tx, on, k, t) => pop(k, t, `left:${x}px;top:640px;width:210px;text-align:center;color:#fff;${FT}`, `<div style="margin:0 auto;width:150px;height:150px;border-radius:50%;box-sizing:border-box;border:8px solid ${on ? '#FFD0B8' : '#69707C'};background:${on ? 'radial-gradient(circle at 40% 35%,#FF9A62,#C82A1C 75%)' : '#2B313C'}"></div><div style="font-size:46px;margin-top:10px;color:${on ? '#fff' : '#9AA3B2'}">${tx}</div>`);
const vidaCx = (n, c) => `<div style="position:absolute;left:530px;top:936px;width:516px;height:180px;${cx}"><span style="font-size:58px;line-height:180px;vertical-align:top">VIDA </span><span style="font-size:140px;line-height:172px;color:${c}">${n}</span></div>`;
const LAPIDE = `<div style="position:absolute;left:150px;width:780px;top:500px;height:760px;border-radius:390px 390px 20px 20px;background:linear-gradient(160deg,#8D97A6,#566070);border:14px solid #0A0E14;box-sizing:border-box"></div>`;
const F11 = vis(11, null, M.voce, FUNDO + caixa(306, 64, '3ª REGRA: SOBROU MANA') + sozinha(11, 'manaflare', 'vermelho', L_[11].start - .02, M.voce))
  + vis(11, M.voce, M.chamava, FUNDO + cab('ANTES:', 'NO FIM DA FASE') + img('manaflare', 460, 'left:40px;top:446px') + `<div style="position:absolute;left:530px;top:446px;width:516px;padding:12px 0 18px;font-size:54px;line-height:1.15;${cx}">1 TERRENO<br>= 2 MANAS</div>`
    + bola(545, 'GASTO', 0, 11, M.voce + .02) + bola(815, 'SOBROU', 1, 11, M.voce + .16) + vis(11, null, M.vida, vidaCx(20, '#fff')) + vis(11, M.vida, null, vidaCx(20, '#fff')) + pop(11, M.vida, 'left:0;top:0;width:1080px;height:1920px;transform-origin:790px 1026px', vidaCx(19, VERM).replace('.90)', '1)'))
    + carimbo(11, M.nove, 2009, 1148))
  + vis(11, M.chamava, null, FUNDO + cab('HOJE:', 'SOBROU? SOME.', 80) + LAPIDE + pop(11, M.burn, `left:150px;width:780px;top:640px;text-align:center;color:#0A0E14;${FT}font-size:150px;line-height:1.02`, 'MANA<br>BURN') + carimbo(11, M.chamava - 1, 2009, 1012).replace(/data-entra="[^"]*"/, ''));
// ---------- fala 13: o título perde metade ----------
const TIT = 'font:400 176px/1 Bangers;letter-spacing:5px;';
const TITULO = `<div style="position:absolute;left:60px;top:306px;width:960px;height:330px;box-sizing:border-box;border:16px solid #3A2614;border-radius:44px;background:repeating-linear-gradient(0deg,rgba(0,0,0,.25) 0 3px,transparent 3px 8px),radial-gradient(circle at 50% 45%,#24344A 0%,#0B121C 85%)">
  <div style="position:absolute;left:0;right:0;top:34px;text-align:center;white-space:nowrap;${TIT}color:#F2EBDA">MANA<span style="color:#1F2B3B"> &amp; BURN</span></div><div style="position:absolute;left:0;right:0;top:34px;text-align:center;white-space:nowrap;${TIT}color:#F2EBDA" data-some="${fr(13, M.fim)}">MANA &amp; BURN</div>
  <div style="position:absolute;left:0;right:0;bottom:16px;height:66px;display:flex;align-items:center;justify-content:center;gap:16px;color:#fff;font-size:42px;${FT}"><img src="logo/logo_mark.png" style="height:60px">BINDER</div></div>`;
return {
  id: 'ep43_tres_regras_morreram',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/isamaru.png', cred: C_I },
  legenda_paginas: 58,
  cartazes: [
    { "de": 0, ate: 0, html: caixa(306, 68, 'Parou em 2008.<br>Volta só por STAR WARS.', 'padding:16px 20px 22px;line-height:1.14;') + pop(0, M.star, 'left:0;top:0;width:1080px;height:600px;transform-origin:540px 400px', caixa(306, 68, 'Parou em 2008.<br>Volta só por <span style="color:#FFD84A">STAR WARS.</span>', 'padding:16px 20px 22px;line-height:1.14;background:#3A3A3E;')) + `<div data-entra="${fr(0, .6)}" style="position:absolute;left:34px;right:34px;top:508px;padding:10px 10px 18px;font-size:86px;line-height:1.1;white-space:nowrap;${cx}">3 REGRAS MORRERAM</div>` },
    { "de": 1, ate: 1, html: OBITO },
    { "de": 3, ate: 3, html: LENDAS_ANTES },
    { "de": 5, ate: 5, html: LENDAS_HOJE },
    { "de": 7, ate: 7, html: F7 },
    { "de": 9, ate: 9, html: TEMPO },
    { "de": 11, ate: 11, html: F11 },
    { "de": 13, ate: 13, html: TITULO },
  ],
  cams: {
    abre: { s: 1.3, cx: 590, cy: 650, tx: 540, ty: 1040 },
    mana: { s: 1.5, cx: 330, cy: 650, tx: 540, ty: 985 },
    cuB: { s: 1.88, cx: 420, cy: 650, tx: 540, ty: 985 }, cuB2: { s: 1.88, cx: 485, cy: 650, tx: 540, ty: 985 },
    aponta: { s: 1.45, cx: 660, cy: 650, tx: 540, ty: 985 },
    encolhe: { s: 1.7, cx: 485, cy: 650, tx: 540, ty: 985 },
    fim: { s: 2.1, cx: 640, cy: 640, tx: 540, ty: 930 },
    seco: { s: 1.12, cx: 520, cy: 650, tx: 540, ty: 1030 },
  },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'abre'],        // 0 B eufórico para a câmera
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'mana'],        // 1 M avisa ele (depois, obituário em ecrã cheio)
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],        // 2 B quem morreu
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 3 M lendas, antes (tela cheia)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB2'],     // 4 B os dois cachorros
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 5 M lendas, hoje (tela cheia)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'aponta'],      // 6 B aponta para a TV
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 7 M se for lendário; ordem de dano (tela cheia)
    ['rest', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],          // 8 B defensivo; TV: os 6 no segundo
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 9 M linha do tempo (tela cheia)
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'encolhe'],     // 10 B e a terceira
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],          // 11 M mana burn (tela cheia)
    ['rest', 'rest', 'cam', 'other', 'up', 'flat', 'fim'],            // 12 B peraí (TV: título)
    ['rest', 'rest', 'other', 'cam', 'up', 'flat', 'seco'],           // 13 M o Burn morreu (título perde BURN)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'desconfiado', 'neutro', 'indignado', 'neutro', 'neutro', 'neutro', 'desconfiado', 'admirado', 'neutro', 'neutro', 'desconfiado', 'admirado'],
  inserts: [],
  canais: [
    { de: 0, ch: 43, canal: '3 REGRAS', img: 'cards/isamaru.png', cred: C_I, meter: null, table: null },
    { de: 1, ch: 43, canal: 'OBITUÁRIO', img: 'cards/tv_obito.png', cred: CR, meter: null, table: null },
    { de: 3, ch: 1, canal: 'REGRA 1', img: 'cards/isamaru.png', cred: C_I, meter: null, table: null },
    { de: 6, ch: 1, canal: 'REGRA 1', img: 'cards/tv_vazias.png', cred: 'Star Wars em Magic: anunciado para 2027, sem cartas reveladas até 23/12/2026.<br>' + CR, meter: null, table: null },
    { de: 7, ch: 2, canal: 'REGRA 2', img: 'cards/craw.png', cred: C_W, meter: null, table: null },
    { de: 8, ch: 2, canal: 'REGRA 2', img: 'cards/tv_dano_a.png', meio: { at: 0.42, img: 'cards/tv_dano_b.png' }, cred: C_W, meter: null, table: null },
    { de: 11, ch: 3, canal: 'REGRA 3', img: 'cards/manaflare.png', cred: C_F, meter: null, table: null },
    { de: 12, ch: 43, canal: 'PERAÍ', img: 'cards/tv_titulo.png', cred: CR, meter: null, table: null },
    { de: 13, ch: 43, canal: 'BINDER', img: 'cards/tv_titulo.png', meio: { at: Number(fr(13, M.fim)), img: 'cards/tv_mana.png' }, cred: CR, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '20:09', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Regra antiga passa mal e não resiste',
      'Primo volta e pergunta quem é esse povo',
      'Caixa de 2008 é aberta; cheira a 2008',
      'Velório terá fila para lendários',
    ],
  },
};
})();
