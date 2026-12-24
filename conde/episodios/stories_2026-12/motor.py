"""Motor dos Stories do lote de 24/12/2026 (Conde e TUBO). Quadros em PIL -> ffmpeg. Tempos pelas palavras da voz; sem voz, tempos estimados (prévia muda)."""
import json,math,os,re,subprocess,sys,wave,pathlib
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
from functools import lru_cache
R='/home/user/ibisson254/gerador-de-video-binder'; W,H,FPS=1080,1920,30; SR=44100
INK,PAPER,GREY,BORDO=(17,17,17),(244,240,230),(119,115,108),(118,47,50)
NAVY=(14,19,37); VERDE=(74,222,150); BR=(240,246,244); VERM=(255,96,84); AM=(255,216,74); CZ=(150,170,185)
G='/home/user/st/fontes/'
@lru_cache(None)
def F(n,s):
    p,v={'lora':(G+'Lora.ttf','Bold'),'lorai':(G+'LoraI.ttf','SemiBold Italic'),'lorar':(G+'Lora.ttf','Regular'),
      'geist':('/tmp/Geist.ttf',None),'mono':(G+'Mono.ttf','Bold')}[n]
    if not os.path.exists(p):
        from fontTools.ttLib import TTFont
        k='/home/user/w46/kit/node_modules/geist/dist/fonts/'; s0=k+('geist-sans/Geist-Bold.woff2' if n=='geist' else 'geist-mono/GeistMono-Bold.woff2'); f=TTFont(s0); f.flavor=None; f.save(p)
    f=ImageFont.truetype(p,s)
    if v: f.set_variation_by_name(v)
    return f
ease=lambda q:1-(1-max(0,min(1,q)))**3
@lru_cache(None)
def carta(k,w):
    im=Image.open(f'cards/{k}.png').convert('RGBA'); h=round(w*1040/744); im=im.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),round(w*2*.046),fill=255); im.putalpha(m.resize((w,h),Image.LANCZOS)); return im
