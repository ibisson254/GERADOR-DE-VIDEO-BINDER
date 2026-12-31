// MB-ESP09 · 12 badaladas. Mão nova. Especial de Ano Novo (31/12/2026), formato Sofá. Helpers iguais aos do MB-EP75.
const EP = (() => {
const COR = 'azul', CR = "Midnight Clock / Relógio da Meia-noite (Throne of Eldraine), nº 54. Arte: Alexander Forssberg.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
const CAMS = { duo: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1230 }, perto: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 } };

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

// ---------- MB-ESP09 ----------
const pop_ = (v, x, y, h) => v > 0 ? surge(v, x, y, h) : '';
const FIMV = DATA.T_SLAM;                                         // o cartaz da última fala vai até a TV apagar
const fimk = k => L_[k + 1] ? L_[k + 1].start : FIMV + .1;
const SALA = (k, a, b, fn) => quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? fimk(k) : b, fn) + (k === 0 && a === null ? '' : '');
// carta inteira à direita, na sala, com aura e flutuação
const CD = (t, j, o = {}) => { const { x = 588, y = 322, w = 446, s = 1, r = 1.2 } = o; return `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translateY(${(8 * w_(t, 2.2)).toFixed(1)}px) rotate(${(r + .9 * w_(t, 3.1)).toFixed(2)}deg) scale(${(s * (1 + .014 * w_(t, 1))).toFixed(4)})">${aura(x, y, w, j)}${carta('relogio', x, y, w)}</div>`; };
// contador grande à esquerda: caixa cinza, texto branco
const CT = (n, o = {}) => { const { s = 1, dx = 0, y = 372, luz = 0 } = o; return `<div style="${D}transform-origin:300px ${y + 150}px;transform:translateX(${dx.toFixed(1)}px) scale(${s.toFixed(3)})"><div style="position:absolute;left:44px;top:${y}px;width:512px;height:318px;border-radius:18px;${cx}background:rgba(58,58,62,.95);${luz ? `box-shadow:0 0 ${70 * luz}px ${16 * luz}px rgba(92,180,255,${.95 * luz}),inset 0 0 0 7px ${AZUL};` : ''}"><div style="font-size:204px;line-height:226px;letter-spacing:-6px">${n}<span style="font-size:112px;letter-spacing:-2px">/12</span></div><div style="font-size:36px;line-height:50px;letter-spacing:1px">MARCADORES DE HORA</div></div></div>`; };
const bate_ = (u, d = .26, a = .16) => u >= 0 && u < d ? 1 + a * Math.sin(Math.PI * u / d) : 1;
const caixa = (ls, x, y, w, s, lh = 1.12) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;padding:20px 0 24px;border-radius:18px;font-size:${s}px;line-height:${lh};${cx}background:rgba(58,58,62,.95)">${ls.join('<br>')}</div>`;
// luz azul a abrir atrás da carta: raios e clarão, sem fogos
const RAIOS = (x, y, q, rot, o = 1) => `<div style="position:absolute;left:${x - 1300}px;top:${y - 1300}px;width:2600px;height:2600px;opacity:${o.toFixed(2)};transform:rotate(${rot.toFixed(1)}deg) scale(${q.toFixed(3)});background:repeating-conic-gradient(rgba(130,200,255,.62) 0deg 7deg,rgba(60,130,255,0) 11deg 26deg,rgba(130,200,255,.62) 30deg);-webkit-mask-image:radial-gradient(circle,#000 0,rgba(0,0,0,.65) 32%,transparent 68%)"></div>`;
const CLARAO = o => o > .01 ? `<div style="${D}background:radial-gradient(circle at 50% 42%,rgba(235,247,255,${o.toFixed(2)}) 0,rgba(92,180,255,${(o * .8).toFixed(2)}) 45%,rgba(20,60,140,${(o * .55).toFixed(2)}) 100%)"></div>` : '';
const FUNDO_AZUL = `<div style="${D}background:radial-gradient(ellipse 900px 1000px at 50% 44%,rgba(70,150,255,.42) 0,rgba(20,50,110,.3) 60%,rgba(5,10,16,0) 100%)"></div>`;
// doze marcadores: duas filas de seis
const PIPS = (n, t, y = 1262) => [...Array(12)].map((_, i) => { const x = 165 + (i % 6) * 150, yy = y + (i > 5 ? 118 : 0), on = i < n, ult = i === 11; return `<div style="position:absolute;left:${x - 50}px;top:${yy - 50}px;width:100px;height:100px;border-radius:50%;box-sizing:border-box;border:6px solid ${on ? '#fff' : AZUL};background:${on ? '#2E7FD6' : 'rgba(20,24,30,.92)'};color:#fff;text-align:center;line-height:88px;font-size:50px;${FT}transform:scale(${ult && !on && n >= 11 ? (1 + .12 * w_(t, .5)).toFixed(3) : 1})">${i + 1}</div>`; }).join('');
const LEQUE = (n, t, u, px, py, R, w, passo, dt) => [...Array(7)].map((_, i) => { const v = u - i * dt; if (v < 0 || i >= n) return ''; const q = ease_(cl(v / .24)), a = (i - 3) * passo * q + 1.2 * w_(t, 1.3, i / 7); return `<div style="${D}transform-origin:${px}px ${py}px;transform:rotate(${a.toFixed(2)}deg) translateY(${(260 * (1 - q)).toFixed(0)}px)">${verso(px - w / 2, py - R, w, true)}</div>`; }).join('');
const pilhaV = (x, y, w, n = 5) => [...Array(n)].map((_, i) => verso(x - w / 2 + i * 3, y - i * 7, w, false)).join('');

