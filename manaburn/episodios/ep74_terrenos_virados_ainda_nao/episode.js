// MB-EP74 · Terrenos virados. Ainda não.. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.
const EP = (() => {
const COR = 'azul', CR = "Force of Will (Alliances), nº 28. Arte: Terese Nielsen. Island: Anson Maddocks.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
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
const AMC = 'rgba(20,24,30,.96)', AZ = '90,150,220';
const rec = (img, x, y, w, [cx0, cy0, cw, ch], ms = [], borda = '#fff') => { const e = w / cw; return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${ch * e}px;overflow:hidden;border-radius:14px;outline:6px solid ${borda}"><img src="cards/${img}.png" style="position:absolute;width:${745 * e}px;left:${-cx0 * e}px;top:${-cy0 * e}px">${ms.map(m => `<div style="position:absolute;left:${(m[0] - cx0) * e}px;top:${(m[1] - cy0) * e}px;width:${m[2] * e}px;height:${m[3] * e}px;border-radius:12px;border:7px solid ${AM};box-shadow:0 0 24px ${AM};box-sizing:border-box"></div>`).join('')}</div>`; };
const LUZ = `<div style="${D}background:radial-gradient(ellipse 620px 640px at 50% 43%,rgba(226,232,244,.6) 0,rgba(226,232,244,.32) 55%,rgba(226,232,244,0) 100%)"></div>`;
// terreno virado de lado: q = 0 de pé, 1 virado
const ilha = (cx, cy, w, q = 1, esc = 1) => G(cx, cy, 90 * q, esc, carta('ilha', cx - w / 2, cy - w * 520 / 745, w));
const fila = (t, cy, w, dx, q = 1) => [0, 1, 2, 3].map(i => ilha(540 + (i - 1.5) * dx, cy + 5 * w_(t, .9, i / 4), w, q)).join('');
const t0 = em(0, 'Ainda'), F0 = BG(0, null, null, (t, j) => { const u = t - .4 - t0, p = u > 0 && u < .3 ? .06 * Math.sin(Math.PI * u / .3) : 0; return fila(t, 1290, 232, 255) + G(540, 860, 0, 1 + p, grandeC('fow', 'azul', t, j, { x: 330, y: 570, w: 420 })); }) + TT2('TERRENOS VIRADOS', 'AINDA NÃO', 92, 112);
const t1 = em(1, 'Pode'), t1b = em(1, 'medo.'), F1 = TV(1, L_[1].start + .02, t1, (t) => LUZ + [0, 1, 2, 3].map(i => { const q = ease_(cl((t - .12 - i * .16) / .22)); return ilha(i % 2 ? 790 : 290, i < 2 ? 640 : 990, 220, q); }).join('') + surge(t - .8, 540, 815, cxa('0 DE MANA', 240, 730, 600, 170, 116, AM, AMC))) + BG(1, t1, null, (t) => { const T = t + t1, q = ease_(cl(t / .4)), v = T - t1b; return LUZ + fila(t, 565, 186, 254) + G(540, 960, 0, 1 + (v > 0 && v < .3 ? .07 * Math.sin(Math.PI * v / .3) : 0) + .03 * t, `<div style="${D}transform:translateY(${(700 * (1 - q)).toFixed(0)}px) rotate(${(2 * w_(t, 1.1)).toFixed(1)}deg)">${carta('gish', 320, 690, 440)}</div>`); }) + vis(1, null, t1, TT('SEM MANA?', 120)) + vis(1, t1, null, TT('JOGA TUDO', 120));
const t2 = em(2, 'Cinco') - .1, t2a = em(2, 'um'), t2b = em(2, 'uma'), t2c = em(2, 'azul');
const F2 = TV(2, L_[2].start + .02, t2, (t) => brilho(540, 850, 640, AZ, .45) + G(540, 850, 2 * w_(t, 1.1), 1 + .06 * t, carta('fow', 290, 500, 500))) + TV(2, t2, t2a, (t) => LUZ + G(540, 640, 0, mix(.7, 1, ease_(cl(t / .28))) * (1 + .01 * w_(t, .8)), rec('fow', 50, 500, 980, [330, 24, 380, 78], [[560, 36, 134, 54]])) + surge(t - .25, 540, 990, cxa('5 DE MANA', 140, 880, 800, 220, 150, AM, AMC)) + surge(t + t2 - em(2, 'papel…'), 540, 1210, cxa('3 + 1 + 1', 240, 1130, 600, 150, 110, '#fff', AMC)))
  + BG(2, t2a, null, (t) => { const T = t + t2a, b = T > t2b, q = ease_(cl((T - t2c - .1) / .6)), n = T > t2a + .4 ? 39 : 40, u = t - .4; return LUZ + G(540, 560, 0, 1 + .008 * w_(t, .8), rec('fow', 40, 460, 1000, [92, 640, 520, 102], b ? [[240, 650, 148, 42], [98, 688, 156, 40]] : [[240, 650, 148, 42]]))
    + cxa('VIDA', 40, 720, 430, 100, 68, '#fff', AMC) + G(255, 950, 0, u > 0 && u < .3 ? 1 + .18 * Math.sin(Math.PI * u / .3) : 1, cxa(n, 40, 834, 430, 230, 190, n < 40 ? VERM : '#fff', AMC)) + (u > 0 ? surge(u, 255, 1160, cxa('−1', 105, 1090, 300, 150, 130, VERM, AMC)) : '')
    + (b ? `<div style="${D}opacity:${(1 - .75 * q).toFixed(2)};filter:grayscale(${q.toFixed(2)})">` + surge(T - t2b, 770, 1000, G(770, 1000, 3 * w_(t, 1) + 14 * q, 1 - .12 * q, carta('warp', 575, 725, 390))) + '</div>' + (q > .5 ? surge(T - t2c - .42, 770, 1000, cxa('EXÍLIO', 545, 920, 450, 150, 108, '#fff', '#5A3FA0')) : '') : `<div style="position:absolute;left:575px;top:725px;width:390px;height:544px;border-radius:18px;border:6px dashed rgba(255,255,255,.4);box-sizing:border-box"></div>`); })
  + vis(2, null, t2, TT('FORCE OF WILL', 112)) + vis(2, t2, t2a, TT('5 DE MANA NO PAPEL', 88)) + vis(2, t2a, null, TT('1 DE VIDA + 1 CARTA AZUL', 74));
const t3 = em(3, 'anulou') - .1, t3b = em(3, 'terreno'), F3 = BG(3, null, null, (t, j) => { const T = t + L_[3].start, v = T - t3, q = ease_(cl(v / .25)), h = v > .2 && v < .45 ? (Math.floor(t * 30) % 2 ? 10 : -10) : 0, z = T - t3b, p = z > 0 && z < .35 ? 1 + .12 * Math.sin(Math.PI * z / .35) : 1; return brilho(540, 820, 700, AZ, .5) + `<div style="${D}filter:grayscale(${q.toFixed(2)}) brightness(${(1 - .35 * q).toFixed(2)});transform:translate(${h}px,0)">${G(370, 810, -7 - 5 * q, 1, carta('gish', 170, 530, 400))}</div>` + (v > 0 ? `<div style="${D}transform:translateX(${(700 * (1 - q)).toFixed(0)}px)">${grandeC('fow', 'azul', t, j, { x: 520, y: 500, w: 440 })}</div>` + surge(v - .22, 540, 1060, G(540, 1060, -5, 1, cxa('ANULADA', 170, 975, 740, 170, 150, '#fff', VERM))) : '') + G(540, 1310, 0, p, fila(t, 1310, 190, 256)); }) + vis(3, null, t3b, TT('ANULOU', 124)) + vis(3, t3b, null, TT('COM 0 DE MANA', 112));
const t4 = em(4, 'não'), t4a = em(4, 'É'), t4b = em(4, 'preço'), F4 = TV(4, L_[4].start + .02, t4a, (t) => { const T = t + L_[4].start, q = ease_(cl(t / .3)); return LUZ + ilha(540, 830, 470, q) + (T > t4 ? surge(T - t4, 540, 850, G(540, 850, -5, 1, cxa('MESA ABERTA', 90, 760, 900, 180, 124, '#fff', AMC) + `<div style="position:absolute;left:70px;top:${838}px;width:${(940 * ease_(cl((T - t4 - .2) / .25))).toFixed(0)}px;height:24px;background:${VERM};border-radius:12px"></div>`)) : ''); }) + BG(4, t4a, t4b, (t) => brilho(540, 830, 700, AZ, .4) + G(540, 850, 0, 1, `<div style="position:absolute;left:50px;top:470px;width:980px;height:790px;overflow:hidden;border-radius:14px;outline:6px solid #fff"><img src="cards/fow.png" style="position:absolute;width:1246px;left:-133px;top:-163px;transform-origin:660px 400px;transform:scale(${(1 + .16 * t).toFixed(3)})"></div>` + surge(t - .15, 540, 1290, cxa('ARTE: TERESE NIELSEN', 90, 1230, 900, 116, 70, '#fff', AMC)))) + BG(4, t4b, Z(4) + .9, (t, j) => grandeC('fow', 'azul', t, j, { x: 290, y: 470, w: 500 }) + surge(t - .05, 280, 1260, cxa('5 DE MANA', 40, 1190, 470, 140, 82, '#A9A9B0', AMC) + `<div style="position:absolute;left:62px;top:1252px;width:${(426 * ease_(cl((t - .3) / .2))).toFixed(0)}px;height:14px;background:${VERM};border-radius:8px"></div>`) + surge(t - .4, 800, 1260, cxa('1 VIDA + 1 AZUL', 530, 1190, 510, 140, 62, VD, AMC)))
  + vis(4, null, t4a, TT('TERRENO VIRADO', 104)) + vis(4, t4a, null, TT('O PREÇO MUDOU', 112));
return {
  id: 'ep74_terrenos_virados_ainda_nao', bug: 'TV SAL', poster: 'comandante',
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
  canais: [{"de": 0, "ch": 5, "canal": "O PREÇO", "img": "", "cred": "Force of Will (Alliances), nº 28. Arte: Terese Nielsen. Island: Anson Maddocks.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 1, "ch": 8, "canal": "O PREÇO", "img": "", "cred": "Gishath: Zack Stella. Island (Ice Age): Anson Maddocks.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 2, "ch": 9, "canal": "O PREÇO", "img": "", "cred": "Force of Will: Terese Nielsen. Time Warp: Jon Foster.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}, {"de": 3, "ch": 3, "canal": "O PREÇO", "img": "", "cred": "Force of Will: Terese Nielsen. Gishath: Zack Stella. Island: Anson Maddocks.<br>© Wizards of the Coast. Conteúdo de fã não oficial.", "meter": null, "table": null}],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Quatro terrenos deitados, zero sossego", "Mesa relaxa cinco segundos cedo demais", "Dinossauro volta para a caixa", "Azul diz que não estava dormindo"] },
};
})();
