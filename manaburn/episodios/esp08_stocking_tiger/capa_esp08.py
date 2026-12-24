"""MB-ESP08: capa pedida pelo fundador (24/12/2026): modelo fixo da série (carta na largura toda, frase, foco, faixa) mais duas peças do pedido,
o booster visível e o Burn ganancioso, tirado do próprio motor (index.html), sem redesenho. Nada tapa o tigre nem o nome da carta.
Uso, na pasta do kit, com data.js e episode.js do episódio:  python3 capa_esp08.py MB_ESP08_CAPA.png"""
import sys, pathlib, io, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
W, H = 1080, 1920; YEL = (255, 216, 74); INK = (18, 14, 12); WHITE = (250, 246, 236)
f = TTFont('node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b)
F = lambda s: ImageFont.truetype(io.BytesIO(b.getvalue()), s)
with sync_playwright() as p:
    c = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome')); pg = c.new_page(viewport={'width': W, 'height': H})
    pg.goto(pathlib.Path('index.html').resolve().as_uri()); pg.wait_for_function('window.READY()'); pg.wait_for_timeout(300)
    svg = pg.evaluate("EP.cartazes.find(c=>c.html.includes('BOOSTER</text>')).html.match(/<svg viewBox=\"-10 -10 320 460\"[\\s\\S]*?<\\/svg>/)[0]")
    pg.evaluate("""()=>{ render(2.9); document.querySelectorAll('#cam > *').forEach(e=>e.style.display='none');
      document.getElementById('burn').innerHTML=burnTorso()+burnHead({look:'other',brow:'up',mouth:'open'})+burnArms('arms_up');
      const g=document.getElementById('burn'); g.style.display=''; document.getElementById('cam').setAttribute('transform','translate(540 900) scale(2.1) translate(-485 -640)');
      for(const id of ['fx','cartazes','prova','sub','bug','cred','ins','abertura','gancho']){ const e=document.getElementById(id); if(e) e.style.display='none'; }
      let e=g; while(e&&e.style){ e.style.background='transparent'; e=e.parentElement; } }""")
    burn = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA'); burn = burn.crop(burn.getbbox())
    pg2 = c.new_page(viewport={'width': 700, 'height': 900}); pg2.goto(pathlib.Path('index.html').resolve().as_uri())   # mesma página, para ter a fonte Bangers
    pg2.evaluate("s=>{document.body.style.background='transparent';document.documentElement.style.background='transparent';document.body.innerHTML=s;const e=document.body.firstElementChild;e.style.cssText='position:absolute;left:60px;top:40px;width:540px;height:776px;overflow:visible'}", svg)
    pg2.wait_for_timeout(300); pack = Image.open(io.BytesIO(pg2.screenshot(omit_background=True))).convert('RGBA'); pack = pack.crop(pack.getbbox()); c.close()
im = Image.new('RGBA', (W, H), INK + (255,))
card = Image.open('cards/src/tiger.png').convert('RGBA'); card = card.resize((W, int(card.height * W / card.width)), Image.LANCZOS); im.alpha_composite(card, (0, 210))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
for y in range(1010, H): d.line((0, y, W, y), fill=INK + (int(250 * min(1, (y - 1010) / 120)),))
im.alpha_composite(g)
t = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(t).rectangle((0, 0, W, 205), fill=INK + (200,)); im.alpha_composite(t.filter(ImageFilter.GaussianBlur(24)))
def poe(b, alt, x, y, g=0):
    b = b.resize((int(b.width * alt / b.height), alt), Image.LANCZOS)
    if g: b = b.rotate(g, expand=True, resample=Image.BICUBIC)
    m = Image.new('RGBA', (b.width + 24, b.height + 24), (0, 0, 0, 0)); m.paste(b, (12, 12))
    a = m.split()[3].filter(ImageFilter.MaxFilter(13)); o = Image.new('RGBA', m.size, WHITE + (0,)); o.putalpha(a); o.alpha_composite(m); im.alpha_composite(o, (x, y))
BX, BA = 20, 600
poe(burn, BA, BX, 965); poe(pack, 330, 752, 1012, -7)
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
for y in range(1312, H): d.line((0, y, W, y), fill=INK + (int(255 * min(1, (y - 1312) / 60)),))
im.alpha_composite(g); d = ImageDraw.Draw(im)
def txt(xy, s, tam, cor, larg, anchor='mm', stroke=12):
    while d.textlength(s, font=F(tam)) > larg: tam -= 2
    d.text(xy, s, font=F(tam), fill=cor, anchor=anchor, stroke_width=stroke, stroke_fill=INK)
txt((W / 2 - 20, 1336), 'O PRESENTE', 104, WHITE, 980); txt((W / 2, 1475), 'PERFEITO?', 218, YEL, 1000, stroke=14)
d.rectangle((0, 1572, W, H), fill=INK); d.line((0, 1572, W, 1572), fill=YEL, width=6)
txt((60, 1619), 'MANA & BURN · ESPECIAL', 62, YEL, 700, anchor='lm', stroke=0); txt((W - 60, 1619), 'NATAL', 62, WHITE, 300, anchor='rm', stroke=0)
out = sys.argv[1]; im.convert('RGB').save(out); im.convert('RGB').crop((0, 240, W, 1680)).save(out.replace('.png', '_grelha.png'))
