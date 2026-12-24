// MB-EP46 · Paga 1? (24/12/2026). Pacote lote01 ep2 (Drive), falas sem alterações. Três jogadores fora de cena (J, O, P) + Burn e Mana.
// Factos, conta e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0. Peças de tela como no MB-EP44.
const EP = (() => {
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const C_R = 'Na TV: Rhystic Study (Judge Gift Cards 2018), nº 7. Arte: Paul Scott Canavan.<br>' + CR;
const C_T = 'Rhystic Study: P. Scott Canavan. Sol Ring: T. Lunter. Cultivate: D. Zablockis.<br>Arcane Signet: J. Solano. ' + CR;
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
// aura oficial da Vitrine atrás de uma carta de largura w (quadros a 15 por segundo)
const aura = (x, y, w, q) => { const k = w / 920; return `<img src="cards/aura/azul_${String(q % 90).padStart(3, '0')}.webp" style="position:absolute;left:${x - 210 * k}px;top:${y - 210 * k}px;width:${1340 * k}px;height:${(920 * 1040 / 744 + 420) * k}px">`; };
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, a + (j + 1) * p - .004, fn(j * p, j))).join(''); };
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
const CAMS_ = { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cartaz: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 }, cuM: { s: 2.05, cx: 165, cy: 590, tx: 540, ty: 930 } };
const MESA = VEU(.66);
const placaU = '<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;';
// mão do dono do Rhystic: versos desenhados (não é o verso oficial); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .08}px;background:#1B1410;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><div style="position:absolute;left:7%;top:5%;right:7%;bottom:5%;border-radius:${w * .05}px;background:#6B4426"></div><div style="position:absolute;left:18%;top:17%;right:18%;bottom:17%;border-radius:50%;background:#B27B43;border:3px solid #2B1A0E;box-sizing:border-box"></div></div>`;
const mao = (n, novo, y = 1236) => { const w = 118, passo = Math.min(98, 620 / Math.max(1, n - 1)), x0 = 60; return `<div style="position:absolute;left:34px;top:${y - 22}px;width:1012px;height:${w * 1.4 + 44}px;${cx}"></div>` + [...Array(n)].map((_, j) => verso(x0 + j * passo, y, w, novo && j === n - 1)).join('') + `<div style="position:absolute;left:810px;top:${y + 4}px;width:226px;text-align:center;color:#fff;${FT}"><div style="font-size:27px;line-height:40px;white-space:nowrap">MÃO (EXEMPLO)</div><div style="font-size:112px;line-height:116px;color:${novo ? AZUL : '#fff'}">${n}</div></div>`; };
const PAGA = (z = 1, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:306px;height:124px;${cx}"></div><div style="position:absolute;left:34px;right:34px;top:306px;text-align:center;font-size:112px;line-height:120px;color:${cor};transform:scale(${z.toFixed(3)});${FT}">PAGA <span style="color:${AZUL}">1?</span></div>`;
const NAO = '<div style="position:absolute;left:34px;right:34px;top:306px;height:124px;' + cx + `font-size:100px;line-height:120px;color:${VERM}">NÃO PAGOU</div>`;
const pulsaT = (k, t) => anim(k, t, .3, q => PAGA(1 + .13 * Math.sin(Math.PI * q))) ;
// ---------- fala 0: a Rhystic bate na mesa, grande, com a pergunta já no quadro 0 ----------
const Z = k => fim(k), HX = 235, HY = 462, HW = 610, T0p = em(0, 'Paga');
const HYs = 466, HWs = 528, HXs = 275;
const maoTV = (n, novo) => `<div style="position:absolute;left:17px;top:1150px;width:1046px;height:267px;background:rgba(58,58,62,.92)"></div>` + [...Array(n)].map((_, j) => verso(40 + j * Math.min(130, 520 / Math.max(1, n - 1)), 1170, 158, novo && j === n - 1)).join('') + `<div style="position:absolute;left:760px;top:1164px;width:290px;text-align:center;color:#fff;${FT}"><div style="font-size:54px;line-height:62px">NA MÃO</div><div style="font-size:170px;line-height:170px;color:${novo ? AZUL : '#fff'}">${n}</div></div>`;
const FTV = `<div style="${D}background:radial-gradient(ellipse at 50% 45%,#1C3550,#0B1420 75%)"></div>`;
const bate0 = (t, j) => { const q = Math.min(1, t / .2), s = 1.32 - .32 * q * q, tr = t > .2 && t < .42 ? (j % 2 ? 7 : -7) : 0; return placaU + `transform-origin:540px 920px;transform:translate(${tr}px,${-tr}px) scale(${(s * (1 + .012 * w_(t, 1.4))).toFixed(3)})">${aura(CGX, CGY, CGW, j)}${carta('rhy', CGX, CGY, CGW)}</div>`; };
const F0 = MESA + quadros(0, 0, Z(0), bate0) + vis(0, null, T0p, PAGA()) + pulsaT(0, T0p) + vis(0, T0p + .3, null, PAGA());
// ---------- falas 1 a 4: a mágica do oponente à esquerda, a Rhystic à direita, a mão a crescer ----------
const CY = 520, CW = 478, CL = 44, CR_ = 558;
const nome = (h) => `<div style="position:absolute;left:${CL}px;top:462px;width:${CW}px;height:58px;font-size:36px;line-height:56px;${cx}">${h}</div><div style="position:absolute;left:${CR_}px;top:462px;width:${CW}px;height:58px;font-size:36px;line-height:56px;${cx}">DONO DA RHYSTIC</div>`;
const par = (k, a, b, img, viva) => quadros(k, a, b, (t, j) => aura(CR_, CY + 12, CW, j) + `${placaU}transform-origin:${CR_ + CW / 2}px 860px;transform:scale(${(1 + (viva ? .035 * Math.max(0, Math.sin(2 * Math.PI * t / .8)) : 0)).toFixed(3)})">${carta('rhy', CR_, CY + 12, CW)}</div>`) + img;
const joga = (k, img) => anim(k, L_[k].start, .27, q => { const e = ease_(q); return placaU + `transform:translateX(${Math.round(-560 * (1 - e))}px) rotate(${(-6 * (1 - e)).toFixed(1)}deg)">${carta(img, CL, CY + 12, CW)}</div>`; }) + vis(k, L_[k].start + .27, null, carta(img, CL, CY + 12, CW));
const duo = (t, j, img, n, viva, q = 1, e = 1) => FTV + `${placaU}transform:translateX(${(-700 * (1 - e)).toFixed(0)}px) rotate(${(-6 * (1 - e)).toFixed(1)}deg)">${carta(img, 40, 420, 490)}</div>` + `${placaU}transform-origin:795px 760px;transform:scale(${(1 + .02 * w_(t, .8)).toFixed(3)})">${aura(550, 420, 490, j)}${carta('rhy', 550, 420, 490)}</div>` + maoTV(n, viva);
const opo = (k, img, n, quem) => { const a = L_[k].start + .2; return naTV(k, a, Z(k), (t, j) => duo(t, j, img, n, false, 1, ease_(cl(t / .27)))) + vis(k, null, L_[k].start + .3, PAGA()) + pulsaT(k, L_[k].start + .3) + vis(k, L_[k].start + .6, null, PAGA()); };
const perg = (k, img, n, quem) => { const s = L_[k].start, tn = s + L_[k].dur + .12, tc = tn + .28;
  return MESA + par(k, s, Z(k), '', true) + vis(k, null, tn, carta(img, CL, CY + 12, CW)) + vis(k, tn, null, carta(img, CL, CY + 12, CW, 'filter:brightness(.5);')) + nome(quem)
    + vis(k, null, s + .02, PAGA()) + pulsaT(k, s + .02) + vis(k, s + .32, tn, PAGA()) + vis(k, tn, null, NAO) + vis(k, null, tc, mao(n, false)) + vis(k, tc, null, mao(n + 1, true)); };
const F1 = opo(1, 'sol', 4, 'OPONENTE 1'), F2 = perg(2, 'sol', 4, 'OPONENTE 1'), F3 = opo(3, 'cult', 5, 'OPONENTE 2'), F4 = perg(4, 'cult', 5, 'OPONENTE 2');
// ---------- fala 5: Burn na sala; depois três mágicas, ninguém pagou ----------
const T5 = em(5, 'Todo'), T5b = em(5, 'um de'), TR = [['sol', 'OPONENTE 1'], ['cult', 'OPONENTE 2'], ['signet', 'OPONENTE 3']], TW = 326, TX = j => 34 + j * 343;
const topoNP = `<div style="position:absolute;left:34px;right:34px;top:306px;height:124px;font-size:100px;line-height:120px;${cx}">NINGUÉM PAGA</div>`;
const F5 = vis(5, null, T5, topoNP) + vis(5, T5, null, MESA + topoNP + TR.map(([i, n], j) => `<div style="position:absolute;left:${TX(j)}px;top:560px;width:${TW}px;height:58px;font-size:34px;line-height:56px;${cx}">${n}</div>`).join(''))
  + TR.map(([i], j) => { const t = T5 + .05 + j * .16; return anim(5, t, .2, q => placaU + `transform:translateY(${Math.round(260 * (1 - ease_(q)))}px)">${carta(i, TX(j), 640, TW)}</div>`) + vis(5, t + .2, null, carta(i, TX(j), 640, TW)); }).join('')
  + TR.map((_, j) => vis(5, T5b + j * .3, null, `<div style="position:absolute;left:${TX(j)}px;top:1112px;width:${TW}px;height:84px;font-size:44px;line-height:82px;color:${VERM};${cx.replace('color:#fff;', '')}">NÃO PAGOU</div>`)).join('')
  + vis(5, T5, T5b, mao(6, false)) + vis(5, T5b, null, mao(7, true));
// ---------- fala 6: «Faz.» na sala; a mão enche, uma carta de cada vez ----------
const T6 = em(6, 'Ele'), FIM6 = Z(6), N0 = 7, N1 = 16, passo6 = (FIM6 - .25 - T6) / (N1 - N0);
const leque = (n) => [...Array(n)].map((_, j) => { const u = n > 1 ? j / (n - 1) - .5 : 0, a = u * Math.min(48, 7 * n); return `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1560px;transform:rotate(${a.toFixed(1)}deg)">${verso(430, 640, 220, j === n - 1)}</div>`; }).join('');
const topoM = `<div style="position:absolute;left:34px;right:34px;top:306px;height:124px;font-size:80px;line-height:120px;${cx}">ELE COMPROU A MESA</div>`;
const F6 = vis(6, T6, null, MESA + topoM) + [...Array(N1 - N0 + 1)].map((_, j) => vis(6, T6 + j * passo6, j < N1 - N0 ? T6 + (j + 1) * passo6 : null, leque(N0 + j) + `<div style="position:absolute;left:270px;top:1130px;width:540px;height:210px;${cx}"><div style="font-size:38px;line-height:52px;padding-top:8px">EXEMPLO · CARTAS NA MÃO</div><div style="font-size:138px;line-height:140px;color:${AZUL}">${N0 + j}</div></div>`)).join('');
// ---------- fala 7: a carta grande, a linha acesa; volta à sala para a TV desligar ----------
const T7a = em(7, 'Ela'), T7b = L_[7].start + L_[7].dur + .02;
const F7 = vis(7, null, T7a, MESA) + quadros(7, L_[7].start, T7a, (t, j) => grandeC('rhy', 'azul', t, j)) + naTV(7, T7a, Z(7) + .6, (t, j) => FTV + grandeC(t > .5 ? 'rhy_hl' : 'rhy', 'azul', t + .3, j, { x: 225, y: 400, w: 630, s: 1 + .05 * Math.max(0, w_(t, .9)) })) + vis(7, null, T7a, PAGA()) + anim(7, T7a, .35, q => PAGA(1 + .1 * Math.sin(Math.PI * q))) + vis(7, T7a + .35, null, PAGA());
const seg = (f, t, img, z) => ({ fala: f, "de": t == null ? 0 : fr(f, t), img: `cards/${img}.png`, aura: 'azul', ...(z || {}) });
const BAIXA = '<style>#sub{transform:translateY(70px)}</style>';
return {
  id: 'ep46_paga_1',
  bug: 'TV SAL',
  poster: 'encantamento',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/rhy.png', cred: C_R },
  legenda_paginas: 58,
  legenda_em: { 0: [[0, 'Rhystic Study. *Paga um?*']], 5: [[0, '*Ninguém paga.*'], [T5, 'Todo mundo acha que *um de mana* não faz falta.']], 6: [[0, '*Faz.*'], [T6, 'Ele comprou a mesa inteira, *um por um*.']], 7: [[0, 'A carta mais *educada* do Commander.'], [T7a, 'Ela só *pergunta*.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: CAMS_,
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],             // 0 J Rhystic na mesa
    ['point_tv', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 1 O Sol Ring
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],             // 2 J paga um?
    ['point_tv', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 3 P Ramp
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],             // 4 J paga um?
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 5 B ninguém paga (rosto → três cartas)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],         // 6 M faz (rosto → mão)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],            // 7 B educada (prova)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'neutro', 'neutro', 'neutro', 'neutro', 'desconfiado', 'desconfiado', 'admirado'],
  inserts: [],
  canais: [
    { de: 0, ch: 1, canal: 'PAGA 1?', img: '', cred: C_T, meter: null, table: null },
    { "de": 1, ch: 2, canal: 'OPONENTE 1', img: '', cred: C_T, meter: null, table: null },
    { "de": 3, ch: 3, canal: 'OPONENTE 2', img: '', cred: C_T, meter: null, table: null },
    { "de": 7, ch: 1, canal: 'PAGA 1?', img: '', cred: C_R, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Mesa inteira economiza um de mana', 'Jogador educado pergunta pela décima vez', 'Oponente diz que agora vai pagar', 'Mão cheia: dono da carta pede sleeves emprestadas'],
  },
};
})();
