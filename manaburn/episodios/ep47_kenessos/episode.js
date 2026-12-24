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

const AM = '#FFD84A', VD = '#62D87E';
// 0 · o preço bate na mesa
const F0 = MESA + bate(0, 0, Z(0), 'ken', 260, 474, 560) + T('US$ 37,94', 132, AM) + rod('Draftsim · 22/12/2026', 1284);
// 1 · duas barras: 8,02 → 37,94
const T1 = em(1, 'No'), T1b = em(1, 'custava'), BY = 1180, ALT = 560;
const barra = (x, v, cor, q = 1) => { const h = ALT * v / 37.94 * q; return `<div style="position:absolute;left:${x}px;top:${BY - h}px;width:300px;height:${h}px;background:${cor};border-radius:14px 14px 0 0;box-shadow:0 0 30px rgba(0,0,0,.5)"></div>`; };
const val = (x, v, h, cor) => `<div style="position:absolute;left:${x - 80}px;top:${BY - ALT * v / 37.94 - 96}px;width:460px;text-align:center;color:${cor};font-size:80px;line-height:88px;text-shadow:0 3px 0 #000;${FT}">${h}</div>`;
const leg = (x, a, b) => `<div style="position:absolute;left:${x - 80}px;top:${BY + 10}px;width:460px;height:104px;color:#fff;text-align:center;font-size:42px;line-height:50px;${FT}">${a}<br><span style="font-size:32px;color:#C9D6E6">${b}</span></div>`;
const F1 = MESA + vis(1, null, T1, viva(1, L_[1].start, T1, 'ken', 260, 474, 560) + T('KENESSOS', 112))
  + vis(1, T1, null, T('KENESSOS', 112) + leg(150, '29/10/2026', 'MTG Rocks') + leg(630, '22/12/2026', 'Draftsim') + `<div style="position:absolute;left:60px;top:${BY}px;width:960px;height:5px;background:#C9D6E6"></div>`)
  + anim(1, T1, .3, q => barra(630, 37.94, AM, ease_(q))) + vis(1, T1 + .3, null, barra(630, 37.94, AM) + val(630, 37.94, 'US$ 37,94', AM))
  + anim(1, T1b, .25, q => barra(150, 8.02, AZUL, ease_(q))) + vis(1, T1b + .25, null, barra(150, 8.02, AZUL) + val(150, 8.02, 'US$ 8,02', AZUL))
  + vis(1, T1, null, rod('Hoje, 24/12: cerca de US$ 29 (Scryfall)', 1318, 42));
const F2 = '';
// 3 · a habilidade, grande
const T3 = em(3, 'Se for');
const tipos = `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;font-size:54px;line-height:72px;${cx}color:${AZUL}">KRAKEN · LEVIATHAN<br>OCTOPUS · SERPENT</div>`;
const F3 = vis(3, null, T3, T('OLHA O TOPO', 104)) + chama(3, T3, tipos) + vis(3, T3 + .3, null, tipos);
// 4 · o Leviathan de 8 entra por 4
const T4a = em(4, 'oito'), T4b = em(4, 'Entrou'), s4 = L_[4].start;
const F4 = MESA + viva(4, s4, Z(4), 'ken', 34, 700, 330) + anim(4, s4 + .02, .3, q => `${placaU}transform:translateY(${Math.round(-900 * (1 - ease_(q)))}px) rotate(${(5 * (1 - ease_(q))).toFixed(1)}deg)">${carta('lev', 410, 474, 600)}</div>`)
  + vis(4, s4 + .32, null, carta('lev', 410, 474, 600)) + vis(4, null, T4b, T('CUSTA <span style="color:' + VERM + '">8</span>', 124)) + vis(4, T4b, em(4, 'quatro'), T('ENTROU POR…', 112)) + chama(4, em(4, 'quatro'), T('ENTROU POR <span style="color:' + VD + '">4</span>', 112)) + vis(4, em(4, 'quatro') + .3, null, T('ENTROU POR <span style="color:' + VD + '">4</span>', 112));
