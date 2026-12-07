"""Monta o carrossel C01 «Aggro é só bater?» (Contra & Ficha, PROPOSTA): um quadro por slide 4:5.
Uso: python3 -I carrossel.py <pasta_folhas> <pasta_saida> <pb|cor> <PatrickHand.ttf>
Zero créditos: recorta poses das folhas de expressões tratadas em nanquim, escala fixa por personagem, balões e letras."""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
rng=np.random.default_rng(5)
FOLHAS,OUT,MODE=sys.argv[1],sys.argv[2],sys.argv[3]
FONT=sys.argv[4] if len(sys.argv)>4 else 'PatrickHand.ttf'
INK=(26,26,26); PAPER=(0xF4,0xEF,0xE3); BAL=(252,250,244)
S=2; W,H=1080*S,1350*S

def cell(sheet, idx, cols=4, rows=3):
    im=Image.open(f'{FOLHAS}/{sheet}_nanquim_{MODE}.png').convert('RGB')
    w,h=im.size; cw,ch=w/cols,h/rows; r,c=divmod(idx,cols)
    box=im.crop((int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)))
    a=np.asarray(box).astype(int)
    diff=(np.abs(a-np.array(PAPER)).sum(-1)>40).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(diff,np.ones((25,25),np.uint8)))
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); keep=(lab==big)&(diff>0)
    a2=a.copy(); a2[(diff>0)&(lab!=big)]=PAPER
    ys,xs=np.where(keep); box=Image.fromarray(a2.astype(np.uint8)); p=6
    return box.crop((max(0,xs.min()-p),max(0,ys.min()-p),min(box.width,xs.max()+p),min(box.height,ys.max()+p)))

def paste(canvas,img,x,y,k):
    img=img.resize((int(img.width*k),int(img.height*k)),Image.LANCZOS)
    reg=canvas.crop((x,y,x+img.width,y+img.height))
    canvas.paste(Image.fromarray(np.minimum(np.asarray(reg),np.asarray(img))),(x,y))
    return img.width,img.height

def wrap(t,font,maxw,d):
    out=[];cur=''
    for w_ in t.split():
        s=(cur+' '+w_).strip()
        if d.textlength(s,font=font)<=maxw: cur=s
        else: out.append(cur); cur=w_
    out.append(cur); return out

def balloon(d,text,cx,top,tail,maxw=600*S,size=54*S):
    font=ImageFont.truetype(FONT,size); lines=wrap(text,font,maxw,d); lh=int(size*1.1)
    tw=max(d.textlength(l,font=font) for l in lines); th=lh*len(lines)
    bw,bh=tw*1.2+50*S,th*1.28+40*S
    x0=min(max(cx-bw/2,40*S),W-40*S-bw); y0=top; x1,y1=x0+bw,y0+bh
    bx=min(max(tail[0],x0+bw*0.25),x1-bw*0.25)
    tri=[(bx-18*S,y1-12*S),tail,(bx+18*S,y1-12*S)]
    d.polygon(tri,fill=BAL); d.line(tri,fill=INK,width=4*S)
    d.ellipse((x0,y0,x1,y1),fill=BAL,outline=INK,width=4*S)
    d.polygon([(bx-15*S,y1-16*S),(bx+15*S,y1-16*S),(bx,y1+1*S)],fill=BAL)
    for i,l in enumerate(lines):
        d.text(((x0+x1)/2-d.textlength(l,font=font)/2,y0+(bh-th)/2+i*lh-5*S),l,font=font,fill=INK)
    return y1

def cards(d,x,y,n):
    for i in range(n):
        cx=x+i*64*S; cy=y+rng.normal(0,3)
        d.rounded_rectangle((cx,cy,cx+56*S,cy+78*S),radius=7*S,fill=(250,247,238),outline=INK,width=4*S)
        d.rectangle((cx+9*S,cy+11*S,cx+47*S,cy+42*S),outline=INK,width=3*S)
