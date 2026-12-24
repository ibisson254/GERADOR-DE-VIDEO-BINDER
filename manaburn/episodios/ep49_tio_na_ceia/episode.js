// MB-EP49 · Seu tio pegou sua carta na ceia (24/12/2026). Pacote do Muse em 01_prompts; falas e textos à letra.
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

const D = 'position:absolute;left:0;top:0;width:1080px;height:1920px;', CW = 540, CH = CW * 1040 / 744, X0 = 262, Y0 = 566;
const VERD = '#3DDC97', AMB = '#FFD84A';
const im = (n, x, y, w, extra = '') => `<img src="cards/ceia/${n}.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;${extra}">`;
const TELA = im('ceia', 0, 0, 1080);
const clip = h => `<div style="${D}clip-path:inset(293px 17px 495px 17px round 44px)">${h}</div>`;
const T2 = (a, b, s1 = 104, s2 = s1) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:236px;${cx}padding-top:8px"><div style="font-size:${s1}px;line-height:110px">${a}</div><div style="font-size:${s2}px;line-height:110px">${b}</div></div>`;
const T1 = (a, s = 96) => `<div style="position:absolute;left:34px;right:34px;top:306px;height:150px;font-size:${s}px;line-height:148px;${cx}">${a}</div>`;
// o que o tio segura: a carta oficial ou o verso desenhado do estúdio. gx, gy = ponta do polegar na carta; a = ângulo do braço
const frente_ = (x, y, w) => carta('iron', x, y, w);
const plast = (x, y, w, dy = 0) => { const h = w * 1040 / 744; return `<div style="position:absolute;left:${x - 16}px;top:${y - 22 + dy}px;width:${w + 32}px;height:${h + 38}px;box-sizing:border-box;border:5px solid rgba(255,255,255,.75);border-radius:16px;background:linear-gradient(115deg,rgba(255,255,255,.30) 0%,rgba(255,255,255,.05) 22%,rgba(255,255,255,.03) 55%,rgba(255,255,255,.24) 70%,rgba(255,255,255,.04) 84%)"></div>`; };
const segura = (j, o = {}) => { const { x = X0, y = Y0, w = CW, r = 0, s = 1, dx = 0, dy = 0, gx = .82, gy = .86, a = 50, face = frente_, fx = 1, sk = 0, brilho = true, por = '', escala = w / CW } = o, h = w * 1040 / 744, px = x + w * gx, py = y + h * gy, m = 1200 * escala, mo = `left:${px - 90 * escala}px;top:${py - 230 * escala}px;transform-origin:${90 * escala}px ${230 * escala}px;transform:rotate(${a}deg);width:${m}px`;
  return `<div style="${D}transform-origin:${px}px ${py}px;transform:translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px) rotate(${r.toFixed(2)}deg) scale(${s.toFixed(3)})">${brilho && fx > .6 ? aura(x, y, w, j) : ''}<img src="cards/ceia/mao_tras.png" style="position:absolute;${mo}"><div style="${D}transform-origin:${x + w / 2}px ${y + h / 2}px;transform:scaleX(${fx.toFixed(3)}) skewY(${sk.toFixed(2)}deg)">${face(x, y, w)}${por}</div><img src="cards/ceia/mao_frente.png" style="position:absolute;${mo}"></div>`; };
