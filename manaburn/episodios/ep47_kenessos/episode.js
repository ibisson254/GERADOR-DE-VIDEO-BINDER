// MB-EP47 · Kenessos (24/12/2026). Pauta do prompt mestre, item 6. Preços com fonte e data no ecrã; sem conselho de compra.
const EP = (() => {
const COR = 'azul', CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const C_K = 'Na TV: Kenessos, Priest of Thassa (Jumpstart 2022), nº 13. Arte: Joshua Raphael.<br>' + CR;
const C_P = 'Preços: Draftsim (22/12/2026), MTG Rocks (22/11/2026), Scryfall (24/12/2026).<br>Arte: Joshua Raphael. ' + CR;
const C_L = 'Stormtide Leviathan (Commander Legends), nº 407. Arte: Karl Kopinski.<br>Kenessos: Joshua Raphael. ' + CR;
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
const aura = (x, y, w, q, cor = COR) => { const k = w / 920; return `<img src="cards/aura/${cor}_${String(q % 90).padStart(3, '0')}.webp" style="position:absolute;left:${x - 210 * k}px;top:${y - 210 * k}px;width:${1340 * k}px;height:${(920 * 1040 / 744 + 420) * k}px">`; };
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, a + (j + 1) * p - .004, fn(j * p, j))).join(''); };
const placaU = '<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;';
// mão do dono do Rhystic: versos desenhados (não é o verso oficial); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .08}px;background:#1B1410;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><div style="position:absolute;left:7%;top:5%;right:7%;bottom:5%;border-radius:${w * .05}px;background:#6B4426"></div><div style="position:absolute;left:18%;top:17%;right:18%;bottom:17%;border-radius:50%;background:#B27B43;border:3px solid #2B1A0E;box-sizing:border-box"></div></div>`;
const mao = (n, novo, y = 1236) => { const w = 118, passo = Math.min(98, 620 / Math.max(1, n - 1)), x0 = 60; return `<div style="position:absolute;left:34px;top:${y - 22}px;width:1012px;height:${w * 1.4 + 44}px;${cx}"></div>` + [...Array(n)].map((_, j) => verso(x0 + j * passo, y, w, novo && j === n - 1)).join('') + `<div style="position:absolute;left:810px;top:${y + 4}px;width:226px;text-align:center;color:#fff;${FT}"><div style="font-size:27px;line-height:40px;white-space:nowrap">MÃO (EXEMPLO)</div><div style="font-size:112px;line-height:116px;color:${novo ? AZUL : '#fff'}">${n}</div></div>`; };
const Z = k => fim(k);
const T = (h, size = 104, cor = '#fff') => TT(h, Math.min(size, 104), { cor });
const rod = (h, y = 1300, size = 40) => `<div style="position:absolute;left:34px;right:34px;top:${y}px;height:84px;font-size:${size}px;line-height:82px;${cx}">${h}</div>`;
const chama = (k, t, h, y = 300) => anim(k, t, .3, q => `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px ${y + 75}px;transform:scale(${(1 + .1 * Math.sin(Math.PI * q)).toFixed(3)})">${h}</div>`);
const viva = (k, a, b, img, x, y, w, cor = COR) => quadros(k, a, b, (t, j) => `${placaU}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:scale(${(1 + .015 * Math.sin(2 * Math.PI * t / 1.4)).toFixed(3)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`);
const bate = (k, a, b, img, x, y, w, cor = COR) => quadros(k, a, b, (t, j) => { const q = Math.min(1, t / .2), s = 1.32 - .32 * q * q, tr = t > .2 && t < .42 ? (j % 2 ? 7 : -7) : 0; return `${placaU}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translate(${tr}px,${-tr}px) scale(${(s * (1 + .012 * Math.sin(2 * Math.PI * t / 1.4))).toFixed(3)})">${aura(x, y, w, j, cor)}${carta(img, x, y, w)}</div>`; });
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
const MESA = VEU(.66), TELA0 = `<div style="${D}background:radial-gradient(ellipse at 50% 45%,#1C3550,#0B1420 75%)"></div>`;
const dentroTV = (k, a, b, h) => vis(k, a, b >= Z(k) ? null : b, naTVem(k, (a + Math.min(b, L_[k].start + L_[k].dur)) / 2, TELA0 + h));
const BAIXA = '<style>#sub{transform:translateY(70px)}</style>';

