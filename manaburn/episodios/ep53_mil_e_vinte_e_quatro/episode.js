// MB-EP53 · 10 terrenos. 1.024 insetos.. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.
const EP = (() => {
const COR = 'verde', CR = "Scute Swarm (Duskmourn: House of Horror Commander), nº 197. Arte: Alex Konstad.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
const num = (a, b, x, y, w, h, cor, s = 1, f = 130, g = 46) => G(x + w / 2, y + h / 2, 0, s, `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:18px;${cx}background:rgba(58,58,62,.95)"><div style="font-size:${f}px;line-height:${h - g - 26}px;letter-spacing:-3px;color:${cor}">${a}</div><div style="font-size:${g}px;line-height:${g + 6}px">${b}</div></div>`);
// n cartas exatas numa grelha: azulejo da mesma imagem oficial
const gra = (n, cx0, y0, W, H) => { const k = Math.round(Math.log2(n)), c = 2 ** Math.ceil(k / 2), l = n / c, w = Math.min(W / c, H / l / 1.398), h = w * 1.398; return `<div style="position:absolute;left:${cx0 - c * w / 2}px;top:${y0 + (H - l * h) / 2}px;width:${c * w}px;height:${l * h}px;background:url(cards/scute.png) 0 0/${w}px ${h}px;filter:drop-shadow(0 8px 12px rgba(0,0,0,.55))"></div>`; };
const NUM = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024], pt = n => n >= 1000 ? '1.024' : '' + n;
const ins = (x, y, w, r = 0, s = 1) => G(x, y, r, s, carta('scute', x - w / 2, y - w * .699, w, 'filter:drop-shadow(0 8px 10px rgba(0,0,0,.55));'));
const t0 = em(0, 'Mil') - .05;
const F0 = SALA(0, null, null, (t, j) => CD('scute', t, j, { s: 1 + .015 * t }) + num('10', 'TERRENOS NOVOS', 44, 334, 512, 220, '#fff', bate_(t, .35, .1), 150, 46) + num('1.024', 'INSETOS', 44, 580, 512, 250, VD, bate_(t - t0, .4, .14), 176, 54));
const F1 = SALA(1, null, null, (t) => { const n = Math.min(12, Math.floor(t * 9) + 1); return caixa(['ISSO É CARTA', 'OU INFESTAÇÃO?'], 44, 322, 992, 92) + [...Array(n)].map((_, i) => { const u = t - i / 9, e = ease_(cl(u / .18)), x = 120 + (i * 5 % 12) * 77, y = 700 + (i % 3) * 62 - 60 * (1 - e); return ins(x, y, 168, (i * 37) % 40 - 20 + 2 * w_(t, .8, i / 6), .5 + .5 * e); }).join(''); });
const t2 = em(2, 'Com') - .08 || L_[2].start + 1, t2c = em(2, 'cada') - .05, t2b = em(2, 'dobra') - .05;
const F2 = SALA(2, null, t2, (t, j) => CD('scute', t, j, { s: 1 + .03 * t }) + surge(t - .03, 300, 520, caixa(['SCUTE', 'SWARM'], 44, 400, 512, 124)))
  + SALA(2, t2, null, (t) => { const T = t + t2, u = T - t2b, e = ease_(cl(u / .3)); return rec('scute', 40, 326, 1000, [56, 672, 632, 132], T > t2c ? [[62, 767, 624, 36]] : [[152, 736, 356, 36]])
    + (T < t2c ? surge(t - .05, 540, 730, caixa(['SEIS TERRENOS', 'OU MAIS'], 190, 620, 700, 82)) : (u > 0 ? ins(mix(200, 420, e), 750, 210, 3 * e) : '') + ins(200, 750, 210, -2 * e) + (u > 0 ? num('×2', 'CADA TERRENO', 590, 610, 446, 280, VD, bate_(u, .35, .16), 190, 50) : surge(T - t2c, 813, 750, num('+1', 'TERRENO', 590, 610, 446, 280, '#fff', 1, 190, 50)))); });
const F3 = SALA(3, null, null, (t, j) => CD('scute', t + 1, j) + surge(t, 300, 520, caixa(['TUDO', 'QUANTO?'], 44, 400, 512, 98)));
const ms = [L_[4].start + .02, em(4, 'Quatro.'), em(4, 'Oito.'), em(4, 'Dezesseis.')], t4 = em(4, 'décimo,');
const H4 = ms.concat([...Array(5)].map((_, i) => ms[3] + .35 + i * Math.max(.05, (t4 - ms[3] - .35) / 5)), [t4]);
const F4 = SALA(4, null, null, (t) => { const T = t + L_[4].start, i = Math.max(1, H4.filter(h => T >= h).length), v = T - H4[i - 1]; return G(330, 620, 0, bate_(v, .2, i > 9 ? .07 : .03), gra(NUM[i], 330, 326, 590, 600)) + num(i + 'º', 'TERRENO', 664, 334, 372, 220, '#fff', bate_(v, .2, .06), 140, 50) + num(pt(NUM[i]), 'INSETOS', 664, 580, 372, 300, VD, bate_(v, .25, i > 9 ? .2 : .1), i > 9 ? 122 : 180, 54); });
const monte = (n, t) => [...Array(n)].map((_, i) => { const l = Math.floor(i / 9), x = 70 + (i % 9) * 118 + (l % 2 ? 50 : 0), y = 880 - l * 74 + 6 * w_(t, .6, i / 7); return ins(x, y, 128, (i * 47) % 60 - 30); }).join('');
const F5 = SALA(5, null, null, (t) => monte(Math.min(36, 14 + Math.floor(t * 26)), t) + surge(t, 540, 430, caixa(['NÃO CABE NA MESA'], 44, 322, 992, 92)));
const F6 = SALA(6, null, null, (t) => monte(Math.min(63, 36 + Math.floor(t * 30)), t) + surge(t, 540, 430, caixa(['NEM NA CASA'], 44, 322, 992, 120)));
const F7 = SALA(7, null, null, (t, j) => { const e = ease_(cl((t - .1) / .35)); return CD('forest', t, j, { x: mix(700, 588, e), y: mix(200, 322, e) }) + surge(t, 300, 520, caixa(['ERA SÓ', 'UM', 'TERRENO'], 44, 370, 512, 96)); });
const t8 = em(8, 'B,') - .05;
const op = (l, a, y, on) => `<div style="position:absolute;left:44px;top:${y}px;width:512px;height:236px;border-radius:18px;${cx}background:rgba(58,58,62,.95);box-shadow:${on ? '0 0 0 7px #fff' : 'none'}"><div style="font-size:120px;line-height:130px">${l}</div><div style="font-size:50px;line-height:64px">${a}</div></div>`;
const F8 = SALA(8, null, null, (t, j) => { const T = t + L_[8].start; return CD('scute', t, j) + surge(t, 300, 452, op('A', 'INSETICIDA', 334, T < t8)) + (T > t8 ? surge(T - t8, 300, 712, op('B', 'JOGO COM ELA', 594, true)) : ''); });
const t9 = em(9, 'Com') - .05;
const F9 = SALA(9, null, null, (t) => { const T = t + L_[9].start; return ins(250, 660, 360, -3 + 1.5 * w_(t, 1.3)) + (T < t9 ? surge(t, 740, 640, caixa(['EU', 'JOGO'], 480, 520, 540, 124)) : surge(T - t9, 740, 640, caixa(['COM O', 'INSETICIDA', 'NA MÃO'], 470, 470, 560, 88))); });
const tA = em(10, 'Escaneia') - .05;
const F10 = SALA(10, null, null, (t, j) => { const T = t + L_[10].start; return CD('scute', t, j, { s: 1 + .008 * t }) + (T < tA ? surge(t - .03, 300, 500, caixa(['TEM UMA', 'DESSAS?'], 44, 400, 512, 98)) : surge(T - tA, 300, 500, caixa(['ESCANEIA', 'NO', 'BINDER'], 44, 370, 512, 92))); });
return {
  id: 'ep53_mil_e_vinte_e_quatro', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/scute.png', cred: CR }, legenda_paginas: 58, legenda_em: {  },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10].map((h, k) => ({ "de": k, ate: k, html: ([].includes(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'perto'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'perto'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'perto'],
    ['rest', 'finger', 'cam', 'cam', 'up', 'flat', 'duo'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ["neutro", "desconfiado", "neutro", "indignado", "neutro", "admirado", "neutro", "desconfiado", "neutro", "indignado", "neutro"],
  inserts: [],
  canais: [{"de": 0, "ch": 5, "canal": "A CONTA", "img": "cards/scute.png", "cred": "Scute Swarm (Duskmourn: House of Horror Commander), nº 197. Arte: Alex Konstad.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 7, "ch": 8, "canal": "A CONTA", "img": "cards/scute.png", "cred": "Forest (Foundations), nº 280. Arte: Rebecca Guay.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 8, "ch": 9, "canal": "A CONTA", "img": "cards/scute.png", "cred": "Scute Swarm (Duskmourn: House of Horror Commander), nº 197. Arte: Alex Konstad.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Inseto dobra e pede mesa maior", "Terreno novo assusta vizinhança", "Calculadora abandona a partida", "Loja estuda dedetização"] },
};
})();
