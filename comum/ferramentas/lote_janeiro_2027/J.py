"""Lote de janeiro (MB-EP52 a EP61): gera o kit de cada episódio no design v2/v3 a partir de uma ficha curta."""
import sys,json,pathlib,shutil,subprocess,re
sys.path.insert(0,'/home/user/gera'); sys.path.insert(0,'/home/user/asr')
from base import CARTAS
H=pathlib.Path('/home/user'); SRC=H/'x50c/kit'; META=json.load(open(H/'cartas_jan/meta.json'))
WOTC='© Wizards of the Coast. Conteúdo de fã não oficial.'
ART={k:f"{v['name'].split(' // ')[0]} ({v['set_name']}), nº {v['n']}. Arte: {v['artist']}.<br>{WOTC}" for k,v in META.items()}
def cred(*ks): return ART[ks[0]] if len(ks)==1 else ' '.join(f"{META[k]['name'].split(' // ')[0]}: {META[k]['artist']}." for k in ks)+'<br>'+WOTC
POSE=dict(TV=['point_tv','rest','tv','tv','up','flat','tv'],TV2=['point_tv','finger','tv','cam','normal','x','tv'],CB=['shrug','rest','cam','other','up','flat','cuB'],CB2=['arms_up','rest','cam','other','up','flat','cuB'],BIG=['rest','finger','other','cam','normal','x','cartaz'],BIG2=['shrug','finger','cam','other','up','flat','cartaz'],CM=['rest','finger','other','cam','normal','x','cuM'],AB=['rest','finger','other','cam','normal','x','cartaz'],DUO=['shrug','rest','cam','other','up','flat','cartaz'])
s=(SRC/'episode.js').read_text(); BASE=s[s.index('const $ = id') if 'const $ = id' in s else 0:s.index('// 0 · o amigo em grande')]
O=s; pega=lambda a,b:O[O.index(a):O.index(b,O.index(a))]
BASE+=pega('const cartas5 =','const g0 =')+pega('const dado =','const F4 =')+pega('const relogio =','const F6 =')+r"""
const TELA0 = `<div style="${D}background:radial-gradient(ellipse at 50% 45%,#1C3550,#0B1420 75%)"></div>`, VD = '#3DDC97', AM = '#FFD84A', nada = '';
// plano com a carta (ou o objeto) em grande sobre a sala escurecida
const BG = (k, a, b, fn, v = .66) => vis(k, a, b, VEU(v)) + (k === 0 && a === null ? vis(0, null, .02, fn(.4, 0)) : '') + quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? Z(k) : b, (t, j) => fn(k === 0 && a === null ? t + .4 : t, j));
const BC = (k, a, b, img, cor, o = {}) => BG(k, a, b, (t, j) => { const q = t < .3 && !o.calma ? (j % 2 ? 6 : -6) : 0; return `<div style="${D}transform:translate(${q}px,${-q}px)">${grandeC(img, cor, t, j, o)}</div>` + (o.mais ? o.mais(t, j) : ''); });
const TV = (k, a, b, fn, fundo = TELA0) => naTV(k, a === null ? L_[k].start + (k ? .2 : 0) : a, b === null ? Z(k) : b, (t, j) => fundo + fn(t, j));
const surge = (t, c0, c1, h, t0 = 0) => { const u = t - t0; if (u < 0) return ''; const q = cl(u / .22); return `<div style="${D}transform-origin:${c0}px ${c1}px;transform:scale(${(.6 + .4 * ease_(q) + .1 * Math.sin(Math.PI * q)).toFixed(3)})">${h}</div>`; };
const tx = (h, x, y, w, s, cor = '#fff', extra = '') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;text-align:center;font-size:${s}px;line-height:1.05;color:${cor};white-space:nowrap;text-shadow:0 6px 0 rgba(0,0,0,.75);${FT}${extra}">${h}</div>`;
const cxa = (h, x, y, w, a, s, cor = '#fff', bg = 'rgba(58,58,62,.94)') => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${a}px;border-radius:14px;background:${bg};text-align:center;font-size:${s}px;line-height:${a}px;color:${cor};white-space:nowrap;${FT}">${h}</div>`;
const maos = (v, xs = [['f1', 700, 760, 14], ['f2', 370, 900, 190], ['f3', 700, 1060, -14]]) => xs.map(([n, x, y, a], i) => { const u = v - i * .16; if (u < 0) return ''; const d = 460 * (1 - ease_(cl(u / .22))) + 16 * w_(u, .5, i * .3); return `<img src="cards/ceia/${n}.png" style="position:absolute;width:1080px;left:${x - 18}px;top:${y - 111}px;transform-origin:18px 111px;transform:rotate(${a}deg) translateX(${d.toFixed(0)}px)${Math.abs(a) > 90 ? ' scaleY(-1)' : ''}">`; }).join('');
"""
SALA=r"""
// ---------- desenho «sala» (31/12/2026): dupla e TV inteiras em baixo, carta e contas na parede ----------
const AMC = 'rgba(20,24,30,.96)', RX = '150,100,215';
const rec = (img, x, y, w, [cx0, cy0, cw, ch], ms = [], borda = '#fff') => { const e = w / cw; return `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${ch * e}px;overflow:hidden;border-radius:14px;outline:6px solid ${borda}"><img src="cards/${img}.png" style="position:absolute;width:${745 * e}px;left:${-cx0 * e}px;top:${-cy0 * e}px">${ms.map(m => `<div style="position:absolute;left:${(m[0] - cx0) * e}px;top:${(m[1] - cy0) * e}px;width:${m[2] * e}px;height:${m[3] * e}px;border-radius:12px;border:7px solid ${AM};box-shadow:0 0 24px ${AM};box-sizing:border-box"></div>`).join('')}</div>`; };
const pop_ = (v, x, y, h) => v > 0 ? surge(v, x, y, h) : '';
const fimk = k => L_[k + 1] ? L_[k + 1].start : DATA.T_SLAM + .1;
const SALA = (k, a, b, fn) => (k === 0 && a === null ? vis(0, null, .02, fn(0, 0)) : '') + quadros(k, a === null ? (k ? L_[k].start : 0) : a, b === null ? fimk(k) : b, fn);
const CD = (img, t, j, o = {}) => { const { x = 588, y = 322, w = 446, s = 1, r = 1.2 } = o; return `<div style="${D}transform-origin:${x + w / 2}px ${y + w * .7}px;transform:translateY(${(8 * w_(t, 2.2)).toFixed(1)}px) rotate(${(r + .9 * w_(t, 3.1)).toFixed(2)}deg) scale(${(s * (1 + .014 * w_(t, 1))).toFixed(4)})">${aura(x, y, w, j)}${carta(img, x, y, w)}</div>`; };
const bate_ = (u, d = .26, a = .16) => u >= 0 && u < d ? 1 + a * Math.sin(Math.PI * u / d) : 1;
const caixa = (ls, x, y, w, s, lh = 1.12) => `<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;padding:20px 0 24px;border-radius:18px;font-size:${s}px;line-height:${lh};${cx}background:rgba(58,58,62,.95)">${ls.join('<br>')}</div>`;
const FUNDO = `<div style="${D}background:radial-gradient(ellipse 900px 1000px at 50% 44%,rgba(150,100,215,.36) 0,rgba(60,30,110,.24) 60%,rgba(5,10,16,0) 100%)"></div>`;
"""
CAMSALA="const CAMS = { duo: { s: 1, cx: 540, cy: 675, tx: 540, ty: 1230 }, perto: { s: 1.45, cx: 235, cy: 650, tx: 520, ty: 1090 } };"
def pose_sala(p): return {'M':['rest','finger','other','cam','normal','x'],'B':['shrug','rest','cam','other','up','flat'],'B!':['arms_up','rest','cam','other','up','flat'],'BC':['shrug','rest','cam','cam','up','flat'],'MC':['rest','finger','cam','cam','up','flat']}[p.split('/')[0]]+[p.split('/')[1]]
def kit(E,vozes=False):
    n=E['n']; K=H/f'x{n}/kit'
    if not K.exists():
        shutil.copytree(SRC,K,symlinks=True,ignore=shutil.ignore_patterns('frames*','prev_*','qc_*','*.mp4','MB_EP*','capa_ep*','burn*.mp3','mana*.mp3','_*.wav','verso_x','aura'))
        for f in (K/'cards').glob('*.png'):
            if f.name!='verso_oficial.png': f.unlink()
        (K/'cards/src').mkdir(exist_ok=True); (K/'cards/aura').mkdir(exist_ok=True)
        for f in (K/'cards/src').glob('*'): f.unlink()
    ks=tuple(E['cartas']); 
    for k in ks: shutil.copy(H/f'cartas_jan/src/{k}.png',K/'cards/src')
    if ks:
        (K/'cartas_ep.py').write_text(CARTAS%(ks if len(ks)>1 else f"('{ks[0]}',)",'{}')); subprocess.run(['python3','cartas_ep.py'],cwd=K,check=True)
    for c in set(E['cartas'].values()):
        if not (K/f'cards/aura/{c}_089.webp').exists():
            c0=H/f'jan/aura/{c}_089.webp'
            if not c0.exists(): aura(c,ks[0])
            for i in range(90): shutil.copy(H/f'jan/aura/{c}_{i:03d}.webp',K/'cards/aura')
    F=E['falas']
    ep={"schema":2,"versao":f"MB-EP{n} · {E['titulo']} (lote de janeiro, 24/12/2026)","chamada":E['titulo'],"comeca":"M","fala_fecho":not E.get("cta_sala"),"falas":[dict(quem=q,tags=t,legenda=l) for q,t,l,*_ in F],
     "gap":E.get('gap') or [0]+[.03]*(len(F)-2)+[0],"ins":[],"respiro_max":0.14,"tempo":E.get('tempo',{"B":1.14,"M":1.16}),"mix":{"intro_db":0,"fala_db":-14,"pausa_db":-7,"fecho_db":0},"sfx":{"tv":True,"destaque":True,"carta":"flick","raiva":False},"outro":{"scanner":0,"hold":2.75},
     "music":{"file":"musica.mp3","body_start":77.2,"slam_src":126.3,"stop_len":0.9,"snap":False}}
    (K/'episode.json').write_text(json.dumps(ep,ensure_ascii=False,indent=1)); (K/'sons.json').write_text(json.dumps(E['sons'],ensure_ascii=False))
    N=len(F)-(0 if E.get('cta_sala') else 1); cr=E['cred']; J=lambda x:json.dumps(x,ensure_ascii=False)
    js=f"// MB-EP{n} · {E['titulo']}. Lote de janeiro (24/12/2026), no design das v2/v3 de 24/12/2026.\nconst EP = (() => {{\nconst COR = '{next(iter(E['cartas'].values()),'incolor')}', CR = {J(cr[0][2])};\n"+(re.sub(r"const CAMS = .*",lambda m:CAMSALA,BASE).replace("a + (j + 1) * p - .004","Math.min(b, a + (j + 1) * p) - .004")+SALA if E.get("sala") else BASE)+E['js'].strip()+"\n"
    js+=f"""return {{
  id: '{E['pasta']}', bug: 'TV SAL', poster: '{E.get('poster','comandante')}',
  fx: {{ foco: true, tremor: true, poster: true, celular: true, scanner: false, tv_ligada: true }},
  outro: {{ assinatura: 'Escaneie suas cartas e organize sua coleção.' }},
  card: {{ img: '{E.get('tv_img','')}', cred: CR }}, legenda_paginas: 58, legenda_em: {{ {E.get('legenda_em','')} }},
  cartazes: [{', '.join(f'F{k}' for k in range(N))}].map((h, k) => ({{ "de": k, ate: k, html: ({J(E.get('baixa',[k for k,f in enumerate(F[:N]) if f[3].startswith('BIG')]))}.includes(k) ? BAIXA : '') + h }})),
  cams: CAMS,
  pose: [\n{chr(10).join('    '+str(pose_sala(f[3]) if E.get('sala') else POSE[f[3]])+',' for f in F[:N])}\n  ],
  quadroDir: 'kit/v3/conde/', quadro: {J([('neutro' if f[0]=='M' else ['desconfiado','indignado','admirado'][k//2%3]) for k,f in enumerate(F[:N])])},
  inserts: [],
  canais: {J([dict(de=d,ch=c,canal=nm,img=E.get('tv_img',''),cred=cc,meter=None,table=None) for (d,nm,cc),c in zip(cr,[5,8,9,3,2,13,7,4,1])])},
  tv: {{ channel: 'TV SAL', clock: '21:15', meter: null, table: null, plantaoCor: '#D8D2C0', inteira: true, news: {J(E['news'])} }},
}};
}})();
"""
    (K/'episode.js').write_text(js)
    p=(SRC/'process.py').read_text()
    if E.get('cta_sala'):
        for o,n_ in (("T_SLAM = trilha.slam_time(MUSIC, last['start'])","T_SLAM = last['start'] + last['dur'] + 0.25"),("trilha.bed(MUSIC, last['start'], T_SLAM, T_END, SR)","trilha.bed(MUSIC, T_SLAM - 0.1, T_SLAM, T_END, SR)")): assert o in p; p=p.replace(o,n_)
    (K/'process.py').write_text(p)
    (K/'parada.py').write_text('def aplica(s): return s\n' if E.get('cta_sala') else (SRC/'parada.py').read_text()); return K
