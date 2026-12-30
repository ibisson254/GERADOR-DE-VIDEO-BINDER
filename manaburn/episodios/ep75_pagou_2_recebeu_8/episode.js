// MB-EP75 · Pagou 2. Recebeu 8.. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.
const EP = (() => {
const COR = 'preto', CR = "Cabal Coffers (Torment), nº 139. Arte: Don Hazeltine. Swamp: Jerry Tiritilli.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
const AMC = 'rgba(20,24,30,.96)', RX = '150,100,215';
const rec = (img, x, y, w, [cx0, cy0, cw, ch], ms = [], borda = '#fff') => { const e = w / cw; return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${ch * e}px;overflow:hidden;border-radius:14px;outline:6px solid ${borda}"><img src="cards/${img}.png" style="position:absolute;width:${745 * e}px;left:${-cx0 * e}px;top:${-cy0 * e}px">${ms.map(m => `<div style="position:absolute;left:${(m[0] - cx0) * e}px;top:${(m[1] - cy0) * e}px;width:${m[2] * e}px;height:${m[3] * e}px;border-radius:12px;border:7px solid ${AM};box-shadow:0 0 24px ${AM};box-sizing:border-box"></div>`).join('')}</div>`; };
const LUZ = `<div style="${D}background:radial-gradient(ellipse 620px 640px at 50% 43%,rgba(226,232,244,.55) 0,rgba(226,232,244,.28) 55%,rgba(226,232,244,0) 100%)"></div>`;
const PK = ['p1', 'p2', 'p3', 'p4', 'p2', 'p1', 'p4', 'p3'];
// símbolo de mana preta: recorte exato da caveira impressa no Swamp de Odyssey
const cav = (cx, cy, s, off = 0) => { const e = s / 222; return `<div style="position:absolute;left:${cx - s / 2}px;top:${cy - s / 2}px;width:${s}px;height:${s}px;overflow:hidden;border-radius:50%;outline:${Math.max(4, s * .045)}px solid ${off ? VERM : '#fff'};filter:${off ? 'grayscale(1) brightness(.55)' : 'none'}"><img src="cards/p1.png" style="position:absolute;width:${745 * e}px;left:${-262 * e}px;top:${-667 * e}px"></div>`; };
const pop_ = (v, cx, cy, h) => v > 0 ? surge(v, cx, cy, h) : '';
const terra = (k, cx, cy, w, r = 0) => G(cx, cy, r, 1, carta(k, cx - w / 2, cy - w * 520 / 745, w));
const mesa = (t, w, dx, y1, y2, n = 8, esc = 1) => PK.slice(0, n).map((k, i) => G(540 + (i % 4 - 1.5) * dx, (i < 4 ? y1 : y2) + 5 * w_(t, .9, i / 8), 0, esc, carta(k, 540 + (i % 4 - 1.5) * dx - w / 2, (i < 4 ? y1 : y2) - w * 520 / 745, w))).join('');
const t0 = em(0, 'Recebeu'), F0 = BG(0, null, null, (t, j) => { const T = t - .4, n = T < t0 ? 0 : Math.min(8, 1 + Math.floor((T - t0) / .07)); return grandeC('coffers', 'preto', t, j, { x: 345, y: 605, w: 390 }) + (n ? PK.map((_, i) => i < n ? pop_(T - t0 - i * .07 + .02, 120 + i * 120, 1290, cav(120 + i * 120, 1290, 108)) : '').join('') : G(540, 1290, 0, 1, cxa('PAGOU 2', 270, 1215, 540, 150, 116, '#fff', AMC))); }) + TT2('PAGOU 2', 'RECEBEU 8', 104, 128);
const t1 = em(1, 'só?') - .25, N1 = (T) => Math.max(0, Math.min(8, Math.floor((T - .1) / ((t1 - L_[1].start - .1) / 8)) + 1));
const F1 = TV(1, L_[1].start + .02, t1, (t) => { const n = N1(t + .02), p = ((t - .08) % ((t1 - L_[1].start - .1) / 8)); return LUZ + mesa(t, 214, 232, 610, 935, n) + G(540, 1170, 0, 1 + .08 * Math.max(0, 1 - p / .12), cxa(n || '0', 390, 1085, 300, 170, 150, n > 7 ? VD : AM, AMC)); }) + BG(1, t1, null, (t) => LUZ + G(540, 850, 0, 1 + .03 * t, mesa(t, 224, 240, 660, 1000)) + surge(t - .05, 540, 1275, cxa('8 PÂNTANOS', 170, 1195, 740, 160, 104, AM, AMC))) + vis(1, null, t1, TT('UM TERRENO SÓ?', 108)) + vis(1, t1, null, TT('CONTA OS PÂNTANOS', 92));
const t2 = em(2, 'Paga') - .1, t2v = em(2, 'vira,'), t2e = em(2, 'entra'), t2p = em(2, 'por');
const F2 = TV(2, L_[2].start + .02, t2, (t) => brilho(540, 850, 640, RX, .5) + G(540, 850, 2 * w_(t, 1.1), 1 + .06 * t, carta('coffers', 290, 500, 500))) + BG(2, t2, t2e, (t) => { const T = t + t2, q = ease_(cl((T - t2v) / .28)); return LUZ + G(540, 540, 0, 1, rec('coffers', 40, 470, 1000, [84, 652, 562, 96], T > t2v ? [[92, 662, 88, 40]] : [[90, 662, 40, 40]])) + G(540, 985, 90 * q, 1 + .01 * w_(t, .8), carta('coffers', 350, 720, 380)) + pop_(t - .15, 150, 960, cxa('2', 50, 870, 200, 180, 160, AM, AMC)) + pop_(T - t2v - .2, 900, 960, cxa('VIRA', 822, 900, 220, 120, 80, '#fff', AMC)); })
  + BG(2, t2e, null, (t) => { const T = t + t2e, d = Math.min(.17, (Z(2) - t2e - .5) / 8), n = Math.max(0, Math.min(8, Math.floor((t - .1) / d) + 1)), v = (t - .1) % d; return LUZ + mesa(t, 172, 200, 590, 850) + PK.map((_, i) => { const u = t - .1 - i * d; if (u < 0) return ''; const q = ease_(cl(u / .3)), x0 = 540 + (i % 4 - 1.5) * 200, y0 = i < 4 ? 650 : 910; return cav(mix(x0, 120 + i * 120, q), mix(y0, 1075, q) - 60 * Math.sin(Math.PI * q), 108); }).join('') + G(540, 1250, 0, n && n < 8 ? 1 + .07 * Math.max(0, 1 - v / .1) : 1, cxa('+' + n + (n > 7 ? ' PRETAS' : ''), n > 7 ? 190 : 390, 1160, n > 7 ? 700 : 300, 180, n > 7 ? 106 : 140, n > 7 ? VD : AM, AMC)); })
  + vis(2, null, t2, TT('CABAL COFFERS', 112)) + vis(2, t2, t2e, TT('PAGA 2 E VIRA', 112)) + vis(2, t2e, null, TT('1 POR PÂNTANO', 112));
const t3 = em(3, 'Ele') - .05, t3b = em(3, 'juros.');
const F3 = BG(3, null, null, (t, j) => { const T = t + L_[3].start, p = T - .55 - L_[3].start, z = T - t3b; return grandeC('coffers', 'preto', t, j, { x: 365, y: 480, w: 350 }) + PK.map((_, i) => { const o = i > 5, q = o ? ease_(cl((p - (i - 6) * .22) / .25)) : 0, x = 120 + i * 120; return G(x, 1085, 0, 1 - .12 * q, `<div style="${D}transform:translateY(${(24 * q).toFixed(0)}px)">${cav(x, 1085 + 5 * w_(t, .9, i / 8), 108, q > .5)}</div>`); }).join('') + (T < t3 ? pop_(p, 540, 1255, cxa('8 − 2', 290, 1170, 500, 170, 140, '#fff', AMC)) : surge(T - t3, 540, 1255, G(540, 1255, 0, z > 0 && z < .35 ? 1 + .12 * Math.sin(Math.PI * z / .35) : 1, cxa('LÍQUIDO +6', 150, 1165, 780, 180, 112, VD, AMC)))); }) + vis(3, null, t3, TT('PAGOU 2, VIERAM 8', 94)) + vis(3, t3, null, TT('COM JUROS', 124));
const t4 = em(4, 'relaxa,') - .05, t4a = em(4, 'descobre'), t4b = em(4, 'jogada');
const F4 = TV(4, L_[4].start + .02, t4a, (t) => { const T = t + L_[4].start; return LUZ + G(540, 790, 0, 1 + .02 * t, mesa(t, 214, 232, 640, 965)) + pop_(T - t4, 540, 800, G(540, 800, -5, 1, cxa('RELAXOU', 170, 700, 740, 190, 130, '#fff', AMC))); })
  + BG(4, t4a, t4b, (t) => brilho(540, 800, 700, RX, .5) + G(540, 800, 0, 1, `<div style="position:absolute;left:50px;top:470px;width:980px;height:740px;overflow:hidden;border-radius:14px;outline:6px solid #fff"><img src="cards/coffers.png" style="position:absolute;width:1260px;left:-140px;top:-172px;transform-origin:660px 500px;transform:scale(${(1 + .16 * t).toFixed(3)})"></div>`) + surge(t - .12, 540, 1280, cxa('ARTE: DON HAZELTINE', 90, 1225, 900, 112, 70, '#fff', AMC)))
  + BG(4, t4b, Z(4) + .9, (t, j) => grandeC('coffers', 'preto', t, j, { x: 340, y: 470, w: 400 }) + PK.map((_, i) => pop_(t - .02 - i * .08, 0, 0, '') || t > i * .08 ? (() => { const q = ease_(cl((t - i * .08) / .3)), x = 120 + i * 120; return cav(x, mix(400, 1130, q) + 6 * w_(t, .9, i / 8), 112); })() : '').join('') + surge(t - .7, 540, 1290, cxa('8 PRONTAS PRA JOGAR', 100, 1220, 880, 130, 68, VD, AMC)))
  + vis(4, null, t4a, TT('SÓ 8 PÂNTANOS…', 108)) + vis(4, t4a, null, TT('NÃO RELAXA', 124));
return {
  id: 'ep75_pagou_2_recebeu_8', bug: 'TV SAL', poster: 'comandante',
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
  canais: [{"de": 0, "ch": 5, "canal": "O TERRENO", "img": "", "cred": "Cabal Coffers (Torment), nº 139. Arte: Don Hazeltine. Swamp: Jerry Tiritilli.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 1, "ch": 8, "canal": "O TERRENO", "img": "", "cred": "Swamps (Odyssey): J. Tiritilli, A. Swekel, R. Alexander, A. Pollack.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 2, "ch": 9, "canal": "O TERRENO", "img": "", "cred": "Cabal Coffers: Don Hazeltine. Swamps: Tiritilli, Swekel, Alexander, Pollack.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 3, "ch": 3, "canal": "O TERRENO", "img": "", "cred": "Cabal Coffers (Torment): Don Hazeltine. Swamp: Jerry Tiritilli.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Terreno paga a conta e deixa troco", "Pântano número oito fecha o caixa", "Cofre abre com duas manas na mão", "Mesa relaxa e o cofre agradece"] },
};
})();
