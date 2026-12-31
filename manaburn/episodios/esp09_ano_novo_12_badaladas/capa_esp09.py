"""Capa do MB-ESP09 (1080x1920): sala da série, carta oficial com aura azul, contador 12/12. Nada tapa a caixa de texto da carta.
Tudo o que importa fica entre y=240 e y=1680 (recorte 3:4 da grelha). Uso, na pasta do kit: python3 capa_esp09.py capa.jpg"""
import sys, pathlib
from playwright.sync_api import sync_playwright
H = '''(() => { EP.cams.duo = {s:1,cx:540,cy:675,tx:540,ty:1515}; render(12.0); render(12.95);
 for (const i of ['sub','bug','cred']) document.getElementById(i).style.display='none';
 const c = document.getElementById('cartazes'), x=556, y=620, w=486, k=w/920, a=c.cloneNode(false);
 const B='font-family:Bangers;color:#fff;text-align:center;white-space:nowrap;', G='background:rgba(48,48,54,.96);border-radius:18px;position:absolute;';
 const st=document.createElement('div'); st.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:9';
 st.innerHTML = `<div style="position:absolute;inset:0;background:linear-gradient(rgba(5,12,30,.86) 0,rgba(5,12,30,.62) 45%,rgba(5,12,30,.0) 72%)"></div>
 <div style="position:absolute;left:${x+w/2-1300}px;top:${y+340-1300}px;width:2600px;height:2600px;background:repeating-conic-gradient(rgba(130,200,255,.42) 0deg 7deg,rgba(60,130,255,0) 11deg 26deg,rgba(130,200,255,.42) 30deg);-webkit-mask-image:radial-gradient(circle,#000 0,rgba(0,0,0,.6) 28%,transparent 52%)"></div>
 <div style="${B}position:absolute;left:0;right:0;top:236px;font-size:192px;line-height:190px;letter-spacing:2px;-webkit-text-stroke:18px #050A10;paint-order:stroke fill">12 BADALADAS.</div>
 <div style="${B}position:absolute;left:0;right:0;top:420px;font-size:192px;line-height:190px;letter-spacing:2px;color:#7CC4FF;-webkit-text-stroke:18px #050A10;paint-order:stroke fill">MÃO NOVA.</div>
 <img src="cards/aura/azul_030.webp" style="position:absolute;left:${x-210*k}px;top:${y-210*k}px;width:${1340*k}px;height:${(920*1040/744+420)*k}px"><img src="cards/relogio.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px">
 <div style="${G}left:40px;top:700px;width:476px;height:330px;box-shadow:0 0 60px 12px rgba(92,180,255,.8),inset 0 0 0 7px #5CB4FF;color:#fff;text-align:center;font-family:Geist;font-weight:700"><div style="font-size:216px;line-height:250px;letter-spacing:-6px">12<span style="font-size:120px">/12</span></div><div style="font-size:34px">MARCADORES DE HORA</div></div>
 <div style="${B}${G}left:128px;top:1070px;width:300px;height:92px;line-height:98px;font-size:66px;letter-spacing:3px;background:#2E7FD6">ANO NOVO</div>
 <div style="${B}${G}left:330px;top:1590px;width:420px;height:88px;line-height:94px;font-size:66px;letter-spacing:4px;background:rgba(20,18,16,.92);color:#F2EBDA">MANA &amp; BURN</div>
 <div style="position:absolute;left:40px;right:40px;top:1850px;text-align:center;font:500 20px Geist;color:#F5EEDC;text-shadow:0 1px 3px #000">Arte: Alexander Forssberg. © Wizards of the Coast. Conteúdo de fã não oficial.</div>`;
 document.getElementById('stage').appendChild(st); c.style.display='none'; })()'''
r = pathlib.Path(__file__).parent
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.goto((r / 'index.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.wait_for_function('window.READY()'); g.evaluate(H); g.wait_for_timeout(600)
    g.screenshot(path=sys.argv[1], type='jpeg', quality=93); b.close()