// 0 · BURN «Dez… onze…»: a carta e o 11/12 já no quadro 0; o contador anda com a contagem dele
const c10 = em(0, 'Dez…'), c11 = em(0, 'onze…');
const F0 = SALA(0, null, null, (t, j) => { const n = t < c10 ? 11 : t < c11 ? 10 : 11, u = t < c10 ? -1 : t - (n === 10 ? c10 : c11), tr = t < c10 ? (j % 2 ? 7 : -7) : 0; return CD(t, j, { s: 1 + .022 * t }) + CT(n, { s: Math.max(bate_(u), 1 + .018 * w_(t, .5)), dx: tr }); });
// 1 · MANA «Para de contar. Isso aí é um relógio, não é Ano Novo.»: ele de perto; corte seco para a carta
const c1 = em(1, 'Isso') - .05, c1b = em(1, 'não') - .03;
const F1 = SALA(1, null, c1, (t, j) => CT(11, { s: 1 + .03 * w_(t, .5), y: 330 })) + BC(1, c1, null, 'relogio', 'azul', {})
  + vis(1, c1, c1b, TT('É UM RELÓGIO', 112)) + vis(1, c1b, null, TT('NÃO É ANO NOVO', 104));
// 2 · BURN «É o Relógio da Meia-noite. Doze marcadores de hora…»
const c2 = em(2, 'Doze') - .05;
const F2 = SALA(2, null, c2, (t, j) => CD(t, j, { s: 1 + .02 * t }) + surge(t - .1, 300, 500, caixa(['RELÓGIO', 'DA MEIA-', 'NOITE'], 44, 372, 512, 106)))
  + BG(2, c2, null, (t, j) => FUNDO_AZUL + grandeC('relogio', 'azul', t, j, { x: 292, y: 462, w: 496, s: 1 }) + PIPS(Math.min(11, Math.floor(t / Math.max(.05, (fimk(2) - c2 - .35) / 11)) + 1), t)) + vis(2, c2, null, TT('12 MARCADORES DE HORA', 78));
