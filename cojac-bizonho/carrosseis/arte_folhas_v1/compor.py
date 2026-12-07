import json, os, sys, shutil
from lib import *
from PIL import ImageDraw
S=2; W,H=1000*S,1182*S; CHAO=H-70
HB=1170; HC=840          # altura total do Bizonho (com orelhas) e do Cojac deitado
cache={}
def C(i):
    k=('C',i)
    if k not in cache: cache[k]=recorte('cojac_REFERENCIA_FIXA.jpg',COJ[i],f=5,rosto=False,grow=8)
    return cache[k]
def B(r,c):
    k=('B',r,c)
    if k not in cache: cache[k]=recorte('bizonho_expressoes_v1.jpg',bcell(r,c),f=5,engrossar=2 if (r,c)==(2,2) else 4,cortar=True)
    return cache[k]
def pos(canvas,im,cx,h,base=CHAO,espelho=False):
    k=h/im.height; im=im.resize((int(im.width*k),int(h)),Image.LANCZOS)
    if espelho: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    x=int(cx-im.width/2); y=int(base-h); canvas.alpha_composite(im,(max(x,-im.width//3),y)); return (x,y,im.width,int(h))
def carta(d,x,y,w=70,h=98,ang=0):
    import math
    pts=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]
    a=math.radians(ang); R=[(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pts]
    d.polygon(R,fill=FILL+(255,),outline=INK+(255,),width=7)
    pi=[(px*0.72,py*0.78) for px,py in pts]; Ri=[(x+px*math.cos(a)-py*math.sin(a),y+px*math.sin(a)+py*math.cos(a)) for px,py in pi]
    d.line(Ri+[Ri[0]],fill=INK+(255,),width=3)
def mesa(d,x0,x1,y,esp=34):
    d.rectangle((x0,y,x1,y+esp),fill=FILL+(255,),outline=INK+(255,),width=9)
    for lx in (x0+60,x1-90): d.rectangle((lx,y+esp,lx+30,CHAO+40),fill=FILL+(255,),outline=INK+(255,),width=8)
def sacola(d,cx,base,w=330,h=360):
    d.polygon([(cx-w/2,base-h),(cx+w/2,base-h),(cx+w/2+25,base),(cx-w/2-25,base)],fill=FILL+(255,),outline=INK+(255,),width=10)
    d.arc((cx-90,base-h-120,cx+90,base-h+60),180,360,fill=INK+(255,),width=10)
    for i in range(5): carta(d,cx-120+i*60,base-h-10-(i%2)*30,ang=-12+i*6)
def macos(d,cx,base,n=6):
    for i in range(n):
        x=cx-180+(i%3)*150; y=base-60-(i//3)*120
        d.rounded_rectangle((x-55,y-50,x+55,y+50),12,fill=FILL+(255,),outline=INK+(255,),width=8)
        d.line((x-55,y-20,x+55,y-20),fill=INK+(255,),width=5)
def silhueta(d,cx,base,h=700):
    sh=(70,62,58,255)
    d.ellipse((cx-110,base-h,cx+110,base-h+220),fill=sh); d.rounded_rectangle((cx-220,base-h+190,cx+220,base),90,fill=sh)
def chao(d,x0=60,x1=W-60):
    d.line((x0,CHAO+6,x1,CHAO+6),fill=INK+(255,),width=8)
def cab(b,lado):   # alvo do balão: cabeça
    x,y,w,h=b
    if lado=='Cd': return ((x+w*0.70)/W,(y+h*0.42)/H)   # Cojac espelhado (cabeça à direita)
    if lado=='Ce': return ((x+w*0.30)/W,(y+h*0.42)/H)
    return ((x+w*0.5)/W,(y+h*0.30)/H)
def painel(spec):
    cv=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cv); al={}
    for item in spec:
        t=item[0]
        if t=='mesa': mesa(d,*item[1:])
        elif t=='chao': chao(d)
        elif t=='sacola': sacola(d,*item[1:])
        elif t=='macos': macos(d,*item[1:])
        elif t=='sil': silhueta(d,*item[1:])
        elif t=='cartas':
            for (x,y,a) in item[1]: carta(d,x,y,ang=a)
        elif t=='cartasB':
            x,y,w,h=al['_b']
            for (fx,fy,a) in item[1]: carta(d,x+w*fx,y+h*fy,w=95,h=133,ang=a)
        elif t=='C':
            _,i,cx,base,esc,esp=item; b=pos(cv,C(i),cx,HC*esc,base,esp); al['C']=cab(b,'Cd' if esp else 'Ce')
        elif t=='B':
            _,rc,cx,base,esc=item; b=pos(cv,B(*rc),cx,HB*esc,base); al['B']=cab(b,'B'); al['_b']=b
        elif t=='Bc':   # Bizonho deitado/escala por largura
            _,rc,cx,base,larg=item; im=B(*rc); h=larg*im.height/im.width; b=pos(cv,im,cx,h,base); al['B']=((b[0]+b[2]*0.25)/W,(b[1]+b[3]*0.3)/H)
        elif t=='dupla':
            _,cx,base,h=item
            im=recorte('dupla_v1.jpg',DUP[1],f=5,engrossar=2,rosto=False,grow=8,fecho=1,apagar=[(531,34,981,150),(531,150,600,300),(760,150,981,215)])
            b=pos(cv,im,cx,h,base); x,y,w,hh=b; al['B']=((x+w*0.38)/W,(y+hh*0.45)/H); al['C']=((x+w*0.80)/W,(y+hh*0.62)/H)
    return cv,al
L,R=540,1470
T={
't01_uma_carta_so':[
  [('chao',),('C',0,L,CHAO,1,True),('B',(0,0),R,CHAO,1),('sacola',R+380,CHAO)],
  [('chao',),('C',2,L,CHAO,1,True),('B',(0,1),R,CHAO,0.86),('sacola',R+380,CHAO)],
  [('chao',),('C',1,L-120,CHAO,0.95,True),('macos',R-560,CHAO),('B',(2,0),R+80,CHAO,1),('sacola',R+420,CHAO)],
  [('chao',),('C',3,L,CHAO,1,True),('B',(2,1),R,CHAO,0.86)],
],
't02_a_mao_que_fala':[
  [('dupla',W/2,CHAO,1500)],
  [('chao',),('B',(0,3),W/2,CHAO,1.15),('cartasB',[(0.10,0.30,-25),(0.17,0.29,-8),(0.24,0.30,8)])],
  [('chao',),('C',2,L,CHAO,1,True),('B',(0,3),R,CHAO,0.86),('cartasB',[(0.10,0.30,-25),(0.17,0.29,-8),(0.24,0.30,8)])],
  [('chao',),('B',(2,0),L,CHAO,1),('C',9,R,CHAO,1,False)],
],
't03_o_topo_me_odeia':[
  [('chao',),('Bc',(1,2),W/2,CHAO,1500),('cartas',[(300,CHAO-40,70),(560,CHAO-25,-30),(1450,CHAO-50,15),(1700,CHAO-30,-60),(1250,CHAO-20,40)])],
  [('chao',),('mesa',60,980,CHAO-470),('C',8,L-60,CHAO-470,0.85,True),('Bc',(1,2),R+20,CHAO,1050),('cartas',[(1150,CHAO-30,70),(1750,CHAO-40,-30)])],
  [('chao',),('C',5,L,CHAO,1,True),('cartas',[(L+330,CHAO-120,10)]),('B',(0,1),R,CHAO,0.86)],
  [('chao',),('C',11,L,CHAO,1,True),('B',(0,2),R,CHAO,1)],
],
't04_quem_ataca_primeiro':[
  [('sil',700,CHAO-560,640),('sil',1300,CHAO-560,640),('C',0,L-60,CHAO-300,0.9,True),('B',(2,3),R+60,CHAO,1),('mesa',40,W-40,CHAO-330,40),('cartas',[(600,CHAO-345,80),(800,CHAO-345,95),(1200,CHAO-345,85),(1400,CHAO-345,92)])],
  [('C',1,W/2,CHAO+260,2.0,True)],
  [('chao',),('B',(0,2),L,CHAO,1),('C',7,R,CHAO,1,False)],
  [('sil',700,CHAO-560,640),('sil',1300,CHAO-560,640),('B',(1,0),L-60,CHAO,1),('C',4,R+60,CHAO-300,0.9,False),('mesa',40,W-40,CHAO-330,40),('macos',W/2,CHAO-340,3)],
],
't05_a_tese':[
  [('chao',),('C',0,L,CHAO,1,True),('B',(2,2),R+40,CHAO,0.9)],
  [('chao',),('C',2,L,CHAO,1,True),('B',(2,0),R,CHAO,0.86)],
  [('chao',),('C',5,L,CHAO,1,True),('B',(0,2),R,CHAO,0.9)],
  [('chao',),('C',6,L,CHAO,1,True),('B',(0,0),R,CHAO,1)],
],
}
SRC='/tmp/repo/quadrinhos/carrosseis'; OUT='/tmp/final'
for tira,qs in T.items():
    if len(sys.argv)>1 and sys.argv[1] not in tira: continue
    dst=f'{OUT}/{tira}'; os.makedirs(dst,exist_ok=True)
    r=json.load(open(f'{SRC}/{tira}/roteiro.json'))
    for n,spec in enumerate(qs,1):
        cv,al=painel(spec); cv.save(f'{dst}/q{n}.png')
        al.pop('_b',None)
        for b in r['quadros'][n-1]['baloes']:
            if b['quem'] in al: b['alvo']=[round(al[b['quem']][0],3),round(al[b['quem']][1],3)]
    json.dump(r,open(f'{dst}/roteiro.json','w'),ensure_ascii=False,indent=1)
    print('ok',tira)
