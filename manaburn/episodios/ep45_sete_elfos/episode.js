// MB-EP45 · 7 elfos. 64 de dano a mais. (24/12/2026). Pacote lote01 ep1 (Drive), falas sem alterações.
// Factos, conta e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0. Peças de tela como no MB-EP44.
const EP = (() => {
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const C_H = 'Na TV: Craterhoof Behemoth (Tarkir: Dragonstorm, 2025), nº 138. Arte: Magali Villeneuve.<br>' + CR;
const C_E = 'Elfos: K. Walker, I. Oliwiak, I. Kieryluk, rk post, D. Dos Santos, R. Guay, Z. Wużyk.<br>Craterhoof: M. Villeneuve. ' + CR;
const $ = id => document.getElementById(id);
$('cartazes').style.zIndex = 2; $('sub').style.zIndex = 3; $('cred').style.zIndex = 5; $('sub').style.textWrap = 'balance';
new MutationObserver(() => { if ($('bug').style.zIndex !== '5') $('bug').style.zIndex = 5; }).observe($('bug'), { attributes: true }); $('bug').style.zIndex = 5;
const L_ = DATA.lines, VERM = '#FF5A4E', VERDE = '#62D87E', FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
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
const aura = (x, y, w, q) => { const k = w / 920; return `<img src="cards/aura/verde_${String(q % 90).padStart(3, '0')}.webp" style="position:absolute;left:${x - 210 * k}px;top:${y - 210 * k}px;width:${1340 * k}px;height:${(920 * 1040 / 744 + 420) * k}px">`; };
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, a + (j + 1) * p - .004, fn(j * p, j))).join(''); };
const Z = k => fim(k);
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
const dentroTV = (k, a, b, h) => { const cs = (T, z) => { const p = cl((T - L_[k].start) / Math.max(.5, L_[k].dur)); return .93 + .012 * p; }, m = (a + Math.min(b, L_[k].start + L_[k].dur)) / 2; return vis(k, a, b >= Z(k) ? null : b, naTVem(k, m, '<div style="' + D + 'background:#0B1420"></div>' + h)); };
const zoomT = h => `<div style="${D}transform-origin:540px 870px;transform:scale(.98)">${h}</div>`;
const EL = [1, 2, 3, 4, 5, 6, 7].map(i => 'e' + i);
// ---------- fala 0: sete elfos de um lado, o Craterhoof entra grande, a conta final já no quadro 0 ----------
const HX = 452, HY = 590, HW = 560, T0 = 0, Z0 = fim(0), TS = em(0, 'Sessenta');
const lupa = (img, y) => `${VEU(.8)}<div style="position:absolute;left:40px;top:560px;width:1000px;height:640px;overflow:hidden;border-radius:30px;box-shadow:0 0 80px rgba(98,216,126,.45)"><img src="cards/${img}.png" style="position:absolute;left:0;top:${-y * 1000 / 1060}px;width:1000px"></div>`;
const LADO = [...Array(7)].map((_, j) => j < 4 ? [40, 580 + j * 172] : [236, 666 + (j - 4) * 172]);
const passo = 1 / 15, A0 = [...Array(Math.ceil((Z0 - T0) / passo))].map((_, j) => { const t = j * passo, e = ease_(Math.min(1, t / .4)), s = 1.07 - .07 * e, b = 8 * Math.sin(2 * Math.PI * t / 2.4);
  return vis(0, j ? t - .004 : null, t + passo - .004, `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:${HX + HW / 2}px ${HY + 390}px;transform:translateY(${b.toFixed(1)}px) scale(${s.toFixed(3)})">${aura(HX, HY, HW, j)}${carta('hoof', HX, HY, HW)}</div>`); }).join('');
