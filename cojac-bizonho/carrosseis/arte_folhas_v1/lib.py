import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
D='/mnt/project-files/quadrinhos/folhas/gemini_2026-12-06/'
INK=(28,24,22); FILL=(251,247,238)
COJ=[(49,42,341,289),(349,36,616,290),(630,38,899,290),(898,33,1195,291),(53,323,344,580),(356,337,625,578),(618,319,890,581),(908,329,1174,580),(29,645,342,867),(352,619,619,857),(633,630,900,858),(912,626,1174,861)]
BXE=[0,320,590,880,1200]; BYE=[0,345,600,896]
DUP=[(33,8,528,483),(531,34,981,413),(990,89,1367,744),(597,440,924,749)]
def disk(r):
    y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
def selecionar(g,cell,grow=3,cortar=False):
    if cortar:
        g=g.copy(); x0,y0,x1,y1=cell; m=np.ones_like(g,bool); m[y0:y1,x0:x1]=False; g[m]=255
    ink=g<150; lab,n=nd.label(nd.binary_dilation(ink,iterations=grow))
    x0,y0,x1,y1=cell; keep=np.zeros(n+1,bool)
    cm=nd.center_of_mass(np.ones_like(lab),lab,range(1,n+1)); ar=nd.sum(np.ones_like(lab),lab,range(1,n+1))
    for i,(c,a) in enumerate(zip(cm,ar),1):
        if a>60 and x0<=c[1]<x1 and y0<=c[0]<y1: keep[i]=True
    if cortar:
        ids=np.where(keep)[0]; big=ids[np.argmax(ar[ids-1])]; sl=nd.find_objects(lab)
        by,bx=sl[big-1]
        for i in ids:
            y,x=sl[i-1]
            if y.stop<by.start or y.start>by.stop or x.stop<bx.start or x.start>bx.stop: keep[i]=False
    sel=keep[lab]; ys,xs=np.where(sel)
    return sel,(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
def recorte(sheet,cell,f=5,engrossar=0,rosto=False,grow=3,fecho=3,apagar=(),cortar=False):
    g=np.asarray(Image.open(D+sheet).convert('L')).astype(float)
    sel,(x0,y0,x1,y1)=selecionar(g,cell,grow,cortar)
    p=6; x0,y0=max(x0-p,0),max(y0-p,0); x1,y1=min(x1+p,g.shape[1]),min(y1+p,g.shape[0])
    c=g[y0:y1,x0:x1].copy(); c[~sel[y0:y1,x0:x1]]=245
    for ax0,ay0,ax1,ay1 in apagar: c[max(ay0-y0,0):max(ay1-y0,0),max(ax0-x0,0):max(ax1-x0,0)]=245
    im=Image.fromarray(c.astype(np.uint8)).resize(((x1-x0)*f,(y1-y0)*f),Image.BICUBIC).filter(ImageFilter.GaussianBlur(f*0.35))
    G=np.asarray(im).astype(float); ink=G<135
    if engrossar: ink=nd.binary_dilation(ink,structure=disk(engrossar))
    if rosto: ink=clarear_rosto(ink,f)
    k=f*fecho; sil=nd.binary_erosion(nd.binary_fill_holes(nd.binary_dilation(ink,iterations=k)),iterations=k)|ink
    out=np.zeros(ink.shape+(4,),np.uint8); out[...]=FILL+(255,); out[ink]=INK+(255,); out[~sil,3]=0
    a=Image.fromarray(out,'RGBA'); return a
def clarear_rosto(ink,f):
    r=int(f*4.5); core=nd.binary_erosion(ink,structure=disk(r))
    lab,n=nd.label(core)
    if n==0: return ink
    ar=nd.sum(core,lab,range(1,n+1)); i=int(np.argmax(ar))+1
    F=nd.binary_fill_holes(nd.binary_dilation(lab==i,structure=disk(r+1)))
    F=nd.binary_erosion(F,structure=disk(max(1,f//2)))
    hole=F&~ink                     # traços claros dentro do rosto (olhos, boca, sobrancelhas)
    lab2,n2=nd.label(hole); feat=np.zeros_like(ink)
    for j,sl in enumerate(nd.find_objects(lab2),1):
        m=lab2[sl]==j
        if m.sum()<f*f*2: continue
        filled=nd.binary_fill_holes(m)
        edge=filled&~nd.binary_erosion(filled,structure=disk(max(2,int(f*1.0))))
        pup=filled&~m               # pupilas (preto dentro do branco)
        if m.sum()< f*f*40 and (pup.sum()<m.sum()*0.15): # traço fino (pálpebra, boca, sobrancelha): vira linha cheia
            feat[sl]|=filled
        else:
            feat[sl]|=edge|pup
    contorno=F&~nd.binary_erosion(F,structure=disk(int(f*1.6)))
    new=ink.copy(); new[F]=False; new|=feat|contorno
    return new
def bcell(r,c):
    ye=[0,333,600,896] if c==3 else ([0,345,562,896] if c==2 else BYE)
    return (BXE[c],ye[r],BXE[c+1],ye[r+1])
