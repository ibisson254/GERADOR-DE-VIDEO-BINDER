// MB-VIT05 · 1 comandante. 2 verbos. Vitrine da coleção no design das v2/v3 de 24/12/2026 (ordem de trabalho de 26/12/2026).
const EP = (() => {
const COR = 'preto', CR = "Vito, Thorn of the Dusk Rose (Core Set 2021), nº 127. Arte: Lie Setiawan.<br>© Wizards of the Coast. Conteúdo de fã não oficial.";
const CRA = "Vito, Thorn of the Dusk Rose (Core Set 2021), nº 127. Arte: Lie Setiawan. © Wizards of the Coast.<br>Telas reais do BINDER Vision; cartas na tela © Wizards, Marvel, CBS. Conteúdo de fã não oficial.";
const $ = id => document.getElementById(id);
$('cartazes').style.zIndex = 2; $('sub').style.zIndex = 3; $('cred').style.zIndex = 5; $('sub').style.textWrap = 'balance';
new MutationObserver(() => { if ($('bug').style.zIndex !== '5') $('bug').style.zIndex = 5; }).observe($('bug'), { attributes: true }); $('bug').style.zIndex = 5;
const L_ = DATA.lines, VERM = '#FF5A4E', AZUL = '#5CB4FF', FT = 'font-family:Geist,Arial,sans-serif;font-weight:700;';
const em = (k, w) => { const c = k + ':' + w; if (DATA.m && DATA.m[c] != null) return DATA.m[c];
  const s = L_[k].text.replace(/\*/g, ''), i = s.indexOf(w); if (i < 0) throw Error('palavra em falta: ' + c); return L_[k].start + L_[k].dur * i / s.length; };
const fr = (k, t) => Number(((t - L_[k].start) / L_[k].dur).toFixed(5));
const fim = k => L_[k + 1] ? L_[k + 1].start : L_[k].start + L_[k].dur + .3;
const ease_ = q => 1 - Math.pow(1 - q, 3);
const sn = t => (Math.round(t * 30) - .5) / 30;
const vis = (k, a, b, h) => `<div ${a == null ? '' : `data-risca="${fr(k, sn(a))},0.00001"`} ${b == null ? '' : `data-some="${fr(k, sn(b))}"`} style="position:absolute;left:0;top:0;width:1080px;height:1920px">${h}</div>`;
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

const G = (cx0, cy0, rot, s, h) => `<div style="${D}transform-origin:${cx0}px ${cy0}px;transform:rotate(${rot.toFixed(2)}deg) scale(${s.toFixed(3)})">${h}</div>`;

const naTela = (k, a, b, fn) => naTV(k, a, b, fn);
const brilho = (x, y, r, cor, o) => `<div style="position:absolute;left:${x - r}px;top:${y - r}px;width:${2 * r}px;height:${2 * r}px;border-radius:50%;background:radial-gradient(circle,rgba(${cor},${o.toFixed(2)}) 0,rgba(${cor},0) 68%)"></div>`;



const TELA0 = `<div style="${D}background:radial-gradient(ellipse at 50% 45%,#1C3550,#0B1420 75%)"></div>`, VD = '#3DDC97', AM = '#FFD84A', nada = '';
// plano com a carta (ou o objeto) em grande sobre a sala escurecida
const BG = (k, a, b, fn, v = .66) => vis(k, a, b, VEU(v)) + (k === 0 && a === null ? vis(0, null, .02, fn(.4, 0)) : '') + quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? Z(k) : b, (t, j) => fn(k === 0 && a === null ? t + .4 : t, j));
const BC = (k, a, b, img, cor, o = {}) => BG(k, a, b, (t, j) => { const q = t < .3 && !o.calma ? (j % 2 ? 6 : -6) : 0; return `<div style="${D}transform:translate(${q}px,${-q}px)">${grandeC(img, cor, t, j, o)}</div>` + (o.mais ? o.mais(t, j) : ''); });
const TV = (k, a, b, fn, fundo = TELA0) => naTV(k, a === null ? L_[k].start + (k ? .2 : 0) : a, b === null ? Z(k) : b, (t, j) => fundo + fn(t, j));
const surge = (t, c0, c1, h, t0 = 0) => { const u = t - t0; if (u < 0) return ''; const q = cl(u / .22); return `<div style="${D}transform-origin:${c0}px ${c1}px;transform:scale(${(.6 + .4 * ease_(q) + .1 * Math.sin(Math.PI * q)).toFixed(3)})">${h}</div>`; };
const tx = (h, x, y, w, s, cor = '#fff', extra = '') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;text-align:center;font-size:${s}px;line-height:1.05;color:${cor};white-space:nowrap;text-shadow:0 6px 0 rgba(0,0,0,.75);${FT}${extra}">${h}</div>`;
const cxa = (h, x, y, w, a, s, cor = '#fff', bg = 'rgba(58,58,62,.94)') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${a}px;border-radius:14px;background:${bg};text-align:center;font-size:${s}px;line-height:${a}px;color:${cor};white-space:nowrap;${FT}">${h}</div>`;


// ---------- cenas ----------
const VDE = '#3DDC97';
const pul = (t, t0, a = .16, d = .3) => t < t0 || t > t0 + d ? 1 : 1 + a * Math.sin(Math.PI * (t - t0) / d);
const esc = (x, y, s, h) => `<div style="${D}transform-origin:${x}px ${y}px;transform:scale(${s.toFixed(3)})">${h}</div>`;
// contador de vida: caixa cinza, texto branco; o número muda de cor quando a vida se move
const cont = (x, y, w, nome, v, cor) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:226px;border-radius:22px;background:rgba(58,58,62,.95);box-shadow:inset 0 0 0 5px ${cor === '#fff' ? 'rgba(255,255,255,.16)' : cor}"></div>` + tx(nome, x, y + 20, w, 42) + tx(v, x, y + 66, w, 142, cor);
const DUAS = (t, t1) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:${t >= t1 ? 232 : 124}px;${cx}"></div>` + tx('1 COMANDANTE.', 34, 320, 1012, 98) + (t >= t1 ? esc(540, 470, pul(t, t1), tx('2 VERBOS.', 34, 424, 1012, 98, AM)) : '');
// selo que declara a gravação real
const SELO = (x, y, h = 'TELA REAL DO APP') => `<div style="position:absolute;left:${x}px;top:${y}px;padding:9px 18px 10px;border-radius:10px;background:#10B981;color:#04130D;font-size:29px;line-height:1.1;white-space:nowrap;${FT}">${h}</div>`;
const foto = (src, x, y, w, h, r = 26) => `<img src="cards/app/${src}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:${r}px;box-shadow:0 0 0 5px rgba(255,255,255,.14),0 18px 50px rgba(0,0,0,.65)">`;
const desliza = (dy, h) => `<div style="${D}transform:translateY(${dy.toFixed(0)}px)">${h}</div>`;

// 0 · Vito em grande com o brilho dele; depois a sala e a TV da série inteira
const t0 = em(0, 'Dois'), t0b = em(0, 'A mesa');
const F0 = BC(0, null, t0, 'vito', COR, { calma: true, mais: () => DUAS(0, 9) }) + quadros(0, t0, Z(0), t => { const T = t + t0; return esc(540, 420, pul(T, t0b, .05), DUAS(T, t0)); });
// 1 · a carta inteira, depois a linha de regra, com os dois contadores em 40
const t1 = em(1, 'ganha'), t1b = em(1, 'perde'), t1z = em(1, 'quando'), t1u = em(1, 'um');
const F1 = BC(1, null, t1z, 'vito', COR, { calma: true, mais: () => TT('VITO', 100) }) + vis(1, t1z, null, VEU(.8)) + quadros(1, t1z, Z(1), (t, j) => {
  const T = t + t1z, q = ease_(cl(t / .35)), s = 1 + .42 * q + .012 * w_(t, 1.5), a = T >= t1, b = T >= t1b;
  return `<div style="${D}clip-path:inset(444px 0 734px 0)"><div style="${D}transform-origin:540px 1200px;transform:translateY(${(-300 * q).toFixed(1)}px) scale(${s.toFixed(4)})">${aura(200, 444, 680, j, COR)}${carta('vito', 200, 444, 680)}</div></div>`
    + (a ? TT(`<span style="color:${VDE}">GANHA VIDA</span>${b ? `, <span style="color:${VERM}">DRENA VIDA</span>` : ''}`, 74) : TT('VITO', 100))
    + esc(290, 1310, pul(T, t1, .07), cont(34, 1204, 498, 'VOCÊ', 40, a ? VDE : '#fff')) + esc(790, 1310, pul(T, t1b, .07), cont(548, 1204, 498, 'OPONENTE', 40, b ? VERM : '#fff')); });
// 2 · verbo um: ganhar; depois o scanner real (gravação do acervo) e a coleção real
const t2 = em(2, 'ganhar'), t2s = em(2, 'Cada'), t2c = em(2, 'escaneada');
const cel = n => foto(`s${String(n).padStart(2, '0')}.jpg`, 304, 452, 473, 950, 40);
const F2 = vis(2, null, t2, TT('VERBO 1', 104)) + quadros(2, t2, t2s, t => esc(540, 368, pul(t, 0, .05), TT('VERBO 1: GANHAR', 96, { cor: VDE })))
  + vis(2, t2s, null, VEU(.78)) + quadros(2, t2s, t2c, t => TT('ESCANEIA E ORGANIZA', 80) + esc(540, 900, .93 + .07 * ease_(cl(t / .2)) + .018 * cl(t / 1.2), cel(Math.min(26, 11 + Math.floor(t * 12)))) + SELO(382, 1346))
  + quadros(2, t2c, Z(2), t => { const q = ease_(cl(t / .28)); return TT('ESCANEIA E ORGANIZA', 80) + `<div style="${D}transform-origin:540px 900px;transform:translateX(${(-296 * q).toFixed(0)}px) scale(${(1 - .16 * q).toFixed(3)})">${cel(38)}</div>` + `<div style="${D}transform:translateX(${(700 * (1 - q)).toFixed(0)}px)">` + foto('top3.png', 474, 640, 576, 352) + foto('patrimonio.png', 474, 1030, 576, 139) + '</div>' + SELO(612, 560); });
// 3 · verbo dois: drenar, 40 -> 34 e 40 -> 46; depois a vitrine com o valor de referência
const t3 = em(3, 'drenar'), t3o = em(3, 'O contador'), t3a = em(3, 'cai'), t3b = em(3, 'sobe'), t3c = em(3, 'e a'), t3v = em(3, 'quanto');
const pas = (T, a) => Math.max(0, Math.min(6, Math.floor((T - a) / .075) + 1));
const F3 = vis(3, null, t3c, VEU(.62)) + quadros(3, L_[3].start, t3c, (t, j) => { const T = t + L_[3].start, a = pas(T, t3a), b = pas(T, t3b), tr = a > 0 && a < 6 ? (j % 2 ? 7 : -7) : 0;
    return `<div style="${D}transform:translate(${tr}px,${-tr}px)">${grandeC('vito', COR, t + .3, j, { x: 290, y: 462, w: 500 })}</div>` + (T < t3 ? TT('VERBO 2', 104) : esc(540, 368, pul(T, t3, .05), TT('VERBO 2: DRENAR', 96, { cor: VERM })))
    + esc(290, 1310, pul(T, t3b, .07, .5), cont(34, 1204, 498, 'VOCÊ', 40 + b, b ? VDE : '#fff')) + esc(790, 1310, pul(T, t3a, .07, .5), cont(548, 1204, 498, 'OPONENTE', 40 - a, a ? VERM : '#fff')); })
  + vis(3, t3c, null, VEU(.82)) + quadros(3, t3c, Z(3), t => { const T = t + t3c, q = ease_(cl(t / .25)), r = cl((T - t3v) / .3);
    return TT('VALOR DE REFERÊNCIA', 84) + desliza(300 * (1 - q), SELO(40, 450) + foto('top3.png', 40, 514, 1000, 611))
      + (T >= t3v ? esc(540, 1260, .8 + .2 * ease_(r) + .05 * Math.sin(Math.PI * r) + .008 * w_(t, .9), foto('patrimonio.png', 60, 1146, 960, 232)) : ''); })
  + vis(3, t3v, null, `<div style="position:absolute;left:34px;right:34px;top:1398px;height:50px;font-size:29px;line-height:48px;${cx}">Estimativa em R$ · Scryfall, US$ convertido · 11/11/2026</div>`);
// 4 · exportação: o botão real; depois o que deixa de ser preciso
const t4 = em(4, 'exporta'), t4a = em(4, 'planilha'), t4s = em(4, 'Sem'), t4b = em(4, 'foto');
const xis = (x, y, w, q) => `<svg style="position:absolute;left:${x}px;top:${y}px" width="${w}" height="${w}"><path d="M30 30 L${w - 30} ${w - 30}" stroke="${VERM}" stroke-width="34" stroke-linecap="round" pathLength="1" stroke-dasharray="${cl(q * 2).toFixed(2)} 2"/>${q > .5 ? `<path d="M${w - 30} 30 L30 ${w - 30}" stroke="${VERM}" stroke-width="34" stroke-linecap="round" pathLength="1" stroke-dasharray="${cl(q * 2 - 1).toFixed(2)} 2"/>` : ''}</svg>`;
const PLAN = `<div style="position:absolute;left:60px;top:560px;width:450px;height:566px;background:#F4F6F4;border-radius:14px;overflow:hidden"><div style="height:62px;background:#2C7A4B"></div>${[...Array(9)].map((_, i) => `<div style="position:absolute;left:0;right:0;top:${62 + i * 56}px;height:2px;background:#B9C4BC"></div><div style="position:absolute;left:24px;top:${82 + i * 56}px;width:${120 + (i * 53) % 90}px;height:18px;background:#8D9891"></div><div style="position:absolute;left:310px;top:${82 + i * 56}px;width:${50 + (i * 31) % 50}px;height:18px;background:#8D9891"></div>`).join('')}<div style="position:absolute;left:270px;top:62px;bottom:0;width:2px;background:#B9C4BC"></div></div>`;
const FOTO = `<div style="${D}transform-origin:790px 840px;transform:rotate(17deg)"><div style="position:absolute;left:590px;top:600px;width:390px;height:470px;background:#F3EEE2;box-shadow:0 14px 40px rgba(0,0,0,.6)"></div><div style="position:absolute;left:614px;top:624px;width:342px;height:350px;background:linear-gradient(160deg,#6B5A45,#2C231A)"></div><div style="position:absolute;left:665px;top:716px;width:240px;height:210px;background:#8A2F25;border-radius:8px;filter:blur(3px)"></div><div style="position:absolute;left:665px;top:716px;width:240px;height:70px;background:#5F1E17;border-radius:8px;filter:blur(3px)"></div></div>`;
const F4 = vis(4, null, t4s, VEU(.82)) + quadros(4, L_[4].start, t4s, t => { const T = t + L_[4].start, on = T >= t4, k = on ? T - t4 : 0, p = Math.sin(2 * Math.PI * k / .8);
    return (on ? TT('EXPORTA PARA A LIGAMAGIC', 66) : TT('DECK ESCANEADO', 92)) + SELO(40, 450) + foto('patrimonio.png', 40, 514, 1000, 242) + (on ? esc(840, 691, 1 + .03 * p, `<div style="position:absolute;left:693px;top:632px;width:294px;height:119px;border-radius:61px;border:9px solid ${VDE};box-sizing:border-box;box-shadow:0 0 ${(24 + 20 * p).toFixed(0)}px ${VDE}"></div>`) : '') + desliza(5 * w_(t, 1.6), esc(540, 1090, .9 + .1 * ease_(cl(t / .25)), foto('top3.png', 40, 792, 1000, 611))); })
  + vis(4, t4s, null, VEU(.5)) + quadros(4, t4s, Z(4), t => { const T = t + t4s, f = t4b - .12, x2 = t4b + .5; return TT('EXPORTA PARA A LIGAMAGIC', 66) + surge(t, 285, 840, G(285, 840, 1.6 * w_(t, .9), 1, PLAN)) + (T > t4a ? xis(100, 660, 370, cl((T - t4a) / .3)) : '') + (T > f ? surge(T - f, 785, 840, G(790, 840, 2.4 * w_(t, .8), 1, FOTO)) : '') + (T > x2 ? xis(600, 650, 370, cl((T - x2) / .3)) : ''); });
// 5 · chamada final: o Vito e, com «quanto», o valor real da coleção; o scanner real fecha a seguir
const t5 = em(5, 'para'), t5v = em(5, 'quanto');
const F5 = vis(5, null, null, VEU(.66)) + quadros(5, L_[5].start, L_[5].start + L_[5].dur + .4, (t, j) => { const T = t + L_[5].start, q = ease_(cl((T - t5v) / .25));
  return grandeC('vito', COR, t, j, { x: 200 + 85 * q, y: 444, w: 680 - 170 * q }) + esc(540, 368, pul(t, 0, .05) * pul(T, t5, .05), TT('ESCANEIE O SEU VITO', 84)) + (T >= t5v ? esc(540, 1290, .7 + .3 * q + .012 * w_(t, .8), foto('patrimonio.png', 120, 1188, 840, 203)) : ''); });
return {
  id: 'vit05_vito_primeiro_deck', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/vito.png', cred: CR }, legenda_paginas: 58, legenda_em: {
    1: [[0, 'Vito: quando você *ganha vida*,'], [t1u, 'um oponente *perde* a mesma quantidade.']],
    2: [[0, 'Verbo um, *ganhar*.'], [t2s, 'Cada carta que entra, entra *escaneada*.']],
    3: [[0, 'Verbo dois, *drenar*.'], [t3o, 'O contador dele *cai*, o seu *sobe*,'], [t3c, 'e a coleção mostra quanto isso *vale*.']],
    4: [[0, 'Deck escaneado exporta para a *LigaMagic*.'], [t4s, 'Sem planilha, sem foto torta de caixa.']],
    5: [[0, '*Escaneie o Vito* do seu deck'], [t5, 'para saber quanto a sua coleção *vale*']] },
  cartazes: [F0, F1, F2, F3, F4, F5].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: CAMS,
  pose: [
    ['point_tv', 'rest', 'cam', 'cam', 'up', 'flat', 'wide'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
  ],
  quadroDir: 'kit/v3/conde/', quadro: ['admirado', 'neutro', 'desconfiado', 'neutro', 'admirado', 'neutro'],
  inserts: [],
  canais: [{ "de": 0, "ch": 5, "canal": "VITRINE BINDER", "img": "cards/vito.png", "cred": CR, "meter": null, "table": null }, { "de": 2, "ch": 5, "canal": "VITRINE BINDER", "img": "cards/vito.png", "cred": CRA, "meter": null, "table": null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: ["Deck sai da caixa depois de anos", "Vampiro clérigo cobra a conta", "Mesa aprende dois verbos novos"] },
};
})();