const AM = '#fff', VD = '#62D87E';
// 0 · o preço bate na mesa
const M0 = L_[0].start + L_[0].dur * .56;
const F0 = MESA.replace('<div', `<div data-some="${fr(0, M0)}"`) + bate(0, 0, M0, 'ken', 240, 456, 600) + naTV(0, M0, Z(0), (t, j) => TELA0 + grandeC('ken', 'azul', t + 1, j, { x: 215, y: 400, w: 650 })) + T('US$ 37,94') + chama(0, M0, T('US$ 37,94')) + vis(0, null, M0, rod('Draftsim · 22/12/2026', 1310));
// 1 · duas barras: 8,02 → 37,94
const T1 = em(1, 'No'), T1b = em(1, 'custava'), BY = 1210, ALT = 640;
const barra = (x, v, cor, q = 1) => { const h = ALT * v / 37.94 * q; return `<div style="position:absolute;left:${x}px;top:${BY - h}px;width:300px;height:${h}px;background:${cor === '#fff' ? VD : cor};border-radius:14px 14px 0 0;box-shadow:0 0 30px rgba(0,0,0,.5)"></div>`; };
const val = (x, v, h, cor) => `<div style="position:absolute;left:${x - 80}px;top:${BY - ALT * v / 37.94 - 96}px;width:460px;text-align:center;color:${cor};font-size:92px;white-space:nowrap;line-height:92px;text-shadow:0 3px 0 #000;${FT}">${h}</div>`;
const leg = (x, a, b) => `<div style="position:absolute;left:${x - 80}px;top:${BY + 10}px;width:460px;height:180px;color:#fff;text-align:center;font-size:66px;line-height:74px;${FT}">${a}<br><span style="font-size:54px;color:#C9D6E6">${b}</span></div>`;
const F1 = vis(1, null, T1, MESA) + quadros(1, L_[1].start, T1, (t, j) => grandeC('ken', 'azul', t, j)) + T('KENESSOS')
  + dentroTV(1, T1, Z(1), leg(150, '29/10/26', 'MTG Rocks') + leg(630, '22/12/26', 'Draftsim') + `<div style="position:absolute;left:60px;top:${BY}px;width:960px;height:5px;background:#C9D6E6"></div>`
    + anim(1, T1, .3, q => barra(630, 37.94, AM, ease_(q))) + vis(1, T1 + .3, null, barra(630, 37.94, AM) + val(630, 37.94, 'US$ 37,94', AM))
    + anim(1, T1b, .25, q => barra(150, 8.02, AZUL, ease_(q))) + vis(1, T1b + .25, null, barra(150, 8.02, AZUL) + val(150, 8.02, 'US$ 8,02', AZUL)))
  + vis(1, T1, null, rod('Hoje, 24/12: cerca de US$ 29 (Scryfall)', 1318, 42));
const F2 = '';
// 3 · a habilidade, grande
const T3 = em(3, 'Se for');
const tipos = `<div style="position:absolute;left:34px;right:34px;top:306px;height:150px;font-size:54px;line-height:72px;${cx}color:${AZUL}">KRAKEN · LEVIATHAN<br>OCTOPUS · SERPENT</div>`;
const F3 = vis(3, null, T3, T('OLHA O TOPO', 104)) + chama(3, T3, tipos) + vis(3, T3 + .3, null, tipos);
// 4 · o Leviathan de 8 entra por 4
const T4a = em(4, 'oito'), T4b = em(4, 'Entrou'), s4 = L_[4].start;
const T4q = em(4, 'quatro'), OITO = T('CUSTA <span style="color:' + VERM + '">8</span>'), QUATRO = T('ENTROU POR <span style="color:' + VD + '">4</span>', 96);
const F4 = vis(4, null, T4b, MESA) + quadros(4, s4, T4b, (t, j) => `<div style="${D}transform:translateY(${Math.round(-900 * (1 - ease_(cl(t / .3))))}px)">${grandeC('lev', 'azul', t + .3, j)}</div>`)
  + naTV(4, T4b, Z(4), (t, j) => TELA0 + grandeC('ken', 'azul', t + 1, j, { x: 40, y: 640, w: 400 }) + `<div style="${D}transform:translate(${Math.round(500 * (1 - ease_(cl(t / .3))))}px,0)">${carta('lev', 440, 400, 600)}</div>`)
  + vis(4, null, T4b, OITO) + vis(4, T4b, T4q, T('ENTROU POR…', 96)) + chama(4, T4q, QUATRO) + vis(4, T4q + .3, null, QUATRO);
