"""MB-EP24 (30/11/2026) · telas da TV SAL e painéis do plano de prova. CSS e fontes do MB-EP22 (Bangers + Geist), sem alterações.
Só cartas reais (PNG do Scryfall em cards/src/, nomes SET_Nº). Factos: anúncio de banidas e restritas da Wizards de 30/11/2026
(lido por Star City Games, MTG Insider, Gamertag Mythras, Draftsim e MTG Rocks a 30/11/2026); Oracle no Scryfall (30/11/2026);
metagame de outubro: Quiet Speculation (David Ernenwein, 10/11/2026). Previsões: MTG Rocks (09/10 e 27/11/2026).
Uso, na pasta do kit:  python3 telas_seis.py   → cards/*.png (744x1040)  [CHROME=<caminho> opcional]"""
import os, pathlib, shutil
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path('.').resolve(); SRC = ROOT / 'cards' / 'src'
u = lambda n: (SRC / n).as_uri()
CSS = """
@font-face{font-family:Bangers;src:url(node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)}
@font-face{font-family:Geist;font-weight:700;src:url(node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2)}
@font-face{font-family:Geist;font-weight:500;src:url(node_modules/geist/dist/fonts/geist-sans/Geist-Medium.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:744px;height:1040px;background:#0F172A;color:#F4F1E8;font-family:Geist;overflow:hidden;position:relative}
.f{position:absolute;inset:18px;border:6px solid #FFD84A;border-radius:18px;overflow:hidden}
.badge{position:absolute;left:30px;top:26px;z-index:3;background:#C8352B;color:#FFD84A;font:400 44px Bangers;letter-spacing:3px;padding:2px 18px;border-radius:6px}
.fonte{position:absolute;left:28px;right:28px;bottom:22px;font:500 22px/1.25 Geist;color:#8F8A7C;z-index:3}
.card{position:absolute;border-radius:10px;box-shadow:0 10px 0 rgba(0,0,0,.45)}
.stamp{position:absolute;font:400 52px/1 Bangers;color:#FF5A4E;border:5px solid #FF5A4E;border-radius:10px;padding:4px 14px;background:rgba(15,23,42,.86);letter-spacing:2px;white-space:nowrap;z-index:4}
.stamp.ok{color:#6FE39A;border-color:#6FE39A}
.stamp.obs{color:#FFD84A;border-color:#FFD84A}
.lv1{position:absolute;left:24px;right:24px;text-align:center;font:400 96px/0.95 Bangers;color:#FFD84A;letter-spacing:1px;text-shadow:0 0 24px rgba(255,216,74,.35)}
.lv2{position:absolute;left:36px;right:36px;text-align:center;font:700 34px/1.22 Geist;color:#F4F1E8}
.lv2 em{font-style:normal;color:#FFD84A}
.tag{position:absolute;text-align:center;font:400 40px/1 Bangers;color:#F4F1E8;letter-spacing:1px}
.opt{position:absolute;left:40px;right:40px;border:6px solid #F4F1E8;border-radius:18px;background:#16213A}
.opt .l{position:absolute;left:24px;font:400 200px/1 Bangers;color:#FFD84A}
.opt .t{position:absolute;left:175px;right:20px;top:50%;transform:translateY(-50%);font:400 74px/0.95 Bangers;color:#F4F1E8}
.step{position:absolute;left:36px;right:36px;height:120px;border:5px solid #F4F1E8;border-radius:16px;background:#16213A}
.step .n{position:absolute;left:20px;top:10px;font:400 96px/1 Bangers;color:#FFD84A}
.step .t{position:absolute;left:100px;right:16px;top:50%;transform:translateY(-50%);font:400 50px/1 Bangers;color:#F4F1E8}
.col{position:absolute;top:96px;height:420px;width:330px;border-radius:16px;border:5px solid}
"""
CR = '© Wizards of the Coast. Conteúdo de fã não oficial.'
B_R = 'Anúncio de banidas e restritas da Wizards, 30/11/2026.'
def card(n, x, y, w, rot=0, cinza=False):
    f = 'filter:grayscale(.85) brightness(.65);' if cinza else ''
    return f'<img class="card" src="{u(n)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{f}">'
