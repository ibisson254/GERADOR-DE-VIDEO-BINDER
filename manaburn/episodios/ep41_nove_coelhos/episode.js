// MB-EP41 · Nove coelhos matam a mesa inteira (23/12/2026). Pacote do fundador; Hare Apparent + Impact Tremors + Baylen.
// Factos, conta (conta.py) e fontes: ficha.md e fontes.md da pasta do episódio. Índices de fala a partir de 0.
// Exceções só deste episódio (nucleo/DECISOES.md, 23/12/2026): 12 falas, sem «Comenta aí» e, na versão A, sem fecho (loop).
const CR = '© Wizards of the Coast. Conteúdo de fã não oficial.';
const cr = (n, s, num, a) => 'Na TV: ' + n + ' (' + s + '), nº ' + num + '. Arte: ' + a + '.<br>' + CR;
const C_H = cr('Hare Apparent', 'Foundations, 2024', 15, 'Milivoj Ćeran');
const C_T = cr('Impact Tremors', 'March of the Machine Commander, 2023', 285, 'Lake Hurwitz');
const C_B = cr('Baylen, the Haymaker', 'Bloomburrow, 2024', 205, 'Ryan Pancoast');
// blocos de texto medidos nos PNG do Scryfall (744x1040), 23/12/2026
const HL_ANY = [[0.066, 0.757, 0.80, 0.072]], HL_FICHAS = [[0.066, 0.626, 0.86, 0.131]];
const HL_TREMORS = [[0.066, 0.634, 0.86, 0.150]], HL_BAYLEN = [[0.066, 0.627, 0.82, 0.076]];
const TXT_H = [0.06, 0.62, 0.88, 0.22], TXT_T = [0.06, 0.62, 0.88, 0.18], TXT_B = [0.06, 0.61, 0.88, 0.12];
// destaque do plano de prova sem retângulo amarelo (regra de 05/12/2026): o resto da carta escurece, a linha fica acesa
document.head.insertAdjacentHTML('beforeend', `<style>
 #pvHL{overflow:hidden;border-radius:30px}
 .pvhl{border:3px solid rgba(255,255,255,.95)!important;background:none!important;box-shadow:0 0 0 1400px rgba(5,10,16,.5)!important}
</style>`);
const CAIXA = 'position:absolute;left:34px;right:34px;background:rgba(58,58,62,.88);text-align:center;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.55);font-family:Geist,Arial,sans-serif;font-weight:700;';
// ---------- a conta (fala 8): uma linha por coelho; mesmos tempos que os sons (montar_ab.py lê "conta" no episode.json) ----------
const DEG = [0.03, 0.07, 0.11, 0.15, 0.19, 0.23, 0.27, 0.31], NONO = 0.38, TOTAL = 0.77;
const col = (v, x, extra) => `<span style="position:absolute;left:${x}px;width:240px;text-align:center;${extra || ''}">${v}</span>`;
const X4 = [20, 250, 490, 740];
let dano = 0; const linhas = [...Array(9)].map((_, k) => { const n = k + 1; dano += n; const nono = n === 9, y = 88 + k * 80;
  const e = nono ? 'font-size:62px;' : '', at = nono ? NONO : DEG[k];
  return `<div data-entra="${at}" style="position:absolute;left:0;right:0;top:${y}px;height:76px;line-height:76px;font-size:50px;${k % 2 ? '' : 'background:rgba(255,255,255,.07);'}">
    ${col(n + 'º', X4[0], e)}${col(n === 1 ? '0' : '+' + (n - 1), X4[1], e)}${nono ? '' : col(dano, X4[2]) + col(40 - dano, X4[3])}</div>`
    + (nono ? `<div data-entra="${TOTAL}" style="position:absolute;left:0;right:0;top:${y}px;height:76px;line-height:76px;font-size:76px">${col(dano, X4[2])}${col(0, X4[3], 'color:#FF6A5E')}</div>` : ''); }).join('');
