// MB-EP78 · 10 permanentes. 10 de vida. A mesa toda.. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.
const EP = (() => {
const COR = 'preto', CR = "Bolas's Citadel (War of the Spark), nº 79. Arte: Jonas De Ro.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
const quadros = (k, a, b, fn) => { const p = 1 / 15, n = Math.ceil((b - a) / p); return [...Array(n)].map((_, j) => vis(k, a + j * p - .004, Math.min(b, a + (j + 1) * p) - .004, fn(j * p, j))).join(''); };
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
const CAMS = { duo: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1230 }, perto: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1185 } };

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

// ---------- desenho «sala» (31/12/2026): dupla e TV inteiras em baixo, carta e contas na parede ----------
const AMC = 'rgba(20,24,30,.96)', RX = '150,100,215';
const rec = (img, x, y, w, [cx0, cy0, cw, ch], ms = [], borda = '#fff') => { const e = w / cw; return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${ch * e}px;overflow:hidden;border-radius:14px;outline:6px solid ${borda}"><img src="cards/${img}.png" style="position:absolute;width:${745 * e}px;left:${-cx0 * e}px;top:${-cy0 * e}px">${ms.map(m => `<div style="position:absolute;left:${(m[0] - cx0) * e}px;top:${(m[1] - cy0) * e}px;width:${m[2] * e}px;height:${m[3] * e}px;border-radius:12px;border:7px solid ${AM};box-shadow:0 0 24px ${AM};box-sizing:border-box"></div>`).join('')}</div>`; };
const pop_ = (v, x, y, h) => v > 0 ? surge(v, x, y, h) : '';
const fimk = k => L_[k + 1] ? L_[k + 1].start : DATA.T_SLAM + .1;
const SALA = (k, a, b, fn) => (k === 0 && a === null ? vis(0, null, .02, fn(0, 0)) : '') + quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? fimk(k) : b, fn);
const CD = (img, t, j, o = {}) => { const { x = 588, y = 322, w = 446, s = 1, r = 1.2 } = o; return `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translateY(${(8 * w_(t, 2.2)).toFixed(1)}px) rotate(${(r + .9 * w_(t, 3.1)).toFixed(2)}deg) scale(${(s * (1 + .014 * w_(t, 1))).toFixed(4)})">${aura(x, y, w, j)}${carta(img, x, y, w)}</div>`; };
const bate_ = (u, d = .26, a = .16) => u >= 0 && u < d ? 1 + a * Math.sin(Math.PI * u / d) : 1;
const caixa = (ls, x, y, w, s, lh = 1.12) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;padding:20px 0 24px;border-radius:18px;font-size:${s}px;line-height:${lh};${cx}background:rgba(58,58,62,.95)">${ls.join('<br>')}</div>`;
const FUNDO = `<div style="${D}background:radial-gradient(ellipse 900px 1000px at 50% 44%,rgba(150,100,215,.36) 0,rgba(60,30,110,.24) 60%,rgba(5,10,16,0) 100%)"></div>`;
const PK = ['zumbi', 'servo', 'zumbi', 'servo', 'zumbi', 'servo', 'zumbi', 'servo', 'zumbi', 'servo'], VM = '#FF7A6E';
const px = i => 118 + (i % 5) * 152, py = (i, a, b) => i < 5 ? a : b;
const ficha = (i, x, y, w, r = 0, s = 1) => G(x, y, r, s, carta(PK[i], x - w / 2, y - w * .699, w, 'filter:drop-shadow(0 8px 10px rgba(0,0,0,.55));'));
const lin = (a, b, y, cor, s = 1) => G(300, y + 100, 0, s, `<div style="position:absolute;left:44px;top:${y}px;width:512px;height:204px;border-radius:18px;${cx}background:rgba(58,58,62,.95)"><div style="font-size:132px;line-height:132px;letter-spacing:-3px;color:${cor}">${a}</div><div style="font-size:54px;line-height:56px">${b}</div></div>`);
// 0 · carta e a conta inteira no quadro 0
const t0 = em(0, 'de') - .35, t0b = em(0, 'A');
const F0 = SALA(0, null, null, (t, j) => CD('citadel', t, j, { s: 1 + .015 * t }) + lin('10', 'PERMANENTES', 334, '#fff', bate_(t, .35, .1)) + lin('−10', 'DE VIDA', 556, VM, bate_(t - t0, .35, .14)) + (t < t0b ? '' : surge(t - t0b, 300, 830, caixa(['A MESA TODA'], 44, 778, 512, 62))));
// 1 · as dez entram uma a uma
const t1 = em(1, 'coisas?');
const F1 = SALA(1, null, null, (t) => { const d = (t1 - L_[1].start) / 10, n = Math.max(1, Math.min(10, Math.floor((t - .04) / d) + 1)), v = t - .04 - (n - 1) * d; return caixa(['CONTA COMIGO'], 44, 322, 992, 74) + PK.map((_, i) => { const u = t - .04 - i * d; if (u < 0) return ''; const e = ease_(cl(u / .2)); return ficha(i, px(i), py(i, 560, 774) - 90 * (1 - e) + 4 * w_(t, .9, i / 8), 142, 2 * w_(t, 1.3, i / 6), .6 + .4 * e); }).join('')
  + G(926, 664, 0, bate_(v, .18, n > 9 ? .2 : .08), `<div style="position:absolute;left:816px;top:534px;width:222px;height:262px;border-radius:18px;${cx}background:rgba(58,58,62,.95);color:${n > 9 ? VD : '#fff'}"><div style="font-size:150px;line-height:180px;letter-spacing:-4px">${n}</div><div style="font-size:27px;line-height:46px">PERMANENTES</div></div>`); });
