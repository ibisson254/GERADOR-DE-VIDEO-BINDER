"""Capa do MB-EP50 (1080x1920, legível em 3:4): o amigo do deckzinho, dupla em miniatura, rodapé com o verde da marca."""
from playwright.sync_api import sync_playwright
import pathlib, random, base64
from PIL import Image
R = pathlib.Path.cwd(); U = R.as_uri(); random.seed(3)
G = '#10B981'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    dup = 'data:image/png;base64,' + base64.b64encode(open('cards/am/dupla.png', 'rb').read()).decode()
    html = f'''<meta charset=utf-8><style>@font-face{{font-family:Bg;src:url({U}/node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)}}
    body{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;background:#0B1420}} .t{{position:absolute;left:0;width:1080px;text-align:center;font-family:Bg;color:#FFF9EA;-webkit-text-stroke:26px #140C08;paint-order:stroke fill;white-space:nowrap}}</style>
    <div style="position:absolute;inset:0;background:repeating-linear-gradient(90deg,#8a6a45 0 62px,#7d5f3d 62px 124px)"></div>
    <img src="cards/am/malandro.png" style="position:absolute;left:20px;top:610px;width:1080px">
    <div style="position:absolute;left:0;top:1350px;width:1080px;height:300px;background:#1f4a63;border-top:26px solid #5a3420"></div>
    <img src="cards/am/caixa_forte.png" style="position:absolute;left:450px;top:1000px;width:590px">
    <div style="position:absolute;inset:0;background:linear-gradient(#0b0f16 0,rgba(11,15,22,.9) 26%,rgba(11,15,22,0) 42%,rgba(11,15,22,0) 72%,rgba(11,15,22,.75) 90%)"></div>
    <div style="position:absolute;left:44px;top:1196px;width:400px;height:355px;border-radius:34px;border:10px solid #140C08;outline:6px solid #FFF9EA;overflow:hidden;background:url({dup}) center/cover"></div>
    <div class="t" style="top:262px;font-size:250px;line-height:210px">SEU AMIGO</div>
    <div class="t" style="top:480px;font-size:162px;line-height:180px;color:{G}">ANTES DA PARTIDA</div>
    <div style="position:absolute;left:44px;top:1064px;height:96px;padding:0 30px;background:#FFF9EA;color:#140C08;border:8px solid #140C08;border-radius:20px;font:400 60px/98px Bg;transform:rotate(-4deg);white-space:nowrap">HORÓSCOPO DE MAGIC</div>
    <div style="position:absolute;left:0;top:1592px;width:1080px;height:328px;background:{G};border-top:10px solid #140C08"></div>
    <div style="position:absolute;left:0;top:1602px;width:1080px;text-align:center;font:400 66px/80px Bg;letter-spacing:3px;color:#06120D">BINDER ORIGINALS</div>
    <svg style="position:absolute;inset:0;mix-blend-mode:overlay;opacity:.5" width="1080" height="1920"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.4 -.4"/></filter><rect width="1080" height="1920" filter="url(#n)"/></svg>'''
    (R / '_capa.html').write_text(html); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto(U + '/_capa.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600); pg.screenshot(path='MB_EP50_CAPA.png'); b.close()
(R / '_capa.html').unlink(); im = Image.open('MB_EP50_CAPA.png').convert('RGB'); im.save('MB_EP50_CAPA.png'); im.crop((0, 240, 1080, 1680)).save('MB_EP50_CAPA_grelha.png')
