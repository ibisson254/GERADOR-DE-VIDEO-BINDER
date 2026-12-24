// MB-EP50 · Seu amigo pelo que ele fala antes da partida (25/12/2026). Briefing do Muse; falas e textos à letra. Sem carta real, por desenho.
const EP = (() => {
const COR = 'incolor', CR = 'Conteúdo de fã não oficial. Magic: The Gathering é marca da Wizards of the Coast.';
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
const im = (n, x, y, w, extra = '') => `<img src="cards/am/${n}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;${extra}">`;
const clip = h => `<div style="${D}clip-path:inset(293px 17px 495px 17px round 44px)">${h}</div>`;
const T1 = (a, s = 96) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:150px;font-size:${s}px;line-height:148px;${cx}">${a}</div>`;
const T2 = (a, b, s1 = 104, s2 = s1) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:236px;${cx}padding-top:8px"><div style="font-size:${s1}px;line-height:110px">${a}</div><div style="font-size:${s2}px;line-height:110px">${b}</div></div>`;
const w_ = (t, T, f = 0) => Math.sin(2 * Math.PI * (t / T + f)), cl = q => Math.max(0, Math.min(1, q));
const cena = (k, a, b, fn) => quadros(k, a, b, (t, j) => clip(fn(t, j)));
const FU = n => im(n, 0, 0, 1080);
// o amigo sentado atrás da mesa (a base do desenho cai na borda da mesa)
const am = (m, t, o = {}) => { const { x = 540, w = 730, r = 0, s = 1, dx = 0, dy = 0 } = o, h = w * .94; return `<div style="${D}clip-path:inset(0 0 790px 0)">${im(m, x - w / 2 + dx, 1134 - h + dy + 14, w, `transform-origin:50% 100%;transform:rotate(${r.toFixed(2)}deg) scale(${s.toFixed(3)},${(s * (1 + .012 * w_(t, .8))).toFixed(3)})`)}</div>`; };
const G = (cx0, cy0, rot, s, h) => `<div style="${D}transform-origin:${cx0}px ${cy0}px;transform:rotate(${rot.toFixed(2)}deg) scale(${s.toFixed(3)})">${h}</div>`;
const TA = T2('SEU AMIGO', 'ANTES DA PARTIDA', 116, 100);
// 0 e 1 · a dupla no sofá
const t0 = em(0, 'já'), F1 = TA;
const F0 = TA + vis(0, t0, null, MESA) + cena(0, t0, Z(0), (t) => FU('fA') + am('malandro', t, { w: 650, r: 2 * w_(t, 1.2) }) + [0, 1, 2, 3, 4].map(i => { const q = ease_(cl((t - i * .09) / .22)); return `<div style="${D}transform-origin:${240 + i * 150}px 1290px;transform:translateY(${(260 * (1 - q)).toFixed(0)}px) rotate(${(-10 + i * 5 + 2 * w_(t, .9, i / 5)).toFixed(1)}deg)">${verso(175 + i * 150, 1195, 130, false)}</div>`; }).join('')) + vis(0, t0, null, TA);
// 2 · o deckzinho
const s2 = L_[2].start, t2 = em(2, 'montou'), TB = T1('É SÓ UM DECKZINHO', 92);
const F2 = MESA + cena(2, s2, t2, (t) => FU('fA') + am('sorriso', t, { r: 1.5 * w_(t, 1.4) }) + im('caixa', 540 - 170 + 8 * w_(t, .7), 1010 + 8 * w_(t, .5), 340)) + cena(2, t2, Z(2), (t, j) => { const q = ease_(cl(t / .4)), tr = t > .3 && t < .6 ? (j % 2 ? 9 : -9) : 0; return FU('fA') + am('malandro', t, { dy: -40 }) + `<div style="${D}transform:translate(${tr}px,${-tr}px)">` + G(540, 1330, 2 * w_(t, .9), (.35 + .65 * q) * (1 + .025 * w_(t, .6)), im('caixa_forte', 100, 660, 880)) + '</div>'; }) + TB;
const F3 = TB;
// 4 · não tem combo: os versos entram em órbita
const s4 = L_[4].start, t4 = em(4, 'ganha'), t4b = em(4, 'Com'), TC = T1('NÃO TEM COMBO', 104);
const dado = (x, y, w, r) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:${w * .2}px;background:#F4EFE4;border:9px solid #24140D;box-sizing:border-box;transform:rotate(${r}deg)">${[[.27, .27], [.73, .27], [.5, .5], [.27, .73], [.73, .73]].map(([a, b]) => `<div style="position:absolute;left:${(a * 100 - 10)}%;top:${b * 100 - 10}%;width:20%;height:20%;border-radius:50%;background:${VERM}"></div>`).join('')}</div>`;
const orb = (t, n, v, frente) => [...Array(n)].map((_, i) => { const a = 2 * Math.PI * (i / n + t * v), s = Math.sin(a), f = s > 0; if (f !== frente) return ''; const z = .8 + .25 * s, w = 150 * z; return `<div style="${D}transform-origin:${540 + 400 * Math.cos(a)}px ${880 + 150 * s}px;transform:rotate(${(18 * Math.cos(a)).toFixed(1)}deg)">${verso(540 + 400 * Math.cos(a) - w / 2, 880 + 150 * s - w * .7, w, frente)}</div>`; }).join('');
const F4 = MESA + cena(4, s4, t4, (t) => FU('fA') + am('inocente', t, { r: 2.5 * w_(t, 1.3) })) + cena(4, t4, Z(4), (t) => { const u = t + t4 - t4b, q = ease_(cl(t / .25)), n = u > 0 ? 9 : 4, v = u > 0 ? .75 : .45; return FU('fA') + orb(t, n, v, false) + am('malandro', t, { w: 700, s: 1 + (u > 0 ? .05 * Math.exp(-4 * u) : 0) }) + orb(t, n, v, true) + dado(430, 1160 - 260 * (1 - q), 220, 14 * w_(t, .8)); }) + TC;
const F5 = TC;
// 6 · diversão
const s6 = L_[6].start, t6 = em(6, 'fica'), TD = T2('EU JOGO', 'PRA ME DIVERTIR', 104, 104);
const F6 = MESA + cena(6, s6, t6, (t) => FU('fA') + am('sorriso', t, { w: 640, r: 5 * w_(t, .9), dy: -14 * Math.abs(w_(t, .9)) }) + [0, 1, 2].map(i => `<div style="${D}transform-origin:${330 + i * 210}px 1260px;transform:rotate(${-8 + i * 8}deg)">${verso(260 + i * 210, 1190 + 6 * w_(t, .7, i / 3), 140, false)}</div>`).join('')) + cena(6, t6, Z(6), (t, j) => { const tr = j % 2 ? 8 : -8; return FU('fV') + `<div style="${D}transform:translate(${t < .7 ? tr : tr / 3}px,0)">${am('bravo', t, { w: 640, s: 1.02 + .03 * w_(t, .4) })}</div>` + [...Array(9)].map((_, i) => { const vx = (i - 4) * 150, u = t * 1.25, x = 540 + vx * u * 1.3, y = 1250 - (1150 + (i * 97) % 300) * u + 1000 * u * u; return `<div style="${D}transform-origin:${x}px ${y}px;transform:rotate(${((i % 2 ? 1 : -1) * 340 * u + i * 20).toFixed(0)}deg)">${verso(x - 62, y - 87, 124, false)}</div>`; }).join(''); }) + TD;
const F7 = TD;
// 8 · tô fraco: bandeira branca e, depois, sete cartas na mão
const s8 = L_[8].start, t8 = em(8, 'está'), TE = T2('PODE ATACAR,', 'TÔ FRACO', 104, 112);
const leque = (t, q, y = 1330) => [...Array(7)].map((_, i) => { const a = (i - 3) * 11 * q; return `<div style="${D}transform-origin:540px ${y + 420}px;transform:translateY(${(420 * (1 - q)).toFixed(0)}px) rotate(${(a + 1.2 * w_(t, 1.1, i / 9)).toFixed(2)}deg)">${verso(540 - 122, y - 340, 244, false)}</div>`; }).join('');
const F8 = MESA + cena(8, s8, t8, (t) => FU('fA') + am('inocente', t, { x: 400, w: 640, r: 2 * w_(t, 1.2) }) + G(720, 1150, 9 * w_(t, .55), 1, im('bandeira', 670, 640, 330))) + cena(8, t8, Z(8), (t) => FU('fA') + am('malandro', t, { w: 640, dy: -20 }) + leque(t, ease_(cl(t / .35)))) + TE;
const F9 = TE;
// 10 · três da manhã
const s10 = L_[10].start, t10 = em(10, 'ainda'), t10b = em(10, 'três'), TF = T2('SÓ MAIS', 'UMA PARTIDA', 112, 112);
const relogio = (x, y, w, h) => { const c = w / 2, pont = (a, l, g, cor) => `<div style="position:absolute;left:${x + c - g / 2}px;top:${y + c - l}px;width:${g}px;height:${l}px;border-radius:${g}px;background:${cor};transform-origin:50% 100%;transform:rotate(${a.toFixed(1)}deg)"></div>`; return im('relogio', x, y, w) + pont(h * 30, w * .24, 18, '#24140D') + pont(h * 360, w * .36, 12, VERM) + `<div style="position:absolute;left:${x + c - 14}px;top:${y + c - 14}px;width:28px;height:28px;border-radius:50%;background:#24140D"></div>`; };
const F10 = MESA + cena(10, s10, Z(10), (t) => { const T0 = t + s10, h = 10 + 5 * ease_(cl((T0 - t10 + .3) / (t10b - t10 + .3))), so = T0 > t10, u = T0 - t10b, b = u > 0 ? .16 * Math.exp(-5 * u) : 0; return FU('fN') + am(so ? 'sono' : 'sorriso', t, { x: 440, w: 640, r: so ? 4 * w_(t, 1.6) : 2 * w_(t, .8), dy: so ? 16 : 0 }) + [0, 1, 2].map(i => verso(230 + i * 170, 1190 + 6 * w_(t, .9, i / 3), 130, false)).join('') + G(870, 760, 0, 1 + b, relogio(715, 605, 310, h)); }) + TF;
const F11 = TF;
// 12 · A ou B
const s12 = L_[12].start, t12 = em(12, 'B,'), painel = (y, l, a, b, on, cor, h) => `<div style="position:absolute;left:34px;top:${y}px;width:1012px;height:545px;border-radius:30px;overflow:hidden;background:rgba(40,40,46,.94);box-sizing:border-box;border:8px solid ${on ? cor : 'rgba(255,255,255,.18)'}">${h}<div style="position:absolute;left:30px;top:26px;width:150px;height:150px;border-radius:30px;background:${cor};color:#0B1017;text-align:center;font-size:126px;line-height:150px;${FT}">${l}</div><div style="position:absolute;left:30px;top:${b ? 218 : 270}px;color:#fff;font-size:${b ? 98 : 112}px;line-height:112px;text-shadow:0 4px 0 rgba(0,0,0,.6);white-space:nowrap;${FT}">${a}${b ? '<br>' + b : ''}</div></div>`;
const F12 = MESA + cena(12, s12, Z(12), (t) => { const on = t + s12 > t12; return painel(306, 'A', 'SOU EU', '', !on, AZUL, `<div style="position:absolute;right:26px;top:${(56 + 6 * w_(t, .8)).toFixed(0)}px;width:440px;height:391px;border-radius:24px;overflow:hidden;border:8px solid #24140D;box-sizing:border-box">${im('dupla', 0, 0, 440)}</div>`) + painel(872, 'B', 'É MEU', 'AMIGO', on, VERD, im('malandro', 500, 70 + 8 * w_(t, .7), 500, `transform-origin:50% 100%;transform:rotate(${(3 * w_(t, 1)).toFixed(1)}deg)`)); });
// 13 · toda a gente aponta para o amigo
const t13 = em(13, 'Quero');
const F13 = vis(13, t13, null, MESA) + cena(13, t13, Z(13) + .6, (t) => FU('fA') + am('inocente', t, { w: 800, dy: -30, r: 2.5 * w_(t, .5) }) + [['f1', 700, 760, 14], ['f2', 370, 900, 190], ['f3', 700, 1060, -14]].map(([n, x, y, a], i) => { const u = t - i * .16; if (u < 0) return ''; const d = 460 * (1 - ease_(cl(u / .22))) + 16 * w_(u, .5, i * .3); return `<img src="cards/ceia/${n}.png" style="position:absolute;width:1080px;left:${x - 18}px;top:${y - 111}px;transform-origin:18px 111px;transform:rotate(${a}deg) translateX(${d.toFixed(0)}px)${Math.abs(a) > 90 ? ' scaleY(-1)' : ''}">`; }).join(''));
return {
  id: 'ep50_antes_da_partida', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: '', cred: CR },
  legenda_paginas: 58,
  legenda_em: { 2: [[0, 'O que fala “é só um deckzinho”'], [t2, 'montou *o deck mais forte da mesa*.']], 4: [[0, 'O que fala “não tem combo”'], [t4, 'ganha no turno cinco. *Com combo*.']], 6: [[0, 'O que fala “jogo pra me divertir”'], [t6, 'fica bravo se perder *a primeira*.']], 8: [[0, 'O que fala “pode atacar, tô fraco”'], [t8, 'está com a mão *cheia de resposta*.']], 10: [[0, 'E o que fala “só mais uma partida”'], [t10, 'ainda está jogando *às três da manhã*.']], 12: [[0, 'A, *sou eu*.'], [t12, 'B, é *meu amigo*.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cuZ: { s: 2.12, cx: 386, cy: 610, tx: 540, ty: 930 } },
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cuB'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuZ'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuZ'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['rest', 'rest', 'other', 'cam', 'normal', 'x', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuZ'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'], ['shrug', 'finger', 'cam', 'other', 'up', 'flat', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'indignado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro', 'indignado', 'neutro', 'admirado', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 5, canal: 'HORÓSCOPO DE MAGIC', img: '', cred: CR, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Deckzinho vence a mesa outra vez', 'Jogador sem combo ganha com combo', 'Partida amigável termina em revanche', 'Mesa promete parar depois desta'] },
};
})();