def stamp(t, x, y, rot=-8, cls='', size=52): return f'<div class="stamp {cls}" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);font-size:{size}px">{t}</div>'
def big(t, top, size=150, color='#FFD84A'): return f'<div class="lv1" style="top:{top}px;font-size:{size}px;color:{color}">{t}</div>'
def sub(t, top, size=38): return f'<div class="lv2" style="top:{top}px;font-size:{size}px">{t}</div>'
def tag(t, x, y, w, color='#F4F1E8', size=40): return f'<div class="tag" style="left:{x}px;top:{y}px;width:{w}px;color:{color};font-size:{size}px">{t}</div>'
FT = lambda t: f'<div class="fonte">{t}</div>'
WALK, CUB, DISP, RAGE = 'xln_216.png', 'tla_167.png', 'stx_91.png', 'woe_142.png'
BROOD, RUMB, KCMD, EMRA, AMAL, BLADE = 'mh3_145.png', 'mh3_161.png', 'mh3_11.png', 'inr_5.png', 'lci_221.png', 'lcc_300.png'
TELAS = {
 # fala 1 (TV): o placar do anúncio
 't00_placar': f"""<div class="f">
   {big('6 CAÍRAM', 30, 120, '#FF5A4E')}
   {tag('PIONEER · 4', 20, 150, 400, '#FFD84A', 44)}{tag('MODERN · 2', 440, 150, 260, '#FFD84A', 44)}
   {card(WALK, 24, 200, 96, -3, True)}{card(CUB, 124, 200, 96, 2, True)}{card(DISP, 224, 200, 96, -2, True)}{card(RAGE, 324, 200, 96, 3, True)}
   {card(BROOD, 470, 200, 96, -3, True)}{card(RUMB, 570, 200, 96, 3, True)}
   {big('2 ESCAPARAM', 380, 110, '#6FE39A')}
   {card(KCMD, 120, 500, 220, -4)}{card(EMRA, 368, 500, 220, 4)}
   {FT('Pioneer e Modern. ' + B_R)}</div>""",
 # fala 2 (prova): Walker entra, Amalia sai
 't02_troca': f"""<div class="f"><span class="badge">PIONEER</span>
   {card(WALK, 20, 110, 320, -2, True)}{stamp('BANIDO', 60, 330, -10, '', 64)}
   {card(AMAL, 366, 110, 320, 2)}{stamp('LIBERADA', 384, 330, 8, 'ok', 64)}
   {big('TROCARAM<br>DE LUGAR', 580, 104)}
   {sub('o antigo combo das duas <em>não volta</em>', 800, 36)}
   {FT(B_R)}</div>""",
 # fala 4 (prova): a peça presa agora é o Walker
 't04_walker': f"""<div class="f"><span class="badge">LÊ O ANÚNCIO</span>
   {card(AMAL, 70, 110, 290, -3)}{card(WALK, 380, 110, 290, 3, True)}{stamp('PRESO', 410, 300, 8, '', 70)}
   {big('A AMALIA VOLTA<br>SOZINHA', 560, 104)}
   {sub('com o lifegain que já existe hoje', 800, 34)}
   {FT(B_R)}</div>""",
 # fala 7 (TV): três decks no caixão?
 't07_caixao': f"""<div class="f">
   {card(RAGE, 40, 90, 210, -4, True)}{card(DISP, 266, 90, 210, 0, True)}{card(CUB, 492, 90, 210, 4, True)}
   {tag('PROWESS', 40, 400, 210, '#FFD84A', 40)}{tag('MONO-RED', 266, 400, 210, '#FFD84A', 40)}{tag('VERDE', 492, 400, 210, '#FFD84A', 40)}
   {big('NO CAIXÃO?', 520, 150, '#FF5A4E')}
   {FT('Opinião do Burn. ' + B_R)}</div>""",
 # fala 8 (prova): perderam ferramentas
 't08_ferramentas': f"""<div class="f"><span class="badge">PIONEER</span>
   {big('PERDERAM<br>PEÇAS', 130, 150)}
   {big('NÃO O DECK', 450, 120, '#6FE39A')}
   {sub('impacto real: <em>só com torneios</em> depois do anúncio', 620, 34)}
   
   {FT(B_R)}</div>""",
 # fala 8, segunda metade (prova): o Pioneer de 2027
 't08_2027': f"""<div class="f"><span class="badge">PIONEER</span>
   {big('2027', 150, 230)}
   {sub('a Wizards promete <em>mais foco competitivo</em> no Pioneer', 470, 38)}
   {sub('e banimentos <em>sem tanta espera</em>', 600, 38)}
   {big('MAIS LENTO', 730, 120, '#6FE39A')}
   {FT(B_R)}</div>""",
 # fala 9 (TV): o lagarto no Modern
 't09_modern': f"""<div class="f"><span class="badge">MODERN</span>
   {card(BROOD, 192, 90, 360)}
   {big('17,7%', 600, 150)}
   {sub('dos decks em papel em outubro', 760, 36)}
   {FT('Quiet Speculation, metagame de outubro (10/11/2026): 259 de 1.460 decks.')}</div>""",
 # fala 10 (prova): o loop Broodscale + Blade
 't10_loop': f"""<div class="f"><span class="badge">O LOOP</span>
   {card(BLADE, 40, 100, 200, -3)}{card(BROOD, 470, 100, 200, 3)}
   <div class="lv1" style="top:240px;font-size:110px">+</div>
   <div class="step" style="top:420px"><span class="n">1</span><span class="t">SPAWN MORRE</span></div>
   <div class="step" style="top:556px"><span class="n">2</span><span class="t">BLADE: MARCADOR +1/+1</span></div>
   <div class="step" style="top:692px"><span class="n">3</span><span class="t" style="color:#FFD84A">BROODSCALE: OUTRO SPAWN</span></div>
   {big('REPETE', 830, 100, '#FF5A4E')}
   {FT('Oracle (Scryfall, 30/11/2026).')}</div>""",
 # fala 11 (TV): a galera apostou
 't11_aposta': f"""<div class="f"><span class="badge">A GALERA APOSTOU</span>
   {card(KCMD, 40, 100, 310, -3)}{card(EMRA, 394, 100, 310, 3)}
   {stamp('ESCAPOU', 70, 330, -10, 'ok', 60)}{stamp('ESCAPOU', 420, 330, 8, 'ok', 60)}
   {big('NÃO CAÍRAM', 580, 120, '#FF5A4E')}
   {sub('previsões <em>antes</em> do anúncio', 730, 36)}
   {FT('MTG Rocks, 09/10 e 27/11/2026; r/ModernMagic (thread de 30/11).')}</div>""",
 # fala 12 (prova): BANIDO × SOB OBSERVAÇÃO
 't12_painel': f"""<div class="f">
   <div class="col" style="left:20px;border-color:#FF5A4E"></div><div class="col" style="left:370px;border-color:#FFD84A"></div>
   {tag('BANIDO', 20, 30, 330, '#FF5A4E', 54)}{tag('SOB OBSERVAÇÃO', 360, 34, 330, '#FFD84A', 46)}
   {card(BROOD, 40, 120, 140, -3)}{card(RUMB, 195, 120, 140, 3)}
   {card(KCMD, 390, 120, 140, -3)}{card(EMRA, 545, 120, 140, 3)}
   {tag('2 MANAS<br>CADA', 20, 360, 330, '#F4F1E8', 64)}
   {tag('CONTINUAM<br>LEGAIS', 370, 360, 330, '#F4F1E8', 64)}
   {big('A WIZARDS<br>FOI NAS PEÇAS', 560, 96)}
   {FT(B_R)}</div>""",
 't12_eldrazi': f"""<div class="f"><span class="badge">MODERN</span>
   {card(KCMD, 40, 100, 300, -3)}{card(EMRA, 404, 100, 300, 3)}
   {big('ELDRAZI VIVO', 560, 130, '#6FE39A')}
   {sub('a Wizards quer o Eldrazi no <em>midrange</em> e no <em>big mana</em>', 700, 36)}
   {FT(B_R)}</div>""",
 't13_ab': f"""<div class="f"><span class="badge">E VOCÊ?</span>
   <div class="opt" style="top:130px;height:300px"><span class="l" style="top:40px">A</span><span class="t">ACERTOU<br>NAS SEIS</span></div>
   <div class="opt" style="top:470px;height:300px"><span class="l" style="top:40px">B</span><span class="t">FALTOU O<br>COMMAND</span></div></div>""",
}
TELAS['t13_ab_b'] = TELAS['t13_ab'][:-6] + big('COMENTA AÍ', 820, 100) + '</div>'
COPIA = {'emrakul.png': EMRA, 'brood.png': BROOD, 'rumble.png': RUMB, 'rage.png': RAGE, 'dispute.png': DISP, 'cub.png': CUB,
         'amalia.png': AMAL, 'walker.png': WALK, 'kcmd.png': KCMD, 'blade.png': BLADE}
def main():
    kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
    for dst, s in COPIA.items():
        shutil.copy(SRC / s, ROOT / 'cards' / dst)
    with sync_playwright() as p:
        b = p.chromium.launch(**kw); pg = b.new_page(viewport={'width': 744, 'height': 1040})
        for nome, html in TELAS.items():
            tmp = ROOT / '_tela.html'
            tmp.write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>', encoding='utf-8')
            pg.goto(tmp.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            pg.screenshot(path=str(ROOT / 'cards' / f'{nome}.png')); print('ok', nome)
        b.close(); (ROOT / '_tela.html').unlink(missing_ok=True)
if __name__ == '__main__': main()
