"""MB-EP36 (18/12/2026) · telas da TV SAL e painéis do plano de prova. CSS e funções do MB-EP25 (telas_paga_um.py), sem alterações.
Só cartas reais (PNG do Scryfall em cards/src/, nomes SET_Nº). Factos: Commander Brackets Beta Update e Commander Banned and Restricted
(Wizards of the Coast, 14/12/2026); Oracle, legalidade e marca de Game Changer no Scryfall (18/12/2026).
Uso, na pasta do kit:  python3 telas_brackets.py   → cards/*.png (744x1040)  [CHROME=<caminho> opcional]"""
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
def card(n, x, y, w, rot=0, cinza=False):
    f = 'filter:grayscale(.85) brightness(.65);' if cinza else ''
    return f'<img class="card" src="{u(n)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{f}">'
def stamp(t, x, y, rot=-8, cls='', size=52): return f'<div class="stamp {cls}" style="left:{x}px;top:{y}px;transform:rotate({rot}deg);font-size:{size}px">{t}</div>'
def big(t, top, size=150, color='#FFD84A'): return f'<div class="lv1" style="top:{top}px;font-size:{size}px;color:{color}">{t}</div>'
def sub(t, top, size=38): return f'<div class="lv2" style="top:{top}px;font-size:{size}px">{t}</div>'
def tag(t, x, y, w, color='#F4F1E8', size=40): return f'<div class="tag" style="left:{x}px;top:{y}px;width:{w}px;color:{color};font-size:{size}px">{t}</div>'
FT = lambda t: f'<div class="fonte">{t}</div>'

GRIS, SYL = 'inr_115.png', 'gtc_136.png'
WOTC = 'Commander Brackets Beta Update, Wizards of the Coast, 14/12/2026.'
BR = lambda n, nome, gc, cor='#F4F1E8', top=0: f'<div class="step" style="top:{top}px"><span class="n">{n}</span><span class="t" style="color:{cor}">{nome}' + (f'<span style="font-size:36px;color:#8F8A7C"> · {gc}</span>' if gc else '') + '</span></div>'
TELAS = {
 # fala 0 (TV): o gancho
 't00_mudou': f"""<div class="f"><span class="badge">COMMANDER</span>
   {card(GRIS, 222, 110, 300, -3)}
   {big('SEU DECK MUDOU', 560, 100)}
   {big('DE BRACKET?', 670, 120, '#FF5A4E')}
   {sub('sem trocar <em>uma</em> carta', 800, 38)}
   {FT('Atualização de 14/12/2026. ' + WOTC)}</div>""",
 # fala 1 (prova): a atualização
 't01_update': f"""<div class="f"><span class="badge">LÊ O ANÚNCIO</span>
   {big('14/12', 120, 230)}
   {big('COMMANDER<br>BRACKETS', 390, 130)}
   {sub('atualização <em>beta</em> do Commander Format Panel', 680, 36)}
   {FT(WOTC)}</div>""",
 # fala 3 (prova): os cinco brackets
 't03_cinco': f"""<div class="f"><span class="badge">5 FAIXAS</span>
   {BR(1, 'EXHIBITION', '', top=120)}
   {BR(2, 'BATTLECRUISER', '', top=256)}
   {BR(3, 'CLASH', 'ATÉ 3 GC', '#FFD84A', 392)}
   {BR(4, 'HIGH-POWER', 'ATÉ 6 GC', '#FFD84A', 528)}
   {BR(5, 'UNLIMITED', '', top=664)}
   {sub('<em>3,5</em> não existe', 820, 40)}
   {FT('GC = Game Changers. ' + WOTC)}</div>""",
 # fala 4 (TV): o combo
 't04_combo': f"""<div class="f"><span class="badge">MEU DECK 3</span>
   {big('+', 90, 120)}
   {big('COMBO DE<br>2 CARTAS', 220, 140)}
   {big('= ?', 560, 200, '#FF5A4E')}
   {FT(WOTC)}</div>""",
 # fala 5 (prova): Clash x High-Power
 't05_clash': f"""<div class="f"><span class="badge">LÊ A REGRA</span>
   <div class="col" style="left:28px;width:320px;border-color:#6FB487"><div class="tag" style="left:0;top:24px;width:310px;color:#6FB487;font-size:64px">CLASH</div>
     <div class="tag" style="left:0;top:140px;width:320px;font-size:44px">COMBO DE<br>2 CARTAS</div>
     <div class="tag" style="left:0;top:290px;width:320px;color:#FF5A4E;font-size:70px">NÃO</div></div>
   <div class="col" style="left:364px;width:320px;border-color:#F4B414"><div class="tag" style="left:0;top:24px;width:320px;color:#F4B414;font-size:64px">HIGH-POWER</div>
     <div class="tag" style="left:0;top:140px;width:320px;font-size:44px">COMBO DE<br>2 CARTAS</div>
     <div class="tag" style="left:0;top:290px;width:320px;color:#6FE39A;font-size:70px">SIM</div></div>
   {big('MESMO DECK,', 580, 100)}
   {big('OUTRA FAIXA', 690, 110, '#FFD84A')}
   {FT('Clash: sem combos de duas cartas. High-Power: combos permitidos. ' + WOTC)}</div>""",
 # fala 6 (TV): voltaram
 't06_voltou': f"""<div class="f"><span class="badge">DESBANIDOS</span>
   {card(GRIS, 40, 100, 300, -3)}{card(SYL, 380, 100, 300, 3)}
   {stamp('GAME CHANGER', 60, 330, -8, 'obs', 46)}{stamp('GAME CHANGER', 400, 330, 7, 'obs', 46)}
   {big('VOLTARAM', 590, 150)}
   {sub('fora da lista de banidas do Commander', 760, 34)}
   {FT('Commander Banned and Restricted, Wizards of the Coast, 14/12/2026.')}</div>""",
 # fala 11 (prova): o que conferir
 't11_checklist': f"""<div class="f"><span class="badge">CONFERE</span>
   <div class="step" style="top:130px"><span class="n">1</span><span class="t">QUANTOS GAME CHANGERS</span></div>
   <div class="step" style="top:270px"><span class="n">2</span><span class="t">FAST MANA DA LISTA</span></div>
   <div class="step" style="top:410px"><span class="n">3</span><span class="t">COMBOS DE 2 CARTAS</span></div>
   <div class="step" style="top:550px"><span class="n">4</span><span class="t">TURNOS EXTRAS</span></div>
   {sub('e conversa com a mesa:<br>bracket é <em>combinado</em>, não regra', 720, 36)}
   {FT(WOTC)}</div>""",
 't12_ab': f"""<div class="f"><span class="badge">E VOCÊ?</span>
   <div class="opt" style="top:130px;height:300px"><span class="l" style="top:40px">A</span><span class="t">VOU<br>REVISAR</span></div>
   <div class="opt" style="top:470px;height:300px"><span class="l" style="top:40px">B</span><span class="t">NÃO VI<br>NADA</span></div></div>""",
}
TELAS['t12_ab_b'] = TELAS['t12_ab'][:-6] + big('COMENTA AÍ', 820, 100) + '</div>'
COPIA = {'griselbrand.png': GRIS, 'sylvan.png': SYL}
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
