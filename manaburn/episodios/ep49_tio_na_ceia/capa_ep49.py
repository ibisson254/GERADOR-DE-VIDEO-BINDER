"""Capa do MB-EP49 (1080x1920, legível em 3:4): mão do tio com a carta oficial, dupla em miniatura, rodapé com o verde da marca."""
from playwright.sync_api import sync_playwright
import pathlib, random, base64
from PIL import Image
R = pathlib.Path.cwd(); U = R.as_uri(); random.seed(3)
CW = 660; CH = CW * 1040 / 744; X, Y, G = 300, 690, '#10B981'
px, py = X + CW * .84, Y + CH * .72; e = 1.22; m = 1200 * e
mao = f'position:absolute;left:{px-90*e}px;top:{py-230*e}px;width:{m}px;transform-origin:{90*e}px {230*e}px;transform:rotate(50deg)'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto(U + '/index.html'); pg.wait_for_function('window.READY()')
    pg.evaluate("render(27.2)"); pg.add_style_tag(content='#cartazes,#sub,#bug,#cred{display:none!important}'); pg.screenshot(path='/tmp/dupla.png')
    Image.open('/tmp/dupla.png').convert('RGB').crop((100, 420, 1080, 1290)).save('/tmp/dupla_c.png')
    dup = 'data:image/png;base64,' + base64.b64encode(open('/tmp/dupla_c.png', 'rb').read()).decode()
    html = f'''<style>@font-face{{font-family:Bg;src:url({U}/node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)}}
    body{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;background:#0B1420}} .t{{position:absolute;left:0;width:1080px;text-align:center;font-family:Bg;color:#FFF9EA;-webkit-text-stroke:26px #140C08;paint-order:stroke fill;white-space:nowrap}}</style>
    <img src="cards/ceia/ceia.png" style="position:absolute;left:-190px;top:-330px;width:1460px">
    <div style="position:absolute;inset:0;background:linear-gradient(#0b0f16 0,rgba(11,15,22,.86) 24%,rgba(11,15,22,0) 46%,rgba(11,15,22,0) 72%,rgba(11,15,22,.75) 90%)"></div>
    <div style="position:absolute;inset:0;transform-origin:{px}px {py}px;transform:rotate(-6deg)">
      <img src="cards/aura/incolor_020.webp" style="position:absolute;left:{X-210*CW/920}px;top:{Y-210*CW/920}px;width:{1340*CW/920}px;height:{(920*1040/744+420)*CW/920}px">
      <img src="cards/ceia/mao_tras.png" style="{mao}"><img src="cards/iron.png" style="position:absolute;left:{X}px;top:{Y}px;width:{CW}px"><img src="cards/ceia/mao_frente.png" style="{mao}"></div>
    <div style="position:absolute;left:44px;top:1200px;width:400px;height:355px;border-radius:34px;border:10px solid #140C08;outline:6px solid #FFF9EA;overflow:hidden;background:url({dup}) center/cover"></div>
    <div class="t" style="top:262px;font-size:200px;line-height:200px">SEU TIO PEGOU</div>
    <div class="t" style="top:462px;font-size:262px;line-height:230px;color:{G}">SUA CARTA</div>
    <div style="position:absolute;left:44px;top:1068px;height:96px;padding:0 30px;background:#FFF9EA;color:#140C08;border:8px solid #140C08;border-radius:20px;font:400 68px/98px Bg;transform:rotate(-4deg);white-space:nowrap">POV DE CEIA</div>
    <div style="position:absolute;left:0;top:1592px;width:1080px;height:328px;background:{G};border-top:10px solid #140C08"></div>
    <div style="position:absolute;left:0;top:1602px;width:1080px;text-align:center;font:400 66px/80px Bg;letter-spacing:3px;color:#06120D">BINDER ORIGINALS</div>
    <svg style="position:absolute;inset:0;mix-blend-mode:overlay;opacity:.5" width="1080" height="1920"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.4 -.4"/></filter><rect width="1080" height="1920" filter="url(#n)"/></svg>'''
    (R / '_capa.html').write_text(html); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto(U + '/_capa.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600); pg.screenshot(path='MB_EP49_CAPA.png'); b.close()
(R / '_capa.html').unlink(); im = Image.open('MB_EP49_CAPA.png').convert('RGB'); im.save('MB_EP49_CAPA.png'); im.crop((0, 240, 1080, 1680)).save('MB_EP49_CAPA_grelha.png')
