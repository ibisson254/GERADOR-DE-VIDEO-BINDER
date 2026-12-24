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
// mesa vista de cima: feltro escuro, sem carta desenhada
const MESA = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:radial-gradient(ellipse at 50% 48%,#1C3550 0%,#0D1A2A 58%,#05090F 100%)"></div>
  <div style="position:absolute;left:14px;top:290px;width:1052px;height:1160px;border:5px solid rgba(170,205,240,.16);border-radius:46px;box-sizing:border-box"></div>`;
// aura oficial da Vitrine atrás de uma carta de largura w (quadros a 15 por segundo)
const aura = (x, y, w, q) => { const k = w / 920; return `<img src="cards/aura/azul_${String(q % 90).padStart(3, '0')}.webp" style="position:absolute;left:${x - 210 * k}px;top:${y - 210 * k}px;width:${1340 * k}px;height:${(920 * 1040 / 744 + 420) * k}px">`; };
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, a + (j + 1) * p - .004, fn(j * p, j))).join(''); };
const placaU = '<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;';
// mão do dono do Rhystic: versos desenhados (não é o verso oficial); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .08}px;background:#1B1410;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><div style="position:absolute;left:7%;top:5%;right:7%;bottom:5%;border-radius:${w * .05}px;background:#6B4426"></div><div style="position:absolute;left:18%;top:17%;right:18%;bottom:17%;border-radius:50%;background:#B27B43;border:3px solid #2B1A0E;box-sizing:border-box"></div></div>`;
const mao = (n, novo, y = 1236) => { const w = 118, passo = Math.min(98, 620 / Math.max(1, n - 1)), x0 = 60; return `<div style="position:absolute;left:34px;top:${y - 22}px;width:1012px;height:${w * 1.4 + 44}px;${cx}"></div>` + [...Array(n)].map((_, j) => verso(x0 + j * passo, y, w, novo && j === n - 1)).join('') + `<div style="position:absolute;left:810px;top:${y + 4}px;width:226px;text-align:center;color:#fff;${FT}"><div style="font-size:27px;line-height:40px;white-space:nowrap">MÃO (EXEMPLO)</div><div style="font-size:112px;line-height:116px;color:${novo ? AZUL : '#fff'}">${n}</div></div>`; };
const PAGA = (z = 1, cor = '#fff') => `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;${cx}"></div><div style="position:absolute;left:34px;right:34px;top:300px;text-align:center;font-size:132px;line-height:148px;color:${cor};transform:scale(${z.toFixed(3)});${FT}">PAGA <span style="color:${AZUL}">1?</span></div>`;
const NAO = '<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;' + cx + `font-size:104px;line-height:148px;color:${VERM}">NÃO PAGOU</div>`;
const pulsaT = (k, t) => anim(k, t, .3, q => PAGA(1 + .13 * Math.sin(Math.PI * q))) ;
// ---------- fala 0: a Rhystic bate na mesa, grande, com a pergunta já no quadro 0 ----------
const Z = k => fim(k), HX = 235, HY = 462, HW = 610, T0p = em(0, 'Paga');
const HYs = 466, HWs = 528, HXs = 275;
const F0 = MESA + quadros(0, 0, Z(0), (t, j) => { const q = Math.min(1, t / .2), s = 1.32 - .32 * q * q, tr = t > .2 && t < .42 ? (j % 2 ? 7 : -7) : 0, resp = 1 + .012 * Math.sin(2 * Math.PI * t / 1.4);
    return placaU + `transform-origin:540px 850px;transform:translate(${tr}px,${-tr}px) scale(${(s * resp).toFixed(3)})">${aura(HXs, HYs, HWs, j)}${carta('rhy', HXs, HYs, HWs)}</div>`; })
  + mao(4, false) + vis(0, null, T0p, PAGA()) + pulsaT(0, T0p) + vis(0, T0p + .3, null, PAGA());
// ---------- falas 1 a 4: a mágica do oponente à esquerda, a Rhystic à direita, a mão a crescer ----------
const CY = 520, CW = 478, CL = 44, CR_ = 558;
const nome = (h) => `<div style="position:absolute;left:${CL}px;top:462px;width:${CW}px;height:58px;font-size:36px;line-height:56px;${cx}">${h}</div><div style="position:absolute;left:${CR_}px;top:462px;width:${CW}px;height:58px;font-size:36px;line-height:56px;${cx}">DONO DA RHYSTIC</div>`;
const par = (k, a, b, img, viva) => quadros(k, a, b, (t, j) => aura(CR_, CY + 12, CW, j) + `${placaU}transform-origin:${CR_ + CW / 2}px 860px;transform:scale(${(1 + (viva ? .035 * Math.max(0, Math.sin(2 * Math.PI * t / .8)) : 0)).toFixed(3)})">${carta('rhy', CR_, CY + 12, CW)}</div>`) + img;
const joga = (k, img) => anim(k, L_[k].start, .27, q => { const e = ease_(q); return placaU + `transform:translateX(${Math.round(-560 * (1 - e))}px) rotate(${(-6 * (1 - e)).toFixed(1)}deg)">${carta(img, CL, CY + 12, CW)}</div>`; }) + vis(k, L_[k].start + .27, null, carta(img, CL, CY + 12, CW));
const opo = (k, img, n, quem) => MESA + par(k, L_[k].start, Z(k), '') + joga(k, img) + mao(n, false) + nome(quem) + vis(k, null, L_[k].start + .3, PAGA()) + pulsaT(k, L_[k].start + .3) + vis(k, L_[k].start + .6, null, PAGA());
const perg = (k, img, n, quem) => { const s = L_[k].start, tn = s + L_[k].dur + .12, tc = tn + .28;
  return MESA + par(k, s, Z(k), '', true) + vis(k, null, tn, carta(img, CL, CY + 12, CW)) + vis(k, tn, null, carta(img, CL, CY + 12, CW, 'filter:brightness(.5);')) + nome(quem)
    + vis(k, null, s + .02, PAGA()) + pulsaT(k, s + .02) + vis(k, s + .32, tn, PAGA()) + vis(k, tn, null, NAO) + vis(k, null, tc, mao(n, false)) + vis(k, tc, null, mao(n + 1, true)); };
const F1 = opo(1, 'sol', 4, 'OPONENTE 1'), F2 = perg(2, 'sol', 4, 'OPONENTE 1'), F3 = opo(3, 'cult', 5, 'OPONENTE 2'), F4 = perg(4, 'cult', 5, 'OPONENTE 2');
// ---------- fala 5: Burn na sala; depois três mágicas, ninguém pagou ----------
const T5 = em(5, 'Todo'), T5b = em(5, 'um de'), TR = [['sol', 'OPONENTE 1'], ['cult', 'OPONENTE 2'], ['signet', 'OPONENTE 3']], TW = 326, TX = j => 34 + j * 343;
const topoNP = `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;font-size:112px;line-height:148px;${cx}">NINGUÉM PAGA</div>`;
const F5 = vis(5, null, T5, topoNP) + vis(5, T5, null, MESA + topoNP + TR.map(([i, n], j) => `<div style="position:absolute;left:${TX(j)}px;top:560px;width:${TW}px;height:58px;font-size:34px;line-height:56px;${cx}">${n}</div>`).join(''))
  + TR.map(([i], j) => { const t = T5 + .05 + j * .16; return anim(5, t, .2, q => placaU + `transform:translateY(${Math.round(260 * (1 - ease_(q)))}px)">${carta(i, TX(j), 640, TW)}</div>`) + vis(5, t + .2, null, carta(i, TX(j), 640, TW)); }).join('')
  + TR.map((_, j) => vis(5, T5b + j * .3, null, `<div style="position:absolute;left:${TX(j)}px;top:1112px;width:${TW}px;height:84px;font-size:44px;line-height:82px;color:${VERM};${cx.replace('color:#fff;', '')}">NÃO PAGOU</div>`)).join('')
  + vis(5, T5, T5b, mao(6, false)) + vis(5, T5b, null, mao(7, true));
// ---------- fala 6: «Faz.» na sala; a mão enche, uma carta de cada vez ----------
const T6 = em(6, 'Ele'), FIM6 = Z(6), N0 = 7, N1 = 16, passo6 = (FIM6 - .25 - T6) / (N1 - N0);
const leque = (n) => [...Array(n)].map((_, j) => { const u = n > 1 ? j / (n - 1) - .5 : 0, a = u * Math.min(58, 7 * n); return `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:540px 1560px;transform:rotate(${a.toFixed(1)}deg)">${verso(430, 640, 220, j === n - 1)}</div>`; }).join('');
const topoM = `<div style="position:absolute;left:34px;right:34px;top:300px;height:150px;font-size:80px;line-height:148px;${cx}">ELE COMPROU A MESA</div>`;
const F6 = vis(6, T6, null, MESA + topoM) + [...Array(N1 - N0 + 1)].map((_, j) => vis(6, T6 + j * passo6, j < N1 - N0 ? T6 + (j + 1) * passo6 : null, leque(N0 + j) + `<div style="position:absolute;left:270px;top:1130px;width:540px;height:210px;${cx}"><div style="font-size:38px;line-height:52px;padding-top:8px">EXEMPLO · CARTAS NA MÃO</div><div style="font-size:138px;line-height:140px;color:${AZUL}">${N0 + j}</div></div>`)).join('');
// ---------- fala 7: a carta grande, a linha acesa; volta à sala para a TV desligar ----------
const T7a = em(7, 'Ela'), T7b = L_[7].start + L_[7].dur + .02;
const F7 = vis(7, null, T7a, PAGA()) + anim(7, T7a, .35, q => PAGA(1 + .1 * Math.sin(Math.PI * q))) + vis(7, T7a + .35, null, PAGA());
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
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 470, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [ seg(7, null, 'rhy'), seg(7, T7a, 'rhy_hl') ] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 } },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 0 J Rhystic na mesa
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 1 O Sol Ring
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 2 J paga um?
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 3 P Ramp
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],             // 4 J paga um?
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 5 B ninguém paga (rosto → três cartas)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cuM'],         // 6 M faz (rosto → mão)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],            // 7 B educada (prova)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'neutro', 'neutro', 'neutro', 'neutro', 'desconfiado', 'desconfiado', 'admirado'],
  inserts: [],
  canais: [
    { de: 0, ch: 1, canal: 'PAGA 1?', img: 'cards/rhy.png', cred: C_T, meter: null, table: null },
    { "de": 7, ch: 1, canal: 'PAGA 1?', img: 'cards/rhy_hl.png', cred: C_R, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Mesa inteira economiza um de mana', 'Jogador educado pergunta pela décima vez', 'Oponente diz que agora vai pagar', 'Mão cheia: dono da carta pede sleeves emprestadas'],
  },
};
})();
