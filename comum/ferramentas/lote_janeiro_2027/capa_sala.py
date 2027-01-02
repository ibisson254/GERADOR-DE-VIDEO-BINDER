"""Capa da sala (1080x1920), regra do Muse de 30/12: carta inteira à vista e título fora da caixa de texto. Uso: python3 capa_sala.py 75 76"""
import sys, pathlib
sys.path.insert(0,'/home/user/jan')
from playwright.sync_api import sync_playwright
from e4 import E as EP
from fila import rad, VS
CRED={75:'Arte: Don Hazeltine.',76:'Arte: Rebecca Guay. Ficha: Jim Nelson.',78:'Arte: Jonas De Ro. Fichas: Simon Dominic, Victor Adame Minguez.',79:'Arte: Steve Prescott. Ficha: David Palumbo.',53:'Arte: Alex Konstad.'}; T={75:12.3,76:2.6,78:3.2,79:1.2,53:1.2}; COR={75:'#5BE39A',76:'#C9A2FF',78:'#FF7A6E',79:'#5BE39A',53:'#5BE39A'}
def js(n):
    img,L,au,num,rot,tag,ex=EP[n]['capa2']; c=COR[n]; fs=[min(200,int(1000/(len(l)*.40))) for l in L]
    fada=('<img src="cards/%s.png" style="position:absolute;left:52px;top:880px;width:218px;transform:rotate(-4deg)">'%ex[0] if len(ex)==1 else ''.join(f'<img src="cards/{k}.png" style="position:absolute;left:{44+i*78}px;top:{886+i*10}px;width:176px;transform:rotate({-7+i*11}deg)">' for i,k in enumerate(ex))) if ex else ''
    ty,tl,tw,tf=(985,284,236,50 if len(tag)<11 else 45) if ex else (1070,108,340,66); bh,nf=(196,136) if ex else (320,210)
    return '''(() => { EP.cams.duo = {s:1,cx:540,cy:675,tx:540,ty:1515}; render(%s); render(%s);
 for (const i of ['sub','bug','cred']) { const e=document.getElementById(i); if(e) e.style.display='none'; }
 const c=document.getElementById('cartazes'), x=556,y=620,w=486,k=w/920;
 const B='font-family:Bangers;color:#fff;text-align:center;white-space:nowrap;', G='background:rgba(48,48,54,.96);border-radius:18px;position:absolute;';
 const st=document.createElement('div'); st.style.cssText='position:absolute;left:0;top:0;width:1080px;height:1920px;z-index:9';
 st.innerHTML=`<div style="position:absolute;inset:0;background:linear-gradient(rgba(10,8,16,.86) 0,rgba(10,8,16,.55) 45%%,rgba(10,8,16,0) 72%%)"></div>
 <div style="${B}position:absolute;left:0;right:0;top:236px;font-size:%dpx;line-height:190px;letter-spacing:2px;-webkit-text-stroke:18px #0A080C;paint-order:stroke fill">%s</div>
 <div style="${B}position:absolute;left:0;right:0;top:420px;font-size:%dpx;line-height:190px;letter-spacing:2px;color:%s;-webkit-text-stroke:18px #0A080C;paint-order:stroke fill">%s</div>
 <img src="cards/aura/%s_030.webp" style="position:absolute;left:${x-210*k}px;top:${y-210*k}px;width:${1340*k}px;height:${(920*1040/744+420)*k}px"><img src="cards/%s.png" style="position:absolute;left:${x}px;top:${y}px;width:${w}px">
 <div style="${G}left:40px;top:660px;width:476px;height:%dpx;box-shadow:0 0 0 6px #fff;color:#fff;text-align:center;font-family:Geist;font-weight:700"><div style="font-size:%dpx;line-height:%dpx;letter-spacing:-6px">%s</div><div style="font-size:46px">%s</div></div>%s
 <div style="${B}${G}left:%dpx;top:%dpx;width:%dpx;height:92px;line-height:98px;font-size:%dpx;letter-spacing:2px">%s</div>
 <div style="${B}${G}left:330px;top:1560px;width:420px;height:88px;line-height:94px;font-size:66px;letter-spacing:4px;background:rgba(20,18,16,.92);color:#F2EBDA">MANA &amp; BURN</div>
 <div style="position:absolute;left:0;right:0;top:1656px;text-align:center;font:700 26px Geist;letter-spacing:5px;color:#fff;text-shadow:0 1px 4px #000">BINDER ORIGINALS</div>
 <div style="position:absolute;left:10px;right:10px;top:1850px;text-align:center;white-space:nowrap;font:500 18px Geist;color:#F5EEDC;text-shadow:0 1px 3px #000">%s © Wizards of the Coast. Conteúdo de fã não oficial.</div>`;
 document.getElementById('stage').appendChild(st); if(c) c.style.display='none'; })()''' % (T[n],T[n]+.05,fs[0],L[0],fs[1],c,L[1],au,img,bh,nf,int(nf*1.02) if ex else 236,num,rot,fada,tl,ty,tw,tf,tag,CRED[n])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n in map(int,sys.argv[1:]):
        g=b.new_page(viewport={'width':1080,'height':1920}); g.goto(pathlib.Path(f'/home/user/x{n}/kit/index.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(300); g.wait_for_function('window.READY()'); g.evaluate(js(n)); g.wait_for_timeout(600)
        g.screenshot(path=f'/home/user/entrega/{rad(n)}{VS.get(n,"_v1")}_capa.jpg',type='jpeg',quality=93); g.close()
    b.close()
