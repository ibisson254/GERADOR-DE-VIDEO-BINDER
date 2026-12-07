import sys, json, os
sys.path.insert(0,'/tmp/sep'); sys.path.insert(0,'/tmp/arte')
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
        elif t=='Bclose':
            _,k,cx,h,frac=it; b=close(k,frac,cx,H+5,h,cv); al['B']=((b[0]+b[2]*0.47)/W,(b[1]+b[3]*0.45)/H); al['_B']=b
        elif t=='cena':
            _,cx,base,h=it; b=pos(cv,P('CENA'),cx,h,base); al['B']=head(b,'CENA_B'); al['C']=head(b,'CENA_C')
    return cv,al
L,R=560,1430
T={
't01_uma_carta_so':[
 [('chao',),('C','CW1',L,CHAO,1,False),('B','BS',R,CHAO,1,False),('sacola',R+390,CHAO)],
 [('chao',),('C','CM',L,CHAO,1,False),('B','BS',R,CHAO,0.92,False),('sacola',R+390,CHAO)],
 [('chao',),('C','CW3',L-180,CHAO,0.95,False),('macos',L+330,CHAO),('B','BS',R+40,CHAO,1,False),('sacola',R+420,CHAO)],
 [('chao',),('C','CM',L,CHAO,1,False),('B','BB',R,CHAO,0.92,False)],
],
't02_a_mao_que_fala':[
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CM',L-60,CHAO-470,0.95,False),('cartas',[(R-300,CHAO-445,85),(R-120,CHAO-445,95),(L+260,CHAO-445,80)])],
 [('Bclose','BS',W/2,1250,0.42),('cartas',[(640,1640,-25),(690,1625,-8),(740,1635,8)])],
 [('chao',),('C','CW1',L,CHAO,1,False),('B','BS',R,CHAO,0.9,False),('cartas',[(R-215,CHAO-950,-25),(R-170,CHAO-960,-8),(R-125,CHAO-950,8)])],
 [('chao',),('B','BS',L,CHAO,0.92,False),('C','CW2',R,CHAO,1,False)],
],
't03_o_topo_me_odeia':[
 [('chao',),('B','BB',W/2,CHAO,1,False),('cartas',[(300,CHAO-40,70),(560,CHAO-25,-30),(1450,CHAO-50,15),(1700,CHAO-30,-60),(1250,CHAO-20,40)])],
 [('chao',),('mesa',60,980,CHAO-470),('C','CM',L-40,CHAO-470,0.9,False),('B','BB',R+60,CHAO,0.88,False),('cartas',[(1150,CHAO-30,70),(1750,CHAO-40,-30)])],
 [('chao',),('C','CW1',L,CHAO,1,False),('cartas',[(L+330,CHAO-120,10)]),('B','BS',R,CHAO,0.9,False)],
 [('chao',),('C','CM',L,CHAO,1,False),('B','BF',R,CHAO,0.92,False)],
],
't04_quem_ataca_primeiro':[
 [('sil',720,CHAO-560,640),('sil',1280,CHAO-560,640),('B','BS',R+60,CHAO,1,False),('mesa',40,W-40,CHAO-330,40),('C','CM',L-80,CHAO-345,0.85,False),('cartas',[(700,CHAO-345,80),(900,CHAO-345,95),(1150,CHAO-345,85)])],
 [('C','CM',W/2,CHAO+200,2.4,False)],
 [('chao',),('B','BS',L,CHAO,0.9,False),('C','CW1',R,CHAO,1,True)],
 [('sil',720,CHAO-560,640),('sil',1280,CHAO-560,640),('B','BS',L-60,CHAO,1,False),('mesa',40,W-40,CHAO-330,40),('C','CM',R+80,CHAO-345,0.85,False),('macos',W/2,CHAO-340,3)],
],
't05_a_tese':[
 [('chao',),('C','CM',L,CHAO,1,False),('B','BF',R,CHAO,1,False)],
 [('chao',),('C','CW1',L,CHAO,1,False),('B','BS',R,CHAO,0.9,False)],
 [('chao',),('C','CM',L,CHAO,1,False),('B','BS',R,CHAO,0.9,False)],
 [('chao',),('cena',W/2,CHAO,1000)],
],
}
SRC='/tmp/final'; OUT='/tmp/final_sep'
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