const topo2 = (a, b) => `<div style="position:absolute;left:34px;right:34px;top:300px;height:250px;${cx}">${a}${b}</div>`;
const SOMA = z => `<div style="position:absolute;left:34px;right:34px;top:404px;text-align:center;font-size:116px;line-height:130px;color:${VERDE};text-shadow:0 0 ${Math.round(260 * (z - 1))}px rgba(98,216,126,.8),0 3px 0 rgba(0,0,0,.55);transform:scale(${z.toFixed(3)});${FT}">+64 DE DANO</div>`;
const ELF0 = LADO.map(([x, y], j) => carta(EL[j], x, y, 184, 'box-shadow:0 8px 18px rgba(0,0,0,.5);border-radius:9px;'));
const cena0 = (t, j) => ELF0.map((h, n) => { const s = 1 + .1 * Math.max(0, Math.sin(2 * Math.PI * (t / 1.4 - n / 7))); return `<div style="${D}transform-origin:${LADO[n][0] + 92}px ${LADO[n][1] + 128}px;transform:scale(${s.toFixed(3)})">${h}</div>`; }).join('') + `<div style="${D}transform-origin:${HX + HW / 2}px ${HY + 390}px;transform:translateY(${(8 * w_(t, 2.4)).toFixed(1)}px) scale(${(1.07 - .07 * ease_(cl(t / .4))).toFixed(3)})">${aura(HX, HY, HW, j)}${carta('hoof', HX, HY, HW)}</div>`;
const V = h => `<span style="color:${VERDE}">${h}</span>`;
const F0 = '<style>#sub{transform:translateY(70px)}</style>' + vis(0, null, TS, MESA + topo2('<div style="font-size:84px;line-height:96px;padding-top:10px">7 ELFOS</div>', '<div style="height:130px"></div>') + SOMA(1)) + vis(0, null, .02, cena0(0, 0)) + quadros(0, 0, TS, cena0)
  + naTV(0, TS, Z(0), (t, j) => zoomT(cena0(t + 2, j))) + vis(0, TS, null, TT(`7 ELFOS = ${V('+64 DE DANO')}`, 82)) + anim(0, TS, .3, q => `<div style="${D}transform-origin:540px 368px;transform:scale(${(1 + .08 * Math.sin(Math.PI * q)).toFixed(3)})">${TT(`7 ELFOS = ${V('+64 DE DANO')}`, 82)}</div>`);
