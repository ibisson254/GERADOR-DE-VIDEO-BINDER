import json,math,sys,subprocess,functools,multiprocessing as mp,pathlib
sys.path.insert(0,'/home/user/gerador-de-video-binder/manaburn/kit/vitrine')
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from aura_carta import AuraCarta
D=json.load(open('/tmp/w/t.json')); N,DUR,W_=D['N'],D['D'],D['w']; FPS=30; W,H=1080,1920
tm=lambda s,k=0:[q for x,q in W_ if x==s][k]
CX=dict(tree='/tmp/w/cards/tree_emn.png',blood='/tmp/w/cards/blood_lci.png')
CRED=dict(tree='Tree of Perdition · Eldritch Moon (EMN) nº 109 · Arte: Jung Park',blood='Bloodletter of Aclazotz · LCI nº 92 · Arte: Antonio José Manzanedo')
BR,VM,VI=(255,255,255),(255,106,94),(200,160,255); CZ=(58,58,62,238)
F=functools.lru_cache(None)(lambda s,n='geist':ImageFont.truetype(f'/tmp/w/f/{n}.ttf',s))
ez=lambda q:1-(1-max(0,min(1,q)))**3
BW,MG=720,164; SW=BW+2*MG; CH=round(BW*1040/745); SH=CH+2*MG; NA=40
@functools.lru_cache(None)
def A(c): return AuraCarta(CX[c],'preto',BW,margem=MG,seed=7)
@functools.lru_cache(60)
def spr(c,j): return A(c).camada(j/15,1.0)
@functools.lru_cache(None)
def fundo(c):
    a=Image.open(CX[c]).convert('RGB').crop((60,120,685,570)); s=2100/a.height; a=a.resize((round(a.width*s),2100),Image.BICUBIC).filter(ImageFilter.GaussianBlur(38))
    v=Image.new('RGB',a.size,(24,12,38)); return Image.blend(a,v,.68)