const TABELA = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:rgba(5,10,16,.92)"></div>
  <div style="${CAIXA}top:318px;height:826px"><div style="position:absolute;left:0;right:0;top:18px;font-size:31px;line-height:60px">
    ${col('COELHO', X4[0])}${col('FICHAS', X4[1])}${col('DANO SOMADO', X4[2])}${col('VIDA', X4[3])}</div>${linhas}</div>
  <div data-entra="${TOTAL}" style="${CAIXA}top:1164px;padding:14px 20px 18px;font-size:60px;line-height:1.1">45 de dano<div style="font-size:36px;margin-top:4px">em cada oponente de 40 de vida</div></div>`;
const DANO = { title: 'DANO', value: '36', fill: 0.9, calc: ['de 40', 'em cada', 'oponente'], levels: [['40', '#FF5A4E'], ['20', '#F4B414'], ['0', '#6FB487']] };
const EP = {
  id: 'ep41_nove_coelhos',
  bug: 'TV SAL',
  poster: 'magica',
  fx: { foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true },
  outro: { assinatura: 'Escaneie suas cartas e organize sua coleção.' },
  card: { img: 'cards/hare.png', cred: C_H },
  abertura: { img: 'cards/hare.png', ate: 1.0, w: 650, top: 452, fundoTop: 224 },
  legenda_paginas: 58,
  marca: { fala: 11 },
  cartazes: [
    { de: 0, ate: 0, html: `<div style="${CAIXA}top:314px;padding:14px 20px 20px;font-size:71px;line-height:1.15;white-space:nowrap;letter-spacing:-1px">9 COELHOS. MESA MORTA?</div>` },
    { de: 4, ate: 4, html: `<img data-entra="0.62" id="c3" src="cards/tv_c3.png" style="position:absolute;left:267px;top:721px;width:349px">` },
    { de: 7, ate: 7, html: TABELA },
  ],
  prova: { w: 680, top: 462, infoTop: 306, infoSize: 44, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92, segs: [
    { fala: 3, de: 0, img: 'cards/hare.png', info: 'Hare Apparent' },
    { fala: 3, de: 0.14, img: 'cards/hare.png', hl: HL_ANY, zoom: { de: 0.14, alvo: TXT_H, s: 1.22 }, info: 'Quantos você quiser no deck' },
    { fala: 3, de: 0.27, img: 'cards/hare.png', hl: HL_FICHAS, zoom: { de: 0.0, alvo: TXT_H, s: 1.22 }, info: '1 ficha para cada outro<br>Hare Apparent seu' },
    { fala: 5, de: 0, img: 'cards/tremors.png', info: 'Impact Tremors' },
    { fala: 5, de: 0.28, img: 'cards/tremors.png', hl: HL_TREMORS, zoom: { de: 0.28, alvo: TXT_T, s: 1.22 }, info: 'Cada criatura sua que entra:<br>1 de dano em cada oponente' },
    { fala: 9, de: 0, img: 'cards/baylen.png', info: 'Baylen, the Haymaker' },
    { fala: 9, de: 0.2, img: 'cards/baylen.png', hl: HL_BAYLEN, zoom: { de: 0.3, alvo: TXT_B, s: 1.22 }, info: '2 fichas viradas = 1 mana' },
    { fala: 9, de: 0.52, img: 'cards/baylen.png', hl: HL_BAYLEN, zoom: { de: 0.0, alvo: TXT_B, s: 1.22 }, info: '4 fichas = 2 manas<br>= mais 1 coelho' },
  ] },
  cams: { cuB: { s: 1.88, cx: 349, cy: 650, tx: 540, ty: 930 }, cuB2: { s: 2.15, cx: 420, cy: 650, tx: 540, ty: 930 } },
  // pose por fala: [Burn, Mana, olharB, olharM, sobrancelhaB, sobrancelhaM, plano]
  pose: [
    ['point_tv', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],     // 0 B gancho (abertura)
    ['rest', 'finger', 'tv', 'cam', 'up', 'flat', 'tv'],             // 1 M duas manas (a carta voa para a TV)
    ['shrug', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB'],       // 2 B uma de cada (rosto)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 3 M lê a carta (prova)
    ['point_tv', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],        // 4 B 1/1 (TV: contador)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 5 M Impact Tremors (prova)
    ['point_tv', 'rest', 'cam', 'other', 'up', 'flat', 'tv'],        // 6 B acabou? (TV: 9?)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 7 M a conta
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'cuB2'],    // 8 B mentira (grande plano, tremor)
    ['rest', 'finger', 'other', 'x', 'normal', 'x', 'tv'],           // 9 M Baylen (prova)
    ['arms_up', 'rest', 'cam', 'other', 'angry', 'flat', 'tv'],      // 10 B banido (de pé atrás da TV: 36)
    ['rest', 'finger', 'tv', 'cam', 'up', 'flat', 'tv'],             // 11 M faltou um coelho (TV: VIDA 4 + logo)
  ],
  quadroDir: 'kit/v3/conde/',
  quadro: ['neutro', 'neutro', 'desconfiado', 'neutro', 'neutro', 'neutro', 'desconfiado', 'admirado', 'indignado', 'indignado', 'indignado', 'neutro'],
  inserts: [],
  canais: [
    { de: 0, ch: 9, canal: 'NOVE COELHOS', img: 'cards/hare.png', cred: C_H, meter: null, table: null },
    { de: 1, ch: 2, canal: 'DUAS MANAS', img: 'cards/hare.png', meio: { at: 0.42, img: 'cards/tv_custo.png' }, cred: C_H, meter: null, table: null },
    { de: 4, ch: 11, canal: 'FICHAS 1/1', img: 'cards/tv_c1.png', meio: { at: 0.34, img: 'cards/tv_c2.png' }, cred: C_H.replace('<br>', ' Ficha: Rabbit (Foundations Tokens, nº 5), Gina Matarazzo.<br>'), meter: null, table: null },
    { de: 5, ch: 1, canal: 'IMPACT TREMORS', img: 'cards/tremors.png', cred: C_T, meter: null, table: null },
    { de: 6, ch: 9, canal: 'ACABOU?', img: 'cards/tv_9.png', cred: C_T, meter: null, table: null },
    { de: 7, ch: 45, canal: 'A CONTA', img: 'cards/tv_9.png', cred: 'Conta com o Impact Tremors em jogo antes do 1.º coelho. Hare Apparent · Impact Tremors.<br>' + CR, meter: null, table: null },
    { de: 9, ch: 5, canal: 'BAYLEN', img: 'cards/baylen.png', cred: C_B, meter: null, table: null },
    { de: 10, ch: 36, canal: 'NO OITAVO', img: 'cards/tv_36.png', cred: C_H, meter: DANO, table: null },
    { de: 11, ch: 4, canal: 'FALTOU UM', img: 'cards/tv_vida4.png', cred: C_H, subir: 0.01, meter: DANO, table: null },
  ],
  tv: {
    channel: 'TV SAL', clock: '09:45', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true,
    news: [
      'Coelho comum chega com a família inteira',
      'Mesa pede para contar de novo; deu 45 outra vez',
      'Oponente guarda a varredura para o nono e se arrepende',
      'Fábrica de sleeves não acompanha o deck',
      'Herdeiro aparece; e os primos dele também',
      'Tremor de terra tem patas pequenas',
    ],
  },
};
