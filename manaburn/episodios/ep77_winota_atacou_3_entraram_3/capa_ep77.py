"""Capa do MB-EP77 (1080x1920): sala da série, Winota inteira com aura, título fora da carta. Uso, na pasta do kit: python3 capa_ep77.py capa.jpg"""
import sys, pathlib
from playwright.sync_api import sync_playwright
H = '''(() => { EP.cams.duo = EP.cams.duo2 = {s:1,cx:540,cy:675,tx:540,ty:1505}; render(11.5); render(12.6);
 for (const i of ['sub','bug','cred']) document.getElementById(i).style.display='none';
 const c = document.getElementById('cartazes'), w=530, x=(1080-w)/2, y=612, k=w/920;
 const B='font-family:Bangers;color:#fff;text-align:center;white-space:nowrap;', P='-webkit-text-stroke:18px #0A080C;paint-order:stroke fill;';
 const st=document.createElement('div'); st.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:9';
 st.innerHTML = `<div style="position:absolute;inset:0;background:linear-gradient(rgba(14,6,8,.9) 0,rgba(14,6,8,.66) 52%,rgba(14,6,8,0) 76%)"></div>
 <img src="cards/aura/winota_030.webp" style="position:absolute;left:${x-210*k}px;top:${y-210*k}px;width:${1340*k}px;height:${(920*1040/744+420)*k}px"><img src="cards/winota.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px">
 <div style="${B}${P}position:absolute;left:0;right:0;top:240px;font-size:142px;line-height:150px;letter-spacing:2px">ATACOU COM 3.</div>
 <div style="${B}${P}position:absolute;left:0;right:0;top:388px;font-size:142px;line-height:166px;letter-spacing:2px">ENTRARAM MAIS <span style="color:#FFD84A;font-size:180px">3.</span></div>
 <div style="${B}position:absolute;left:240px;top:1580px;width:600px;height:92px;line-height:98px;font-size:66px;letter-spacing:4px;border-radius:18px;background:rgba(20,18,16,.94);color:#F2EBDA">MANA &amp; BURN · EP. 77</div>
 <div style="position:absolute;left:40px;right:40px;top:1850px;text-align:center;font:500 20px Geist;color:#F5EEDC;text-shadow:0 1px 3px #000">Arte: Magali Villeneuve. © Wizards of the Coast. Conteúdo de fã não oficial.</div>`;
 document.getElementById('stage').appendChild(st); c.style.display='none'; })()'''
r = pathlib.Path(__file__).parent
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); g = b.new_page(viewport={'width': 1080, 'height': 1920})
    g.goto((r / 'index.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.wait_for_function('window.READY()'); g.evaluate(H); g.wait_for_timeout(600)
    g.screenshot(path=sys.argv[1], type='jpeg', quality=93); b.close()