// ---------- grelha 4 × 2: sete elfos e, na fala 3, o Craterhoof; o poder fica por baixo da carta ----------
const GX = j => 40 + (j % 4) * 252, GY = j => 480 + Math.floor(j / 4) * 462, GW = 244, GH = GW * 1040 / 744;
const placa = (j, h, cor = '#fff', f = 1) => `<div style="position:absolute;left:${GX(j)}px;top:${GY(j) + GH - 6}px;width:${GW}px;height:104px;font-size:${88 * f}px;line-height:100px;border-radius:14px;${cx}color:${cor}">${h}</div>`;
const T1 = L_[1].start + L_[1].dur * .42, C4 = j => j < 4 ? 0 : 126;    // segunda fila de três, centrada
const F1 = vis(1, null, T1, tit('7 × 1/1', 92)) + vis(1, T1, null, MESA + tit('7 × 1/1', 92)) + EL.map((e, j) => `<div data-risca="${fr(1, T1)},0.00001" style="position:absolute;left:0;top:0;width:1080px;height:1920px"><div style="position:absolute;left:${C4(j)}px;top:0;width:1080px;height:1920px">${pop(1, T1 + j * .07, 'left:0;top:0;width:1080px;height:1920px', carta(e, GX(j), GY(j), GW) + placa(j, '1/1'))}</div></div>`).join('');
// ---------- fala 2: a carta; a linha; 8 criaturas = +8/+8 ----------
const T2a = em(2, 'Oito cri'), T2b = em(2, 'todo mundo'), T2c = em(2, 'mais oito, mais');
const F2 = vis(2, null, T2a, tit('CRATERHOOF BEHEMOTH', 74)) + vis(2, T2a, T2b, tit('8 CRIATURAS')) + vis(2, T2b, null, lupa('hoof_hl', 860)) + vis(2, T2b, T2c, tit('X = 8 CRIATURAS')) + vis(2, T2c, null, tit(`8 CRIATURAS = <span style="color:${VERDE}">+8/+8</span>`, 74));
// ---------- fala 3: a soma corre, um elfo de cada vez, 1/1 → 9/9; depois o Craterhoof, 5/5 → 13/13 ----------
const T3a = L_[3].start + .12, T3b = em(3, 'cinquenta'), T3c = em(3, 'Mais oito'), DT = (T3b - T3a) / 7;
const F3g = EL.map((e, j) => { const t = T3a + j * DT;
    return carta(e, GX(j), GY(j), GW, 'filter:brightness(.62);') + vis(3, null, t, placa(j, '1/1')) + anim(3, t, .2, q => { const s = 1 + .12 * Math.sin(Math.PI * q); return `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:${GX(j) + GW / 2}px ${GY(j) + GH / 2}px;transform:scale(${s.toFixed(3)})">${carta(e, GX(j), GY(j), GW)}</div>` + placa(j, `${1 + Math.round(8 * q)}/${1 + Math.round(8 * q)}`, VERDE); })
      + vis(3, t + .2, null, carta(e, GX(j), GY(j), GW, 'box-shadow:0 0 34px rgba(98,216,126,.75);border-radius:12px;') + placa(j, '9/9', VERDE)); }).join('')
  + carta('hoof', GX(7), GY(7), GW, 'filter:brightness(.62);') + vis(3, null, T3c, placa(7, '5/5'))
  + anim(3, T3c, .3, q => { const s = 1 + .16 * Math.sin(Math.PI * q); return `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:${GX(7) + GW / 2}px ${GY(7) + GH / 2}px;transform:scale(${s.toFixed(3)})">${carta('hoof', GX(7), GY(7), GW)}</div>` + placa(7, `${5 + Math.round(8 * q)}/${5 + Math.round(8 * q)}`, VERDE, .92); })
  + vis(3, T3c + .3, null, carta('hoof', GX(7), GY(7), GW, 'box-shadow:0 0 44px rgba(98,216,126,.95);border-radius:12px;') + placa(7, '13/13', VERDE, .92));
const F3 = dentroTV(3, L_[3].start + .2, Z(3), F3g) + vis(3, null, T3a, tit('+0', 96)) + EL.map((_, j) => vis(3, T3a + j * DT, j < 6 ? T3a + (j + 1) * DT : T3b, tit(`+${8 * (j + 1)}`, 96, VERDE))).join('')
  + vis(3, T3b, T3c, tit('7 × 8 = +56', 96, VERDE)) + vis(3, T3c, null, tit('56 + 8 = +64', 96, VERDE));