// 3 · MANA «E ele marca em toda manutenção. Da mesa inteira.»: a linha da carta e depois os quatro lugares da mesa
const c3 = em(3, 'toda') - .1, c3b = em(3, 'Da') - .05;
const LUG = [['VOCÊ', 540, 1300], ['JOGADOR 2', 188, 860], ['JOGADOR 3', 540, 538], ['JOGADOR 4', 892, 860]];
const F3 = SALA(3, null, c3, (t, j) => CD(t, j) + CT(11, { s: 1 + .02 * w_(t, .5) }))
  + BG(3, c3, c3b, (t, j) => FUNDO_AZUL + `<div style="${D}transform-origin:540px 900px;transform:scale(${(1 + .035 * t).toFixed(3)})">${rec('relogio', 40, 640, 1000, [52, 655, 640, 285], t > .25 ? [[60, 742, 622, 74]] : []).replaceAll(AM, AZUL)}</div>` + surge(t - .1, 540, 1215, cxa('A CADA MANUTENÇÃO, +1', 90, 1150, 900, 124, 70)))
  + BG(3, c3b, null, (t, j) => { const d = Math.min(.24, (fimk(3) - c3b - .35) / 4); return FUNDO_AZUL + grandeC('relogio', 'azul', t + .2, j, { x: 372, y: 632, w: 336 }) + LUG.map(([n, x, y], i) => { const u = t - .04 - i * d; return G(x, y, 0, u > 0 ? bate_(u, .24, .14) : .94, `<div style="position:absolute;left:${x - 158}px;top:${y - 78}px;width:316px;height:156px;border-radius:16px;${cx}background:${u > 0 ? 'rgba(46,127,214,.97)' : 'rgba(58,58,62,.95)'}"><div style="font-size:46px;line-height:62px">${n}</div><div style="font-size:80px;line-height:80px">${u > 0 ? '+1' : '·'}</div></div>`); }).join(''); })
  + vis(3, c3, null, TT('TODA MANUTENÇÃO', 100));
// 4 · BURN «Na décima segunda badalada, mão e cemitério voltam pro grimório…»: 12/12 no sino, a luz abre
const c4 = em(4, 'badalada,') + .02, c4b = em(4, 'mão') - .04, c4c = em(4, 'voltam') - .05;
const F4 = SALA(4, null, c4b, (t, j) => { const T = t + L_[4].start, u = T - c4, on = u >= 0; return (on ? RAIOS(811, 634, .3 + .9 * ease_(cl(u / .5)), 22 * u, Math.min(1, u * 8)) : '') + CD(t, j, { s: on ? 1.02 * bate_(u, .4, .07) : 1 + .012 * t }) + CT(on ? 12 : 11, { s: on ? bate_(u, .4, .2) : 1 + .03 * w_(t, .4), dx: on ? 0 : 4 * w_(t, .13), luz: on ? 1 : 0 }) + (on ? CLARAO(.6 * (1 - cl(u / .35))) : ''); })
  + BG(4, c4b, null, (t, j) => { const u = t + c4b - c4c, D1 = Math.max(.5, fimk(4) - c4c - .35); let h = FUNDO_AZUL + RAIOS(540, 900, 1, 14 * t, .35);
      for (let i = 0; i < 5; i++) { const q = ease_(cl((u - i * D1 / 8) / (D1 * .45))), arc = Math.sin(Math.PI * q);
        const x1 = mix(190 + (i - 2) * 34, 540, q), y1 = mix(640 + Math.abs(i - 2) * 9, 1010, q) - 90 * arc, r1 = mix((i - 2) * 9, 180, q);
        const x2 = mix(890 + i * 4, 540, q), y2 = mix(640 - i * 9, 1010, q) - 90 * arc, r2 = mix(6 * (i % 2 ? 1 : -1), -180, q);
        if (q < 1) h += G(x1, y1, r1 + 2 * w_(t, .8, i / 5), 1, verso(x1 - 90, y1 - 126, 180, false)) + G(x2, y2, r2, 1, verso(x2 - 90, y2 - 126, 180, false)); }
      return h + G(540, 1010, 0, u > 0 ? 1 + .035 * Math.abs(Math.sin(u * 11)) : 1, pilhaV(540, 900, 230, 6)) + cxa('MÃO', 60, 800, 260, 88, 60) + cxa('CEMITÉRIO', 740, 800, 300, 88, 50) + cxa('GRIMÓRIO', 350, 1262, 380, 100, 66); })
  + vis(4, c4b, null, TT('TUDO VOLTA', 116));