// 5 · uma impressão só
const T5 = em(5, 'Jumpstart');
const F5 = MESA + viva(5, L_[5].start, Z(5), 'ken', 260, 474, 560) + vis(5, null, T5, T('1 IMPRESSÃO EM PAPEL', 84)) + chama(5, T5, T('JUMPSTART 2022', 102, AZUL)) + vis(5, T5 + .3, null, T('JUMPSTART 2022', 102, AZUL)) + rod('Única impressão em papel · Scryfall, 24/12/2026', 1284, 38);
const F6 = '';
// 7 · lista vazada: rumor
const T7 = em(7, 'não'), T7b = em(7, 'rumor');
const folha = `<div style="position:absolute;left:150px;top:500px;width:780px;height:760px;background:#EFE9DA;border-radius:18px;box-shadow:0 18px 50px rgba(0,0,0,.6);color:#1B1B1F;${FT}"><div style="font-size:46px;line-height:60px;padding:34px 44px 0">LISTA QUE VAZOU</div><div style="font-size:30px;line-height:40px;padding:0 44px;color:#5B5B62">precon «Terrors of the Abyss» · via Draftsim</div>${[0, 1, 2, 3, 4, 5].map(j => `<div style="position:absolute;left:44px;top:${190 + j * 62}px;width:${[560, 470, 610, 520, 430, 580][j]}px;height:26px;border-radius:13px;background:#C9C1AE"></div>`).join('')}<div style="position:absolute;left:44px;top:590px;font-size:62px;line-height:90px">KENESSOS</div></div>`;
const F7 = MESA + T('NO PRECON NOVO?', 100) + folha + anim(7, T7, .2, q => `<div style="position:absolute;left:560px;top:1094px;width:330px;height:92px;background:${VERM};border-radius:14px;color:#fff;text-align:center;font-size:62px;line-height:90px;transform:scale(${(1.5 - .5 * q).toFixed(2)});${FT}">NÃO</div>`) + vis(7, T7 + .2, null, `<div style="position:absolute;left:560px;top:1094px;width:330px;height:92px;background:${VERM};border-radius:14px;color:#fff;text-align:center;font-size:62px;line-height:90px;${FT}">NÃO</div>`)
  + vis(7, T7b, null, `<div style="position:absolute;left:240px;top:740px;width:600px;height:180px;border:12px solid ${VERM};border-radius:20px;color:${VERM};background:rgba(239,233,218,.9);text-align:center;font-size:140px;line-height:160px;box-sizing:border-box;transform:rotate(-9deg);${FT}">RUMOR</div>`);
const F8 = '';
const seg = (f, t, img, z) => ({ fala: f, "de": t == null ? 0 : fr(f, t), img: `cards/${img}.png`, aura: 'azul', ...(z || {}) });
return {
  id: 'ep47_kenessos', bug: 'TV SAL', poster: 'criatura',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/ken.png', cred: C_K },
  legenda_paginas: 58,
  legenda_em: { 1: [[0, 'Kenessos.'], [T1, 'No fim de outubro, custava *oito*.']], 3: [[0, 'Olha o *topo* do deck.'], [T3, 'Se for *monstro do mar*, entra direto em jogo.']], 4: [[0, 'Esse aqui custa *oito*!'], [T4b, 'Entrou por *quatro*?!']], 5: [[0, 'E ele só saiu numa coleção.'], [T5, '*Jumpstart 2022*.']] },
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 470, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [seg(3, null, 'ken_hl')] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 } },
  pose: [
    ['arms_up', 'rest', 'cam', 'tv', 'up', 'flat', 'tv'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'other', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['arms_up', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'tv'],
    ['shrug', 'rest', 'down', 'other', 'normal', 'x', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['admirado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro', 'desconfiado', 'desconfiado', 'indignado'],
  inserts: [],
  canais: [{ de: 0, ch: 13, canal: 'KENESSOS', img: 'cards/ken.png', cred: C_P, meter: null, table: null }, { "de": 4, ch: 13, canal: 'KENESSOS', img: 'cards/lev.png', cred: C_L, meter: null, table: null }, { "de": 5, ch: 13, canal: 'KENESSOS', img: 'cards/ken.png', cred: C_K, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Tritão sobe mais do que a maré', 'Homem procura na caixa a carta que trocou', 'Lista vazada continua a ser só rumor', 'Refrigerante de 2022 também valorizou'] },
};
})();
