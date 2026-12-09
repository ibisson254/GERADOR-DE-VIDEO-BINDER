"""MB-REACT Star Wars · sprites do Mana e do Burn tirados do kit (index.html), fundo transparente.
Uso: python3 sprites.py <pasta_kit> <saida> ; estados definidos em ESTADOS."""
import sys, json, pathlib, itertools
from playwright.sync_api import sync_playwright
KIT, OUT = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(); OUT.mkdir(exist_ok=True)
# nome: (burnArms, manaArms, lookB, lookM, browB, browM)
ESTADOS = {
  "burnfala": ("rest","rest","cam","other","normal","flat"),
  "manafala": ("rest","rest","other","cam","normal","flat"),
  "olha": ("rest","rest","tv","tv","normal","flat"),
  "aponta": ("point_tv","rest","tv","tv","normal","flat"),
}
ANTIGOS = {
  'choque':   ('arms_up', 'rest', 'tv', 'tv', 'up', 'up'),
  'manafala': ('rest', 'finger', 'tv', 'cam', 'normal', 'flat'),
  'quer':     ('point_tv', 'rest', 'tv', 'other', 'up', 'flat'),
  'calma':    ('rest', 'finger', 'other', 'other', 'normal', 'up'),
  'olha':     ('rest', 'rest', 'tv', 'tv', 'normal', 'flat'),
  'genial':   ('arms_up', 'rest', 'cam', 'other', 'up', 'flat'),
  'desconf':  ('shrug', 'chip', 'other', 'cam', 'normal', 'flat'),
}
JS = """([b,m,lb,lm,bb,bm,mb,mm]) => {
  document.querySelectorAll('body > *').forEach(e=>{ if(e.id!=='spr') e.style.display='none'; });
  document.documentElement.style.background='transparent'; document.body.style.background='transparent';
  world.innerHTML=''; shot2.innerHTML='';
  let s=document.getElementById('spr'); if(!s){ s=document.createElementNS('http://www.w3.org/2000/svg','svg'); s.id='spr';
    s.setAttribute('width',1080); s.setAttribute('height',1920); s.setAttribute('viewBox','0 0 1080 1920');
    s.style.cssText='position:fixed;left:0;top:0;z-index:99'; document.body.appendChild(s); }
  let h = defs + `<g filter="url(#rough2)">` + manaHeadBack()+manaLegs()+manaTorso()+manaHead({look:lm,brow:bm,mouth:mm,blink:false,bob:mm==='open'})+manaArms(m,false)
   + `</g><g filter="url(#rough2)">` + burnLegs()+burnTorso()+burnHead({look:lb,brow:bb,mouth:mb,blink:false,bob:mb==='open'})+burnArms(b) + `</g>`;
  s.innerHTML = h.replace(/id="([\w-]+)"/g,'id="spr_$1"').replace(/url\(#([\w-]+)\)/g,'url(#spr_$1)');
}"""
with sync_playwright() as p:
    br = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto((KIT / 'index.html').as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
    for nome, st in ESTADOS.items():
        for mb, mm in itertools.product(('closed', 'mid', 'open'), repeat=2):
            if mb != 'closed' and mm != 'closed': continue
            pg.evaluate(JS, list(st) + [mb, mm]); pg.wait_for_timeout(30)
            pg.screenshot(path=str(OUT / f'{nome}_{mb}_{mm}.png'), omit_background=True)
    br.close()
print('ok', len(list(OUT.glob('*.png'))))