def fichas(d,x,y,n):
    for i in range(n):
        cx=x+(i%3)*60*S; cy=y-(i//3)*40*S
        d.ellipse((cx,cy,cx+52*S,cy+28*S),fill=(250,247,238),outline=INK,width=3*S)

# (sphinx idx, rabbit idx, [(quem, fala)], props, nota)
SLIDES=[
 (0,10,[('F',None),('C','Aggro é só virar carta e bater.')],None),
 (5,4,[('F','Então joga comigo.'),('C','Eu jogo combo. Exige cérebro.')],None),
 (2,1,[('C','Peça um. Peça dois…'),('F','Você está com sete de vida.')],('cards',3)),
 (1,0,[('F','Ataco com três. Seguro duas. Seu bloqueio não fecha a conta.'),('C','Hm.')],('fichas',5)),
 (9,11,[('F','Era a minha janela.')],('fichas',5)),
 (3,8,[('F','Combo é só jogar paciência sozinho.'),('C','Revanche.')],None),
 (11,3,[('C','Peça três. Terceiro turno. Ganhei.')],('cards',3)),
 (10,11,[('C','Velocidade não é simplicidade.'),('F','E complicado não é habilidade.')],None),
 (0,7,[('F','Regra da casa: quem perdeu embaralha.'),('C','Eu não perdi. A informação estava incompleta.')],None),
]
N=len(SLIDES)
KS=None
for i,(si,ri,falas,prop) in enumerate(SLIDES,1):
    sph=cell('esfinge_expressoes',si); rab=cell('coelho_expressoes',ri)
    if KS is None:
        KS=H*0.37/cell('esfinge_expressoes',0).height; KR=H*0.53/cell('coelho_expressoes',4).height
    cv=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(cv)
    floor=H-150*S
    sw,sh=int(sph.width*KS),int(sph.height*KS); sx=50*S
    paste(cv,sph,sx,floor-sh,KS)
    rw,rh=int(rab.width*KR),int(rab.height*KR); rx=W-rw-60*S
    paste(cv,rab,rx,floor-rh,KR)
    pts=[(40*S+j*70*S,floor+8*S+rng.normal(0,2)) for j in range(int((W-80*S)/(70*S))+2)]
    for a,b in zip(pts,pts[1:]): d.line([a,b],fill=INK,width=5*S)
    if prop:
        k,n=prop
        if k=='cards': cards(d,sx+sw+5*S,floor-82*S,n)
        else: fichas(d,rx-190*S,floor-32*S,n)
    top=150*S
    for quem,fala in falas:
        if not fala: continue
        tail=(sx+sw*0.5,floor-sh+20*S) if quem=='C' else (rx+rw*0.5,floor-rh+30*S)
        cx=W*0.36 if quem=='C' else W*0.62
        top=balloon(d,fala,cx,top,tail)+40*S
    # header, counter, border
    hf=ImageFont.truetype(FONT,40*S); d.text((50*S,40*S),'Contra & Ficha',font=hf,fill=INK)
    cf=ImageFont.truetype(FONT,36*S); t=f'{i}/{N}'; d.text((W-50*S-d.textlength(t,font=cf),44*S),t,font=cf,fill=INK)
    if i==N:
        sf=ImageFont.truetype(FONT,26*S)
        sig='@binder_vision · Magic: The Gathering © Wizards of the Coast · conteúdo de fã não oficial'
        d.text(((W-d.textlength(sig,font=sf))/2,H-70*S),sig,font=sf,fill=INK)
    elif i==1:
        sf=ImageFont.truetype(FONT,36*S); t='deslize'; tx=W-150*S-d.textlength(t,font=sf); d.text((tx,H-88*S),t,font=sf,fill=INK)
        ay=H-66*S; d.line([(W-140*S,ay),(W-70*S,ay)],fill=INK,width=5*S); d.line([(W-92*S,ay-16*S),(W-70*S,ay),(W-92*S,ay+16*S)],fill=INK,width=5*S)
    cv.resize((1080,1350),Image.LANCZOS).save(f'{OUT}/C01_{i:02d}_{MODE}.png')
print('ok',MODE,N)
