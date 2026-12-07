"""Carrossel Contra & Ficha v2 (PROPOSTA): tira de 4 quadros -> 5 slides 4:5.
Slides 1-4 = um quadro cada, ampliado; slide 5 = a tira inteira (2x2).
Uso: python3 -I tira.py <pasta_folhas> <pasta_saida> <pb|cor> <fonte.ttf> <roteiro: c01|c02>
Zero créditos: recorta poses das folhas nanquim; fundo de cor plana por quadro."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FOLHAS,OUT,MODE,FONT,ROT=sys.argv[1:6]
INK=(26,26,26); PAPER=(0xF4,0xEF,0xE3); BAL=(250,246,234)
COR={'amarelo':(242,212,121),'laranja':(239,169,74),'verde':(197,204,134),'azul':(168,198,214),'rosa':(233,183,168)}
S=2; W,H=1080*S,1350*S; M=34*S  # margem de papel
rng=np.random.default_rng(7)

def cell(sheet, idx, cols=4, rows=3):
    im=Image.open(f'{FOLHAS}/{sheet}_nanquim_{MODE}.png').convert('RGB')
    w,h=im.size; cw,ch=w/cols,h/rows; r,c=divmod(idx,cols)
    a=np.asarray(im.crop((int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)))).astype(int)
    diff=(np.abs(a-np.array(PAPER)).sum(-1)>40).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(diff,np.ones((25,25),np.uint8)))
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); keep=((lab==big)&(diff>0)).astype(np.uint8)
    sil=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    ff=np.pad(sil,1).copy(); m=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8)
    cv2.floodFill(ff,m,(0,0),2); sil=(ff[1:-1,1:-1]!=2).astype(np.uint8)
    ys,xs=np.where(sil>0); p=4
    y0,y1,x0,x1=max(0,ys.min()-p),ys.max()+p,max(0,xs.min()-p),xs.max()+p
    rgb=Image.fromarray(a[y0:y1,x0:x1].astype(np.uint8)); alpha=Image.fromarray(sil[y0:y1,x0:x1]*255)
    rgb.putalpha(alpha); return rgb

def put(cv,img,xc,base,hgt,flip=False):
    if flip: img=img.transpose(Image.FLIP_LEFT_RIGHT)
    k=hgt/img.height; img=img.resize((int(img.width*k),int(hgt)),Image.LANCZOS)
    x=int(xc-img.width/2); y=int(base-img.height); cv.paste(img,(x,y),img)
    return (x,y,img.width,img.height)

def wrap(t,font,maxw,d):
    if '|' in t: return [x.strip() for x in t.split('|')]
    base=_wrap(t,font,maxw,d); n=len(base); w=maxw
    while w>100 and len(_wrap(t,font,w-10,d))==n: w-=10
    return _wrap(t,font,w,d)
def _wrap(t,font,maxw,d):
    out=[];cur=''
    for w_ in t.split():
        s=(cur+' '+w_).strip()
        if d.textlength(s,font=font)<=maxw: cur=s
        else: out.append(cur); cur=w_
    out.append(cur); return out

def texto(d,t,cx,top,maxw,size):
    font=ImageFont.truetype(FONT,size); lines=wrap(t.upper(),font,maxw,d); lh=int(size*1.05)
    tw=max(d.textlength(l,font=font) for l in lines)
    for i,l in enumerate(lines):
        d.text((cx-d.textlength(l,font=font)/2,top+i*lh),l,font=font,fill=INK,stroke_width=int(1.6*S),stroke_fill=INK)
    return tw,lh*len(lines)

def fala_solta(d,t,cx,top,alvo,maxw,size):
    tw,th=texto(d,t,cx,top,maxw,size); y=top+th+24*S
    d.line([(cx-20*S,y),(cx-4*S,y+70*S)],fill=INK,width=5*S)  # risco de fala, sem balão

def balao(d,t,cx,top,alvo,maxw,size,x0l,x1l):
    font=ImageFont.truetype(FONT,size); lines=wrap(t.upper(),font,maxw,d); lh=int(size*1.05)
    tw=max(d.textlength(l,font=font) for l in lines); th=lh*len(lines)
    bw,bh=min(tw*1.22+70*S,x1l-x0l),th*1.3+60*S
    x0=max(min(max(cx-bw/2,x0l),x1l-bw),x0l); y0=top; x1,y1=x0+bw,y0+bh
    bx=min(max(alvo[0],x0+bw*0.3),x1-bw*0.3)
    tip=(alvo[0]*0.5+bx*0.5, min(alvo[1], y1+110*S))
    tri=[(bx-22*S,y1-14*S),tip,(bx+22*S,y1-14*S)]
    d.polygon(tri,fill=BAL); d.line(tri,fill=INK,width=5*S)
    d.ellipse((x0,y0,x1,y1),fill=BAL,outline=INK,width=5*S)
    d.polygon([(bx-19*S,y1-20*S),(bx+19*S,y1-20*S),(bx,y1+1*S)],fill=BAL)
    for i,l in enumerate(lines):
        d.text(((x0+x1)/2-d.textlength(l,font=font)/2,y0+(bh-th)/2+i*lh-4*S),l,font=font,fill=INK,stroke_width=int(1.4*S),stroke_fill=INK)
    return y1

def sombra(d,xc,base,w):
    for j in range(7):
        y=base+2*S+j*7*S; ww=w*(0.62-j*0.07)
        d.line([(xc-ww/2+rng.normal(0,4),y),(xc+ww/2+rng.normal(0,4),y)],fill=INK,width=3*S)

def tufo(d,x,y):
    for a in (-30,-12,8,26):
        r=np.radians(a); d.line([(x,y),(x+np.sin(r)*36*S,y-np.cos(r)*46*S)],fill=(70,95,40) if MODE=='cor' else INK,width=5*S)

def textura(img):
    a=np.asarray(img).astype(float); n=rng.normal(0,5,a.shape[:2])[...,None]
    return Image.fromarray(np.clip(a+n,0,255).astype(np.uint8))

ROTEIROS={
 # quadro: cor, [(personagem, idx, x_rel, altura_rel, flip)], [(tipo,quem,fala)]
 'c01':('Exige cérebro',[
   ('amarelo',[('E',11,0.5,0.54,False)],[('solta','E','Eu jogo combo. Exige cérebro.')]),
   ('laranja',[('E',3,0.5,0.54,False)],[('balao','E','Aggro é só virar carta e bater.')]),
   ('verde',[('C',7,0.27,0.56,False),('E',6,0.70,0.40,False)],[('balao','C','Você morreu no turno quatro.'),('balao','E','Oh.')]),
   ('rosa',[('E',8,0.5,0.50,False)],[('balao','E','Pensei tanto no|meu combo que esqueci|de pensar no jogo.')]),
 ]),
 'c02':('É simples',[
   ('azul',[('C',0,0.5,0.62,False)],[('solta','C','Eu jogo aggro. É simples.')]),
   ('amarelo',[('C',2,0.5,0.62,False)],[('balao','C','Viro a carta. Ataco. Pronto.')]),
   ('verde',[('E',5,0.30,0.40,False),('C',1,0.74,0.56,True)],[('balao','E','Três manas abertos. Vai atacar?')]),
   ('laranja',[('C',3,0.5,0.58,False)],[('balao','C','O plano é simples.|A hora de atacar, não.')]),
 ]),
}
titulo,quadros=ROTEIROS[ROT]
FOLHA={'E':'esfinge_expressoes','C':'coelho_expressoes'}

def quadro(qi,cor,figs,falas):
    cv=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(cv)
    bx0,by0,bx1,by1=M,M,W-M,H-M
    d.rectangle((bx0,by0,bx1,by1),fill=COR[cor] if MODE=='cor' else (238,233,220))
    base=by1-120*S; boxes={}
    for who,idx,xr,hr,flip in figs:
        img=cell(FOLHA[who],idx); bw=W-2*M
        b=put(cv,img,bx0+bw*xr,base,(H-2*M)*hr,flip); boxes[who]=b
        sombra(d,b[0]+b[2]/2,base,b[2])
    tufo(d,bx0+110*S,by1-40*S); tufo(d,bx1-150*S,by1-36*S) if qi!=3 else None
    top=by0+80*S; size=(92*S if len(falas[0][2])<34 else 78*S) if len(falas)==1 else 80*S
    for tipo,who,t in falas:
        x,y,w_,h_=boxes[who]; alvo=(x+w_*0.5,y+30*S); cx=alvo[0] if len(falas)>1 else W/2
        maxw=(W-2*M)*((0.62 if len(t)<34 else 0.75) if len(falas)==1 else 0.46)
        if tipo=='solta': fala_solta(d,t,W/2,top,alvo,maxw,size)
        else: top=balao(d,t,cx,top,alvo,maxw,size,bx0+40*S,bx1-40*S)+20*S
    d.rectangle((bx0,by0,bx1,by1),outline=INK,width=9*S)
    return cv

pan=[quadro(i,*q) for i,q in enumerate(quadros)]
for i,p in enumerate(pan,1):
    sl=p.copy(); d=ImageDraw.Draw(sl)
    if i==4:
        f=ImageFont.truetype(FONT,30*S); s='CONTRA & FICHA'; d.text((W-M-40*S-d.textlength(s,font=f),H-M-60*S),s,font=f,fill=INK)
    textura(sl).resize((1080,1350),Image.LANCZOS).save(f'{OUT}/{ROT.upper()}_{i}_{MODE}.png')
# slide 5: tira inteira 2x2
g=12*S; tw_=(W-2*M-g)//2; th_=int(tw_*1.25)
full=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(full)
oy=(H-2*th_-g)//2-20*S
for i,p in enumerate(pan):
    r,c=divmod(i,2); im=p.crop((M,M,W-M,H-M)).resize((tw_,th_),Image.LANCZOS)
    full.paste(im,(M+c*(tw_+g),oy+r*(th_+g)))
f=ImageFont.truetype(FONT,26*S)
s='Contra & Ficha · @binder_vision · Magic: The Gathering © Wizards of the Coast · fã, não oficial'
d.text(((W-d.textlength(s,font=f))/2,oy+2*th_+g+22*S),s,font=f,fill=INK)
textura(full).resize((1080,1350),Image.LANCZOS).save(f'{OUT}/{ROT.upper()}_5_{MODE}.png')
print('ok',ROT,MODE)