// farofa a cair: migalhas em posições fixas por índice
const cai = (t, n = 14, x = 700, y = 1180) => [...Array(n)].map((_, i) => { const p = ((t * 1.1 + i * .137) % 1), r = (i * 53) % 97 / 97; return `<div style="position:absolute;left:${(x - 180 + r * 380 + 24 * Math.sin(i + 4 * p)).toFixed(0)}px;top:${(y + p * p * 420).toFixed(0)}px;width:${9 + i % 4 * 4}px;height:${8 + i % 3 * 3}px;border-radius:50%;background:${['#E8B64C', '#F3CE74', '#C98A2B'][i % 3]};border:2px solid #24140D"></div>`; }).join('');
const zoom = (s, ox, oy, h) => `<div style="${D}transform-origin:${ox}px ${oy}px;transform:scale(${s.toFixed(3)})">${h}</div>`;
const w_ = (t, T, f = 0) => Math.sin(2 * Math.PI * (t / T + f));
const cena = (k, a, b, fn) => quadros(k, a, b, (t, j) => clip(fn(t, j)));
const verso_ = (x, y, w) => verso(x, y, w, false);
// 0 · a mão entra com a carta
const f0 = (t, j) => { const q = ease_(Math.min(1, t / .35)); return TELA + segura(j, { dy: 8 * w_(t, .9), r: 3.2 * w_(t, 1.1), s: 1.03 - .03 * q }) + cai(t); };
const F0 = MESA + vis(0, null, .02, clip(f0(0, 0))) + cena(0, 0, Z(0), f0) + T2('SEU TIO PEGOU', 'SUA CARTA');
// 1 · a dupla; depois a mão da farofa em grande plano
const t1 = em(1, 'Com'), F1 = T2('SEU TIO PEGOU', 'SUA CARTA') + vis(1, t1, null, MESA) + cena(1, t1, Z(1), (t, j) => zoom(1.55 + .1 * Math.min(1, t / 1), 760, 1240, TELA + segura(j, { r: 2.5 * w_(t, .8), dy: 6 * w_(t, .5) }) + cai(t, 20))) + vis(1, t1, null, T2('SEU TIO PEGOU', 'SUA CARTA'));
// 2 · o tio traz a carta para perto dos olhos
const s2_ = L_[2].start, TV_ = T1('ISSO VALE QUANTO?', 94), Y1 = 520;
const F2 = MESA + cena(2, s2_, Z(2), (t, j) => TELA + segura(j, { y: Y1, s: .92 + .13 * ease_(Math.min(1, t / .9)), r: -4 + 7 * w_(t, 1.3), dy: 10 * w_(t, .7) })) + TV_;
const F3 = TV_;
// 4 · ele quer número: três pontos de interrogação
const s4 = L_[4].start, t4 = em(4, 'Agora'), t4b = em(4, 'número'), IN = [[150, 640, -14], [900, 600, 12], [170, 1010, -8]];
const F4 = MESA + cena(4, s4, Z(4), (t, j) => { const u = t + s4 - t4b, g = u > 0 && u < .3 ? (j % 2 ? 9 : -9) : 0; return TELA + segura(j, { y: Y1, r: 2 + 3 * w_(t, .9), dx: g, dy: 7 * w_(t, .6), s: 1 + .03 * w_(t, 1.6) }) + IN.map(([x, y, a], n) => { const v = t + s4 - t4 - n * .28; if (v < 0) return ''; const z = 1.5 - .5 * ease_(Math.min(1, v / .18)) + .06 * w_(v, .8); return `<div style="position:absolute;left:${x - 100}px;top:${y - 130}px;width:200px;text-align:center;font-size:250px;line-height:260px;color:${AMB};-webkit-text-stroke:14px #24140D;paint-order:stroke fill;transform:rotate(${a}deg) scale(${z.toFixed(3)});${FT}">?</div>`; }).join(''); }) + TV_;
// 5 · abana a carta como leque
const s5 = L_[5].start, TP = T2('É SÓ UM PEDAÇO', 'DE PAPEL', 96, 112);
const F5 = MESA + cena(5, s5, Z(5), (t, j) => TELA + segura(j, { r: 13 * w_(t, .62), sk: 3 * w_(t, .62, .2), dx: 16 * w_(t, .62), s: .97 }) + cai(t, 18)) + TP;
const F6 = TP;
// 7 · a capa plástica desce sobre a carta
const s7 = L_[7].start, t7 = em(7, 'plástico'), t7b = em(7, 'que vale');
const F7 = MESA + cena(7, s7, Z(7), (t, j) => { const u = t + s7 - t7, v = t + s7 - t7b, q = ease_(Math.max(0, Math.min(1, u / .35))), b = v > 0 ? .1 * Math.exp(-5 * v) : 0; return TELA + segura(j, { r: 2.4 * w_(t, 1), dy: 6 * w_(t, .7), s: 1 + b + (v > 0 ? .02 * w_(v, .5) : 0), por: u > 0 ? plast(X0, Y0, CW, -700 * (1 - q)) : '' }); }) + TP;
// 8 · vira a carta; a cada «não dobra» ela verga
const s8 = L_[8].start, d8 = L_[8].dur / 3, TC = T1('ELE VIROU A CARTA', 98);
const F8 = MESA + cena(8, s8, Z(8), (t, j) => { const q = Math.min(1, t / .42), c = Math.cos(Math.PI * ease_(q)), n = (t % d8) / d8; return TELA + segura(j, { y: Y1, s: 1.04 + .05 * Math.min(1, t / 1.6), fx: Math.max(.04, Math.abs(c)), face: c > 0 ? frente_ : verso_, brilho: c > 0, sk: q < 1 ? 0 : 7 * Math.sin(Math.PI * Math.min(1, n * 1.6)), r: q < 1 ? -5 * Math.sin(Math.PI * q) : 3 * w_(t, .5) }); }) + TC;
// 9 · lê o verso com a lupa
const s9 = L_[9].start, lupa = (x, y) => `<svg style="${D}" viewBox="0 0 1080 1920"><g transform="translate(${x.toFixed(0)} ${y.toFixed(0)}) rotate(38)"><rect x="118" y="-18" width="190" height="36" rx="16" fill="#3A2A20" stroke="#24140D" stroke-width="8"/><circle r="122" fill="rgba(200,230,255,.24)" stroke="#24140D" stroke-width="30"/><circle r="122" fill="none" stroke="#C9CED6" stroke-width="16"/><path d="M-74 -40 Q-50 -84 0 -88" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".8"/></g></svg>`;
const F9 = MESA + cena(9, s9, Z(9), (t, j) => TELA + segura(j, { y: Y1, face: verso_, brilho: false, r: 1.6 * w_(t, 1.2), s: 1.09 }) + lupa(470 + 150 * w_(t, 1.7), 800 + 170 * w_(t, 2.6, .1))) + TC;
// 10 · o scanner real (gravação do app, quadros 9 a 24)
const TE = T1('ESCANEIA E MOSTRA', 90), tel = (j, x, y, w) => im('tel' + String(j).padStart(2, '0'), x, y, w), PW = 566, PX = (1080 - PW) / 2, PY = 480;
const s10 = L_[10].start, t10 = em(10, 'escaneio');
const F10 = MESA + cena(10, s10, Z(10), (t, j) => { const u = t + s10 - t10, q = ease_(Math.max(0, Math.min(1, u / .3))); return TELA + segura(j, { y: Y1, r: 2 * w_(t, .9), s: 1 - .12 * q, dy: 6 * w_(t, .7) }) + (u > 0 ? `<div style="${D}transform:translateY(${(960 * (1 - q)).toFixed(0)}px)">${tel(Math.min(24, 9 + Math.floor(u * 10)), PX, PY, PW)}</div>` : ''); }) + TE;
// 11 · a família aponta para o telefone
const s11 = L_[11].start, A11 = [['f1', em(11, 'Agora'), 640, 800, 12], ['f2', em(11, 'inteira'), 430, 1010, 192], ['f3', em(11, 'quer'), 650, 1190, -14]];
const F11 = MESA + cena(11, s11, Z(11), (t, j) => TELA + zoom(1 + .03 * Math.min(1, t / 3), 540, 900, tel(24, PX, PY + 5 * w_(t, 1.1), PW)) + A11.map(([n, at, x, y, a], i) => { const u = t + s11 - at; if (u < 0) return ''; const q = ease_(Math.min(1, u / .25)), d = 460 * (1 - q) + 14 * w_(u, .55, i * .3); return `<img src="cards/ceia/${n}.png" style="position:absolute;width:1080px;left:${x - 18}px;top:${y - 111}px;transform-origin:18px 111px;transform:rotate(${a}deg) translateX(${d.toFixed(0)}px)${Math.abs(a) > 90 ? ' scaleY(-1)' : ''}">`; }).join('')) + TE;
// 12 · A ou B
const s12 = L_[12].start, t12 = em(12, 'B,'), painel = (y, l, a, b, on, cor, h) => `<div style="position:absolute;left:34px;top:${y}px;width:1012px;height:545px;border-radius:30px;overflow:hidden;background:rgba(40,40,46,.94);box-sizing:border-box;border:8px solid ${on ? cor : 'rgba(255,255,255,.18)'}">${h}<div style="position:absolute;left:30px;top:26px;width:150px;height:150px;border-radius:30px;background:${cor};color:#0B1017;text-align:center;font-size:126px;line-height:150px;${FT}">${l}</div><div style="position:absolute;left:30px;top:218px;color:#fff;font-size:98px;line-height:112px;text-shadow:0 4px 0 rgba(0,0,0,.6);white-space:nowrap;${FT}">${a}<br>${b}</div></div>`;
const F12 = MESA + cena(12, s12, Z(12), (t, j) => { const ub = t + s12 - t12, on = ub > 0, q = on ? ease_(Math.min(1, ub / .5)) : 0;
  const a = `<div style="position:absolute;left:0;top:0;width:996px;height:529px;overflow:hidden">${segura(j, { x: 640, y: 66, w: 280, gx: .7, gy: .7, a: 46, r: 4 * w_(t, .8) })}</div>`;
  const b = `<div style="position:absolute;left:0;top:0;width:996px;height:529px;overflow:hidden">${aura(640, 66, 280, j)}${carta('iron', 640, 66, 280)}${on ? `<img src="cards/ceia/mao_tras.png" style="position:absolute;width:640px;left:${(900 - 48).toFixed(0)}px;top:${400 - 123}px;transform-origin:48px 123px;transform:rotate(38deg) translateX(${(330 * (1 - q) + 12 * w_(ub, .5)).toFixed(0)}px)">` : ''}</div>`;
  return painel(306, 'A', 'MEU TIO', 'JÁ FEZ', !on, AZUL, a) + painel(872, 'B', 'VAI FAZER', 'HOJE', on, VERD, b); });
