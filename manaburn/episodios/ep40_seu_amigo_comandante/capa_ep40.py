"""MB-EP40 · capa pedida pelo fundador (22/12/2026): duas linhas, selo HORÓSCOPO DE MAGIC, rodapé BINDER ORIGINALS, arte de um comandante, Mana e Burn.
Exceção ao modelo fixo do capa_mb.py (que não tem personagens). Personagens tirados do próprio motor (index.html), sem redesenho.
Uso, na pasta do kit, com data.js e episode.js do episódio:  python3 capa_ep40.py MB_EP40_CAPA.png"""
import sys, pathlib, io, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from fontTools.ttLib import TTFont
from playwright.sync_api import sync_playwright
W, H = 1080, 1920; YEL = (255, 216, 74); RED = (226, 59, 46); INK = (18, 14, 12); WHITE = (250, 246, 236)
f = TTFont('node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2'); f.flavor = None; b = io.BytesIO(); f.save(b)
F = lambda s: ImageFont.truetype(io.BytesIO(b.getvalue()), s)
def boneco(pg, qual, js):
    pg.evaluate(f"""()=>{{ render(0.6); document.querySelectorAll('#cam > *').forEach(e=>e.style.display='none'); {js}
      const g=document.getElementById('{qual}'); g.style.display=''; document.getElementById('cam').setAttribute('transform','translate(540 900) scale(2.1) translate('+({{mana:-240,burn:-485}})['{qual}']+' -640)');
      for(const id of ['fx','cartazes','prova','sub','bug','cred','tv','ins','abertura','gancho']){{ const e=document.getElementById(id); if(e&&id!=='tv') e.style.display='none'; }}
      let e=g; while(e&&e.style){{ e.style.background='transparent'; e=e.parentElement; }} }}""")
    im = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA'); return im.crop(im.getbbox())
with sync_playwright() as p:
    c = p.chromium.launch(executable_path=os.environ.get('CHROME', '/usr/bin/google-chrome')); pg = c.new_page(viewport={'width': W, 'height': H})
    pg.goto(pathlib.Path('index.html').resolve().as_uri()); pg.wait_for_function('window.READY()'); pg.wait_for_timeout(300)
    mana = boneco(pg, 'mana', "document.getElementById('mana').innerHTML=manaHeadBack()+manaTorso()+manaHead({look:'cam',brow:'x',mouth:'closed'})+manaArms('finger',false);")
    burn = boneco(pg, 'burn', "document.getElementById('burn').innerHTML=burnTorso()+burnHead({look:'other',brow:'up',mouth:'open'})+burnArms('shrug');"); c.close()
im = Image.new('RGBA', (W, H), INK + (255,))
art = Image.open('cards/yshtola.png').convert('RGBA').crop((57, 118, 687, 578))          # janela da arte da carta oficial
s = 1.98; art = art.resize((int(art.width * s), int(art.height * s)), Image.LANCZOS); im.alpha_composite(art.crop((120, 0, 1200, art.height)), (0, 352))
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
for y in range(860, H): d.line((0, y, W, y), fill=INK + (int(255 * min(1, (y - 860) / 260)),))
im.alpha_composite(g)
def poe(b, alt, x, y):
    b = b.resize((int(b.width * alt / b.height), alt), Image.LANCZOS); m = Image.new('RGBA', (b.width + 24, b.height + 24), (0, 0, 0, 0)); m.paste(b, (12, 12))
    a = m.split()[3].filter(ImageFilter.MaxFilter(13)); o = Image.new('RGBA', m.size, WHITE + (0,)); o.putalpha(a); o.alpha_composite(m); im.alpha_composite(o, (x, y))
poe(mana, 760, 14, 620); poe(burn, 560, 572, 740)
g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
for y in range(1040, H): d.line((0, y, W, y), fill=INK + (int(255 * min(1, (y - 1040) / 120)),))
im.alpha_composite(g); d = ImageDraw.Draw(im)
def txt(xy, t, tam, cor, larg, anchor='mm', stroke=12):
    while d.textlength(t, font=F(tam)) > larg: tam -= 2
    d.text(xy, t, font=F(tam), fill=cor, anchor=anchor, stroke_width=stroke, stroke_fill=INK); return tam
txt((W / 2, 1238), 'SEU AMIGO', 270, WHITE, 980); txt((W / 2, 1438), 'PELO COMANDANTE DELE', 170, YEL, 990)
t = 'HORÓSCOPO DE MAGIC'; w = d.textlength(t, font=F(58)) + 56
d.rounded_rectangle((W / 2 - w / 2, 254, W / 2 + w / 2, 344), 20, fill=RED, outline=INK, width=7); txt((W / 2, 300), t, 58, WHITE, 900, stroke=5)
d.rectangle((0, 1560, W, H), fill=INK); d.line((0, 1560, W, 1560), fill=YEL, width=6); txt((W / 2, 1615), 'BINDER ORIGINALS', 66, WHITE, 900, stroke=0)
out = sys.argv[1]; im.convert('RGB').save(out); im.convert('RGB').crop((0, 240, W, 1680)).save(out.replace('.png', '_grelha.png'))
