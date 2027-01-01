// MB-EP77 · Atacou com 3. Entraram mais 3. (Winota), formato Sofá, contrato do fundador de 01/01/2027. Helpers iguais aos do MB-ESP09.
const EP = (() => {
const COR = 'winota', CR_ = '<br>© Wizards of the Coast. Conteúdo de fã não oficial.', CR = 'Winota, Joiner of Forces (Ikoria), nº 216. Arte: Magali Villeneuve.' + CR_;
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

// ---------- MB-EP77 ----------
const FIMV = DATA.T_SLAM, fimk = k => L_[k + 1] ? L_[k + 1].start : FIMV + .1;
const SALA = (k, fn) => quadros(k, k ? L_[k].start : 0, fimk(k), fn);
const bate_ = (u, d = .26, a = .16) => u >= 0 && u < d ? 1 + a * Math.sin(Math.PI * u / d) : 1;
const SOMBRA = `<div style="${D}background:linear-gradient(rgba(12,6,8,.74) 0,rgba(12,6,8,.6) 48%,rgba(12,6,8,0) 62%)"></div>`;
// contador fixo no topo, à direita da tarja: caixa cinza, texto branco
const CONT = (n, u = 9) => `<div style="${D}transform-origin:675px 196px;transform:scale(${bate_(u, .36, .085).toFixed(3)})"><div style="position:absolute;left:330px;top:146px;width:690px;height:100px;border-radius:16px;${cx}background:rgba(58,58,62,.97);${u >= 0 && u < .5 ? 'box-shadow:0 0 0 6px #fff;' : ''}font-size:82px;line-height:98px;letter-spacing:1px">ATACANTES <span style="font-size:96px">${n}</span></div></div>`;
const FAIXA = (h, y, s = 76, a = 112, w = 900) => `<div style="position:absolute;left:${540 - w / 2}px;top:${y}px;width:${w}px;height:${a}px;border-radius:16px;font-size:${s}px;line-height:${a - 2}px;${cx}background:rgba(58,58,62,.97)">${h}</div>`;
// carta virada: 90 graus no sentido horário, centro (x, y), largura w da carta em pé
const virada = (img, x, y, w, rot = 90, extra = '') => { const H = w * 1040 / 744; return `<div style="position:absolute;left:${x - w / 2}px;top:${y - H / 2}px;width:${w}px;height:${H}px;transform:rotate(${rot.toFixed(1)}deg);${extra}"><img src="cards/${img}.png" style="position:absolute;left:0;top:0;width:100%;height:100%"></div>`; };
const seta = (x, y, s, o = 1) => `<svg viewBox="0 0 100 100" style="position:absolute;left:${x - s / 2}px;top:${y - s / 2}px;width:${s}px;height:${s}px;opacity:${o.toFixed(2)}"><path d="M50 4 L92 52 H67 V96 H33 V52 H8 Z" fill="${VERM}" stroke="#fff" stroke-width="7" stroke-linejoin="round"/></svg>`;
const escudo = (x, y, s) => `<svg viewBox="0 0 100 110" style="position:absolute;left:${x - s / 2}px;top:${y - s * .55}px;width:${s}px;height:${s * 1.1}px"><path d="M50 4 L94 18 V54 Q94 88 50 106 Q6 88 6 54 V18 Z" fill="#E9EDF4" stroke="#2A2D36" stroke-width="7"/><path d="M50 17 L82 28 V54 Q82 79 50 93 Z" fill="#A9B4C6"/></svg>`;
const NH = ['guide', 'memnite', 'ornito'], HU = ['thalia', 'mentor', 'ranger'];
// fila de três cartas viradas (chips de 300 x 420): a da esquerda por cima, para os nomes (à direita) ficarem à vista
const FX_ = [270, 540, 810], FILA = (cs, y, f) => [2, 1, 0].map(i => cs[i] ? f(i, FX_[i], y, cs[i]) : '').join('');
// leque das seis do topo: verso oficial; a luz passa carta a carta; a escolhida vira para a frente, sobe e acende
const LX = i => 540 + (i - 2.5) * 142, LY = i => 640 + Math.abs(i - 2.5) ** 2 * 7;
const LEQ = (t, j, o) => { const { hu = null, qual = 3, d = .1, sai = 9, apaga = 9 } = o, acha = .28 + 6 * d; let fr_ = '', h = '';
  for (let i = 0; i < 6; i++) { const q = ease_(cl((t - i * .04) / .22)); if (t < i * .04) continue; const fora = ease_(cl((t - sai) / .42)), r = (i - 2.5) * 5 * q + .8 * w_(t, 1.1, i / 6);
    const x = mix(540, LX(i), q), y = mix(900, LY(i), q), luz = t > .25 + i * d && t < .25 + (i + 1.4) * d, eh = hu && i === qual && t > acha;
    if (eh) { const u = t - acha, v = cl(u / .2), sx = Math.abs(1 - 2 * v), yy = y - 90 * ease_(v); if (t < sai) fr_ = G(x, yy, 0, 1 + .28 * ease_(v), `<div style="${D}transform-origin:${x}px ${yy}px;transform:scaleX(${Math.max(.03, sx).toFixed(3)})">${v > .5 ? aura(x - 105, yy - 147, 210, j, 'humano') + carta(hu, x - 105, yy - 147, 210) : verso(x - 105, yy - 147, 210, true)}</div>`); continue; }
    const some = hu ? (t > acha ? .5 : 1) : (t > .3 + (i + 1) * d ? .38 : 1), pisca = t > apaga ? (Math.floor((t - apaga) * 7) % 2 ? .12 : .5) : 1;
    h += `<div style="${D}opacity:${(pisca * (1 - cl((t - sai - .28) / .14))).toFixed(2)};filter:brightness(${some})">${G(mix(x, 540, fora), mix(y, 1180, fora), r * (1 - fora), 1 - .35 * fora, verso(mix(x, 540, fora) - 105, mix(y, 1180, fora) - 147, 210, luz))}</div>`; }
  return h + fr_; };
// o humano entra: voa do leque, já a virar, e bate no campo virado e atacando
const ENTRA = (t, j, img, x0, o = {}) => { const { y = 640, w = 500, ini = 590 } = o, q = ease_(cl(t / .34)), u = t - .34, x = mix(x0, 540, q), yy = mix(ini, y, q), ww = mix(268, w, q), tr = u > 0 && u < .22 ? (j % 2 ? 7 : -7) : 0, av = u > .3 ? -10 * Math.abs(w_(u, 1.1)) : 0, k = ww / 920, H = ww * 1040 / 744;
  return `<div style="${D}transform:translate(${tr}px,${(av - tr).toFixed(1)}px)"><div style="position:absolute;left:${x - 670 * k}px;top:${yy - H / 2 - 210 * k}px;width:${1340 * k}px;height:${H + 420 * k}px;transform:rotate(${(90 * q).toFixed(1)}deg)"><img src="cards/aura/humano_${String(j % 90).padStart(3, '0')}.webp" style="width:100%;height:100%;-webkit-mask-image:linear-gradient(90deg,transparent 3%,#000 13%,#000 87%,transparent 97%),linear-gradient(transparent 3%,#000 11%,#000 89%,transparent 97%);-webkit-mask-composite:source-in"></div>${virada(img, x, yy, ww, 90 * q)}</div>`; };
const MARCA = [[54, 799, 500, 46]];
// falas de disparo: leque (opcional) e entrada. ENT = instante em que a carta toca o campo
const DISP = (k, n, img, t0, rot, ini) => SALA(k, (t, j) => { const u = t - t0, on = u >= .34; let h = SOMBRA;
  if (u < 0) h += LEQ(t, j, { hu: img, qual: ini, d: .085 }) + FAIXA(rot, 905);
  else h += (u < .5 ? LEQ(t, j, { hu: null, qual: ini, d: 9, sai: t0 }) : '') + ENTRA(u, j, img, LX(ini), {}) + seta(150, 420, 120 * bate_(u - .5, .3, .3), cl((u - .34) * 6)) + (u > .5 ? surge(u - .5, 540, 960, FAIXA('+1 ATACANDO', 905)) : '');
  return h + CONT(on ? n + 1 : n, on ? u - .34 : 9); });

// 0 · BURN «Atacou com três.»: a Winota enorme no quadro 0 (676 px), contador em 3
const F0 = SALA(0, (t, j) => { const tr = t < .22 ? (j % 2 ? 8 : -8) : 0, c = em(0, 'três.'); return SOMBRA + `<div style="${D}transform-origin:540px 780px;transform:translate(${tr}px,${-tr}px) rotate(${(.5 * w_(t, 2.4)).toFixed(2)}deg) scale(${(1 + .006 * w_(t, 1.1)).toFixed(4)})">${aura(202, 318, 676, j)}${carta('winota', 202, 318, 676)}</div>` + CONT(3, t - c); });
// 1 · MANA «Winota olha seis.»: os três não Humanos atacam (viram), depois o 1.º leque de seis
const c1 = Math.max(em(1, 'olha'), L_[1].start + .95) - L_[1].start;
const F1 = SALA(1, (t, j) => SOMBRA + (t < c1 ? FILA(NH, 600, (i, x, y, n) => { const q = ease_(cl((t - .1 - i * .14) / .22)); return virada(n, x, y - 24 * q + 6 * w_(t, .7, i / 3), 300, 90 * q) + (q > .9 ? seta(x + 130, y - 205, 84) : ''); }) + FAIXA('3 NÃO HUMANOS', 905)
  : LEQ(t - c1, j, { hu: 'thalia', qual: 3, d: .16 }) + FAIXA('1ª VEZ: OLHA 6', 905)) + CONT(3));
// 2 · BURN «Entrou um Humano atacando.»: a Thalia entra virada, 4, escudo até o fim do turno
const F2 = SALA(2, (t, j) => { const u = t - .1, on = u >= .34, e = t - 1.55; return SOMBRA + (t < .6 ? LEQ(t + 9, j, { d: 9, sai: 9 }) : '') + (u > 0 ? ENTRA(u, j, 'thalia', LX(3)) : carta('thalia', LX(3) - 134, 362, 268)) + (on ? seta(150, 420, 120 * bate_(u - .5, .3, .3)) : '') + (u > .5 && e < 0 ? surge(u - .5, 540, 960, FAIXA('+1 ATACANDO', 905)) : '') + (e >= 0 ? surge(e, 955, 760, escudo(955, 760, 128)) + surge(e, 540, 960, FAIXA('INDESTRUTÍVEL NO TURNO', 905, 66, 112, 940)) : '') + CONT(on ? 4 : 3, on ? u - .34 : 9); });
const F3 = DISP(3, 4, 'mentor', 1.35, '2ª VEZ: OLHA 6', 1), F4 = DISP(4, 5, 'ranger', 1.15, '3ª VEZ: OLHA 6', 4);
// 5 · MANA «Três ataques viraram seis.»: 3 + 3, os seis atacantes virados
const F5 = SALA(5, (t, j) => { const av = (i, d) => -12 * Math.abs(w_(t + d, 1.2, i / 6)), c = 1.0;
  return SOMBRA + FILA(NH, 484, (i, x, y, n) => virada(n, x, y + (t > c ? av(i, 0) * .6 : 5 * w_(t, .8, i / 3)), 262)) + FILA(HU, 754, (i, x, y, n) => { const u = t - .35 - i * .2; if (u < 0) return ''; const q = ease_(cl(u / .2)); return virada(n, x, y + 260 * (1 - q) + (t > c ? av(i, .3) * .6 : 0), 262); })
    + (t < 2.0 ? surge(t - .1, 540, 945, FAIXA(t < .4 ? '3' : '3 + 3', 892, 100, 118, 420)) : surge(t - 2.0, 540, 945, FAIXA('3 VIRARAM 6', 892, 92, 118, 820))) + CONT(6, t > 2 ? t - 2 : t); });
// 6 · BURN «E ninguém conjurou os três.»: os três entraram sem custo; depois a linha da carta
const c6 = 2.0;
const F6 = SALA(6, (t, j) => SOMBRA + (t < c6 ? FILA(HU, 560, (i, x, y, n) => virada(n, x, y + 6 * w_(t, .8, i / 3), 300)) + [0, 1, 2].map(i => surge(t - .25 - i * .22, FX_[i] + 20, 790, cxa('0', FX_[i] - 50, 722, 140, 130, 110))).join('') + surge(t - .95, 540, 960, FAIXA('MANA: 0', 905, 92, 118, 620))
  : `<div style="${D}transform-origin:540px 600px;transform:scale(${(.97 + .018 * (t - c6)).toFixed(3)})">${rec('winota', 70, 350, 940, [52, 655, 640, 288], t > c6 + .3 ? MARCA : []).replaceAll(AM, VERM)}</div>` + FAIXA('MANA: 0', 905, 92, 118, 620)) + CONT(6));
// 7 · MANA «Se achar Humano nas seis.»: um leque sem Humano pisca e apaga
const F7 = SALA(7, (t, j) => SOMBRA + LEQ(t, j, { d: .2, apaga: 1.7, sai: 2.5 }) + (t > 1.6 ? surge(t - 1.6, 540, 960, FAIXA('SEM HUMANO: +0', 905)) : FAIXA('E SE NÃO TIVER?', 905)) + CONT(6));
// 8 · BURN «Escaneia a Winota no BINDER.»: a carta nomeada, inteira
const F8 = SALA(8, (t, j) => { const w = 500, x = 290, y = 330, b = em(8, 'BINDER.') - L_[8].start; return SOMBRA + `<div style="${D}transform-origin:540px 650px;transform:translateY(${(6 * w_(t, 1.6)).toFixed(1)}px) scale(${(bate_(t, .3, .05) * bate_(t - b, .3, .05)).toFixed(3)})">${aura(x, y, w, j)}${carta('winota', x, y, w)}</div>`; });
const ST = '#sub{left:90px;right:90px;bottom:auto;top:1500px;font-size:56px}', BAIXO = k => `<style>${ST}${k ? '' : '#sub{top:1600px}'}#cred{top:262px}</style>`;
const nomes = { nh: 'Goblin Guide (ZEN 126): Warren Mahy · Memnite (SOM 174): Svetlin Velinov ·<br>Ornithopter (M15 223): Franz Vohwinkel.' + CR_, th: 'Thalia, Guardian of Thraben (Dark Ascension), nº 24. Arte: Jana Schirmer e Johannes Voss.' + CR_, me: 'Mentor of the Meek (Innistrad), nº 21. Arte: Jana Schirmer e Johannes Voss.' + CR_, ra: 'Ranger-Captain of Eos (Modern Horizons), nº 21. Arte: Ryan Pancoast.' + CR_ };
const TELAS = [['winota', CR], ['winota', nomes.nh], ['thalia', nomes.th], ['mentor', nomes.me], ['ranger', nomes.ra], ['winota', 'Arte: Warren Mahy (Goblin Guide) · Svetlin Velinov (Memnite) · Franz Vohwinkel (Ornithopter) ·<br>J. Schirmer e J. Voss (Thalia, Mentor of the Meek) · Ryan Pancoast (Ranger-Captain of Eos).' + CR_], ['winota', CR], ['winota', CR], ['winota', CR]];
return {
  id: 'ep77_winota_entraram_mais_3', bug: 'TV SAL', poster: 'comandante', calendario: { loja: 'BINDER', frase: 'FELIZ ANO NOVO', rodape: '', mes: 'JAN', ano: '2027', dia: '1', semana: 'SEXTA' },
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/winota.png', cred: CR }, legenda_em: {},
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8].map((h, k) => ({ "de": k, ate: k, html: BAIXO(k) + h })),
  cams: { abre: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1530 }, duo: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1390 }, duo2: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1389 } },
  pose: [
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'abre'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'duo2'],
    ['rest', 'chip', 'tv', 'cam', 'normal', 'flat', 'duo'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'up', 'duo2'],
    ['point_tv', 'finger', 'other', 'cam', 'up', 'up', 'duo'],
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'duo2'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'duo'],
    ['point_cam', 'rest', 'cam', 'cam', 'up', 'flat', 'duo2'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ["neutro", "desconfiado", "admirado", "desconfiado", "indignado", "admirado", "indignado", "desconfiado", "neutro"],
  inserts: [],
  canais: TELAS.map(([i, c], k) => ({ "de": k, "ch": 12, "canal": "WINOTA", "img": 'cards/' + i + '.png', "cred": c, "meter": null, "table": null })),
  tv: { channel: 'TV SAL', clock: '20:27', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Três atacam. A mesa conta.", "Winota olha seis de cada vez", "Humano entra virado e atacando", "Mesa pede recontagem"] },
};
})();
