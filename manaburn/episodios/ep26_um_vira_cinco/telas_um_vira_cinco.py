"""MB-EP26 (04/12/2026) · telas do «Um vira cinco», CSS e funções do MB-EP25 sem alterações.
Oracle e rulings: Scryfall, 04/12/2026. Exemplo de 40 de vida marcado EXEMPLO.
Origem do CSS: MB-EP25 (04/12/2026) · telas da TV SAL e painéis do plano de prova. CSS e funções do MB-EP24 (telas_seis.py), sem alterações.
Só cartas reais (PNG do Scryfall em cards/src/, nomes SET_Nº). Factos: EDHREC (json.edhrec.com, 04/12/2026), Oracle, legalidade e
lista de Game Changers no Scryfall (04/12/2026); Commander Check-In de 14/12 e «de olho no Rhystic»: Gavin Verhey, segundo a MTG Salvation
(20/11 e 01/12/2026); rumor Dockside/Lotus: TheGamer (01/12/2026).
Uso, na pasta do kit:  python3 telas_paga_um.py   → cards/*.png (744x1040)  [CHROME=<caminho> opcional]"""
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


TOR, FE, HID, ETF = 'eld_147.png', 'm21_143.png', 'cmm_231.png', 'vow_155.png'
OR = 'Oracle e rulings: Scryfall, 04/12/2026.'
TELAS = {
 't00_um_tres': f"""<div class="f">
   {card(TOR, 192, 60, 360)}
   <div class="lv1" style="top:580px;font-size:230px">1 → 3</div>
   {sub('todo dano de fonte vermelha sua?', 800, 36)}
   {FT('Torbran, Thane of Red Fell. ' + OR)}</div>""",
 't02_festa': f"""<div class="f"><span class="badge">1 EM CADA</span>
   {card(ETF, 192, 90, 360)}
   {big('UM EM CADA', 610, 120)}
   {sub('cada oponente e cada criatura<br>e planeswalker deles', 740, 34)}
   {FT('End the Festivities. ' + OR)}</div>""",
 't03_tres': f"""<div class="f"><span class="badge">COM TORBRAN</span>
   {card(ETF, 40, 90, 260, -3)}
   <div class="lv1" style="top:150px;left:320px;font-size:170px">1 + 2</div>
   <div class="lv1" style="top:330px;left:320px;font-size:200px;color:#6FE39A">= 3</div>
   <div class="step" style="top:560px"><span class="n">3</span><span class="t">EM CADA CRIATURA DELES</span></div>
   <div class="step" style="top:700px"><span class="n">3</span><span class="t">EM CADA OPONENTE</span></div>
   {FT('Cada pedaço de dano recebe o +2. ' + OR)}</div>""",
 't04_hide': f"""<div class="f"><span class="badge">METADE + 2?</span>
   {card(HID, 192, 90, 360)}
   {big('METADE + 2', 610, 120, '#FF5A4E')}
   {sub('de <em>todo mundo</em>?', 740, 40)}
   {FT('Heartless Hidetsugu. ' + OR)}</div>""",
 't05_seca': f"""<div class="f"><span class="badge">EXEMPLO · 40 DE VIDA</span>
   <div class="col" style="left:40px;border-color:#FF5A4E;top:110px;height:470px"></div>
   <div class="col" style="left:370px;border-color:#6FE39A;top:110px;height:470px"></div>
   {tag('OPONENTE', 40, 140, 330, '#FF5A4E', 54)}{tag('VOCÊ', 370, 140, 330, '#6FE39A', 54)}
   {tag('20 + 2', 40, 250, 330, '#F4F1E8', 100)}{tag('20', 370, 250, 330, '#F4F1E8', 100)}
   {tag('= 22', 40, 390, 330, '#FFD84A', 120)}{tag('SECO', 370, 390, 330, '#FFD84A', 120)}
   {sub('o +2 do Torbran só pega <em>oponente</em><br>e o que é <em>dele</em>', 640, 38)}
   {FT('Exemplo de mesa: 40 de vida. ' + OR)}</div>""",
 't06_nove': f"""<div class="f"><span class="badge">TRIPLICA</span>
   {card(FE, 192, 70, 360)}
   <div class="lv1" style="top:590px;font-size:150px">(1+2) × 3</div>
   <div class="lv1" style="top:740px;font-size:150px;color:#FF5A4E">= 9 ?</div>
   {FT('Fiery Emancipation. ' + OR)}</div>""",
 't07_ruling': f"""<div class="f"><span class="badge">RULING · TORBRAN</span>
   {card(TOR, 40, 100, 250, -3)}
   <div class="lv1" style="top:300px;left:300px;font-size:92px">QUEM LEVA<br>O DANO<br>ESCOLHE<br>A ORDEM</div>
   {sub('<em>“the player being dealt damage (...) chooses an order”</em>', 720, 32)}
   {FT('Ruling do Torbran, 04/10/2019 (Scryfall). Regra 616.1.')}</div>""",
 't09_cinco': f"""<div class="f"><span class="badge">O OPONENTE ESCOLHE</span>
   <div class="opt" style="top:110px;height:250px;opacity:.55"><span class="t" style="left:30px;font-size:60px">SOMA ANTES<br>(1+2)×3 = 9</span></div>
   {stamp('NÃO', 470, 190, -8, '', 70)}
   <div class="opt" style="top:400px;height:250px;border-color:#6FE39A"><span class="t" style="left:30px;font-size:60px;color:#6FE39A">TRIPLICA ANTES<br>1×3+2 = 5</span></div>
   {big('UM VIRA 5', 700, 130)}
   {FT('Ordem escolhida por quem leva o dano (rulings, Scryfall 04/12/2026).')}</div>""",
 't11_criatura': f"""<div class="f"><span class="badge">RULING · EMANCIPATION</span>
   {card(FE, 40, 100, 250, 3)}
   <div class="lv1" style="top:150px;left:300px;font-size:84px">NA<br>CRIATURA:<br>O DONO<br>DELA<br>ESCOLHE</div>
   {sub('mesma conta: <em>1 vira 5</em>', 690, 40)}
   {FT('Ruling da Fiery Emancipation, 01/09/2023 (Scryfall).')}</div>""",
 't12_ab': f"""<div class="f"><span class="badge">E VOCÊ?</span>
   <div class="opt" style="top:130px;height:300px"><span class="l" style="top:40px">A</span><span class="t">MATA O<br>ANÃO</span></div>
   <div class="opt" style="top:470px;height:300px"><span class="l" style="top:40px">B</span><span class="t">CONTA<br>ATÉ 5</span></div></div>""",
}
TELAS['t04_hide_b'] = TELAS['t04_hide'].replace("big('METADE + 2', 610, 120, '#FF5A4E')", 'X').replace('METADE + 2</div>', 'TODO MUNDO?</div>', 1).replace('de <em>todo mundo</em>?', 'metade <em>mais dois</em>')
TELAS['t06_nove_b'] = TELAS['t06_nove'].replace('= 9 ?</div>', 'NOVE?!</div>', 1)
TELAS['t12_ab_b'] = TELAS['t12_ab'][:-6] + big('COMENTA AÍ', 820, 100) + '</div>'
COPIA = {'torbran.png': TOR, 'emancipation.png': FE, 'hidetsugu.png': HID, 'festa.png': ETF}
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
