"""Prepara as cinco figuras (1000×1300, fundo transparente) a partir da arte oficial. Uso: python3 figuras.py <saida/>"""
import numpy as np, cv2, sys, os
from PIL import Image
from corta import masc
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
def poli(pts,w,h,s=4):
    m=np.zeros((h*s,w*s),np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*s).astype(np.int32)],255); return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
def refina(im,m,b):                                 # GrabCut só na faixa do contorno
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*b+1,2*b+1)); c=(m>127).astype(np.uint8); de,di=cv2.erode(c,k),cv2.dilate(c,k)
    g=np.where(de>0,1,np.where(di>0,np.where(c>0,3,2),0)).astype(np.uint8); cv2.grabCut(im,g,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    o=((g==1)|(g==3)).astype(np.uint8)*255; n,l,st,_=cv2.connectedComponentsWithStats(o); 
    if n>1: o=np.where(l==1+st[1:,4].argmax(),255,0).astype(np.uint8)
    return cv2.GaussianBlur(cv2.medianBlur(o,5),(0,0),1.0)
def tela(im,a,larg,cx,topo,n):                      # amplia, dá nitidez e assenta na tela
    ys,xs=np.where(a>30); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; k=larg/(x1-x0); im,a=im[y0:y1,x0:x1],a[y0:y1,x0:x1]
    d=(int((x1-x0)*k),int((y1-y0)*k)); im=cv2.resize(im,d,interpolation=cv2.INTER_LANCZOS4 if k>1 else cv2.INTER_AREA); a=cv2.resize(a,d,interpolation=cv2.INTER_CUBIC if k>1 else cv2.INTER_AREA)
    if k>1.2: im=cv2.addWeighted(im,1.6,cv2.GaussianBlur(im,(0,0),1.6*k/1.5),-.6,0); a=np.clip((a.astype(np.float32)-90)*3.2,0,255).astype(np.uint8); a=cv2.GaussianBlur(a,(0,0),.8)
    T=np.zeros((1300,1000,4),np.uint8); x=int(cx-d[0]/2); xa,xb=max(0,x),min(1000,x+d[0]); yb=min(1300,topo+d[1]); T[topo:yb,xa:xb,:3]=im[:yb-topo,xa-x:xb-x]; T[topo:yb,xa:xb,3]=a[:yb-topo,xa-x:xb-x]
    cv2.imwrite(f'{OUT}/{n}.png',T); print(n,'escala',round(k,2),'fim',yb)
ler=lambda f:cv2.cvtColor(np.asarray(Image.open(f).convert('RGB')),cv2.COLOR_RGB2BGR)
# Naruto · visual da 1.ª série
P=[(163,278),(205,215),(157,137),(238,157),(226,57),(305,92),(337,15),(385,85),(463,28),(455,105),(553,85),(520,165),(607,183),(545,228),(597,300),(548,315),(592,332),(640,375),(655,495),(700,530),(710,605),(692,655),(718,700),(725,765),(750,765),(765,845),(785,870),(100,870),(98,830),(68,790),(62,745),(48,712),(75,670),(105,690),(130,722),(190,697),(172,690),(200,640),(265,592),(335,592),(342,562),(290,555),(238,518),(215,440),(203,370),(208,262)]
im=ler('nv1.webp'); h,w=im.shape[:2]; m=poli([(x*1.01+150,y*1.01+600) for x,y in P],w,h); a=refina(im,m,9); tela(im,a,960,500,60,'naruto')
# Light · cabeçalho da VIZ (arte do anime)
P=[(1175,95),(1230,65),(1310,48),(1385,60),(1450,95),(1495,145),(1520,200),(1522,270),(1505,320),(1475,345),(1440,350),(1420,385),(1385,435),(1345,512),(1300,520),(1340,560),(1352,650),(1400,700),(1425,745),(1428,805),(1448,808),(1465,790),(1480,752),(1530,738),(1580,742),(1660,755),(1690,810),(1705,814),(1722,825),(1722,880),(1712,1028),(1056,1028),(1022,900),(950,850),(950,520),(1000,475),(1055,432),(1065,380),(1108,300),(1105,200),(1130,150)]
im=ler('c/l2.img'); h,w=im.shape[:2]; m=poli([((x*1.01-960)/1.3+1200,y*1.01/1.3) for x,y in P],w,h); a=cv2.GaussianBlur(m,(0,0),1.0); tela(im,a,1000,500,170,'light')
# Senku · visual da 1.ª temporada
im=ler('ds06.jpg'); m=masc(Image.open('ds06.jpg').convert('RGB')); m=np.clip((m-.42)/.3,0,1); a=(m*255).astype(np.uint8); a[1330:]=0; tela(im,a,960,500,10,'senku')
# Goku · visual de The Galactic Patrol
im=ler('c/m4162_22.img')[0:840,330:900].copy(); m=masc(Image.fromarray(im[...,::-1])); c=(m>.5).astype(np.uint8); c[:,:40]=0
n_,l,st,_=cv2.connectedComponentsWithStats(cv2.erode(c,np.ones((5,5)))); L=cv2.dilate((l==1+st[1:,4].argmax()).astype(np.uint8),np.ones((9,9)))
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); pedra=(hsv[...,1]<75)&(hsv[...,2]>55)&(hsv[...,2]<215); yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]]
a=(np.clip((m-.45)/.4,0,1)*255*L).astype(np.uint8); a[pedra&(yy>430)]=0; a=cv2.medianBlur(a,3); a[700:]=0; tela(im,a,1000,500,5,'goku')
# Tanjiro · portal oficial, já recortado
T=np.asarray(Image.open('th1.png').convert('RGBA')); tela(cv2.cvtColor(T[...,:3],cv2.COLOR_RGB2BGR),T[...,3].copy(),1000,500,60,'tanjiro')
W=np.full((1300,5000,3),(190,120,60),np.float32)
for i,n in enumerate('naruto senku light tanjiro goku'.split()):
    f=cv2.imread(f'{OUT}/{n}.png',-1).astype(np.float32); al=f[...,3:]/255; W[:,i*1000:i*1000+1000]=W[:,i*1000:i*1000+1000]*(1-al)+f[...,:3]*al
cv2.imwrite('/tmp/s.png',np.hstack([cv2.resize(W[:,i*1000:i*1000+1000].astype(np.uint8),(660,858),interpolation=cv2.INTER_AREA) for i in (0,1,4)]))
