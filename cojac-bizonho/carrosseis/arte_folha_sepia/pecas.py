from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as nd
im=Image.open('/tmp/sep/sheet.png').convert('RGB'); A=np.asarray(im).astype(float); BG=np.load('/tmp/sep/bg.npy')
P={'BS':((924,25,1035,389),[]),
   'BF':((59,30,218,304),[(142,30,218,140)]),
   'BB':((220,30,314,297),[]),
   'CENA':((644,180,904,429),[(805,212,904,290)]),
   'CM':((41,505,206,639),[]),
   'CW1':((628,472,767,599),[]),
   'CW2':((767,472,901,599),[]),
   'CW3':((915,481,1046,598),[]),
}
def peca(k,thr=50):
    (x0,y0,x1,y1),er=P[k]
    a=A[y0:y1,x0:x1]; bg=BG[y0:y1,x0:x1]
    m=np.sqrt(((a-bg)**2).sum(2))>thr
    for ex0,ey0,ex1,ey1 in er: m[ey0-y0:ey1-y0,ex0-x0:ex1-x0]=False
    m=nd.binary_closing(m,iterations=3); m=nd.binary_fill_holes(m)
    m=nd.binary_opening(m,iterations=2)
    lab,n=nd.label(m); ar=nd.sum(m,lab,range(1,n+1)); m=lab==(np.argmax(ar)+1)
    m=nd.binary_fill_holes(m)
    d=np.sqrt(((a-bg)**2).sum(2)); band=m&~nd.binary_erosion(m,iterations=7)
    m=m&~(band&(d<80)); m=nd.binary_opening(m,iterations=1)
    lab,n=nd.label(m); ar=nd.sum(m,lab,range(1,n+1)); m=nd.binary_fill_holes(lab==(np.argmax(ar)+1))
    al=Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
    rgb=Image.fromarray(a.astype(np.uint8)); rgb.putalpha(al)
    ys,xs=np.where(m); rgb=rgb.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    return rgb
if __name__=='__main__':
    cv=Image.new('RGB',(2600,1000),(197,204,134)); x=0
    for k in P:
        p=peca(k); p=p.resize((p.width*2,p.height*2),Image.LANCZOS); cv.paste(p,(x,1000-p.height-10),p); x+=p.width+15
    cv.save('/tmp/sep/recortes.png')