// 2 · nome · vira e sacrifica as dez · os três oponentes descem juntos
const t2 = em(2, 'Vira,') - .08, t2s = em(2, 'sacrifica'), t2n = em(2, 'não') - .05, t2e = em(2, 'cada') - .05, t2p = em(2, 'perde');
const F2 = SALA(2, null, t2, (t, j) => CD('citadel', t, j, { s: 1 + .03 * t }) + surge(t - .05, 300, 520, caixa(["BOLAS'S", 'CITADEL'], 44, 400, 512, 100)))
  + SALA(2, t2, t2e, (t, j) => { const T = t + t2, q = ease_(cl((t - .1) / .3)), d = (t2e - t2s - .45) / 10, k = Math.max(0, Math.min(10, Math.floor((T - t2s) / d) + 1)), v = T - t2s - (k - 1) * d;
    return rec('citadel', 40, 326, 1000, [56, 872, 632, 74], T > t2s ? [[104, 873, 494, 38]] : [[58, 873, 46, 38]]) + PK.map((_, i) => { const u = T - t2s - i * d, e = ease_(cl(u / .3)), x0 = [96, 206, 316, 780, 900][i % 5], y0 = py(i, 575, 765); return e >= 1 ? '' : ficha(i, mix(x0, 540, e), mix(y0, 690, e) + 4 * w_(t, .9, i / 8), 104, 220 * e, 1 - .85 * e); }).join('')
      + G(540, 690, 90 * q, 1 + .03 * (k ? bate_(v, .16, 1) - 1 : 0), aura(430, 536, 220, j) + carta('citadel', 430, 536, 220))
      + (k ? G(540, 890, 0, bate_(v, .16, .08), cxa('SACRIFICOU ' + k, 300, 850, 480, 92, 58)) : cxa('VIRA', 400, 850, 280, 92, 64)) + (T > t2n ? surge(T - t2n, 540, 500, cxa('TERRENO NÃO CONTA', 250, 462, 580, 64, 42)) : ''); })
  + SALA(2, t2e, null, (t) => { const T = t + t2e, u = cl((T - t2p) / .8), n = 40 - Math.round(10 * ease_(u)), b = bate_(T - t2p - .8, .35, .14); return surge(t, 540, 390, cxa(`CADA OPONENTE <span style="color:${VM}">−10</span>`, 44, 326, 992, 130, 82)) + [0, 1, 2].map(i => pop_(t - .1 - i * .12, 198 + i * 342, 610, G(198 + i * 342, 610, 0, b, `<div style="position:absolute;left:${50 + i * 342}px;top:482px;width:296px;height:262px;border-radius:18px;${cx}background:rgba(58,58,62,.95)"><div style="font-size:158px;line-height:184px;letter-spacing:-4px;color:${T > t2p ? VM : '#fff'}">${n}</div><div style="font-size:34px;line-height:44px">OPONENTE ${i + 1}</div></div>`))).join('') + pop_(t - .3, 540, 820, rec('citadel', 250, 782, 580, [56, 904, 336, 42], [])); });
