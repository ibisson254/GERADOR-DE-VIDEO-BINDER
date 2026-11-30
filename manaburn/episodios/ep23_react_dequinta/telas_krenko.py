"""MB-EP23 (28/11/2026) · telas da TV SAL e painéis do React com @magic_dequinta. CSS e fontes do MB-EP22, sem alterações.
Só cartas reais (PNG do Scryfall em cards/src/, conferidos a 28/11/2026): krenko = rvr/114 PT (Ravnica Remastered, arte Karl Kopinski);
grevas = lcc/114 PT (arte Chris Seaman); cofre = 2x2/308 (arte Christine Choi); mox = 2xm/240 (arte Volkan Baǵa);
petala = tpr/225 (arte April Lee); anel = lcc/313 PT (arte Mike Bierek); goblin = ficha tfrc/9 (arte Paolo Parente).
Uso, na pasta do kit:  python3 telas_krenko.py   → cards/t*.png (744x1040)  [CHROME=<caminho> opcional]"""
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
.giant{position:absolute;left:0;right:0;text-align:center;font:400 190px/0.9 Bangers;color:#FFD84A;text-shadow:0 0 30px rgba(255,216,74,.45)}
.fonte{position:absolute;left:28px;right:28px;bottom:22px;font:500 24px/1.25 Geist;color:#C9C3B2;z-index:3}
.card{position:absolute;border-radius:12px;box-shadow:0 12px 0 rgba(0,0,0,.45)}
.stamp{position:absolute;font:400 64px/1 Bangers;color:#FF5A4E;border:6px solid #FF5A4E;border-radius:10px;padding:4px 16px;background:rgba(15,23,42,.86);letter-spacing:2px;white-space:nowrap;z-index:4}
.opt{position:absolute;left:40px;right:40px;height:250px;border:6px solid #F4F1E8;border-radius:18px;background:#16213A}
.opt .l{position:absolute;left:24px;top:22px;font:400 200px/1 Bangers;color:#FFD84A}
.opt .t{position:absolute;left:175px;right:20px;top:50%;transform:translateY(-50%);font:400 66px/0.95 Bangers;color:#F4F1E8}
.lv1{position:absolute;left:30px;right:30px;text-align:center;font:400 96px/0.95 Bangers;color:#FFD84A;letter-spacing:1px;text-shadow:0 0 24px rgba(255,216,74,.35)}
.lv2{position:absolute;left:40px;right:40px;text-align:center;font:700 34px/1.22 Geist;color:#F4F1E8}
.lv2 em{font-style:normal;color:#FFD84A}
.ex{position:absolute;right:30px;top:30px;z-index:3;background:#F4F1E8;color:#0F172A;font:700 24px/1 Geist;letter-spacing:2px;padding:8px 14px;border-radius:6px}
.pile{position:absolute;width:190px;height:250px;border-radius:14px;border:6px solid #F4F1E8;background:#16213A;text-align:center;font:700 26px/1.1 Geist;padding-top:26px;color:#F4F1E8}
.pile b{display:block;font:400 104px/1 Bangers;color:#FFD84A;margin-top:12px}
.pile.ko{border-color:#FF5A4E}.pile.ko b{color:#FF5A4E}
.pile.ex2{border-color:#6FE39A}.pile.ex2 b{color:#6FE39A}
.arr{position:absolute;font:400 80px/1 Bangers;color:#FFD84A}
.seat{position:absolute;width:190px;height:190px;border-radius:50%;border:6px solid #F4F1E8;background:#16213A;text-align:center;font:700 24px/1.1 Geist;padding-top:34px;color:#F4F1E8}
.seat b{display:block;font:400 64px/1 Bangers;color:#FFD84A;margin-top:8px}
.seat.ko{border-color:#FF5A4E}.seat.ko b{color:#FF5A4E}
.quote{position:absolute;left:50px;right:50px;font:700 30px/1.25 Geist;color:#C9C3B2;text-align:left}
"""
CSS += """
.step{position:absolute;left:40px;right:40px;height:150px;border:6px solid #F4F1E8;border-radius:18px;background:#16213A}
.step .n{position:absolute;left:22px;top:12px;font:400 120px/1 Bangers;color:#FFD84A}
.step .t{position:absolute;left:120px;right:20px;top:50%;transform:translateY(-50%);font:700 32px/1.2 Geist;color:#F4F1E8}
.step .t em{font-style:normal;color:#FFD84A}
.tok{position:absolute;width:96px;border-radius:8px;box-shadow:0 6px 0 rgba(0,0,0,.45)}
"""
def card(n, x, y, w, rot=0, extra=''): return f'<img class="card" src="{u(n)}" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);{extra}">'
CR = '© Wizards of the Coast. Conteúdo de fã não oficial.'
FT = lambda t: f'<div class="fonte" style="font-size:22px;color:#8F8A7C">{t}</div>'
def big(t, top, size=150, color='#FFD84A'): return f'<div class="lv1" style="top:{top}px;font-size:{size}px;color:{color}">{t}</div>'
def sub(t, top, size=40): return f'<div class="lv2" style="top:{top}px;font-size:{size}px">{t}</div>'
def gob(n, x0, y0, cols, dx, dy, w=110):
    return ''.join(f'<img class="tok" src="{u("goblin.png")}" style="width:{w}px;left:{x0 + (i % cols) * dx}px;top:{y0 + (i // cols) * dy}px;transform:rotate({(i * 7) % 11 - 5}deg)">' for i in range(n))
TELAS = {
 # fala 3: a conta da mana do vídeo (6 manas: Krenko 4 + Grevas 2)
 't03_mana': f"""<div class="f"><span class="badge">A CONTA</span>
   {card('anel.png', 40, 95, 160, -4)}{card('cofre.png', 205, 95, 160, 2)}{card('petala.png', 370, 95, 160, -2)}{card('mox.png', 535, 95, 160, 4)}
   <div class="lv2" style="top:330px;font-size:34px">+ 1 terreno</div>
   {big('6 MANAS', 400, 150)}
   {card('krenko.png', 120, 550, 215, -3)}{card('grevas.png', 410, 550, 215, 3)}
   <div class="lv2" style="top:900px;left:60px;right:400px;font-size:40px"><em>4</em> Krenko</div>
   <div class="lv2" style="top:900px;left:400px;right:60px;font-size:40px"><em>2</em> Grevas</div>
   {FT('Custos no Oracle (Scryfall, 28/11/2026).')}</div>""",
 't03_mana_b': f"""<div class="f"><span class="badge">RESULTADO</span>
   {card('krenko.png', 60, 90, 300, -3)}
   {gob(1, 420, 150, 1, 0, 0, 240)}
   {big('6 MANAS', 560, 130)}
   {big('= 1 GOBLIN', 700, 130, '#FF5A4E')}
   {FT('Turno 1: X = 1 (só o Krenko é Goblin).')}</div>""",
 # fala 4: dobra todo turno (fichas criadas por ativação, um Krenko, sem remoção)
 't04_dobra': f"""<div class="f"><span class="badge">CADA TURNO</span>
   <div class="step" style="top:110px;height:150px"><span class="n" style="top:12px">T1</span><span class="t" style="left:150px;font:400 70px/1 Bangers">+1 GOBLIN</span></div>
   <div class="step" style="top:285px;height:150px"><span class="n" style="top:12px">T2</span><span class="t" style="left:150px;font:400 70px/1 Bangers">+2</span></div>
   <div class="step" style="top:460px;height:150px"><span class="n" style="top:12px">T3</span><span class="t" style="left:150px;font:400 70px/1 Bangers">+4</span></div>
   <div class="step" style="top:635px;height:150px"><span class="n" style="top:12px">T4</span><span class="t" style="left:150px;font:400 70px/1 Bangers;color:#FFD84A">+8</span></div>
   {big('DOBRA', 810, 120, '#FF5A4E')}
   {FT('X = Goblins que você controla, contando o Krenko. Sem remoção.')}</div>""",
 # fala 6: manto
 't06_manto': f"""<div class="f"><span class="badge">MANTO</span>
   {card('grevas.png', 172, 70, 400)}
   <div class="stamp" style="left:150px;top:230px;transform:rotate(-8deg);font-size:70px">SEM ALVO</div>
   {big('NEM VOCÊ', 660, 140)}
   {sub('<em>nenhuma</em> mágica ou habilidade mira nele', 820, 36)}
   {FT('Oracle (Scryfall, 28/11/2026): manto = não pode ser alvo.')}</div>""",
 't07_ab': f"""<div class="f"><span class="badge">KRENKO T1</span>
   <div class="opt" style="top:150px;height:300px"><span class="l" style="top:40px">A</span><span class="t" style="font-size:80px">PASSA O RODO NA MESA</span></div>
   <div class="opt" style="top:500px;height:300px"><span class="l" style="top:40px">B</span><span class="t" style="font-size:80px">DEIXA ELE VIVER</span></div></div>""",
}
TELAS['t07_ab_b'] = TELAS['t07_ab'][:-6] + big('COMENTA AÍ', 850, 90) + '</div>'
def main():
    kw = {'executable_path': os.environ['CHROME']} if os.environ.get('CHROME') else {}
    for n in ('krenko.png', 'grevas.png', 'goblin.png'):
        shutil.copy(SRC / n, ROOT / 'cards' / n)
    with sync_playwright() as p:
        b = p.chromium.launch(**kw); pg = b.new_page(viewport={'width': 744, 'height': 1040})
        for nome, html in TELAS.items():
            tmp = ROOT / '_tela.html'
            tmp.write_text(f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>', encoding='utf-8')
            pg.goto(tmp.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            pg.screenshot(path=str(ROOT / 'cards' / f'{nome}.png')); print('ok', nome)
        b.close(); (ROOT / '_tela.html').unlink(missing_ok=True)
if __name__ == '__main__': main()
