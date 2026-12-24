"""Capa do MB-EP51 (1080x1920, legível em 3:4): Sneaky Snacker oficial com brilho azul e preto, dupla em miniatura, rodapé com o verde da marca."""
from playwright.sync_api import sync_playwright
import pathlib, random, base64
from PIL import Image
R = pathlib.Path.cwd(); U = R.as_uri(); random.seed(3)
CW = 590; CH = CW * 1040 / 744; X, Y, G = 440, 712, '#10B981'
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
    dup = 'data:image/png;base64,' + base64.b64encode(open('cards/dupla_capa.png', 'rb').read()).decode()
    html = f'''<meta charset=utf-8><style>@font-face{{font-family:Bg;src:url({U}/node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2)}}
    body{{margin:0;width:1080px;height:1920px;overflow:hidden;position:relative;background:radial-gradient(circle at 60% 58%,#24476b,#0B1420 70%)}} .t{{position:absolute;left:0;width:1080px;text-align:center;font-family:Bg;color:#FFF9EA;-webkit-text-stroke:26px #140C08;paint-order:stroke fill;white-space:nowrap}}</style>
    <div style="position:absolute;inset:0;transform-origin:{X+CW/2}px {Y+CH/2}px;transform:rotate(4deg)">
      <img src="cards/aura/dimir_020.webp" style="position:absolute;left:{X-210*CW/920}px;top:{Y-210*CW/920}px;width:{1340*CW/920}px;height:{(920*1040/744+420)*CW/920}px">
      <img src="cards/snack.png" style="position:absolute;left:{X}px;top:{Y}px;width:{CW}px"></div>
    <div style="position:absolute;left:44px;top:1196px;width:400px;height:355px;border-radius:34px;border:10px solid #140C08;outline:6px solid #FFF9EA;overflow:hidden;background:url({dup}) center/cover"></div>
    <div class="t" style="top:262px;font-size:204px;line-height:200px">A CARTA MAIS</div>
    <div class="t" style="top:468px;font-size:168px;line-height:190px;color:{G}">VENDIDA DE 2026</div>
    <div style="position:absolute;left:44px;top:1064px;height:96px;padding:0 26px;background:#FFF9EA;color:#140C08;border:8px solid #140C08;border-radius:20px;font:400 52px/98px Bg;transform:rotate(-4deg);white-space:nowrap">RETROSPECTIVA LIGAMAGIC</div>
    <div style="position:absolute;left:0;top:1592px;width:1080px;height:328px;background:{G};border-top:10px solid #140C08"></div>
    <div style="position:absolute;left:0;top:1602px;width:1080px;text-align:center;font:400 66px/80px Bg;letter-spacing:3px;color:#06120D">BINDER ORIGINALS</div>
    <svg style="position:absolute;inset:0;mix-blend-mode:overlay;opacity:.5" width="1080" height="1920"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.4 -.4"/></filter><rect width="1080" height="1920" filter="url(#n)"/></svg>'''
    (R / '_capa.html').write_text(html); pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.goto(U + '/_capa.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(600); pg.screenshot(path='MB_EP51_CAPA.png'); b.close()
(R / '_capa.html').unlink(); im = Image.open('MB_EP51_CAPA.png').convert('RGB'); im.save('MB_EP51_CAPA.png'); im.crop((0, 240, 1080, 1680)).save('MB_EP51_CAPA_grelha.png')