// 3 · o resto do texto · o topo vira · paga vida igual ao valor de mana
const t3 = em(3, 'Jogar') - .1, t3t = em(3, 'topo'), t3p = em(3, 'pagando') - .05;
const F3 = SALA(3, null, t3, (t, j) => CD('citadel', t, j, { s: 1 + .03 * t }) + surge(t - .05, 300, 520, caixa(['E O RESTO', 'DO TEXTO?'], 44, 400, 512, 84)))
  + SALA(3, t3, null, (t, j) => { const T = t + t3, q = cl((T - t3t + .1) / .4), e = ease_(q), f = Math.cos(Math.PI * q), x = mix(175, 450, e), y = 748 - 40 * Math.sin(Math.PI * q);
    return rec('citadel', 40, 326, 1000, [56, 732, 632, 132], T > t3p ? [[436, 767, 244, 36]] : [[60, 735, 600, 36]]) + [2, 1, 0].map(i => carta('verso_oficial', 65 - i * 7, 594 - i * 7, 220, 'filter:drop-shadow(0 6px 8px rgba(0,0,0,.5));')).join('')
      + G(x, y, 0, 1, `<div style="${D}transform-origin:${x}px ${y}px;transform:scaleX(${Math.max(.03, Math.abs(f)).toFixed(3)})">${f < 0 ? aura(x - 110, y - 154, 220, j) + carta('liliana', x - 110, y - 154, 220) : carta('verso_oficial', x - 110, y - 154, 220)}</div>`)
      + (T > t3p ? surge(T - t3p, 816, 690, lin2()) : pop_(t - .1, 816, 700, caixa(['DO TOPO'], 600, 640, 436, 82))); });
function lin2() { return `<div style="position:absolute;left:600px;top:560px;width:436px;height:340px;border-radius:18px;${cx}background:rgba(58,58,62,.95)"><div style="font-size:42px;line-height:70px">VALOR DE MANA 6</div><div style="font-size:150px;line-height:168px;letter-spacing:-4px;color:${VM}">−6</div><div style="font-size:54px;line-height:70px">DE VIDA</div></div>`; }
// 4 · a chamada na sala, com a carta inteira
const t4 = em(4, 'guarda') - .05, t4b = em(4, 'BINDER') - .05;
const F4 = SALA(4, null, null, (t, j) => { const T = t + L_[4].start; return CD('citadel', t, j, { s: 1 + .008 * t }) + (T < t4 ? surge(t - .05, 300, 500, caixa(['ESCANEIA', 'A TUA'], 44, 400, 512, 98)) : T < t4b ? surge(T - t4, 300, 500, caixa(['GUARDA', 'NA TUA', 'COLEÇÃO'], 44, 370, 512, 100)) : surge(T - t4b, 300, 500, caixa(['BINDER', 'VISION'], 44, 400, 512, 118))); });
return {
  id: 'ep78_10_permanentes_10_de_vida', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/citadel.png', cred: CR }, legenda_paginas: 58, legenda_em: {  },
  cartazes: [F0, F1, F2, F3, F4].map((h, k) => ({ "de": k, ate: k, html: ([].includes(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'perto'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'cam', 'cam', 'up', 'flat', 'duo'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ["neutro", "desconfiado", "neutro", "indignado", "neutro"],
  inserts: [],
  canais: [{"de": 0, "ch": 5, "canal": "A ÚLTIMA LINHA", "img": "cards/citadel.png", "cred": "Bolas's Citadel (War of the Spark), nº 79. Arte: Jonas De Ro.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 1, "ch": 8, "canal": "A ÚLTIMA LINHA", "img": "cards/citadel.png", "cred": "Fichas: Zombie, Simon Dominic. Servo, Victor Adame Minguez.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 2, "ch": 9, "canal": "A ÚLTIMA LINHA", "img": "cards/citadel.png", "cred": "Bolas's Citadel: Jonas De Ro. Fichas: Simon Dominic, Victor Adame Minguez.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 3, "ch": 3, "canal": "A ÚLTIMA LINHA", "img": "cards/citadel.png", "cred": "Bolas's Citadel: Jonas De Ro. Liliana, Dreadhorde General: Chris Rallis.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 4, "ch": 2, "canal": "A ÚLTIMA LINHA", "img": "cards/citadel.png", "cred": "Bolas's Citadel (War of the Spark), nº 79. Arte: Jonas De Ro.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Última linha muda a mesa", "Dez fichas somem de uma vez", "Topo do grimório cobra em vida", "Três oponentes, uma conta"] },
};
})();
