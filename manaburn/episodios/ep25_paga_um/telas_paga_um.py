"""MB-EP25 (04/12/2026) · telas da TV SAL e painéis do plano de prova. CSS e funções do MB-EP24 (telas_seis.py), sem alterações.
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

RS, DOCK, LOTUS = 'j22_114.png', '2x2_107.png', 'cmm_396.png'
EDH = 'EDHREC, consultado a 04/12/2026.'
VER = 'Gavin Verhey (Commander Format Panel), segundo a MTG Salvation.'
TELAS = {
 # fala 0 (TV): o número do gancho
 't00_milhao': f"""<div class="f">
   {card(RS, 192, 70, 360)}
   {big('1,15 MILHÃO', 590, 120)}
   {sub('de decks no EDHREC', 712, 38)}
   {big('PAGA UM?', 790, 110, '#FF5A4E')}
   {FT('1.155.169 decks. ' + EDH)}</div>""",
 # fala 3 (prova): quem decide
 't04_quem': f"""<div class="f"><span class="badge">LÊ A CARTA</span>
   <div class="step" style="top:130px"><span class="n">1</span><span class="t">OPONENTE LANÇA MÁGICA</span></div>
   <div class="step" style="top:270px"><span class="n">2</span><span class="t">O RHYSTIC DISPARA</span></div>
   <div class="step" style="top:410px"><span class="n">3</span><span class="t" style="color:#FFD84A">NA RESOLUÇÃO: PAGA 1?</span></div>
   {big('QUEM LANÇOU<br>DECIDE', 580, 104)}
   {sub('não pagou: o dono do Rhystic <em>pode</em> comprar', 800, 34)}
   {FT('Oracle (Scryfall, 04/12/2026).')}</div>""",
 't04_mana': f"""<div class="f"><span class="badge">DICA DA MESA</span>
   {big('GUARDA', 120, 130)}
   {big('1 MANA', 260, 190, '#6FE39A')}
   {sub('pagou o 1 na resolução:<br>o dono do Rhystic <em>não compra</em>', 500, 38)}
   {sub('não pagou: <em>ele pode comprar</em>', 680, 36)}
   {FT('Oracle (Scryfall, 04/12/2026).')}</div>""",
 # fala 4 (TV): dia 14
 't05_dia14': f"""<div class="f"><span class="badge">COMMANDER</span>
   {big('14/12', 110, 230, '#FFD84A')}
   {big('CHECK-IN', 380, 130)}
   {sub('próxima atualização do <em>Commander Format Panel</em>', 560, 36)}
   {card(RS, 282, 640, 180, -4)}
   {FT('Data: ' + VER + ' (01/12/2026).')}</div>""",
 # fala 5 (prova): check-in não é banimento
 't06_checkin': f"""<div class="f"><span class="badge">LÊ A NOTÍCIA</span>
   {big('CHECK-IN', 130, 140)}
   <div class="lv1" style="top:280px;font-size:150px;color:#FF5A4E">≠</div>
   {big('BANIMENTO<br>CONFIRMADO', 450, 110, '#FF5A4E')}
   {sub('o que vai mudar <em>ninguém anunciou</em>', 700, 36)}
   {FT(VER + ' (01/12/2026).')}</div>""",
 # fala 7 (prova): de olho
 't08_olho': f"""<div class="f"><span class="badge">MAGICCON ATLANTA</span>
   {card(RS, 40, 100, 300, -3)}{stamp('DE OLHO', 360, 200, 6, 'obs', 70)}
   {big('1 EM 4', 540, 160)}
   {sub('decks com <em>azul</em> jogam Rhystic,<br>segundo o Verhey (dados do EDHREC)', 720, 34)}
   {FT(VER + ' (20/11/2026).')}</div>""",
 # fala 9 (prova): brackets
 't10_brackets': f"""<div class="f"><span class="badge">GAME CHANGERS</span>
   <div class="step" style="top:120px"><span class="n">1</span><span class="t">EXHIBITION · NENHUM</span></div>
   <div class="step" style="top:256px"><span class="n">2</span><span class="t">CORE · NENHUM</span></div>
   <div class="step" style="top:392px"><span class="n">3</span><span class="t" style="color:#FFD84A">UPGRADED · ATÉ 3</span></div>
   <div class="step" style="top:528px"><span class="n">4</span><span class="t">OPTIMIZED · SEM LIMITE</span></div>
   <div class="step" style="top:664px"><span class="n">5</span><span class="t">CEDH · SEM LIMITE</span></div>
   {sub('o Rhystic é um dos <em>53</em> Game Changers', 820, 36)}
   {FT('Brackets do Commander (Wizards); lista: Scryfall, 04/12/2026.')}</div>""",
 # fala 10 (TV): voltam?
 't11_voltam': f"""<div class="f"><span class="badge">BOATO</span>
   {card(DOCK, 40, 100, 300, -3)}{card(LOTUS, 380, 100, 300, 3)}
   {big('VOLTAM?', 590, 150)}
   {sub('rumor citado pela TheGamer (01/12/2026)', 760, 34)}
   {FT('Opinião e rumor, sem anúncio oficial.')}</div>""",
 # fala 11 (prova): continuam banidos
 't12_banidos': f"""<div class="f"><span class="badge">HOJE</span>
   {card(DOCK, 40, 100, 300, -3, True)}{card(LOTUS, 380, 100, 300, 3, True)}
   {stamp('BANIDO', 70, 330, -10, '', 64)}{stamp('BANIDA', 420, 330, 8, '', 64)}
   {big('BOATO ≠ ANÚNCIO', 590, 100, '#FFD84A')}
   {sub('dia <em>14</em> a gente vê', 720, 40)}
   {FT('Legalidade no Commander: Scryfall, 04/12/2026.')}</div>""",
 't13_ab': f"""<div class="f"><span class="badge">DIA 14</span>
   <div class="opt" style="top:130px;height:300px"><span class="l" style="top:40px">A</span><span class="t">O RHYSTIC<br>CAI</span></div>
   <div class="opt" style="top:470px;height:300px"><span class="l" style="top:40px">B</span><span class="t">O RHYSTIC<br>FICA</span></div></div>""",
}
TELAS['t13_ab_b'] = TELAS['t13_ab'][:-6] + big('COMENTA AÍ', 820, 100) + '</div>'
COPIA = {'rhystic.png': RS, 'dock.png': DOCK, 'lotus.png': LOTUS}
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
