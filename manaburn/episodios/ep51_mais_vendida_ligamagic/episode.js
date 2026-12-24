// MB-EP51 v2 · A carta mais vendida de 2026 na LigaMagic, no design publicado da série: sala, sofá, TV Telefunken, carta grande com brilho.
const EP = (() => {
const COR = 'incolor', CR = 'Ranking por raridade: LigaMagic, 23/12/2026.<br>© Wizards of the Coast. Conteúdo de fã não oficial.';
const c_ = (c, a) => c + '. Arte: ' + a + '. ' + CR;
const C1 = c_('Sneaky Snacker (MH3)', 'Irina Nordsol'), C2 = c_('Requiting Hex (ECL)', 'Randy Gallegos'), C3 = c_('Practiced Offense (SOS)', 'Raluca Marinescu'), C4 = c_('Moonshadow (ECL)', 'Olivier Bernard'), C5 = 'Artes: I. Nordsol; R. Gallegos; R. Marinescu; O. Bernard. ' + CR;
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

// ---------- design publicado (v2) ----------
const D = 'position:absolute;left:0;top:0;width:1080px;height:1920px;';
const VEU = (o = .7) => `<div style="${D}background:rgba(5,10,16,${o});backdrop-filter:blur(6px)"></div>`;
const w_ = (t, T, f = 0) => Math.sin(2 * Math.PI * (t / T + f)), cl = q => Math.max(0, Math.min(1, q)), mix = (a, b, q) => a + (b - a) * q;
// tela da TV no quadro (plano 'tv' inteiro): escala .93 + .012 p; coluna do plantão fica livre à direita
const TVX = 92, TVY = 694, TVW = 514, TVH = 538;
const naTVem = (k, T, h) => { const p = cl((T - L_[k].start) / Math.max(.5, L_[k].dur)), s = .93 + .012 * p; return `<div style="position:absolute;left:${(540 + s * (TVX - 539)).toFixed(2)}px;top:${(963 + s * (TVY - 963)).toFixed(2)}px;width:${TVW}px;height:${TVH}px;transform-origin:0 0;transform:scale(${s.toFixed(4)});overflow:hidden;border-radius:26px;background:#0B1420"><div style="${D}transform-origin:0 0;transform:scale(.4915) translate(-17px,-322px)">${h}</div><div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 2px,transparent 2px 5px),radial-gradient(ellipse at 50% 45%,transparent 60%,rgba(0,0,0,.45))"></div></div>`; };
const naTV = (k, a, b, fn) => quadros(k, a, b, (t, j) => naTVem(k, a + t, fn(t, j)));
// carta grande com aura e flutuação (680 px, como no MB-EP40), sobre a sala escurecida
const CGX = 200, CGY = 444, CGW = 680;
const grandeC = (img, cor, t, j, o = {}) => { const { x = CGX, y = CGY, w = CGW, s = 1, r = 0 } = o, q = ease_(cl(t / .22)); return `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translateY(${(9 * w_(t, 3)).toFixed(1)}px) rotate(${(r + .7 * w_(t, 4.2)).toFixed(2)}deg) scale(${((.88 + .12 * q) * s * (1 + .012 * w_(t, 1.6))).toFixed(4)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`; };
const cenaG = (k, a, b, fn) => quadros(k, a, b, fn);
const TT = (h, s = 80, o = {}) => { const { top = 306, a = 124, l = 34, r = 34, cor = '#fff' } = o; return `<div style="position:absolute;left:${l}px;right:${r}px;top:${top}px;height:${a}px;font-size:${s}px;line-height:${a - 4}px;${cx}color:${cor}">${h}</div>`; };
const TT2 = (a, b, s1 = 78, s2 = s1, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:306px;padding:14px 0 18px;${cx}"><div style="font-size:${s1}px;line-height:1.08;color:${cor}">${a}</div><div style="font-size:${s2}px;line-height:1.1">${b}</div></div>`;
// A/B sobre a dupla, como no publicado: duas caixas cinza
const AB = (k, a, b, s = 50, top = 330) => { const tb = em(k, 'B,'), cx1 = (l, r, h, on) => `<div style="position:absolute;left:${l}px;right:${r}px;top:${top}px;padding:20px 8px 24px;font-size:${s}px;line-height:1.12;${cx}${on ? 'box-shadow:inset 0 0 0 7px #fff;' : ''}">${h}</div>`; return vis(k, null, tb, cx1(34, 553, a, true)) + vis(k, tb, null, cx1(34, 553, a, false) + cx1(553, 34, b, true)) + anim(k, tb, .2, q => `<div style="${D}transform-origin:800px ${top + 70}px;transform:scale(${(1 + .14 * Math.sin(Math.PI * q)).toFixed(3)})">${cx1(553, 34, b, true)}</div>`); };
const CAMS = { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cartaz: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 }, cuM: { s: 2.05, cx: 165, cy: 590, tx: 540, ty: 930 } };

const FTV = `<div style="${D}background:radial-gradient(ellipse at 40% 45%,#1C3550,#0B1420 78%)"></div>`;
const bat = (t, j) => ({ s: 1 + .2 * Math.exp(-9 * t), r: t < .3 ? (j % 2 ? 1.6 : -1.6) : 0 });
// carta n.º 1 dentro da TV, com o selo ao lado
const naTela = (k, a, img, cor, rar) => naTV(k, a, Z(k), (t, j) => FTV + grandeC(img, cor, t, j, { x: 60, y: 410, w: 610, ...bat(t, j) }) + `<div style="position:absolute;left:690px;top:560px;width:360px;text-align:center;color:#fff;${FT}"><div style="font-size:${rar.length > 6 ? 66 : 92}px;line-height:110px">${rar}</div><div style="font-size:176px;line-height:190px;transform:scale(${(1 + .05 * w_(t, .9)).toFixed(3)})">Nº 1</div></div>`);
const emGrande = (k, a, b, img, cor) => vis(k, a, b, VEU(.62)) + quadros(k, a, b == null ? Z(k) : b, (t, j) => grandeC(img, cor, t, j, bat(t, j)));
const dois = (k, t, a, b, sb = 88) => vis(k, null, t, TT(a, 92)) + vis(k, t, null, TT(b, sb)) + anim(k, t, .25, q => `<div style="${D}transform-origin:540px 368px;transform:scale(${(1 + .07 * Math.sin(Math.PI * q)).toFixed(3)})">${TT(b, sb)}</div>`);
// 0 · a n.º 1 domina o ecrã; em «não» entra na TV
const t0 = em(0, 'não'), f0 = (t, j) => grandeC('snack', 'dimir', t + .3, j, { x: 235, y: 548, w: 610, s: 1 + .12 * Math.exp(-8 * t) });
const F0 = vis(0, null, t0, VEU(.62)) + vis(0, null, .02, f0(0, 0)) + quadros(0, 0, t0, f0) + vis(0, null, t0, TT2('A CARTA MAIS', 'VENDIDA DE 2026', 100, 96)) + naTV(0, t0, Z(0), (t, j) => FTV + grandeC('snack', 'dimir', t + 1, j, { x: 225, y: 400, w: 630 })) + vis(0, t0, null, TT('A MAIS VENDIDA DE 2026', 76)), F1 = '';
const F2 = emGrande(2, L_[2].start, null, 'snack', 'dimir') + TT('É COMUM', 104);
const F3 = naTela(3, L_[3].start + .2, 'snack', 'dimir', 'COMUM') + dois(3, em(3, 'Sneaky'), 'COMUM Nº 1', 'SNEAKY SNACKER'), F4 = '';
const t5 = em(5, 'Requiting'), F5 = naTela(5, L_[5].start + .2, 'hex', 'preto', 'INCOMUM') + emGrande(5, t5, null, 'hex', 'preto') + dois(5, t5, 'INCOMUM Nº 1', 'REQUITING HEX', 96), F6 = '';
const t7 = em(7, 'Practiced'), F7 = naTela(7, L_[7].start + .2, 'off', 'branco', 'RARA') + emGrande(7, t7, null, 'off', 'branco') + dois(7, t7, 'RARA Nº 1', 'PRACTICED OFFENSE', 80), F8 = '';
const t9 = em(9, 'Moonshadow'), F9 = naTela(9, L_[9].start + .2, 'moon', 'preto', 'MÍTICA') + emGrande(9, t9, null, 'moon', 'preto') + dois(9, t9, 'MÍTICA Nº 1', 'MOONSHADOW', 104), F10 = '';
// 11 · as quatro, grandes, sobre a sala
const t11v = em(11, 'Você'), t11 = em(11, 'qual'), Q4 = [['snack', 'dimir'], ['hex', 'preto'], ['off', 'branco'], ['moon', 'preto']];
const quatro = (t, j, u, x0, y0, w, dx, dy) => Q4.map(([im, c], i) => { const v = u - i * .1; if (v < 0) return ''; const on = t > 0 && Math.floor(t / .22) % 4 === i; return grandeC(im, c, v, j, { x: x0 + (i % 2) * dx, y: y0 + Math.floor(i / 2) * dy, w, s: on ? 1.07 : 1 }); }).join('');
const F11 = vis(11, null, t11v, TT('RETROSPECTIVA 2026', 84)) + vis(11, t11v, null, VEU(.62)) + quadros(11, t11v, Z(11), (t, j) => quatro(t + t11v - t11, j, t + .2, 172, 450, 340, 396, 494)) + vis(11, t11v, null, TT('VOCÊ COMPROU QUAL?', 84));
const F12 = AB(12, 'A<br>EU COMPREI', 'B<br>NUNCA VI', 66);
const F13 = naTV(13, L_[13].start + .2, Z(13) + .6, (t, j) => FTV + quatro(t, j, t + .5, 190, 350, 330, 370, 490)) + TT('COMENTA A SUA', 98);
return {
  id: 'ep51_mais_vendida', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/snack.png', cred: C1 },
  legenda_paginas: 58,
  legenda_em: { 11: [[0, 'Retrospectiva da LigaMagic.'], [t11v, 'Você comprou *qual dessas*?']], 12: [[0, 'A, *eu comprei*.'], [em(12, 'B,'), 'B, *nunca vi* na vida.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13].map((h, k) => ({ "de": k, ate: k, html: ([0, 2, 5, 7, 9, 11].includes(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['shrug', 'finger', 'cam', 'other', 'up', 'flat', 'cartaz'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['point_tv', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['point_tv', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'rest', 'other', 'cam', 'up', 'flat', 'cuB'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['point_tv', 'rest', 'cam', 'cam', 'up', 'up', 'tv'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['desconfiado', 'desconfiado', 'admirado', 'admirado', 'admirado', 'neutro', 'admirado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 26, canal: 'RETROSPECTIVA', img: '', cred: C1, table: null }, { "de": 3, ch: 1, canal: 'RETROSPECTIVA', img: '', cred: C1, table: null }, { "de": 5, ch: 2, canal: 'RETROSPECTIVA', img: '', cred: C2, table: null }, { "de": 7, ch: 3, canal: 'RETROSPECTIVA', img: '', cred: C3, table: null }, { "de": 9, ch: 4, canal: 'RETROSPECTIVA', img: '', cred: C4, table: null }, { "de": 11, ch: 26, canal: 'RETROSPECTIVA', img: '', cred: C5, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Lanchinho lidera entre as comuns', 'Jogador garante que previu a lista', 'Mítica do ano sai na sombra', 'Coleção do Burn segue sem organização'] },
};
})();
