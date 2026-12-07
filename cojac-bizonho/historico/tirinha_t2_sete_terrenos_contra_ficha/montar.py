"""Monta a tirinha T2 «Sete terrenos» (Contra & Ficha, PROPOSTA) a partir das folhas de expressões tratadas em nanquim.
Uso: python3 -I montar.py <pasta_folhas> <pasta_saida> <pb|cor> <PatrickHand.ttf>
Zero créditos: recorta poses das folhas, aplica escala fixa por personagem e desenha balões e letras.
"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
rng=np.random.default_rng(11)
FOLHAS=sys.argv[1]; OUT=sys.argv[2]; MODE=sys.argv[3]  # pb | cor
FONT=sys.argv[4] if len(sys.argv)>4 else 'PatrickHand.ttf'  # Patrick Hand, licença OFL (Google Fonts)
INK=(26,26,26); PAPER=(0xF4,0xEF,0xE3)
S=2; W,H=1080*S,1350*S

def cell(sheet, idx, cols=4, rows=3):
    im=Image.open(f'{FOLHAS}/{sheet}_nanquim_{MODE}.png').convert('RGB')
    w,h=im.size; cw,ch=w/cols,h/rows
    r,c=divmod(idx,cols)
    box=im.crop((int(c*cw),int(r*ch),int((c+1)*cw),int((r+1)*ch)))
    a=np.asarray(box).astype(int)
    diff=(np.abs(a-np.array(PAPER)).sum(-1)>40).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(cv2.dilate(diff,np.ones((25,25),np.uint8)))
    big=1+np.argmax(st[1:,cv2.CC_STAT_AREA])
    keep=(lab==big)&(diff>0)
    ys,xs=np.where(keep)
    a2=a.copy(); a2[(diff>0)&(lab!=big)]=PAPER
    box=Image.fromarray(a2.astype(np.uint8))
    pad=6
    return box.crop((max(0,xs.min()-pad),max(0,ys.min()-pad),min(box.width,xs.max()+pad),min(box.height,ys.max()+pad)))

def darken_paste(canvas, img, x, y, k):
    img=img.resize((int(img.width*k),int(img.height*k)),Image.LANCZOS)
    region=canvas.crop((x,y,x+img.width,y+img.height))
    out=Image.fromarray(np.minimum(np.asarray(region),np.asarray(img)))
    canvas.paste(out,(x,y))
    return img.width, img.height

def wobble_line(d, pts, width):
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        d.line([(x0,y0),(x1,y1)],fill=INK,width=width)
def jitter_poly(x0,y0,x1,y1,step=40,amp=2.5):
    pts=[]
    for x in np.arange(x0,x1,step): pts.append((x,y0+rng.normal(0,amp)))
    for y in np.arange(y0,y1,step): pts.append((x1+rng.normal(0,amp),y))
    for x in np.arange(x1,x0,-step): pts.append((x,y1+rng.normal(0,amp)))
    for y in np.arange(y1,y0,-step): pts.append((x0+rng.normal(0,amp),y))
    pts.append(pts[0]); return pts

def wrap(text,font,maxw,d):
    words=text.split(); lines=[]; cur=''
    for w_ in words:
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w_
    lines.append(cur); return lines

def balloon(d, text, cx, top, tail_to, maxw=380*S, size=34*S):
    font=ImageFont.truetype(FONT,size)
    lines=wrap(text,font,maxw,d)
    lh=int(size*1.08)
    tw=max(d.textlength(l,font=font) for l in lines); th=lh*len(lines)
    bw,bh=tw*1.22+40*S,th*1.3+34*S
    x0,y0=cx-bw/2,top; x1,y1=x0+bw,y0+bh
    # tail
    bx=min(max(tail_to[0],x0+bw*0.25),x1-bw*0.25)
    tail=[(bx-14*S,y1-6*S),(tail_to[0],tail_to[1]),(bx+14*S,y1-6*S)]
    d.polygon(tail,fill=(255,255,255) if MODE=='cor' else (252,250,244),outline=INK)
    d.line([tail[0],tail[1],tail[2]],fill=INK,width=3*S)
    d.ellipse((x0,y0,x1,y1),fill=(252,250,244),outline=INK,width=3*S)
    d.polygon([(bx-12*S,y1-10*S),(bx+12*S,y1-10*S),(bx,y1+2*S)],fill=(252,250,244))
    for i,l in enumerate(lines):
        lw=d.textlength(l,font=font)
        d.text((cx-lw/2,y0+(bh-th)/2+i*lh-4*S),l,font=font,fill=INK)
    return y1

def cards(d, x, y, n=7):
    for i in range(n):
        cx=x+i*15*S; cy=y+rng.normal(0,2)
        d.rounded_rectangle((cx,cy,cx+40*S,cy+56*S),radius=5*S,fill=(250,247,238),outline=INK,width=3*S)
        d.rectangle((cx+7*S,cy+8*S,cx+33*S,cy+30*S),outline=INK,width=2*S)
        # simple mountain glyph = land
        d.line([(cx+10*S,cy+27*S),(cx+18*S,cy+15*S),(cx+23*S,cy+22*S),(cx+26*S,cy+18*S),(cx+31*S,cy+27*S)],fill=INK,width=2*S)

M=40*S; G=26*S; TOP=110*S; BOTTOM=70*S
pw=(W-2*M-G)//2; ph=(H-TOP-BOTTOM-G)//2
canvas=Image.new('RGB',(W,H),PAPER)
d=ImageDraw.Draw(canvas)
tf=ImageFont.truetype(FONT,58*S)
title='Contra & Ficha'
d.text(((W-d.textlength(title,font=tf))/2,28*S),title,font=tf,fill=INK)
sf=ImageFont.truetype(FONT,24*S)
sig='@binder_vision · Magic: The Gathering © Wizards of the Coast · conteúdo de fã não oficial'
d.text(((W-d.textlength(sig,font=sf))/2,H-50*S),sig,font=sf,fill=INK)

panels=[(M,TOP),(M+pw+G,TOP),(M,TOP+ph+G),(M+pw+G,TOP+ph+G)]
# (sphinx idx, rabbit idx)
cast=[(0,9),(2,4),(3,11),(11,3)]
KS=ph*0.40/cell('esfinge_expressoes',0).height
KR=ph*0.56/cell('coelho_expressoes',4).height
for i,((px,py),(si,ri)) in enumerate(zip(panels,cast)):
    floor=py+ph-60*S
    sph=cell('esfinge_expressoes',si); rab=cell('coelho_expressoes',ri)
    ks=KS; kr=KR
    sw,sh=int(sph.width*ks),int(sph.height*ks)
    darken_paste(canvas,sph,px+18*S,floor-sh,ks)
    rw_,rh=int(rab.width*kr),int(rab.height*kr)
    darken_paste(canvas,rab,px+pw-rw_-24*S,floor-rh,kr)
    # table line
    wobble_line(d,[(px+10*S+j*60*S,floor+6*S+rng.normal(0,1.5)) for j in range(int(pw/(60*S))+1)],4*S)
    for k in range(4): d.line([(px+pw*0.42+k*14*S,floor+16*S),(px+pw*0.42+k*14*S+30*S,floor+16*S)],fill=INK,width=2*S)
    panel_sph=(px+18*S,floor-sh,sw); panel_rab=(px+pw-rw_-24*S,floor-rh,rw_)
    if i==0:
        cards(d,panel_sph[0]+panel_sph[2]+4*S,floor-50*S,n=7)
        balloon(d,'Sete terrenos. Seguidos.',px+pw*0.55,py+24*S,(panel_rab[0]+panel_rab[2]*0.45,panel_rab[1]+40*S))
    if i==1:
        y=balloon(d,'Não é desculpa. É azar. Puro azar.',px+pw*0.60,py+22*S,(panel_rab[0]+panel_rab[2]*0.5,panel_rab[1]+30*S),maxw=300*S)
        balloon(d,'Hm.',px+pw*0.22,y+18*S,(panel_sph[0]+panel_sph[2]*0.45,panel_sph[1]+10*S))
    if i==2:
        balloon(d,'Semana passada, quando eu perdi, você disse que azar não existe.',px+pw*0.46,py+22*S,(panel_sph[0]+panel_sph[2]*0.5,panel_sph[1]+10*S),maxw=360*S,size=31*S)
    # panel border (hand-ish)
    wobble_line(d,jitter_poly(px,py,px+pw,py+ph),5*S)
canvas=canvas.resize((1080,1350),Image.LANCZOS)
canvas.save(f'{OUT}/contra_ficha_tirinha_sete_terrenos_{MODE}.png')
print('ok',MODE)