@lru_cache(None)
def brilho(w,h,cor,forca=1.0,raio=46):
    p=raio*2; im=Image.new('L',((w+2*p)//4,(h+2*p)//4),0); ImageDraw.Draw(im).rounded_rectangle((p//4-4,p//4-4,(p+w)//4+4,(p+h)//4+4),8,fill=int(255*forca))
    a=im.filter(ImageFilter.GaussianBlur(raio/4*.8)).resize((w+2*p,h+2*p),Image.BILINEAR); o=Image.new('RGBA',a.size,cor+(255,)); o.putalpha(a); return o,p
def alfa(im,a):
    if a>=1: return im
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); return im
def cola(f,im,cx,cy,a=1,s=1,rot=0):
    if a<=0: return
    if s!=1: im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.BICUBIC)
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    im=alfa(im,a); f.paste(im,(round(cx-im.width/2),round(cy-im.height/2)),im)
def poe(f,k,cx,cy,w,t,cor,t0=-9,de=(0,140),aura=True):
    """carta inteira com brilho da cor dela, a entrar em t0 e a respirar"""
    q=ease((t-t0)/.3)
    if t<t0: return
    c=carta(k,w); s=1+.012*math.sin(2*math.pi*t/1.6); x,y=cx+de[0]*(1-q),cy+de[1]*(1-q)
    if aura:
        n=round(6+2*math.sin(2*math.pi*t/1.1)); b,p=brilho(c.width,c.height,cor,n/8,max(24,w//9)); cola(f,b,x,y,q,s)
    cola(f,c,x,y,q,s)
def rico(d,xy,s,fn,base,forte,anchor='m',lh=None,alturaY=None):
    x,y=xy; P=[(p.strip('*'),forte if p.startswith('*') else base) for p in re.findall(r'\*[^*]+\*|[^*]+',s)]
    L=sum(d.textlength(p,font=fn) for p,_ in P); x=x-L/2 if anchor=='m' else x
    for p,c in P: d.text((x,y),p,font=fn,fill=c,anchor='lm'); x+=d.textlength(p,font=fn)
def cabe(d,s,n,tam,maxw):
    while d.textlength(s.replace('*',''),font=F(n,tam))>maxw: tam-=2
    return F(n,tam)
class Voz:
    def __init__(s,id,texto,cps=12.5):
        """texto = o que se lê na legenda; *x* destaque; «|» separa blocos de legenda"""
        s.blocos=[b.split() for b in texto.split('|')]; pl=[w for b in s.blocos for w in b]; s.pl=[w.strip('*') for w in pl]
        s.wav=f'{id}/voz.wav'; p=f'{id}/palavras.json'
        if os.path.exists(p): s.t=json.load(open(p))
        else:
            t=.35; s.t=[]
            for w in s.pl: d=len(w)/cps+.05; s.t.append([t,t+d]); t+=d+(.45 if w[-1] in '.?!…' else .15 if w[-1]==',' else 0)
        assert len(s.t)==len(s.pl),(len(s.t),len(s.pl)); s.fim=s.t[-1][1]; s.muda=not os.path.exists(p)
    def em(s,w,n=1):
        for i,x in enumerate(s.pl):
            if x.strip('.,:?!…')==w:
                n-=1
                if n==0: return s.t[i][0]
        raise KeyError(w)
    def legenda(s,d,t,y,fn,base,forte,apag,maxw=940,lh=70,caixa=None):
        i=0
        for b in s.blocos:
            a,z=s.t[i][0],s.t[i+len(b)-1][1]; nx=s.t[i+len(b)][0] if i+len(b)<len(s.t) else 1e9
            if a-.06<=t<min(nx-.06,z+.9):
                dest=False; it=[]
                for j,w in enumerate(b):
                    if w.startswith('*'): dest=True
                    it.append((w.strip('*'),dest,s.t[i+j][0]))
                    if w.endswith('*'): dest=False
                import itertools
                larg=lambda l:d.textlength(' '.join(x[0] for x in l),font=fn); nl=1
                while True:
                    ops=[[it[p:q] for p,q in zip((0,)+c,c+(len(it),))] for c in itertools.combinations(range(1,len(it)),nl-1)]
                    L=min(ops,key=lambda o:max(map(larg,o)))
                    if max(map(larg,L))<=maxw or nl>=len(it): break
                    nl+=1
                y0=y-(len(L)-1)*lh/2
                if caixa: d.rounded_rectangle((50,y0-lh*.62,W-50,y0+(len(L)-1)*lh+lh*.62),18,fill=caixa)
                for n,l in enumerate(L):
                    x=(W-d.textlength(' '.join(w[0] for w in l),font=fn))/2
                    for w,h,tw in l: d.text((x,y0+n*lh),w,font=fn,fill=(forte if h else base) if t>=tw-.05 else apag,anchor='lm'); x+=d.textlength(w+' ',font=fn)
                return
            i+=len(b)
# ---------- Conde ----------
def papel():
    bg=Image.new('RGB',(W,H),PAPER); n=Image.effect_noise((W//2,H//2),18).resize((W,H),Image.BICUBIC).point(lambda v:128+(v-128)*.35)
    return ImageChops.multiply(bg,Image.merge('RGB',(n,n,n)).point(lambda v:min(255,v+120)))
def cab_conde(sub):
    bg=papel(); d=ImageDraw.Draw(bg); d.line((60,236,W-60,236),fill=INK,width=3); d.line((60,244,W-60,244),fill=INK,width=1)
    d.text((W/2,292),'O TRIBUNAL ESTÉTICO',font=F('lora',60),fill=INK,anchor='mm'); d.text((W/2,350),sub,font=F('lorai',31),fill=GREY,anchor='mm'); d.line((60,384,W-60,384),fill=INK,width=1); return bg
@lru_cache(None)
def conde(k,w=236,h=268):
    im=Image.open(f'{R}/conde/assets/{k}.png').convert('RGB'); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); top=max(0,(im.height-h)//3); im=im.crop((0,top,w,top+h))
    o=Image.new('RGBA',(w+24,h+24),(0,0,0,0)); d=ImageDraw.Draw(o); d.ellipse((0,0,o.width-1,o.height-1),fill=PAPER+(255,),outline=INK+(255,),width=4); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).ellipse((0,0,w-1,h-1),fill=255); o.paste(im,(12,12),m); d.ellipse((10,10,w+14,h+14),outline=INK+(255,),width=3); return o
@lru_cache(None)
def carimbo(txt,w,h,tam,cor=BORDO):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((4,4,w-5,h-5),14,outline=cor+(255,),width=8); d.rounded_rectangle((18,18,w-19,h-19),8,outline=cor+(255,),width=2)
    L=txt.split('\n')
    for i,l in enumerate(L): d.text((w/2,h/2+(i-(len(L)-1)/2)*tam*1.12),l,font=F('lora',tam),fill=cor+(255,),anchor='mm')
    n=Image.effect_noise((w,h),50).point(lambda v:255 if v>45 else 0); im.putalpha(ImageChops.multiply(im.getchannel('A'),n)); b=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(b).rounded_rectangle((4,4,w-5,h-5),14,fill=PAPER+(240,)); b.alpha_composite(im); return b
def bate(f,im,cx,cy,t,t0,rot=0):
    if t>=t0: q=min(1,(t-t0)/.16); cola(f,im,cx,cy,q,1.6-.6*q,rot)
# ---------- TUBO ----------
_T=None
def tubo():
    global _T
    if _T is None:
        im=Image.open(f'{R}/oraculo/assets/tubo_mestra_v2_916.png').convert('RGB').crop((190,440,870,1040)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rectangle((34,34,646,566),fill=255); _T=im,m.filter(ImageFilter.GaussianBlur(14))
    return _T
def chuva(t,rng=np.random.RandomState(4)):
    global _C
    try: _C
    except NameError: _C=[(int(x),rng.uniform(0,1920),rng.uniform(60,160),''.join(rng.choice(list('0123456789ABCDEF#*/<>'),14))) for x in np.linspace(20,1060,22)]
    im=Image.new('RGB',(W,H),NAVY); d=ImageDraw.Draw(im); fn=F('mono',22)
    for x,y0,v,s in _C:
        y=(y0+v*t)%2300-380
        for j,ch in enumerate(s): c=j/14; d.text((x,y+j*28),ch,font=fn,fill=(int(14+8*c),int(19+34*c),int(37+22*c)))
    return im
def poe_tubo(f,cx,cy,s,amp,t):
    im,m=tubo(); w,h=round(im.width*s),round(im.height*s); a,b=im.resize((w,h),Image.BILINEAR),m.resize((w,h),Image.BILINEAR)
    k=1+.35*amp; ov=a.point(lambda v:min(255,int(v*k))); e=[(498-190,590-440,740-190,730-440)][0]; e=[round(x*s) for x in e]; a.paste(ov.crop(e),e[:2])
    y=cy+3*math.sin(2*math.pi*t/2.2)-5*amp; f.paste(a,(round(cx-w/2),round(y-h/2)),b)
def cab_tubo(d,titulo,n,tot):
    d.text((60,262),'META EM CURTO',font=F('mono',34),fill=VERDE,anchor='lm'); d.text((W-60,262),f'{n}/{tot}',font=F('mono',34),fill=CZ,anchor='rm'); d.line((60,296,W-60,296),fill=(50,80,90),width=2)
# ---------- som e render ----------
def som(id,v,musica,ini,db_musica,sons,dur):
    n=int(dur*SR); x=np.zeros((n,2),np.float32)
    ler=lambda p,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-i',p,'-ac','2','-ar',str(SR),'-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).reshape(-1,2).astype(np.float32)/32768
    rms=lambda y:np.sqrt((y[np.abs(y).max(1)>.01]**2).mean())
    m=ler(musica,'-ss',str(ini))[:n]; alvo=.12
    if not v.muda: vz=ler(v.wav); alvo=rms(vz); x[:len(vz)]+=vz[:n]
    fade=np.ones(len(m)); k=int(.9*SR); fade[-k:]=np.linspace(1,0,k); x[:len(m)]+=m*(alvo*10**(-db_musica/20)/rms(m))*fade[:,None]
    sys.path.insert(0,'/home/user/w46/kit'); import sfx
    for t,e,vol in sons:
        s=getattr(sfx,e)(SR); a=int(t*SR); b=min(n,a+len(s)); x[a:b]+=(s[:b-a]*vol*alvo/.12)[:,None]
    x/=max(1,np.abs(x).max()*1.02); p=f'{id}/_mix.wav'; w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close(); g=0
    for _ in range(6):
        cad=f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false,aresample=48000'
        r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af',cad+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; i=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
        if abs(i+14)<.1: break
        g+=-14-i
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-af',cad,f'{id}/trilha.wav'],check=True); return i
def amplitude(v,dur):
    n=int(dur*FPS)+2
    if v.muda: return np.zeros(n)
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v.wav,'-ac','1','-ar','3000','-f','s16le','-'],capture_output=True).stdout,np.int16)/32768; a=np.array([np.abs(y[i*100:(i+1)*100]).mean() if i*100<len(y) else 0 for i in range(n)]); return np.minimum(1,a/(np.percentile(a[a>0],92)+1e-6))
def corre(id,v,quadro,dur,som_kw,folha_t):
    os.makedirs(id,exist_ok=True); amp=amplitude(v,dur); Q=lambda t:quadro(t,amp[min(len(amp)-1,int(t*FPS))])
    if 'previa' in sys.argv:
        ims=[Q(t).resize((360,640),Image.LANCZOS) for t in folha_t]; s=Image.new('RGB',(360*len(ims),640)); [s.paste(i,(360*n,0)) for n,i in enumerate(ims)]; s.save(f'{id}/previa.png'); print(id,'dur',dur); return
    print(id,'LUFS',som(id,v,dur=dur,**som_kw)); Q(0).save(f'{id}/capa_base.png')
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i',f'{id}/trilha.wav','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(dur),f'{id}/video.mp4'],stdin=subprocess.PIPE)
    for i in range(round(dur*FPS)): p.stdin.write(Q(i/FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait()==0
CRED='Conteúdo de fã não oficial, sem aprovação ou endosso da Wizards.'
