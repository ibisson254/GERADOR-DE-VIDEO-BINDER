// MB-EP49 v3 · verso oficial da carta (Scryfall) · Seu tio pegou sua carta na ceia, no design publicado da série: sala, sofá, TV Telefunken, carta grande com brilho.
const EP = (() => {
const COR = 'incolor', CR = '© Wizards of the Coast. © MARVEL. Conteúdo de fã não oficial.';
const C_1 = 'Iron Man Armor (Marvel Super Heroes), nº 248. Arte: Javier Charro.<br>' + CR;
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
// mão do dono do Rhystic: versos desenhados (não é o verso oficial); a carta nova entra a azul
const verso = (x, y, w, novo) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px;border-radius:${w * .08}px;background:#1B1410;box-shadow:${novo ? '0 0 26px 6px rgba(92,180,255,.95)' : '0 4px 10px rgba(0,0,0,.55)'}"><div style="position:absolute;left:7%;top:5%;right:7%;bottom:5%;border-radius:${w * .05}px;background:#6B4426"></div><div style="position:absolute;left:18%;top:17%;right:18%;bottom:17%;border-radius:50%;background:#B27B43;border:3px solid #2B1A0E;box-sizing:border-box"></div></div>`;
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

const CW = 540, X0 = 262, Y0 = 566, AMB = '#FFD84A', verso_ = (x, y, w) => `<img src="cards/verso_oficial.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${w * 1.4}px">`;
const im = (n, x, y, w, extra = '') => `<img src="cards/ceia/${n}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;${extra}">`;
const TELA = im('ceia', 0, 0, 1080);
// o que o tio segura: a carta oficial ou o verso desenhado do estúdio. gx, gy = ponta do polegar na carta; a = ângulo do braço
const frente_ = (x, y, w) => carta('iron', x, y, w);
const plast = (x, y, w, dy = 0) => { const h = w * 1040 / 744; return `<div style="position:absolute;left:${x - 16}px;top:${y - 22 + dy}px;width:${w + 32}px;height:${h + 38}px;box-sizing:border-box;border:5px solid rgba(255,255,255,.75);border-radius:16px;background:linear-gradient(115deg,rgba(255,255,255,.30) 0%,rgba(255,255,255,.05) 22%,rgba(255,255,255,.03) 55%,rgba(255,255,255,.24) 70%,rgba(255,255,255,.04) 84%)"></div>`; };
const segura = (j, o = {}) => { const { x = X0, y = Y0, w = CW, r = 0, s = 1, dx = 0, dy = 0, gx = .82, gy = .86, a = 50, face = frente_, fx = 1, sk = 0, brilho = true, por = '', escala = w / CW } = o, h = w * 1040 / 744, px = x + w * gx, py = y + h * gy, m = 1200 * escala, mo = `left:${px - 90 * escala}px;top:${py - 230 * escala}px;transform-origin:${90 * escala}px ${230 * escala}px;transform:rotate(${a}deg);width:${m}px`;
  return `<div style="${D}transform-origin:${px}px ${py}px;transform:translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) rotate(${r.toFixed(2)}deg) scale(${s.toFixed(3)})">${brilho && fx > .6 ? aura(x, y, w, j) : ''}<img src="cards/ceia/mao_tras.png" style="position:absolute;${mo}"><div style="${D}transform-origin:${x + w / 2}px ${y + h / 2}px;transform:scaleX(${fx.toFixed(3)}) skewY(${sk.toFixed(2)}deg)">${face(x, y, w)}${por}</div><img src="cards/ceia/mao_frente.png" style="position:absolute;${mo}"></div>`; };
// farofa a cair: migalhas em posições fixas por índice
const cai = (t, n = 14, x = 700, y = 1180) => [...Array(n)].map((_, i) => { const p = ((t * 1.1 + i * .137) % 1), r = (i * 53) % 97 / 97; return `<div style="position:absolute;left:${(x - 180 + r * 380 + 24 * Math.sin(i + 4 * p)).toFixed(0)}px;top:${(y + p * p * 420).toFixed(0)}px;width:${9 + i % 4 * 4}px;height:${8 + i % 3 * 3}px;border-radius:50%;background:${['#E8B64C', '#F3CE74', '#C98A2B'][i % 3]};border:2px solid #24140D"></div>`; }).join('');

const zoom = (s, ox, oy, h) => `<div style="${D}transform-origin:${ox}px ${oy}px;transform:scale(${s.toFixed(3)})">${h}</div>`;
const lupa = (x, y) => `<svg style="${D}" viewBox="0 0 1080 1920"><g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(38)"><rect x="118" y="-18" width="190" height="36" rx="16" fill="#3A2A20" stroke="#24140D" stroke-width="8"/><circle r="122" fill="rgba(200,230,255,.24)" stroke="#24140D" stroke-width="30"/><circle r="122" fill="none" stroke="#C9CED6" stroke-width="16"/><path d="M-74 -40 Q-50 -84 0 -88" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".8"/></g></svg>`;
// mão e carta em grande na sala: carta de 640 px
const G = { x: 206, y: 480, w: 640 };
// 0 · abertura: a carta grande na mão do tio e voo para dentro da TV
const s0 = 0, t0 = em(0, 'segura') - .05, TIT = TT2('SEU TIO PEGOU', 'SUA CARTA', 88, 88), TIT1 = TT('SEU TIO PEGOU SUA CARTA', 70);
const f0 = (t, j) => { const q = ease_(cl(t / .3)); return segura(j, { ...G, y: 560, r: 3 * w_(t, 1.1), dy: 8 * w_(t, .9), s: 1.05 - .05 * q }) + cai(t, 14, 760, 1330); };
const F0 = vis(0, null, t0, VEU(.62)) + vis(0, null, .02, f0(0, 0)) + quadros(0, 0, t0, f0) + vis(0, null, t0, TIT)
  + anim(0, t0, .3, q => { const e = ease_(q); return VEU(.62 * (1 - e)) + `<div style="${D}transform-origin:526px 1005px;transform:translate(${(-196 * e).toFixed(1)}px,${(-60 * e).toFixed(1)}px) scale(${mix(1, .4, e).toFixed(3)})">${f0(t0, 8)}</div>`; })
  + naTV(0, t0 + .3, Z(0), (t, j) => TELA + segura(j, { r: 3 * w_(t, 1), dy: 8 * w_(t, .8) }) + cai(t)) + vis(0, t0, null, TIT1);
// 1 · a dupla; «com a mão da farofa» em grande
const t1 = em(1, 'Com'), F1 = vis(1, t1, null, VEU(.62)) + cenaG(1, t1, Z(1), (t, j) => zoom(1.02 + .1 * ease_(cl(t / .9)), 760, 1240, segura(j, { ...G, y: 500, r: 2.5 * w_(t, .8), dy: 6 * w_(t, .5) }) + cai(t, 24, 780, 1260))) + TIT1;
// 2 · traz a carta para perto dos olhos
const TV_ = TT('ISSO VALE QUANTO?', 92), s2_ = L_[2].start;
const F2 = VEU(.62) + cenaG(2, s2_, Z(2), (t, j) => segura(j, { ...G, s: .9 + .12 * ease_(cl(t / .8)), r: -3 + 6 * w_(t, 1.3), dy: 10 * w_(t, .7) })) + TV_;
const F3 = '';
// 4 · na TV: ele quer número
const s4 = L_[4].start + .2, t4 = em(4, 'Agora'), t4b = em(4, 'número'), IN = [[170, 640, -14], [900, 560, 12], [190, 1080, -8]];
const F4 = naTV(4, s4, Z(4), (t, j) => { const u = t + s4 - t4b, g = u > 0 && u < .3 ? (j % 2 ? 14 : -14) : 0; return TELA + segura(j, { y: 520, r: 2 + 3 * w_(t, .9), dx: g, dy: 7 * w_(t, .6), s: 1 + .05 * w_(t, 1.6) }) + IN.map(([x, y, a], n) => { const v = t + s4 - t4 - n * .28; if (v < 0) return ''; const z = 1.5 - .5 * ease_(cl(v / .18)) + .06 * w_(v, .8); return `<div style="position:absolute;left:${x - 150}px;top:${y - 170}px;width:300px;text-align:center;font-size:340px;line-height:340px;color:#fff;-webkit-text-stroke:18px #24140D;paint-order:stroke fill;transform:rotate(${a}deg) scale(${z.toFixed(3)});${FT}">?</div>`; }).join(''); }) + TT('AGORA ELE QUER NÚMERO', 74);
// 5 · vira a carta; a cada «não dobra» ela verga
const s8 = L_[5].start, d8 = L_[5].dur / 3, TC = TT('ELE VIROU A CARTA', 92);
const F5 = VEU(.62) + cenaG(5, s8, Z(5), (t, j) => { const q = cl(t / .42), c = Math.cos(Math.PI * ease_(q)), n = (t % d8) / d8; return segura(j, { ...G, s: 1 + .05 * cl(t / 1.6), fx: Math.max(.04, Math.abs(c)), face: c > 0 ? frente_ : verso_, brilho: c > 0, sk: q < 1 ? 0 : 7 * Math.sin(Math.PI * Math.min(1, n * 1.6)), r: q < 1 ? -5 * Math.sin(Math.PI * q) : 3 * w_(t, .5) }); }) + TC;
// 6 · na TV: lê o verso com a lupa
const F6 = naTV(6, L_[6].start + .2, Z(6), (t, j) => TELA + segura(j, { y: 520, face: verso_, brilho: false, r: 1.6 * w_(t, 1.2), s: 1.09 }) + lupa(470 + 170 * w_(t, 1.7), 800 + 190 * w_(t, 2.6, .1))) + TC;
// 7 · Burn; depois o scanner real (gravação do app, quadros 9 a 24)
const TE = TT('ESCANEIA E MOSTRA', 90), tel = (j, x, y, w) => im('tel' + String(j).padStart(2, '0'), x, y, w), PW = 590, PX = (1080 - PW) / 2, PY = 452, t10 = em(7, 'escaneio');
const F7 = quadros(7, t10, Z(7), (t, j) => { const q = ease_(cl(t / .3)); return VEU(.62 * q) + `<div style="${D}transform:translateY(${(960 * (1 - q)).toFixed(0)}px)">${tel(Math.min(24, 9 + Math.floor(t * 10)), PX, PY, PW)}</div>`; }) + vis(7, t10, null, TE);
// 8 · a família aponta para o telefone
const A8 = [['f1', em(8, 'Agora'), 640, 800, 12], ['f2', em(8, 'inteira'), 430, 1010, 192], ['f3', em(8, 'quer'), 650, 1190, -14]], s11 = L_[8].start;
const F8 = VEU(.62) + cenaG(8, s11, Z(8), (t, j) => zoom(1 + .03 * cl(t / 3), 540, 900, tel(24, PX, PY + 5 * w_(t, 1.1), PW)) + A8.map(([n, at, x, y, a], i) => { const u = t + s11 - at; if (u < 0) return ''; const q = ease_(cl(u / .25)), d = 460 * (1 - q) + 14 * w_(u, .55, i * .3); return `<img src="cards/ceia/${n}.png" style="position:absolute;width:1080px;left:${x - 18}px;top:${y - 111}px;transform-origin:18px 111px;transform:rotate(${a}deg) translateX(${d.toFixed(0)}px)${Math.abs(a) > 90 ? ' scaleY(-1)' : ''}">`; }).join('')) + TE;
// 9 · A/B sobre a dupla
const F9 = AB(9, 'A · MEU TIO<br>JÁ FEZ', 'B · VAI FAZER<br>HOJE', 58);
// 10 · na TV: o tio aprende a segurar pela borda
const t13b = em(10, 'pela');
const F10 = naTV(10, L_[10].start + .2, Z(10) + .6, (t, j) => { const v = t + L_[10].start + .2 - t13b, b = v > 0 ? .09 * Math.exp(-5 * v) : 0; return TELA + segura(j, { x: 250, y: 460, w: 570, gx: .985, gy: .62, a: 24, r: 2 * w_(t, 1.2), dy: 6 * w_(t, .8), s: 1 + b }); }) + TT('MARCA O SEU TIO', 92);
const GR = new Set([0, 1, 2, 5, 7, 8]);
return {
  id: 'ep49_tio_na_ceia', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/iron.png', cred: C_1 },
  legenda_paginas: 58,
  legenda_em: { 9: [[0, 'A, meu tio *já fez*.'], [em(9, 'B,'), 'B, *vai fazer* hoje à noite.']], 10: [[0, 'Marca ele antes da ceia.'], [em(10, 'Pra'), 'Pra ele já ir treinando segurar *pela borda*.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10].map((h, k) => ({ "de": k, ate: k, html: (GR.has(k) ? BAIXA : '') + h })),
  cams: CAMS,
  pose: [
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['arms_up', 'finger', 'tv', 'cam', 'up', 'x', 'cartaz'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['point_tv', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['point_tv', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['point_cam', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['rest', 'finger', 'other', 'cam', 'normal', 'x', 'cartaz'],
    ['point_cam', 'rest', 'cam', 'cam', 'up', 'up', 'tv'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['indignado', 'indignado', 'indignado', 'desconfiado', 'desconfiado', 'indignado', 'desconfiado', 'admirado', 'neutro', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 24, canal: 'POV DE CEIA', img: '', cred: C_1, table: null }, { "de": 4, ch: 12, canal: 'VALE QUANTO?', img: '', cred: C_1, table: null }, { "de": 6, ch: 13, canal: 'POV DE CEIA', img: '', cred: C_1, table: null }, { "de": 10, ch: 24, canal: 'POV DE CEIA', img: '', cred: C_1, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Tio pega carta com a mão da farofa', 'Família pede para ver a coleção', 'Sobrinho pede calma e borda', 'Peru esfria enquanto tio procura o preço'] },
};
})();
