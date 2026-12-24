// MB-EP51 · A carta mais vendida de 2026 na LigaMagic (26/12/2026). Briefing do Muse; falas e textos à letra.
const EP = (() => {
const COR = 'incolor', CR = 'Ranking: LigaMagic, 23/12/2026. © Wizards of the Coast. Conteúdo de fã não oficial.';
const c_ = a => 'Artes: ' + a + '.<br>' + CR;
const C1 = c_('Irina Nordsol; Nicholas Gregory; Carlos Palma Cruchaga'), C2 = c_('Randy Gallegos; Iris Compiet'), C3 = c_('Raluca Marinescu; Caio Monteiro; Aurore Folny'), C4 = c_('Olivier Bernard; Jesper Ejsing; Nils Hamm'), C5 = c_('Irina Nordsol; Randy Gallegos; Raluca Marinescu; Olivier Bernard');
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

const D = 'position:absolute;left:0;top:0;width:1080px;height:1920px;', VERD = '#3DDC97', AMB = '#FFD84A';
const clip = h => `<div style="${D}clip-path:inset(293px 17px 473px 17px round 44px)">${h}</div>`;
const T1 = (a, s = 96) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:150px;font-size:${s}px;line-height:148px;${cx}">${a}</div>`;
const T2 = (a, b, s1 = 104, s2 = s1, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:306px;height:222px;${cx}padding-top:4px"><div style="font-size:${s1}px;line-height:104px;color:${cor}">${a}</div><div style="font-size:${s2}px;line-height:108px">${b}</div></div>`;
const w_ = (t, T, f = 0) => Math.sin(2 * Math.PI * (t / T + f)), cl = q => Math.max(0, Math.min(1, q)), mix = (a, b, q) => a + (b - a) * q;
const cena = (k, a, b, fn) => quadros(k, a, b, (t, j) => clip(fn(t, j)));
const LUZ = { azul: '92,180,255', verde: '98,216,126', branco: '255,240,200', preto: '142,92,208', boros: '255,140,90', simic: '90,220,200', incolor: '230,234,240' };
const grande = (img, cor, x, y, w, t, j, s = 1, r = 0) => `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:rotate(${r.toFixed(2)}deg) scale(${(s * (1 + .014 * w_(t, 1.3))).toFixed(3)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`;
const lugar = (n, img, cor, x, y, w, u) => { if (u < 0) return ''; const q = ease_(cl(u / .24)); return `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translateX(${(460 * (1 - q)).toFixed(0)}px) scale(${(1 + .018 * w_(u, 1.1)).toFixed(3)})">${carta(img, x, y, w, `border-radius:${w * .047}px;box-shadow:0 0 34px 10px rgba(${LUZ[cor]},.75);`)}<div style="position:absolute;left:${x - 34}px;top:${(y + w * 1.398 - 66).toFixed(0)}px;width:104px;height:84px;border-radius:20px;background:#17171b;border:6px solid #fff;box-sizing:border-box;color:#fff;text-align:center;font-size:54px;line-height:72px;${FT}">${n}º</div></div>`; };
// carta n.º 1 ao centro; quando entram as seguintes, encosta à esquerda
const podio = (k, img, cor, seg) => { const s0 = L_[k].start; return cena(k, s0, Z(k), (t, j) => { const T0 = t + s0, u = T0 - seg[0][3], q = ease_(cl(u / .28)), b = .16 * Math.exp(-9 * t), w = mix(610, 540, q), x = mix(235, 52, q), y = mix(552, 590, q); return grande(img, cor, x, y, w, t, j, 1 + b, 0) + seg.map(([n, im, c, at], i) => seg.length > 1 ? lugar(n, im, c, 700, 552 + i * 440, 300, T0 - at) : lugar(n, im, c, 676, 700, 344, T0 - at)).join(''); }); };
// 0 · a n.º 1 domina o ecrã
const s0 = L_[0].start, t0 = em(0, 'não'), TA = T2('A CARTA MAIS', 'VENDIDA DE 2026', 108, 104);
const f0 = (t, j) => { const u = t - t0, b = u > 0 ? .05 * Math.exp(-6 * u) : 0; return grande('snack', 'dimir', 235, 552, 610, t, j, 1 + b, u > 0 && u < .35 ? (j % 2 ? 1.6 : -1.6) : 1.2 * w_(t, 1.8)); };
const F0 = MESA + vis(0, null, .02, clip(f0(0, 0))) + cena(0, 0, Z(0), f0) + TA, F1 = TA;
// 2 · É COMUM
const s2 = L_[2].start, F2 = MESA + cena(2, s2, Z(2), (t, j) => grande('snack', 'dimir', 205, 480, 670, t, j, 1 + .22 * Math.exp(-9 * t), t < .3 ? (j % 2 ? 1.5 : -1.5) : 0)) + T1('É <span style="color:' + AMB + '">COMUM</span>', 132);
const N1 = T2('COMUM Nº 1:', 'SNEAKY SNACKER', 88, 104, '#E6E6EA'), N2 = T2('INCOMUM Nº 1:', 'REQUITING HEX', 88, 112, '#C9D6E2'), N3 = T2('RARA Nº 1:', 'PRACTICED OFFENSE', 88, 94, '#F0CF7A'), N4 = T2('MÍTICA Nº 1:', 'MOONSHADOW', 88, 120, '#FF9A5C');
const F3 = MESA + podio(3, 'snack', 'dimir', [[2, 'cam', 'azul', em(3, 'Sewer')], [3, 'charm', 'branco', em(3, 'Thraben')]]) + N1, F4 = N1;
const F5 = MESA + podio(5, 'hex', 'preto', [[2, 'snare', 'azul', em(5, 'Spell')]]) + N2, F6 = N2;
const F7 = MESA + podio(7, 'off', 'branco', [[2, 'flock', 'azul', em(7, 'Sunderflock')], [3, 'speaker', 'verde', em(7, 'Formidable')]]) + N3, F8 = N3;
const F9 = MESA + podio(9, 'moon', 'preto', [[2, 'wist', 'simic', em(9, 'Wistfulness')], [3, 'bloom', 'verde', em(9, 'Bloom')]]) + N4, F10 = N4;
// 11 · as quatro
const s11 = L_[11].start, t11 = em(11, 'qual'), Q4 = [['snack', 'dimir', 180, 478], ['hex', 'preto', 560, 478], ['off', 'branco', 180, 962], ['moon', 'preto', 560, 962]], TQ = T1('VOCÊ COMPROU QUAL?', 82);
const F11 = MESA + cena(11, s11, Z(11), (t, j) => Q4.map(([im, c, x, y], i) => { const u = t - i * .13; if (u < 0) return ''; const v = t + s11 - t11, on = v > 0 && Math.floor(v / .22) % 4 === i; return grande(im, c, x, y, 332, t + i * .3, j, (1.25 - .25 * ease_(cl(u / .2))) * (on ? 1.06 : 1)); }).join('')) + TQ, F12 = TQ;
// 13 · A ou B
const s13 = L_[13].start, t13 = em(13, 'B,'), painel = (y, l, a, on, cor, h) => `<div style="position:absolute;left:34px;top:${y}px;width:1012px;height:545px;border-radius:30px;overflow:hidden;background:rgba(40,40,46,.94);box-sizing:border-box;border:8px solid ${on ? cor : 'rgba(255,255,255,.18)'}">${h}<div style="position:absolute;left:30px;top:26px;width:150px;height:150px;border-radius:30px;background:${cor};color:#0B1017;text-align:center;font-size:126px;line-height:150px;${FT}">${l}</div><div style="position:absolute;left:30px;top:226px;color:#fff;font-size:88px;line-height:104px;text-shadow:0 4px 0 rgba(0,0,0,.7);white-space:nowrap;${FT}">${a}</div></div>`;
const F13 = MESA + cena(13, s13, Z(13), (t, j) => { const on = t + s13 > t13, mini = (g) => [['snack', 'dimir'], ['hex', 'preto'], ['off', 'branco'], ['moon', 'preto']].map(([im, c], i) => { const x = 496 + i * 104, y = 124 + 10 * w_(t, .9, i / 4); return `<div style="${D}transform-origin:${x + 125}px ${y + 250}px;transform:rotate(${-9 + i * 6}deg);${g}">${carta(im, x, y, 214)}</div>`; }).join('');
  return painel(306, 'A', 'EU<br>COMPREI', !on, AZUL, mini('')) + painel(872, 'B', 'NUNCA<br>VI', on, VERD, mini('filter:brightness(0) drop-shadow(0 0 5px rgba(255,255,255,.85));') + `<div style="position:absolute;left:570px;top:110px;width:330px;text-align:center;font-size:330px;line-height:330px;color:${VERD};-webkit-text-stroke:14px #14161c;paint-order:stroke fill;transform:scale(${(1 + .05 * w_(t, .8)).toFixed(3)});${FT}">?</div>`); });
return {
  id: 'ep51_mais_vendida', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/snack.png', cred: C1 },
  legenda_paginas: 58,
  legenda_em: { 3: [[0, 'Comum número um: *Sneaky Snacker*.'], [em(3, 'Na frente'), 'Na frente de Sewer-veillance Cam e Thraben Charm.']], 5: [[0, 'Incomum número um: *Requiting Hex*.'], [em(5, 'Spell'), 'Spell Snare em segundo.']], 7: [[0, 'Rara número um: *Practiced Offense*.'], [em(7, 'Sunderflock'), 'Sunderflock em segundo, Formidable Speaker em terceiro.']], 9: [[0, 'E a mítica mais vendida: *Moonshadow*.'], [em(9, 'Wistfulness'), 'Wistfulness em segundo, Bloom Tender em terceiro.']], 11: [[0, 'Retrospectiva da LigaMagic.'], [em(11, 'Você'), 'Você comprou *qual dessas*?']], 13: [[0, 'A, *eu comprei*.'], [t13, 'B, *nunca vi* na vida.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cuZ: { s: 2.12, cx: 386, cy: 610, tx: 540, ty: 930 } },
  pose: [
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuZ'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'other', 'cam', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuZ'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'finger', 'cam', 'other', 'up', 'flat', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['desconfiado', 'desconfiado', 'admirado', 'admirado', 'admirado', 'neutro', 'admirado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro', 'indignado', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 26, canal: 'RETROSPECTIVA', img: 'cards/snack.png', cred: C1, meter: null, table: null }, { "de": 5, ch: 26, canal: 'RETROSPECTIVA', img: 'cards/hex.png', cred: C2, meter: null, table: null }, { "de": 7, ch: 26, canal: 'RETROSPECTIVA', img: 'cards/off.png', cred: C3, meter: null, table: null }, { "de": 9, ch: 26, canal: 'RETROSPECTIVA', img: 'cards/moon.png', cred: C4, meter: null, table: null }, { "de": 11, ch: 26, canal: 'RETROSPECTIVA', img: 'cards/snack.png', cred: C5, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Lanchinho lidera entre as comuns', 'Jogador garante que previu a lista', 'Bloom Tender sobe ao pódio', 'Coleção do Burn segue sem organização'] },
};
})();
