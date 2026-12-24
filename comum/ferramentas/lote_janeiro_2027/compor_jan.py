import sys, json, os
sys.path.insert(0,'/home/user/tir'); sys.path.insert(0,'/tmp/arte')
src=open('/tmp/arte/compor.py').read().split("L,R=540,1470")[0].split("cache={}")[1]
from lib import *
from PIL import ImageDraw
S=2; W,H=1000*S,1182*S; CHAO=H-70
exec(src.split("def pos(")[0])  # nothing
exec("def pos("+src.split("def pos(")[1].split("def cab(")[0])
from pecas import peca
CACHE={}
def P(k):
    if k not in CACHE:
        p=peca(k); p=p.resize((p.width*5,p.height*5),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,60,2)); CACHE[k]=p
    return CACHE[k]
CAB={'BS':(0.45,0.14),'BF':(0.40,0.16),'BB':(0.5,0.15),'CM':(0.5,0.55),'CW1':(0.85,0.55),'CW2':(0.9,0.55),'CW3':(0.5,0.5),'CENA_B':(0.47,0.18),'CENA_C':(0.78,0.65)}
HB=1180; HC=520
def cabeca(k):
    pass
def head(b,k,esp=False):
    x,y,w,h=b; fx,fy=CAB[k]; fx=1-fx if esp else fx; return ((x+w*fx)/W,(y+h*fy)/H)
def close(k,frac,cx,base,h,cv,esp=False):
    im=P(k); im=im.crop((0,0,im.width,int(im.height*frac)))
    return pos(cv,im,cx,h,base,esp)
def painel(spec):
    cv=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cv); al={}
    for it in spec:
        t=it[0]
        if t=='mesa': mesa(d,*it[1:])
        elif t=='chao': chao(d)
        elif t=='sacola': sacola(d,*it[1:])
        elif t=='macos': macos(d,*it[1:])
        elif t=='sil': silhueta(d,*it[1:])
        elif t=='cartas':
            for (x,y,a) in it[1]: carta(d,x,y,ang=a)
        elif t in('B','C'):
            _,k,cx,base,esc,esp=it; esc=min(esc,0.8) if t=='B' else esc; h=(HB if t=='B' else HC)*esc
            b=pos(cv,P(k),cx,h,base,esp); al[t]=head(b,k,esp); al['_'+t]=b
        elif t=='cartasB':
            x,y,w,h=al['_B']
            for (fx,fy,a) in [(0.10,0.52,-12),(0.16,0.51,4)]: carta(d,x+w*fx,y+h*fy,w=80,h=112,ang=a)
        elif t=='Bclose':
            _,k,cx,h,frac=it; b=close(k,frac,cx,H+5,h,cv); al['B']=((b[0]+b[2]*0.47)/W,(b[1]+b[3]*0.45)/H); al['_B']=b
        elif t=='cena':
            _,cx,base,h=it; b=pos(cv,P('CENA'),cx,h,base); al['B']=head(b,'CENA_B'); al['C']=head(b,'CENA_C')
    return cv,al
L,R=560,1430
T={
't11_carta_emprestada':[
 [('Bclose','BS',W/2,1250,0.42),('cartas',[(1330,2060,-25),(1400,2040,-8),(1470,2055,8)])],
 [('chao',),('C','CM',L,CHAO,1,False),('B','BS',R,CHAO,1,False),('cartasB',)],
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CW1',L-60,CHAO-426,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-300,CHAO-445,95),(L+260,CHAO-445,85)])],
 [('C','CM',W/2,CHAO+200,2.4,False)],
],
't12_o_plano_do_deck':[
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CM',L-60,CHAO-426,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-300,CHAO-445,95),(L+260,CHAO-445,85),(R+180,CHAO-445,85)])],
 [('chao',),('C','CW1',L,CHAO,1,False),('B','BS',R,CHAO,1,False),('cartasB',)],
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CM',L-60,CHAO-426,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-330,CHAO-452,95),(R-240,CHAO-445,85),(R+110,CHAO-445,85),(R+200,CHAO-450,95),(R+290,CHAO-445,80),(L+230,CHAO-445,85)])],
 [('Bclose','BS',W/2,1250,0.42),('cartas',[(700+60*i,2060-int(26*(1-((i-5)/5)**2)),(i-5)*6) for i in range(11)])],
],
}
SRC='src'; OUT='arte'
for tira,qs in T.items():
    dst=f'{OUT}/{tira}'; os.makedirs(dst,exist_ok=True)
    r=json.load(open(f'{SRC}/{tira}/roteiro.json'))
    for n,spec in enumerate(qs,1):
        cv,al=painel(spec); cv.save(f'{dst}/q{n}.png')
        q=r['quadros'][n-1]
        if len(q['baloes'])>1 or sum(len(b['texto'].split()) for b in q['baloes'])>8: q['corpo']=64
        for b in r['quadros'][n-1]['baloes']:
            if b['quem'] in al: b['alvo']=[round(al[b['quem']][0],3),round(al[b['quem']][1],3)]
    json.dump(r,open(f'{dst}/roteiro.json','w'),ensure_ascii=False,indent=1); print('ok',tira)
