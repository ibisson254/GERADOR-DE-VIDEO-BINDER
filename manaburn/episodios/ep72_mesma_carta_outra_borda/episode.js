// MB-EP72 · Mesma carta. Outra borda.. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.
const EP = (() => {
const COR = 'vermelho', CR = "Lightning Bolt (Alpha, Beta, Unlimited e Revised). Arte: Christopher Rush.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
// mão do dono do Rhystic: verso oficial de Magic (Scryfall); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .05}px;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><img src="cards/verso_oficial.png" style="position:absolute;left:0;top:0;width:100%;height:100%"></div>`;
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

const im = (n, x, y, w, extra = '') => `<img src="cards/am/${n}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;${extra}">`;
const FU = n => im(n, 0, 0, 1080);
// o amigo sentado atrás da mesa (a base do desenho cai na borda da mesa)
const am = (m, t, o = {}) => { const { x = 540, w = 730, r = 0, s = 1, dx = 0, dy = 0 } = o, h = w * .94; return `<div style="${D}clip-path:inset(0 0 790px 0)">${im(m, x - w / 2 + dx, 1134 - h + dy + 14, w, `transform-origin:50% 100%;transform:rotate(${r.toFixed(2)}deg) scale(${s.toFixed(3)},${(s * (1 + .012 * w_(t, .8))).toFixed(3)})`)}</div>`; };
const G = (cx0, cy0, rot, s, h) => `<div style="${D}transform-origin:${cx0}px ${cy0}px;transform:rotate(${rot.toFixed(2)}deg) scale(${s.toFixed(3)})">${h}</div>`;

const naTela = (k, a, b, fn) => naTV(k, a, b, fn);
const brilho = (x, y, r, cor, o) => `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;background:radial-gradient(circle,rgba(${cor},${o.toFixed(2)}) 0,rgba(${cor},0) 68%)"></div>`;
const cartas5 = (t, y, w, p) => [0, 1, 2, 3, 4].map(i => `<div style="${D}transform-origin:${540 + (i - 2) * p}px ${y + 200}px;transform:rotate(${(-12 + i * 6 + 2 * w_(t, .9, i / 5)).toFixed(1)}deg)">${verso(540 + (i - 2) * p - w / 2, y + Math.abs(i - 2) * 12, w, false)}</div>`).join('');
const dado = (x, y, w, r) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w}px;border-radius:${w * .2}px;background:#F4EFE4;border:9px solid #24140D;box-sizing:border-box;transform:rotate(${r}deg)">${[[.27, .27], [.73, .27], [.5, .5], [.27, .73], [.73, .73]].map(([a, b]) => `<div style="position:absolute;left:${(a * 100 - 10)}%;top:${b * 100 - 10}%;width:20%;height:20%;border-radius:50%;background:${VERM}"></div>`).join('')}</div>`;
const orb = (t, n, v, frente) => [...Array(n)].map((_, i) => { const a = 2 * Math.PI * (i / n + t * v), s = Math.sin(a), f = s > 0; if (f !== frente) return ''; const z = .8 + .25 * s, w = 150 * z; return `<div style="${D}transform-origin:${540 + 400 * Math.cos(a)}px ${880 + 150 * s}px;transform:rotate(${(18 * Math.cos(a)).toFixed(1)}deg)">${verso(540 + 400 * Math.cos(a) - w / 2, 880 + 150 * s - w * .7, w, frente)}</div>`; }).join('');

const relogio = (x, y, w, h) => { const c = w / 2, pont = (a, l, g, cor) => `<div style="position:absolute;left:${x + c - g / 2}px;top:${y + c - l}px;width:${g}px;height:${l}px;border-radius:${g}px;background:${cor};transform-origin:50% 100%;transform:rotate(${a.toFixed(1)}deg)"></div>`; return im('relogio', x, y, w) + pont(h * 30, w * .24, 18, '#24140D') + pont(h * 360, w * .36, 12, VERM) + `<div style="position:absolute;left:${x + c - 14}px;top:${y + c - 14}px;width:28px;height:28px;border-radius:50%;background:#24140D"></div>`; };


const TELA0 = `<div style="${D}background:radial-gradient(ellipse at 50% 45%,#1C3550,#0B1420 75%)"></div>`, VD = '#3DDC97', AM = '#FFD84A', nada = '';
// plano com a carta (ou o objeto) em grande sobre a sala escurecida
const BG = (k, a, b, fn, v = .66) => vis(k, a, b, VEU(v)) + (k === 0 && a === null ? vis(0, null, .02, fn(.4, 0)) : '') + quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? Z(k) : b, (t, j) => fn(k === 0 && a === null ? t + .4 : t, j));
const BC = (k, a, b, img, cor, o = {}) => BG(k, a, b, (t, j) => { const q = t < .3 && !o.calma ? (j % 2 ? 6 : -6) : 0; return `<div style="${D}transform:translate(${q}px,${-q}px)">${grandeC(img, cor, t, j, o)}</div>` + (o.mais ? o.mais(t, j) : ''); });
const TV = (k, a, b, fn, fundo = TELA0) => naTV(k, a === null ? L_[k].start + (k ? .2 : 0) : a, b === null ? Z(k) : b, (t, j) => fundo + fn(t, j));
const surge = (t, c0, c1, h, t0 = 0) => { const u = t - t0; if (u < 0) return ''; const q = cl(u / .22); return `<div style="${D}transform-origin:${c0}px ${c1}px;transform:scale(${(.6 + .4 * ease_(q) + .1 * Math.sin(Math.PI * q)).toFixed(3)})">${h}</div>`; };
const tx = (h, x, y, w, s, cor = '#fff', extra = '') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;text-align:center;font-size:${s}px;line-height:1.05;color:${cor};white-space:nowrap;text-shadow:0 6px 0 rgba(0,0,0,.75);${FT}${extra}">${h}</div>`;
const cxa = (h, x, y, w, a, s, cor = '#fff', bg = 'rgba(58,58,62,.94)') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${a}px;border-radius:14px;background:${bg};text-align:center;font-size:${s}px;line-height:${a}px;color:${cor};white-space:nowrap;${FT}">${h}</div>`;
const maos = (v, xs = [['f1', 700, 760, 14], ['f2', 370, 900, 190], ['f3', 700, 1060, -14]]) => xs.map(([n, x, y, a], i) => { const u = v - i * .16; if (u < 0) return ''; const d = 460 * (1 - ease_(cl(u / .22))) + 16 * w_(u, .5, i * .3); return `<img src="cards/ceia/${n}.png" style="position:absolute;width:1080px;left:${x - 18}px;top:${y - 111}px;transform-origin:18px 111px;transform:rotate(${a}deg) translateX(${d.toFixed(0)}px)${Math.abs(a) > 90 ? ' scaleY(-1)' : ''}">`; }).join('');
const AMC = 'rgba(20,24,30,.96)', BR = '255,90,70', NOME = { bolt_a: 'ALPHA', bolt_b: 'BETA', bolt_u: 'UNLIMITED', bolt_r: 'REVISED' }, ED = Object.keys(NOME);
// recorte exato da imagem oficial (px de 745 x 1040), ampliado; marca = [x, y, l, a] em px da carta
const rec = (img, x, y, w, [cx0, cy0, cw, ch], marca, borda = '#fff') => { const e = w / cw; return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${ch * e}px;overflow:hidden;border-radius:14px;outline:6px solid ${borda}"><img src="cards/${img}.png" style="position:absolute;width:${745 * e}px;left:${-cx0 * e}px;top:${-cy0 * e}px">${marca ? `<div style="position:absolute;left:${(marca[0] - cx0) * e}px;top:${(marca[1] - cy0) * e}px;width:${marca[2] * e}px;height:${marca[3] * e}px;border-radius:12px;border:7px solid ${AM};box-shadow:0 0 24px ${AM};box-sizing:border-box"></div>` : ''}</div>`; };
const LUZ = `<div style="${D}background:radial-gradient(ellipse 620px 640px at 50% 43%,rgba(226,232,244,.72) 0,rgba(226,232,244,.4) 55%,rgba(226,232,244,0) 100%)"></div>`;
const et = (k, x, y, w, a = 84, s = 56) => /[ab]$/.test(k) ? cxa(NOME[k], x, y, w, a, s, '#fff', '#0B0B0D') : cxa(NOME[k], x, y, w, a, s, '#111', '#F4F4F4');
const t0 = em(0, 'Outra'), F0 = BG(0, null, null, (t, j) => { const u = t - .4 - t0, q = cl(u / .25), p = u > 0 && u < .35 ? .05 * Math.sin(Math.PI * u / .35) : 0; return G(290, 900, -3 * q, 1 + p, grandeC('bolt_b', 'vermelho', t, j, { x: 50, y: 556, w: 470 })) + G(790, 900, 3 * q, 1 + p, grandeC('bolt_u', 'vermelho', t + .6, j, { x: 560, y: 556, w: 470 })) + surge(u, 285, 1300, cxa('PRETA', 75, 1250, 420, 110, 80, '#fff', '#0B0B0D')) + surge(u - .14, 795, 1300, cxa('BRANCA', 585, 1250, 420, 110, 80, '#111', '#F4F4F4')); }) + TT2('MESMA CARTA', 'OUTRA BORDA', 96, 96);
const t1 = em(1, 'três'), t1b = em(1, 'Mudou'), RT = [0, 640, 660, 190], MT = [142, 686, 492, 126];
const F1 = TV(1, null, t1, (t) => LUZ +  G(290, 850, -3 + 2 * w_(t, 1.1), 1 + .04 * t, carta('bolt_b', 60, 500, 460)) + G(790, 850, 3 - 2 * w_(t, 1.1), 1 + .04 * t, carta('bolt_u', 560, 500, 460))) + TV(1, t1, null, (t) => { const T = t + t1, q = ease_(cl(t / .3)), b = T > t1b ? 1 : 0, s = 1 + .012 * w_(t, .8); return brilho(540, 850, 620, BR, .3) + G(540, 640, 0, s, `<div style="${D}transform:translateX(${(-900 * (1 - q)).toFixed(0)}px)">${rec('bolt_b', 50, 480, 980, RT, MT)}</div>`) + G(540, 980, 0, s, `<div style="${D}transform:translateX(${(900 * (1 - q)).toFixed(0)}px)">${rec('bolt_u', 50, 800, 980, RT, MT)}</div>`) + (b ? surge(T - t1b, 540, 1190, cxa('?', 440, 1110, 200, 200, 170, AM, AMC)) : surge(t - .25, 540, 1190, cxa('TEXTO IGUAL', 190, 1130, 700, 130, 92, '#fff', AMC))); }) + vis(1, null, t1b, TT('3 DE DANO NAS DUAS', 90)) + vis(1, t1b, null, TT('MUDOU O QUÊ?', 116));
const t2 = em(2, 'preta:') - .28, t2a = em(2, 'Alpha'), t2b = em(2, 'Beta,'), t2c = em(2, 'mil'), t2d = em(2, 'branca:') - .28, t2e = em(2, 'Unlimited'), t2f = em(2, 'Revised.');
const par = (T, a, b, ta, tb) => [[a, 45, ta], [b, 555, tb]].map(([k, x, tk], i) => { const v = T - tk, p = v > 0 && v < .3 ? .06 * Math.sin(Math.PI * v / .3) : 0; return G(x + 240, 800, (i ? 1.4 : -1.4) * w_(T, 1.3, i / 2), 1 + p, carta(k, x, 460, 480) + (v > 0 ? surge(v, x + 240, 1185, et(k, x + 10, 1140, 460, 110, 82)) : '')); }).join('');
const F2 = TV(2, L_[2].start + .02, t2, (t) => brilho(540, 900, 640, BR, .3) + ED.map((k, i) => { const u = t + .25 - i * .07, x = i % 2 ? 560 : 200, y = i < 2 ? 456 : 936; return surge(u, x + 160, y + 220, G(x + 160, y + 220, 1.6 * w_(t, .9, i / 4), 1, carta(k, x, y, 322))); }).join('')) + BG(2, t2, t2d, (t) => { const T = t + t2; return LUZ + par(T, 'bolt_a', 'bolt_b', t2a, t2b) + (T > t2c ? surge(T - t2c, 540, 1060, cxa('1993', 340, 985, 400, 140, 124, AM, AMC)) : ''); }) + BG(2, t2d, null, (t) => { const T = t + t2d; return brilho(540, 820, 700, BR, .4) + par(T, 'bolt_u', 'bolt_r', t2e, t2f); }) + vis(2, null, t2, TT('A EDIÇÃO', 120)) + vis(2, t2, t2d, TT('BORDA PRETA', 108)) + vis(2, t2d, null, TT('BORDA BRANCA', 108));
const t3 = em(3, 'mesma?'), F3 = BG(3, null, null, (t) => { const T = t + L_[3].start, v = T - t3 + .25, q = ease_(cl(v / .35)), s = mix(1, 2, q); return brilho(540, 860, 640, '90,150,220', .34) + `<div style="position:absolute;left:50px;top:470px;width:980px;height:783px;overflow:hidden;border-radius:14px;outline:6px solid #fff"><div style="position:absolute;left:0;top:0;width:980px;height:783px;transform-origin:968px 778px;transform:scale(${(s * (1 + .03 * t)).toFixed(3)})"><img src="cards/bolt_b.png" style="position:absolute;width:1285px;left:-155px;top:-188px"></div>${v > .3 ? `<div style="position:absolute;left:758px;top:566px;width:206px;height:206px;border-radius:50%;border:8px solid ${AM};box-shadow:0 0 26px ${AM};box-sizing:border-box"></div>` : ''}</div>` + surge(v - .2, 540, 1345, cxa('ARTE: CHRISTOPHER RUSH', 60, 1285, 960, 120, 68, '#fff', AMC)); }) + TT('E A ARTE?', 120);
const t4 = em(4, 'muda') - .3, t4b = em(4, 'Pra'), t4c = em(4, 'não');
const F4 = BG(4, null, t4, (t) => { const q = ease_(cl((t - .12) / .75)), X = 250, W = 580, A = W * 1040 / 745, c = W * q; return LUZ + G(540, 900, .8 * w_(t, 2), 1, carta('bolt_b', X, 500, W) + `<div style="position:absolute;left:${X}px;top:500px;width:${c.toFixed(0)}px;height:${A}px;overflow:hidden">${carta('bolt_u', 0, 0, W)}</div>` + (q < 1 ? `<div style="position:absolute;left:${(X + c - 5).toFixed(0)}px;top:470px;width:10px;height:${A + 60}px;background:${AM};box-shadow:0 0 30px ${AM}"></div>` : '')); }) + TV(4, t4, t4b, (t) => { const q = ease_(cl(t / .25)), z = 1 + .05 * t; return LUZ + G(290, 850, 0, z, `<div style="${D}transform:translateX(${(-600 * (1 - q)).toFixed(0)}px)">${rec('bolt_b', 50, 560, 470, [0, 640, 330, 400])}</div>`) + G(790, 850, 0, z, `<div style="${D}transform:translateX(${(600 * (1 - q)).toFixed(0)}px)">${rec('bolt_u', 560, 560, 470, [0, 640, 330, 400])}</div>`) + surge(t - .2, 285, 1250, cxa('PRETA', 75, 1190, 420, 110, 80, '#fff', '#0B0B0D')) + surge(t - .32, 795, 1250, cxa('BRANCA', 585, 1190, 420, 110, 80, '#111', '#F4F4F4')); }) + BG(4, t4b, Z(4) + .9, (t) => { const T = t + t4b; return LUZ + ED.map((k, i) => { const v = T - t4c - i * .16, p = v > 0 && v < .3 ? Math.sin(Math.PI * v / .3) : 0, x = 24 + i * 261; return `<div style="${D}transform:translateY(${(-46 * p + 5 * w_(t, .9, i / 4)).toFixed(0)}px)">${carta(k, x, 640, 249)}</div>` + surge(t - .1 - i * .09, x + 124, 1060, et(k, x, 1015, 249, 84, k === 'bolt_u' ? 41 : 52)); }).join('') + (T > t4c + .1 ? surge(T - t4c - .1, 540, 1240, cxa('4 EDIÇÕES', 240, 1160, 600, 150, 104, AM, AMC)) : ''); })
  + vis(4, null, t4, TT('A MESMA ARTE', 112)) + vis(4, t4, t4b, TT('A BORDA ENTREGA A EDIÇÃO', 66)) + vis(4, t4b, t4c, TT('PRA QUEM COLECIONA', 82)) + vis(4, t4c, null, TT('NÃO É A MESMA CARTA', 82));
return {
  id: 'ep72_mesma_carta_outra_borda', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: '', cred: CR }, legenda_paginas: 58, legenda_em: {  },
  cartazes: [F0, F1, F2, F3, F4].map((h, k) => ({ "de": k, ate: k, html: ([0, 3].includes(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['point_tv', 'finger', 'tv', 'cam', 'normal', 'x', 'tv'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['shrug', 'finger', 'cam', 'other', 'up', 'flat', 'cartaz'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ["neutro", "desconfiado", "neutro", "indignado", "neutro"],
  inserts: [],
  canais: [{"de": 0, "ch": 5, "canal": "A BORDA", "img": "", "cred": "Lightning Bolt (Alpha, Beta, Unlimited e Revised). Arte: Christopher Rush.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Raio cai duas vezes na mesma arte", "Colecionador pede para ver a borda", "Mesa inteira olha a caixa de sapato", "Borda branca diz que também é gente"] },
};
})();
