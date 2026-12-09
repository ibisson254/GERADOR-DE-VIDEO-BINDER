"""MB-EP32 (09/12/2026) · telas da TV SAL e painéis do plano de prova, na sala. CSS e funções do MB-EP25 (telas_paga_um.py), sem alterações.
Só a carta real (PNG do Scryfall em cards/src/2xm_235.png). Factos: Oracle e rulings do Blightsteel Colossus (Scryfall, 09/12/2026), Regras Completas 704.5c.
Uso, na pasta do kit:  python3 telas_quarenta.py   → cards/*.png (744x1040)  [CHROME=<caminho> opcional]"""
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


BS = '2xm_235.png'
FONTE = 'Oracle e rulings: Scryfall (09/12/2026). Regras Completas 704.5c.'
TELAS = {
 # fala 0 (TV): o paradoxo
 't00_quarenta': f"""<div class="f"><span class="badge">COMMANDER</span>
   {card(BS, 202, 80, 340)}
   {big('40 DE VIDA', 580, 130)}
   {big('MORTO?', 720, 150, '#FF5A4E')}
   {FT('Partida de exemplo. ' + FONTE)}</div>""",
 # fala 3 (prova): o placar de veneno
 't03_veneno': f"""<div class="f"><span class="badge">LÊ A REGRA</span>
   <div class="col" style="left:40px;width:300px;border-color:#6FE39A"></div>
   <div class="col" style="left:384px;width:300px;border-color:#FF5A4E"></div>
   {tag('VIDA', 40, 130, 300, '#6FE39A', 60)}{tag('VENENO', 384, 130, 300, '#FF5A4E', 60)}
   <div class="lv1" style="left:40px;right:auto;width:300px;top:230px;font-size:230px;color:#6FE39A">40</div>
   <div class="lv1" style="left:384px;right:auto;width:300px;top:230px;font-size:230px;color:#FF5A4E">11</div>
   {big('10 JÁ PERDE', 600, 130, '#FFD84A')}
   {sub('dano de <em>infect</em> não tira vida:<br>vira marcador de <em>veneno</em>', 760, 36)}
   {FT('Exemplo: um ataque do Blightsteel (11/11). ' + FONTE)}</div>""",
 't06_ab': f"""<div class="f"><span class="badge">BLIGHTSTEEL É...</span>
   <div class="opt" style="top:130px;height:300px"><span class="l" style="top:40px">A</span><span class="t">JUSTO</span></div>
   <div class="opt" style="top:470px;height:300px"><span class="l" style="top:40px">B</span><span class="t">ROUBADO</span></div></div>""",
}
TELAS['t06_ab_b'] = TELAS['t06_ab'][:-6] + big('COMENTA AÍ', 820, 100) + '</div>'
COPIA = {'blightsteel.png': BS}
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
