// MB-EP48 · 3 erros que você comete em todo Commander (24/12/2026). Pauta do prompt mestre, item 7.
const EP = (() => {
const COR = 'preto', CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const C_3 = 'Sol Ring: Titus Lunter. Wrath of God: Willian Murai. Phyrexian Arena: Svetlin Velinov.<br>' + CR;
const C_1 = 'Sol Ring: Titus Lunter. Island: John Avon.<br>' + CR;
const C_2 = 'Wrath of God (Commander Masters), nº 70. Arte: Willian Murai.<br>' + CR;
const C_A = 'Phyrexian Arena (Foundations), nº 180. Arte: Svetlin Velinov.<br>' + CR;
const $ = id => document.getElementById(id);
$('cartazes').style.zIndex = 2; $('sub').style.zIndex = 3; $('cred').style.zIndex = 5; $('sub').style.textWrap = 'balance';
new MutationObserver(() => { if ($('bug').style.zIndex !== '5') $('bug').style.zIndex = 5; }).observe($('bug'), { attributes: true }); $('bug').style.zIndex = 5;
const L_ = DATA.lines, VERM = '#FF5A4E', AZUL = '#5CB4FF', FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
const em = (k, w) => { const c = k + ':' + w; if (DATA.m && DATA.m[c] != null) return DATA.m[c];
  const s = L_[k].text.replace(/\*/g, ''), i = s.indexOf(w); if (i < 0) throw Error('palavra em falta: ' + c); return L_[k].start + L_[k].dur * i / s.length; };
const fr = (k, t) => Number(((t - L_[k].start) / L_[k].dur).toFixed(5));
const fim = k => L_[k + 1] ? L_[k + 1].start : L_[k].start + L_[k].dur + .3;
const ease_ = q => 1 - Math.pow(1 - q, 3);
const vis = (k, a, b, h) => `<div ${a == null ? '' : `data-risca="${fr(k, a)},0.00001"`} ${b == null ? '' : `data-some="${fr(k, b)}"`} style="position:absolute;left:0;top:0;width:1080px;height:1920px">${h}</div>`;
const anim = (k, t, s, fn) => { const n = Math.max(1, Math.round(s * 30)); return [...Array(n)].map((_, j) => vis(k, t + j / 30 - .004, t + (j + 1) / 30 - .004, fn((j + 1) / n))).join(''); };
const pop = (k, t, css, h) => `<div data-entra="${fr(k, t)}" style="position:absolute;${css}">${h}</div>`;
const cx = 'color:#fff;text-align:center;text-shadow:0 3px 0 rgba(0,0,0,.55);background:rgba(58,58,62,.92);box-sizing:border-box;white-space:nowrap;' + FT;
const tit = (h, size = 74, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:314px;height:116px;font-size:${size}px;line-height:110px;${cx}color:${cor}">${h}</div>`;
const carta = (img, x, y, w, extra = '') => `<img src="cards/${img}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1040 / 744}px;${extra}">`;
// mesa vista de cima: feltro escuro, sem carta desenhada
const MESA = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 48%,#1C3550 0%,#0D1A2A 58%,#05090F 100%)"></div>
  <div style="position:absolute;left:14px;top:290px;width:1052px;height:1160px;border:5px solid rgba(170,205,240,.16);border-radius:46px;box-sizing:border-box"></div>`;
// aura oficial da Vitrine atrás de uma carta de largura w (quadros a 15 por segundo)
const aura = (x, y, w, q, cor = COR) => { const k = w / 920; return `<img src="cards/aura/${cor}_${String(q % 90).padStart(3, '0')}.webp" style="position:absolute;left:${x - 210 * k}px;top:${y - 210 * k}px;width:${1340 * k}px;height:${(920 * 1040 / 744 + 420) * k}px">`; };
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, a + (j + 1) * p - .004, fn(j * p, j))).join(''); };
const placaU = '<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;';
// mão do dono do Rhystic: versos desenhados (não é o verso oficial); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .08}px;background:#1B1410;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><div style="position:absolute;left:7%;top:5%;right:7%;bottom:5%;border-radius:${w * .05}px;background:#6B4426"></div><div style="position:absolute;left:18%;top:17%;right:18%;bottom:17%;border-radius:50%;background:#B27B43;border:3px solid #2B1A0E;box-sizing:border-box"></div></div>`;
const mao = (n, novo, y = 1236) => { const w = 118, passo = Math.min(98, 620 / Math.max(1, n - 1)), x0 = 60; return `<div style="position:absolute;left:34px;top:${y - 22}px;width:1012px;height:${w * 1.4 + 44}px;${cx}"></div>` + [...Array(n)].map((_, j) => verso(x0 + j * passo, y, w, novo && j === n - 1)).join('') + `<div style="position:absolute;left:810px;top:${y + 4}px;width:226px;text-align:center;color:#fff;${FT}"><div style="font-size:27px;line-height:40px;white-space:nowrap">MÃO (EXEMPLO)</div><div style="font-size:112px;line-height:116px;color:${novo ? AZUL : '#fff'}">${n}</div></div>`; };
const Z = k => fim(k);
const T = (h, size = 112, cor = '#fff', y = 300) => `<div style="position:absolute;left:34px;right:34px;top:${y}px;height:150px;font-size:${size}px;line-height:148px;${cx}color:${cor}">${h}</div>`;
const rod = (h, y = 1300, size = 40) => `<div style="position:absolute;left:34px;right:34px;top:${y}px;height:84px;font-size:${size}px;line-height:82px;${cx}">${h}</div>`;
const chama = (k, t, h, y = 300) => anim(k, t, .3, q => `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px ${y + 75}px;transform:scale(${(1 + .1 * Math.sin(Math.PI * q)).toFixed(3)})">${h}</div>`);
const viva = (k, a, b, img, x, y, w, cor = COR) => quadros(k, a, b, (t, j) => `${placaU}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:scale(${(1 + .015 * Math.sin(2 * Math.PI * t / 1.4)).toFixed(3)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`);
const bate = (k, a, b, img, x, y, w, cor = COR) => quadros(k, a, b, (t, j) => { const q = Math.min(1, t / .2), s = 1.32 - .32 * q * q, tr = t > .2 && t < .42 ? (j % 2 ? 7 : -7) : 0; return `${placaU}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translate(${tr}px,${-tr}px) scale(${(s * (1 + .012 * Math.sin(2 * Math.PI * t / 1.4))).toFixed(3)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`; });
const BAIXA = '<style>#sub{transform:translateY(70px)}</style>';

const AM = '#FFD84A';
const erro = (n, h, size = 84) => `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;${cx}"></div><div style="position:absolute;left:50px;top:312px;width:126px;height:126px;border-radius:26px;background:${VERM};color:#fff;text-align:center;font-size:110px;line-height:126px;${FT}">${n}</div><div style="position:absolute;left:196px;right:50px;top:300px;text-align:center;color:#fff;font-size:${size}px;line-height:148px;white-space:nowrap;${FT}">${h}</div>`;
const gr = (k, t, n) => vis(k, null, t, `<div style="position:absolute;left:0;right:0;top:600px;text-align:center;font-size:560px;line-height:560px;color:${VERM};text-shadow:0 10px 0 #000;${FT}">${n}</div>`);
// 0 · as três cartas em leque
const T0 = em(0, 'comete'), LQ = [['sol', 72, 'incolor', -7], ['wog', 292, 'branco', 0], ['arena', 500, 'preto', 7]];
const F0 = MESA + quadros(0, 0, Z(0), (t, j) => LQ.map(([i, x, c, a], n) => { const q = Math.min(1, t / .22), y = 560 + (n === 1 ? -40 : 0), s = 1.2 - .2 * q; return `${placaU}transform-origin:${x + 248}px ${y + 350}px;transform:rotate(${a}deg) scale(${(s * (1 + .012 * Math.sin(2 * Math.PI * (t / 1.4 + n / 3)))).toFixed(3)})">${aura(x, y, 496, j, c)}${carta(i, x, y, 496)}</div>`; }).join(''))
  + `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;${cx}font-size:128px;line-height:150px"><span style="color:${VERM}">3</span> ERROS</div>` + vis(0, T0, null, rod('EM TODO COMMANDER', 1310, 54));
const F1 = '';
// 2 · Sol Ring e um terreno
const T2 = em(2, 'Sol'), T2b = em(2, 'um terreno'), T2c = em(2, 'e você'), s2 = L_[2].start;
const entra = (k, t, img, x, y, w, de) => anim(k, t, .25, q => `${placaU}transform:translate(${Math.round(de * (1 - ease_(q)))}px,0)">${carta(img, x, y, w)}</div>`);
const F2 = MESA + gr(2, T2, 1) + erro(1, 'A MÃO GANANCIOSA', 76) + entra(2, T2, 'sol', 44, 480, 480, -560) + quadros(2, T2 + .25, Z(2), (t, j) => aura(44, 480, 480, j, 'incolor') + carta('sol', 44, 480, 480)) + entra(2, T2b, 'isl', 556, 480, 480, 560) + vis(2, T2b + .25, null, carta('isl', 556, 480, 480)) + vis(2, T2c, null, mao(5, false, 1236));
// 3 · o segundo terreno não vem: três turnos
const s3 = L_[3].start, D3 = (Z(3) - s3) / 3, vaga = (n) => `<div style="position:absolute;left:556px;top:480px;width:480px;height:671px;border:8px dashed rgba(255,255,255,.55);border-radius:26px;box-sizing:border-box;color:#fff;text-align:center;font-size:300px;line-height:640px;${FT}">?</div>`;
const F3 = MESA + carta('isl', 44, 480, 480) + vaga() + mao(5, false, 1236) + [2, 3, 4].map((n, j) => vis(3, j ? s3 + j * D3 : null, j < 2 ? s3 + (j + 1) * D3 : null, T(`TURNO ${n} · <span style="color:${VERM}">1 TERRENO</span>`, 86))).join('');
// 4 · a mão inteira na mesa, e a Wrath
const T4 = em(4, 'Baixou'), T4b = em(4, 'Wrath'), POS = [...Array(12)].map((_, j) => [70 + (j % 4) * 240, 480 + Math.floor(j / 4) * 262]);
const doze = (n) => POS.slice(0, n).map(([x, y]) => verso(x, y, 176, false)).join('');
const passo4 = .07;
const F4 = MESA + gr(4, T4, 2) + vis(4, null, T4b, erro(2, 'TUDO NA MESA', 92)) + [...Array(12)].map((_, j) => vis(4, T4 + j * passo4, j < 11 ? T4 + (j + 1) * passo4 : null, doze(j + 1))).join('') + vis(4, T4 + .85, T4b, rod('12 CRIATURAS (EXEMPLO)', 1310, 50))
  + vis(4, T4b, null, `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:rgba(0,0,0,.55)"></div>`) + bate(4, T4b, Z(4), 'wog', 250, 474, 580, 'branco') + vis(4, T4b, null, T('WRATH OF GOD', 112));
// 5 · doze bichos fora
const s5 = L_[5].start;
const F5 = MESA + T('12 BICHOS', 124) + quadros(5, s5, Z(5), (t) => POS.map(([x, y], j) => { const u = Math.max(0, t - .1 - (j % 4) * .06), v = 900 * u * u + 60 * u, a = (j % 2 ? 1 : -1) * 70 * u; return `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:${Math.max(0, 1 - u * 1.1).toFixed(2)};transform-origin:${x + 88}px ${y + 120}px;transform:translateY(${v.toFixed(0)}px) rotate(${a.toFixed(1)}deg)">${verso(x, y, 176, false)}</div>`; }).join('')) + vis(5, em(5, 'bichos'), null, `<div style="position:absolute;left:0;right:0;top:640px;text-align:center;font-size:420px;line-height:420px;color:${VERM};text-shadow:0 8px 0 #000;${FT}">0</div>`);
// 6 · Phyrexian Arena: a manutenção já passou
const T6 = em(6, 'Phyrexian'), T6b = em(6, 'Você'), T6c = em(6, 'combate');
const fases = (at) => `<div style="position:absolute;left:34px;top:1236px;width:1012px;height:0">${['MANUTENÇÃO', 'COMPRA', 'PRINCIPAL', 'COMBATE'].map((n, j) => `<div style="position:absolute;left:${j * 256}px;top:0;width:244px;height:92px;border-radius:14px;text-align:center;font-size:29px;line-height:92px;color:#fff;background:${j === at ? (at ? VERM : '#3E8E5A') : 'rgba(58,58,62,.92)'};${FT}">${n}</div>`).join('')}</div>`;
const F6 = MESA + gr(6, T6, 3) + erro(3, 'ESQUECER O GATILHO', 70) + bate(6, T6, Z(6), 'arena', 265, 470, 530, 'preto') + vis(6, T6, T6b, fases(0)) + vis(6, T6b, T6c, fases(2)) + vis(6, T6c, null, fases(3));
const F7 = '';
return {
  id: 'ep48_tres_erros', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/sol.png', cred: C_3 },
  legenda_paginas: 58,
  legenda_em: { 2: [[0, 'Um. *Sol Ring, um terreno*,'], [T2c, 'e você ficou com a mão.']], 4: [[0, 'Dois. Baixou a mão inteira.'], [T4b, '*Wrath of God*.']], 6: [[0, 'Três. *Phyrexian Arena*.'], [T6b, 'Você só lembrou de comprar *no combate*.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 } },
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['arms_up', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['arms_up', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'other', 'cam', 'up', 'flat', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'desconfiado', 'neutro', 'indignado', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 3, canal: '3 ERROS', img: 'cards/sol.png', cred: C_3, meter: null, table: null }, { "de": 2, ch: 3, canal: '3 ERROS', img: 'cards/sol.png', cred: C_1, meter: null, table: null }, { "de": 4, ch: 3, canal: '3 ERROS', img: 'cards/wog.png', cred: C_2, meter: null, table: null }, { "de": 6, ch: 3, canal: '3 ERROS', img: 'cards/arena.png', cred: C_A, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Segundo terreno segue desaparecido', 'Doze criaturas deixam a mesa ao mesmo tempo', 'Jogador lembra do gatilho no turno errado', 'Mesa pede mulligan de amizade'] },
};
})();
