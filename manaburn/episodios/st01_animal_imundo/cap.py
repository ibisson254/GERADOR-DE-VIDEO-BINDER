import sys,pathlib,multiprocessing as mp,subprocess
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).parent.resolve()
def go(a):
    ts,out=a
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920})
        g.on('pageerror',lambda e:print('ERRO',e)); g.goto((R/'index.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_function('window.READY()')
        g.evaluate("""async()=>{const u=['cards/ragavan.png','cards/bolt.png','cards/bolt_s.png'];for(let j=0;j<30;j++)u.push(`cards/aura/vermelho_${String(j).padStart(3,'0')}.webp`);window._k=await Promise.all(u.map(async s=>{const i=new Image();i.src=s;await i.decode();return i}))}""")
        for n,t in ts:
            g.evaluate(f'render({t})'); g.evaluate("Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>0)))")
            g.screenshot(path=f'{out}/{n:05d}.jpg',type='jpeg',quality=93)
        b.close()
if __name__=='__main__':
    out=sys.argv[1]; pathlib.Path(out).mkdir(exist_ok=True)
    L=[(int(float(x)*30),float(x)) for x in sys.argv[2:]] or [(i,i/30) for i in range(243)]
    with mp.get_context('spawn').Pool(4) as P: P.map(go,[(L[k::4],out) for k in range(4) if L[k::4]])