// 5 · uma impressão só
const T5 = em(5, 'Jumpstart');
const F5 = vis(5, null, T5, T('1 IMPRESSÃO EM PAPEL', 80)) + vis(5, T5, null, MESA) + quadros(5, T5, Z(5), (t, j) => grandeC('ken', 'azul', t, j, { x: 240, y: 456, w: 600 })) + chama(5, T5, T('JUMPSTART 2022', 100)) + vis(5, T5 + .3, null, T('JUMPSTART 2022', 100)) + vis(5, T5, null, rod('Única impressão em papel · Scryfall, 24/12/2026', 1312, 38));
const F6 = '';
// 7 · lista vazada: rumor
const T7 = em(7, 'não'), T7b = em(7, 'rumor');
const folha = `<div style="position:absolute;left:150px;top:500px;width:780px;height:760px;background:#EFE9DA;border-radius:18px;box-shadow:0 18px 50px rgba(0,0,0,.6);color:#1B1B1F;${FT}"><div style="font-size:46px;line-height:60px;padding:34px 44px 0">LISTA QUE VAZOU</div><div style="font-size:30px;line-height:40px;padding:0 44px;color:#5B5B62">precon «Terrors of the Abyss» · via Draftsim</div>${[0, 1, 2, 3, 4, 5].map(j => `<div style="position:absolute;left:44px;top:${190 + j * 62}px;width:${[560, 470, 610, 520, 430, 580][j]}px;height:26px;border-radius:13px;background:#C9C1AE"></div>`).join('')}<div style="position:absolute;left:44px;top:590px;font-size:62px;line-height:90px">KENESSOS</div></div>`;
const F7g = folha + anim(7, T7, .2, q => `<div style="position:absolute;left:560px;top:1094px;width:330px;height:92px;background:${VERM};border-radius:14px;color:#fff;text-align:center;font-size:62px;line-height:90px;transform:scale(${(1.5 - .5 * q).toFixed(2)});${FT}">NÃO</div>`) + vis(7, T7 + .2, null, `<div style="position:absolute;left:560px;top:1094px;width:330px;height:92px;background:${VERM};border-radius:14px;color:#fff;text-align:center;font-size:62px;line-height:90px;${FT}">NÃO</div>`)
  + vis(7, T7b, null, `<div style="position:absolute;left:240px;top:740px;width:600px;height:180px;border:12px solid ${VERM};border-radius:20px;color:${VERM};background:rgba(239,233,218,.9);text-align:center;font-size:140px;line-height:160px;box-sizing:border-box;transform:rotate(-9deg);${FT}">RUMOR</div>`);
const F7 = T('NO PRECON NOVO?', 96) + dentroTV(7, L_[7].start + .2, Z(7), `<div style="${D}transform-origin:540px 870px;transform:scale(1.28)">${F7g}</div>`);
const F8 = '';
const seg = (f, t, img, z) => ({ fala: f, "de": t == null ? 0 : fr(f, t), img: `cards/${img}.png`, aura: 'azul', ...(z || {}) });
return {
  id: 'ep47_kenessos', bug: 'TV SAL', poster: 'criatura',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/ken.png', cred: C_K },
  legenda_paginas: 58,
  legenda_em: { 1: [[0, 'Kenessos.'], [T1, 'No fim de outubro, custava *oito*.']], 3: [[0, 'Olha o *topo* do deck.'], [T3, 'Se for *monstro do mar*, entra direto em jogo.']], 4: [[0, 'Esse aqui custa *oito*!'], [T4b, 'Entrou por *quatro*?!']], 5: [[0, 'E ele só saiu numa coleção.'], [T5, '*Jumpstart 2022*.']] },
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 476, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [seg(3, T3, 'ken_hl')] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: CAMS_,
  pose: [
    ['point_tv', 'rest', 'cam', 'tv', 'up', 'flat', 'tv'],
    ['point_tv', 'finger', 'tv', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'flat', 'cartaz'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['point_tv', 'finger', 'tv', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'down', 'other', 'normal', 'x', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['admirado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro', 'desconfiado', 'desconfiado', 'indignado'],
  inserts: [],
  canais: [{ de: 0, ch: 13, canal: 'KENESSOS', img: '', cred: C_P, meter: null, table: null }, { "de": 4, ch: 8, canal: 'KENESSOS', img: '', cred: C_L, meter: null, table: null }, { "de": 5, ch: 13, canal: 'KENESSOS', img: '', cred: C_K, meter: null, table: null }, { "de": 7, ch: 26, canal: 'RUMOR', img: '', cred: C_K, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Tritão sobe mais do que a maré', 'Homem procura na caixa a carta que trocou', 'Lista vazada continua a ser só rumor', 'Refrigerante de 2022 também valorizou'] },
};
})();