// 5 · MANA «E você compra sete cartas. Mão nova. Ano novo.»: embaralha, abre sete, volta à dupla
const c5 = em(5, 'compra') - .02, c5b = em(5, 'Mão') - .05, c5c = em(5, 'Ano') - .03;
const F5 = BG(5, null, c5, (t) => { const f = Math.abs(Math.sin(t * 9)); return FUNDO_AZUL + [...Array(8)].map((_, i) => { const l = i % 2 ? 1 : -1; return G(540, 900, l * 9 * f, 1, verso(540 - 120 + l * 165 * f, 760 - i * 9, 240, false)); }).join(''); })
  + BG(5, c5, c5b, (t) => { const dt = Math.min(.16, (c5b - c5 - .4) / 7), n = Math.max(1, Math.min(7, Math.floor(t / dt) + 1)); return FUNDO_AZUL + RAIOS(540, 900, 1, 12 * t, .4) + LEQUE(7, t, t, 540, 1560, 900, 236, 8.8, dt) + G(540, 1290, 0, bate_(t % dt, dt, n < 7 ? .1 : 0), cxa(n + (n > 1 ? ' CARTAS' : ' CARTA'), 270, 1220, 540, 140, 100)); })
  + vis(5, null, c5, TT('EMBARALHA', 116)) + vis(5, c5, c5b, TT('COMPRA 7', 124))
  + SALA(5, c5b, null, (t) => { const T = t + c5b, z = T - c5c; return RAIOS(540, 690, 1, 14 * t, .5) + LEQUE(7, t, 9, 540, 1290, 800, 200, 9.5, 0) + CLARAO(.6 * (1 - cl(t / .25))) + G(540, 370, 0, z > 0 ? bate_(z, .3, .1) : bate_(t, .3, .1), TT(z > 0 ? 'ANO NOVO' : 'MÃO NOVA', 124)); });
// 6 · BURN: a dupla, a carta com aura e a pergunta
const c6 = em(6, 'BINDER') - .1, c6b = em(6, 'qual') - .05;
const F6 = SALA(6, null, null, (t, j) => { const T = t + L_[6].start, z = T - c6b; return CD(t, j, { s: bate_(z, .35, .05) * (1 + .008 * t) }) + (z < 0 ? surge(t - .05, 300, 500, caixa(T < c6 ? ['ESCANEIA', 'O RELÓGIO'] : ['ESCANEIA', 'NO BINDER'], 44, 400, 512, 86)) : surge(z, 300, 580, caixa(['QUAL CARTA', 'VOCÊ QUER', 'NA SUA', 'MÃO NOVA', 'DE 2027?'], 44, 352, 512, 78))); });
return {
  id: 'esp09_ano_novo_12_badaladas', bug: 'TV SAL', poster: 'comandante', calendario: { loja: 'BINDER', frase: 'FELIZ ANO NOVO', rodape: '', mes: 'DEZ', ano: '2026', dia: '31', semana: 'QUINTA' },
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/relogio.png', cred: CR }, legenda_paginas: 58, legenda_em: {},
  cartazes: [F0, F1, F2, F3, F4, F5, F6].map((h, k) => ({ "de": k, ate: k, html: ([1, 2, 3, 4, 5].includes(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'perto'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'other', 'cam', 'up', 'flat', 'duo'],
    ['shrug', 'rest', 'cam', 'cam', 'up', 'flat', 'duo'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ["neutro", "desconfiado", "neutro", "neutro", "indignado", "neutro", "neutro"],
  inserts: [],
  canais: [{"de": 0, "ch": 12, "canal": "ANO NOVO", "img": "cards/relogio.png", "cred": CR, "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '23:59', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Relógio marca onze. Falta uma.", "Mesa inteira conta junto", "Mão velha vai pro grimório", "Sete cartas para 2027"] },
};
})();