def aura(c,k):
    sys.path.insert(0,str(SRC/'kit/vitrine')); from aura_carta import AuraCarta; from PIL import Image
    (H/'jan/aura').mkdir(exist_ok=True); a=AuraCarta(str(H/f'cartas_jan/src/{k}.png'),c); a.carta=Image.new('RGBA',a.carta.size,(0,0,0,0))
    for i in range(90): a.camada(i/15,.85).save(H/f'jan/aura/{c}_{i:03d}.webp',quality=82)
def tempos(K,extra=True):
    d=json.loads((K/'data.js').read_text()[11:-1]); s=[.3]
    for l in d['lines'][:-1]: s+=[l['start']+.3] if l['dur']<1.2 else [l['start']+l['dur']*.25,l['start']+l['dur']*.62,l['start']+l['dur']*.93]
    return s,round(d['T_SLAM']+4.39,1)
STILL='''
import sys
from playwright.sync_api import sync_playwright
K,out=sys.argv[1:3]; ts=[float(x) for x in sys.argv[3:]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=.32); g.on('pageerror',lambda e:print('ERRO',e)); g.on('requestfailed',lambda r:print('FALTA',r.url[-60:]))
    g.goto(f'file://{K}/index.html'); g.evaluate('document.fonts.ready'); g.wait_for_function('window.READY()'); g.wait_for_timeout(300)
    for i,t in enumerate(ts): g.evaluate(f'render({t})'); g.wait_for_timeout(60); g.screenshot(path=f'{out}_{i:02d}.jpg',type='jpeg',quality=88)
    b.close()
'''
def ver(n,K,ts=None):
    import glob,os
    (H/'jan/still.py').write_text(STILL)
    for f in glob.glob(f'/tmp/j{n}_*.jpg'): os.remove(f)
    t,tot=tempos(K); ts=ts or t; r=subprocess.run(['python3',H/'jan/still.py',K,f'/tmp/j{n}']+[f'{x:.2f}' for x in ts],capture_output=True,text=True); print(n,'total',tot,' '.join(l for l in r.stdout.split(chr(10)) if 'google_play' not in l and 'lote.js' not in l)[:500],r.stderr[-300:] if r.returncode else '')
    subprocess.run(f'montage /tmp/j{n}_*.jpg -tile 12x -geometry 200x+2+2 /tmp/J{n}.jpg',shell=True)
def previa(E):
    K=kit(E); r=subprocess.run(['python3','previa_sem_voz.py'],cwd=K,capture_output=True,text=True)
    if r.returncode: print(E['n'],r.stderr[-900:]); return
    ver(E['n'],K)