// 13 · a dupla; depois o tio aprende a segurar pela borda
const t13 = em(13, 'Pra'), t13b = em(13, 'pela');
const F13 = vis(13, t13, null, MESA) + cena(13, t13, Z(13) + .6, (t, j) => { const v = t + t13 - t13b, b = v > 0 ? .07 * Math.exp(-5 * v) : 0; return TELA + segura(j, { x: 250, y: 420, w: 570, gx: .985, gy: .62, a: 24, r: 2 * w_(t, 1.2), dy: 6 * w_(t, .8), s: 1 + b }); });
return {
  id: 'ep49_tio_na_ceia', bug: 'TV SAL', poster: 'comandante',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/iron.png', cred: C_1 },
  legenda_paginas: 58,
  legenda_em: { 12: [[0, 'A, meu tio *já fez*.'], [t12, 'B, *vai fazer* hoje à noite.']], 13: [[0, 'Marca ele antes da ceia.'], [t13, 'Pra ele já ir treinando segurar *pela borda*.']] },
  cartazes: [F0, F1, F2, F3, F4, F5, F6, F7, F8, F9, F10, F11, F12, F13].map((h, k) => ({ "de": k, ate: k, html: BAIXA + h })),
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 } },
  pose: [
    ['rest', 'rest', 'tv', 'tv', 'up', 'flat', 'tv'],
    ['arms_up', 'finger', 'tv', 'cam', 'up', 'x', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['arms_up', 'rest', 'cam', 'other', 'up', 'flat', 'cuB'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['rest', 'rest', 'tv', 'tv', 'normal', 'flat', 'tv'],
    ['shrug', 'finger', 'cam', 'other', 'up', 'flat', 'cuB'],
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['indignado', 'indignado', 'desconfiado', 'desconfiado', 'desconfiado', 'indignado', 'indignado', 'desconfiado', 'indignado', 'desconfiado', 'neutro', 'admirado', 'neutro', 'admirado'],
  inserts: [],
  canais: [{ de: 0, ch: 12, canal: 'POV DE CEIA', img: 'cards/iron.png', cred: C_1, meter: null, table: null }],
  tv: { channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: ['Tio pega carta com a mão da farofa', 'Família pede para ver a coleção', 'Sobrinho pede calma e borda', 'Peru esfria enquanto tio procura o preço'] },
};
})();