@functools.lru_cache(None)
def vinheta():
    y,x=np.mgrid[0:H//8,0:W//8]; d=np.hypot((x/(W/8)-.5)*1.5,(y/(H/8)-.47)*1.5); m=Image.fromarray((np.clip(d-.35,0,.75)*255).astype(np.uint8)).resize((W,H),Image.BICUBIC); o=Image.new('RGBA',(W,H),(4,2,8,0)); o.putalpha(m); return o
def pon(im,c,j,cx,cy,w,rot=0,marca=None,al=1):
    """carta inteira + aura, centro (cx,cy), largura w, rotação em graus (horário)"""
    s=spr(c,j%NA)
    if marca:
        s=s.copy(); d=ImageDraw.Draw(s); x0,y0,x1,y1,k=marca; cor=(255,255,255,int(255*k))
        d.rounded_rectangle((MG+x0*BW,MG+y0*CH,MG+x1*BW,MG+y1*CH),16,outline=cor,width=8)
    e=BW/w; r=math.radians(rot); co,si=math.cos(r)*e,math.sin(r)*e
    out=s.transform((W,H),Image.AFFINE,(co,si,SW/2-co*cx-si*cy,-si,co,SH/2+si*cx-co*cy),Image.BICUBIC)
    im.paste(out,(0,0),out)
def caixa(im,linhas,y0,y1,esc=1,x0=72,x1=1008,bg=CZ,borda=None):
    """linhas=[(texto ou [(t,cor)..],tamanho)]; centradas na caixa"""
    if esc!=1:
        cx,cy=(x0+x1)/2,(y0+y1)/2; x0,x1=[max(72,min(1008,cx+(v-cx)*esc)) for v in(x0,x1)]; y0,y1=[cy+(v-cy)*esc for v in(y0,y1)]
    l=Image.new('RGBA',(round(x1-x0)+2,round(y1-y0)+2),(0,0,0,0)); d=ImageDraw.Draw(l); d.rounded_rectangle((0,0,l.width-1,l.height-1),18,fill=bg,outline=borda,width=6 if borda else 0)
    L=[]
    for t,s in linhas:
        t=[(t,BR)] if isinstance(t,str) else t; s=round(s*esc)
        while sum(F(s).getlength(a) for a,_ in t)>l.width-36: s-=2
        L.append((t,s))
    tot=sum(s*1.13 for _,s in L); y=(l.height-tot)/2
    for t,s in L:
        x=(l.width-sum(F(s).getlength(a) for a,_ in t))/2
        for a,c in t: d.text((x,y+s*.565),a,font=F(s),fill=c,anchor='lm'); x+=F(s).getlength(a)
        y+=s*1.13
    im.paste(l,(round(x0),round(y0)),l)
pul=lambda t,a,q=.09,d=.28:1+q*math.sin(math.pi*(t-a)/d) if a<=t<=a+d else 1
@functools.lru_cache(None)
def lock():
    a=Image.open('/tmp/w/outro3.png').convert('RGB'); s=a.crop((395,690,700,995)); n=a.crop((240,1015,840,1115))
    def al(x):
        p=np.asarray(x).astype(np.int16); m=np.clip((p.max(2)-34)*3,0,255).astype(np.uint8); o=x.convert('RGBA'); o.putalpha(Image.fromarray(m)); return o.crop(o.getbbox())
    s,n=al(s),al(n); s=s.resize((round(s.width*112/s.height),112),Image.LANCZOS); n=n.resize((round(n.width*66/n.height),66),Image.LANCZOS)
    o=Image.new('RGBA',(s.width+26+n.width,112),(0,0,0,0)); o.paste(s,(0,0)); o.paste(n,(s.width+26,26)); return o
def marca_b(im,y0,y1,esc=1):
    l=lock(); caixa(im,[('',10)],y0,y1,esc,bg=(8,12,18,240)); k=esc; m=l.resize((round(l.width*k),round(l.height*k)),Image.BILINEAR); im.paste(m,((W-m.width)//2,round((y0+y1-m.height)/2)),m)
P=[tm('Um:'),tm('Você'),tm('Quarenta',1),tm('Dois:'),tm('E',1),tm('Vinte'),tm('Sem'),tm('Se'),tm('E',2)]
LEG=[(0,'Quarenta','Fala aí, galera.'),]
def leg():
    f=[('Um:',0,'1: a Tree of Perdition é 0/13.'),('Você',0,'Você vira ela'),('e',1,'e troca a vida do oponente'),('pela',0,'pela resistência dela.'),('Quarenta',1,'40 vira 13.'),('Só',0,'Só aí, ele perdeu 27.'),('Dois:',0,'2: trocar vida conta'),('como',0,'como perder vida.'),
       ('E',1,'E no seu turno,'),('o',0,'o Bloodletter dobra essa perda.'),('Vinte',0,'27 vezes 2, 54.'),('Quarenta',2,'40 menos 54:'),('menos',1,'menos 14.'),('Sem',0,'Sem combate,'),('sem',0,'sem bloqueador,'),('sem',1,'sem segunda chance.'),
       ('Se',0,'Se a Tree of Perdition está parada na sua caixa,'),('escaneia',0,'escaneia ela no BINDER Vision'),('e',99,'e vê quanto ela vale guardada.'),('E',2,'')]
    o=[]
    for w,k,x in f: o.append((tm('vê')-.15 if k==99 else tm(w,k),x))
    return o
LEG=leg()
def legenda(im,t):
    x=next((x for a,x in reversed(LEG) if t>=a-.03),'')
    if not x: return
    s=54; L=[x]
    if F(s).getlength(x)>880:
        w=x.split(); i=min(range(1,len(w)),key=lambda i:abs(F(s).getlength(' '.join(w[:i]))-F(s).getlength(' '.join(w[i:])))); L=[' '.join(w[:i]),' '.join(w[i:])]
    h=62*len(L)+26; larg=max(F(s).getlength(a) for a in L)+56
    caixa(im,[(a,s) for a in L],1576-h,1576,x0=540-larg/2,x1=540+larg/2)
def faixa(im): caixa(im,[('Commander · Tree of Perdition + Bloodletter of Aclazotz · @notthethreatmtg',30)],256,304,bg=(20,14,30,230))
def quadro(n):
    t=n/FPS; j=int(t*15); c='blood' if P[4]<=t<P[6] else 'tree'
    b=fundo(c); dx=(b.width-W)/2; im=b.crop((round(dx+40*math.sin(t*.35)),round(90+40*math.cos(t*.3)),round(dx+40*math.sin(t*.35))+W,round(90+40*math.cos(t*.3))+H)).copy(); im.paste(vinheta(),(0,0),vinheta())
    fy=7*math.sin(2*math.pi*t/3); fr=.5*math.sin(2*math.pi*t/4.2); i=max(k for k,p in enumerate([0]+P) if t>=p); t0=([0]+P)[i]; u=t-t0
    bate=lambda a,q=.10,d=.2:1+q*(1-ez((t-a)/d)) if t>=a else 1
    if i==0:
        a4,a5=tm('Quarenta'),tm('cinquenta'); an=tm('ninguém')
        pon(im,c,j,540,1082+fy*.5,690*(1+.035*t/P[0])*pul(t,a5,.025),fr)
        caixa(im,[([('40',BR if t<a4 else VI),(' DE VIDA.',BR)],100),([('PERDEU ',BR),('54.',VM)],124),('NINGUÉM ATACOU.',72)],256,590,pul(t,a4,.03)*pul(t,a5,.05)*pul(t,an,.035))
    elif i==1:
        z=tm('zero'); k=min(1,max(0,(t-z)/.15)); pon(im,c,j,540,968+fy,650*(1.0+.02*u)*pul(t,z,.03),fr,(.765,.888,.955,.952,k*(.75+.25*math.cos(9*(t-z)))) if k else None)
        caixa(im,[('TREE OF PERDITION',76)] if t<z else [([('RESISTÊNCIA ',BR),('13',VI)],88)],318,470,pul(t,z) if t>=z else 1)
    elif i==2:
        v=tm('ela'); q=ez((t-tm('vira')+.05)/.38); tr=tm('troca'); pon(im,c,j,540,968-60*q+fy,650-10*q,90*q+fr)
        caixa(im,[('VIRA A ÁRVORE',88)] if t<tr else [('TROCA DE VIDA',88)],318,470,pul(t,tr) if t>=tr else 1)
        if t>=tr:
            g=ez((t-tr)/.25); caixa(im,[('VIDA DELE',38),('40',112)],1258,1442,.8+.2*g,72,528); 
            if t>=tm('pela')-.05: caixa(im,[('RESISTÊNCIA',38),([('13',VI)],112)],1258,1442,.8+.2*ez((t-tm('pela')+.05)/.25),552,1008)
    elif i==3:
        z=tm('treze.',1); p=tm('perdeu'); s=tm('sete.'); r=ez(u/.3); pon(im,c,j,540,1010+fy,600*pul(t,z,.03),90*(1-r)+fr,(.765,.888,.955,.952,1) if t>=z else None)
        l=[([('40 → ',BR),('13',VI if t>=z else (120,120,126))],132)]; 
        if t>=p: l.append(([('PERDEU ',BR),('27',VM)],92))
        caixa(im,l,318,560 if t>=p else 480,pul(t,z,.06)*pul(t,s,.05) if t>=z else 1)
    elif i==4:
        z=tm('conta'); pon(im,c,j,540,968+fy,650*(1+.02*u),fr,(.055,.724,.95,.815,min(1,max(0,(t-z)/.2))) if t>z else None)
        caixa(im,[('TROCAR VIDA',78)] if t<z else [('TROCAR VIDA',62),([('= PERDER VIDA',VM)],76)],318,480,pul(t,z) if t>=z else 1)
    elif i==5:
        o=tm('Bloodletter'); d=tm('dobra'); g=ez(u/.28); pon(im,c,j,540+(1-g)*620,968+fy,650*(1+.015*u)*pul(t,o,.03),fr+(1-g)*7,(.055,.682,.95,.806,1) if t>=o else None)
        caixa(im,[('NO SEU TURNO',84)] if t<o else [('BLOODLETTER OF ACLAZOTZ',62)] if t<d else [([('NO SEU TURNO: ',BR),('PERDE ×2',VM)],72)],318,470,pul(t,d) if t>=d else pul(t,o) if t>=o else 1)
    elif i==6:
        m,dd,r=tm('vezes'),tm('dois,'),tm('cinquenta',1); q4,m1,q5,m2=tm('Quarenta',2),tm('menos'),tm('cinquenta',2),tm('catorze.')
        pon(im,c,j,540,1010+fy,592*pul(t,m2,.04),fr+(1.6*math.sin(t*70) if m2<=t<m2+.22 else 0),(.055,.682,.95,.806,1) if t<q4 else None)
        l=[([('27',BR),(' × 2',BR if t>=m else (120,120,126)),(' = ',BR if t>=r else (120,120,126)),('54' if t>=r else '?',VM if t>=r else (120,120,126))],108)]
        if t>=q4: l.append(([('40',BR),(' − 54',BR if t>=m1 else (120,120,126)),(' = ',BR if t>=m2-.1 else (120,120,126)),('−14' if t>=m2-.1 else '?',VM if t>=m2-.1 else (120,120,126))],108))
        caixa(im,l,318,584 if t>=q4 else 480,pul(t,r,.05)*pul(t,m2,.07,.34))
    elif i==7:
        b1,b2=tm('bloqueador,'),tm('segunda'); pon(im,c,j,540,990+fy,690*bate(P[6])*pul(t,b1,.025)*pul(t,b2,.025),fr)
        caixa(im,[('SEM COMBATE.',112)],318,476,pul(t,P[6],.05,.3)*pul(t,b1,.03)*pul(t,b2,.03))
    elif i==8:
        e,bv=tm('escaneia'),tm('Báinder')-.05; pon(im,c,j,540,946+fy,625*pul(t,e,.03)*(1+.012*u),fr)
        if t<bv: caixa(im,[('TREE OF PERDITION',76)] if t<tm('parada') else [('PARADA NA SUA CAIXA?',72)],318,470,pul(t,tm('parada')) if t>=tm('parada') else 1)
        else: marca_b(im,318,470,pul(t,bv))
    else:
        a,po=tm('entra'),tm('podada'); pon(im,c,j,540,962+fy,625*(1+.012*u),fr)
        caixa(im,[('NA SUA MESA:',80)] if t<a-.05 else [([('ENTRA',VI),(' OU É ',BR),('PODADA',VM if t>=po else (120,120,126)),('?',BR)],84)],318,470,pul(t,a) *pul(t,po))
        marca_b(im,1436,1576)
    if i: faixa(im)
    if 1<=i<=8: legenda(im,t)
    d=ImageDraw.Draw(im)
    for k,x in enumerate((CRED[c],'© Wizards of the Coast. Conteúdo de fã não oficial.')): d.text((540,1606+k*32),x,font=F(23),fill=(214,208,224),anchor='mm',stroke_width=2,stroke_fill=(10,6,16))
    return im
def bloco(a):
    k,x,y=a; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-threads','1','-crf','14','-pix_fmt','yuv420p',f'/tmp/w/p{k}.mp4'],stdin=subprocess.PIPE)
    for n in range(x,y): p.stdin.write(quadro(n).tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    if sys.argv[1]=='ver':
        ts=[float(x) for x in sys.argv[2:]]
        with mp.Pool(4) as pl: q=pl.map(quadro,[round(x*30) for x in ts])
        c=5; o=Image.new('RGB',(c*380,-(-len(q)//c)*676))
        for i,m in enumerate(q): o.paste(m.resize((376,668),Image.LANCZOS),(i%c*380,i//c*676))
        o.save('/tmp/w/ver.jpg',quality=88)
    else:
        M=8; c=[N*k//M for k in range(M+1)]
        with mp.Pool(4) as pl: pl.map(bloco,[(k,c[k],c[k+1]) for k in range(M)],1)
        open('/tmp/w/l.txt','w').write(''.join(f"file 'p{k}.mp4'\n" for k in range(M)))