// ---------- fala 4: tudo virado a atacar; exemplo de mesa; volta à sala ----------
const T4z = L_[4].start, T4b = em(4, 'com atro'), T4c = em(4, 'A mesa'), T4d = em(4, 'acabou'), TOD = [...EL, 'hoof'];
const AX = j => j % 2 ? 580 : 104, AY = j => 462 + Math.floor(j / 2) * 232;
const virada = (j, q) => { const w = 172, x = AX(j) + 34, y = AY(j), e = ease_(Math.max(0, Math.min(1, q * 1.7 - j * .09))); return carta(TOD[j], x + (GX(j) - x) * (1 - e), y + (GY(j) - y) * (1 - e), w + (GW - w) * (1 - e), `transform:rotate(${(90 * e).toFixed(1)}deg);`); };
const PODER = j => `<div style="position:absolute;left:${AX(j) + 262}px;top:${AY(j) + 80}px;width:120px;font-size:50px;line-height:76px;border-radius:12px;${cx}color:${VERDE}">${j < 7 ? 9 : 13}</div>`;
const VIDA = [['A', '27', 20], ['B', '27', 20], ['C', '22', 20]];                       // 9+9+9 · 9+9+9 · 9+13
const vida = (j, v, cor) => `<div style="position:absolute;left:34px;right:34px;top:${456 + j * 300}px;height:280px;${cx}"><div style="position:absolute;left:44px;top:28px;font-size:84px;line-height:104px;text-align:left">OPONENTE ${VIDA[j][0]}<div style="font-size:64px;color:#D8D8DC">leva ${VIDA[j][1]} de dano</div></div><div style="position:absolute;right:54px;top:0;font-size:220px;line-height:280px;color:${cor}">${v}</div></div>`;
const F4 = `<div data-some="${fr(4, T4c)}">` + MESA + `<div>` + anim(4, T4z, .6, q => TOD.map((_, j) => virada(j, q)).join('')) + vis(4, T4z + .6, null, TOD.map((_, j) => virada(j, 1)).join('') + TOD.map((_, j) => PODER(j)).join('')) + '</div>'
  + vis(4, null, T4b, tit('76 DE PODER', 96, VERDE)) + vis(4, T4b, T4c, tit('76 DE PODER · ATROPELAR', 66)) 
  + '</div>' + vis(4, T4c, null, tit('A MESA ACABOU', 96)) + dentroTV(4, T4c, Z(4) + .6, `<div style="${D}background:#0B1420"></div><div style="position:absolute;left:17px;right:17px;top:340px;text-align:center;color:#fff;font-size:66px;line-height:100px;${FT}">EXEMPLO: 3 × 20 DE VIDA</div>` + [0, 1, 2].map(j => { const t = T4c + .16 + j * .16; return vis(4, null, t, vida(j, 20, '#fff')) + vis(4, t, null, vida(j, 0, VERM)); }).join(''));
const seg = (f, t, img, z) => ({ fala: f, "de": t == null ? 0 : fr(f, t), img: `cards/${img}.png`, aura: 'verde', ...(z || {}) });
return {
  id: 'ep45_sete_elfos',
  bug: 'TV SAL',
  poster: 'mago',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/hoof.png', cred: C_H },
  legenda_paginas: 58,
  legenda_em: { 3: [[0, 'Sete vezes oito…'], [T3b, '*cinquenta e seis*.'], [T3c, 'Mais *oito* dele…']], 4: [[0, '*Setenta e seis* de poder com atropelar.'], [T4c, 'A mesa *acabou*.']] },
  prova: { semFlip: true, aura: { dir: 'cards/aura/', n: 90, fps: 15 }, w: 680, top: 444, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    seg(2, L_[2].start + .85, 'hoof'), seg(2, T2a, 'hoof_hl'),
  ] },
  cartazes: [0, 1, 2, 3, 4].map(k => ({ "de": k, ate: k, html: (k === 1 || k > 2 ? '<style>#sub{transform:translateY(70px)}</style>' : '') + [F0, F1, F2, F3, F4][k] })),
  cams: CAMS_,
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['point_tv', 'finger', 'tv', 'cam', 'up', 'x', 'tv'],          // 0 M gancho (mesa)
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],           // 1 B palito (rosto → elfos)
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],      // 2 M Craterhoof (prova)
    ['point_tv', 'rest', 'tv', 'other', 'up', 'flat', 'tv'],          // 3 B a soma
    ['point_tv', 'finger', 'tv', 'cam', 'up', 'flat', 'tv'],           // 4 M ataque → sala, TV desliga
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'desconfiado', 'neutro', 'neutro', 'admirado'],
  inserts: [],
  canais: [
    { de: 0, ch: 64, canal: 'SETE ELFOS', img: '', cred: C_E, meter: null, table: null },
    { "de": 2, ch: 64, canal: 'CRATERHOOF', img: 'cards/hoof_hl.png', cred: C_H, meter: null, table: null },
    { "de": 3, ch: 56, canal: 'A CONTA', img: '', cred: C_E, meter: null, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '07:46', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Sete elfos entram na mesa e ninguém liga', 'Fera aparece e o exército cresce oito de uma vez', 'Mesa pede para contar de novo; deu 76', 'Bloqueador lamenta: o dano passou por cima'],
  },
};
})();
