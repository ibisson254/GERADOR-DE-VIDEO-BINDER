"""Stories do TUBO, v2 no design publicado (MC-EP11/EP13): chuva verde sobre preto, fala em caixa-alta no topo com o verde #00FF41, painéis de contorno verde, fonte em caixa vermelha e o TUBO inteiro na pergunta final."""
import motor
from motor import *
MUS=f'{R}/oraculo/musica/tubo_tema.mp3'
FD,PH,EM_,BRA,CI,RED=(5,10,16),(0,255,65),(16,185,129),(236,241,245),(120,140,150),(232,64,52)
@lru_cache(None)
def I(s): return ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',s)
@lru_cache(None)
def J(s): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',s)
def cb(d,s,fn,tam,maxw):
    while d.textlength(s,font=fn(tam))>maxw: tam-=2
    return fn(tam)
_r=np.random.RandomState(7); COL=[(int(x),_r.uniform(0,2600),_r.uniform(150,330),''.join(_r.choice(list('0123456789ABCDEF#*+=<>/:'),18))) for x in np.linspace(14,1050,27)]
@lru_cache(None)
def veu():
    m=Image.new('L',(108,192),0); d=ImageDraw.Draw(m); d.rectangle((3,24,105,152),fill=235); return m.filter(ImageFilter.GaussianBlur(5)).resize((W,H),Image.BICUBIC)
def chuva(t):
    im=Image.new('RGB',(W,H),FD); d=ImageDraw.Draw(im); fn=J(24)
    for x,y0,v,s in COL:
        y=(y0+v*t)%2600-560
        for j,ch in enumerate(s):
            c=(j/18)**1.5; d.text((x,y+j*30),ch,font=fn,fill=(210,255,220) if j==17 else tuple(int(FD[k]+((0,190,60)[k]-FD[k])*c*.85) for k in range(3)))
    im.paste(Image.new('RGB',(W,H),FD),(0,0),veu()); return im
@lru_cache(None)
def _full(): return Image.open(f'{R}/oraculo/assets/tubo_mestra_v2_916.png').convert('RGB').resize((W,H),Image.LANCZOS)
def robo(t,t0,amp):
    im=_full(); z=1.16-.1*ease((t-t0)/.5)+.006*math.sin(2*math.pi*t/2.2); w,h=W/z,H/z; f=im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)*.45,(W+w)/2,(H-h)*.45+h)); a=1+.35*amp
    ex=lambda x,y:((x-(W-w)/2)*z,(y-(H-h)*.45)*z); x0,y0=ex(480,555); x1,y1=ex(745,800); b=tuple(map(round,(x0,y0,x1,y1))); f.paste(f.crop(b).point(lambda v:min(255,int(v*a))),b[:2]); return f
def topo(v,f,t,y=330):
    """a fala do momento, em caixa-alta, palavras-chave a verde (como no MC-EP13)"""
    i=0; d=ImageDraw.Draw(f)
    for n,b in enumerate(v.blocos):
        a=v.t[i][0]; j=i+len(b); nx=v.t[j][0] if j<len(v.t) else 1e9; ini=-1 if n==0 else a-.06
        if ini<=t<nx-.06:
            it=[]; dest=False
            for w in b:
                if w.startswith('*'): dest=True
                it.append((w.strip('*').upper(),dest))
                if w.endswith('*'): dest=False
            fn=I(68); L=lambda l:d.textlength(' '.join(x[0] for x in l),font=fn)
            linhas=[it] if L(it)<=880 else min(([it[:k],it[k:]] for k in range(1,len(it))),key=lambda o:max(map(L,o)))
            q=ease((t-ini)/.15) if n else 1; lh=80; hh=len(linhas)*lh+36; m=max(map(L,linhas))+70; d.rounded_rectangle((W/2-m/2,y-hh/2,W/2+m/2,y+hh/2),22,fill=FD)
            for k,l in enumerate(linhas):
                x=(W-L(l))/2; yy=y+(k-(len(linhas)-1)/2)*lh+14*(1-q)
                for w,h in l: d.text((x,yy),w,font=fn,fill=PH if h else BRA,anchor='lm'); x+=d.textlength(w+' ',font=fn)
            return
        i=j
def fonte(d,s,y=1500):
    fn=cb(d,s,J,30,930); w=d.textlength(s,font=fn); d.rounded_rectangle((W/2-w/2-22,y-32,W/2+w/2+22,y+32),12,fill=FD,outline=RED,width=3); d.text((W/2,y),s,font=fn,fill=BRA,anchor='mm')
def artes(d,*L):
    for i,l in enumerate(L+(CRED,)): d.text((W/2,1566+i*32),l,font=cb(d,l,J,21,1000),fill=CI,anchor='mm')
def painel(d,b,cor=EM_,w=4): d.rounded_rectangle(b,26,fill=(6,18,20),outline=cor,width=w)
def selo(f,s,cx,cy,t,t0,rot=-6,tam=104,cor=BRA):
    if t<t0: return
    q=min(1,(t-t0)/.16); d=ImageDraw.Draw(f); w=int(d.textlength(s,font=I(tam)))+70; im=Image.new('RGBA',(w,tam+62),(0,0,0,0)); dd=ImageDraw.Draw(im); dd.rounded_rectangle((4,4,w-5,tam+57),20,fill=FD+(255,),outline=cor+(255,),width=8); dd.text((w/2,(tam+62)/2),s,font=I(tam),fill=cor+(255,),anchor='mm'); cola(f,im,cx,cy,q,1.5-.5*q,rot)
def numero(f,big,sub,t,t0,y=1330,cor=PH):
    if t<t0: return
    q=ease((t-t0)/.2); d=ImageDraw.Draw(f); painel(d,(150,y-105,W-150,y+105),cor,5); d.text((W/2,y-26),big,font=I(round(130*(1.25-.25*q))),fill=cor,anchor='mm'); d.text((W/2,y+68),sub,font=cb(d,sub,J,38,700),fill=BRA,anchor='mm')
PR,AZ,VR,IN,DO=(150,96,210),(70,150,255),(90,190,100),(180,195,205),(205,170,90)
def s09():
    v=Voz('s09','O Commander *mudou.*|Catorze de dezembro.|*Griselbrand* e *Sylvan Primordial* voltaram.|No bracket três: até *três Game Changers*|e *nenhuma* mana rápida.|*Sol Ring* continua livre.|Entraram *oito* cartas na lista,|além das duas. Saíram *quatro.*|Sua mesa *já combinou?*',cps=13)
    b,c=v.em('No')-.06,v.em('Entraram')-.06; g=v.em('Griselbrand'); y=v.em('Sylvan'); fim=v.em('Sua')-.06; so=v.em('Saíram')-.05
    E8=[('entomb',PR),('dc',PR),('tp',PR),('kit',AZ),('md',AZ),('opal',IN),('amber',IN),('gem',DO)]; S4=['bio','cv','sph','pan']
    def q(t,amp):
        if t>=fim: f=robo(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f)
        if t<b:
            poe(f,'gris',282,840,470,t,PR); poe(f,'sylv',798,840,470,t,VR); selo(f,'VOLTOU',282,1010,t,g,-6,78,PH); selo(f,'VOLTOU',798,1010,t,y,5,78,PH); d=ImageDraw.Draw(f); d.text((W/2,1290),'14/12/2026',font=I(84),fill=BRA,anchor='mm'); fonte(d,'FONTE: MAGIC.WIZARDS.COM · 14/12/2026'); artes(d,'Griselbrand: Igor Kieryluk. Sylvan Primordial: Stephan Martiniere.','© Wizards of the Coast.')
        elif t<c:
            d.text((60,500),'BRACKET 3 · CLASH',font=J(46),fill=EM_,anchor='lm')
            for i,(a,s,cor,t0) in enumerate([('3','GAME CHANGERS, NO MÁXIMO',PH,v.em('três',2)-.05),('0','MANA RÁPIDA',RED,v.em('nenhuma')-.05)]):
                y0=660+i*240; on=t>=t0; painel(d,(60,y0-105,W-60,y0+105),cor if on else (40,60,64),5 if on else 3)
                d.text((290,y0),s,font=cb(d,s,I,62,690),fill=BRA if on else (70,92,98),anchor='lm')
                if not on: d.text((170,y0),'?',font=I(150),fill=(70,92,98),anchor='mm')
                if on: k=ease((t-t0)/.2); d.text((170,y0),a,font=I(round(180*(1.3-.3*k))),fill=cor,anchor='mm')
            t0=v.em('Sol')-.05
            if t>=t0: poe(f,'sol',240,1225,290,t,IN,t0); d=ImageDraw.Draw(f); d.text((430,1180),'SOL RING',font=I(92),fill=BRA,anchor='lm'); d.text((430,1270),'LIVRE',font=I(92),fill=PH,anchor='lm')
            fonte(d,'FONTE: COMMANDER BRACKETS · 14/12/2026'); artes(d,*(('Sol Ring: Titus Lunter. © Wizards of the Coast.',) if t>=t0 else ()))
        else:
            if t<so:
                for i,(k,cor) in enumerate(E8): poe(f,k,156+(i%4)*256,640+(i//4)*356,238,t,cor,c+.1+i*.12)
                numero(f,'+8','CARTAS NA LISTA',t,v.em('oito')-.05)
            else:
                for i,k in enumerate(S4): poe(f,k,156+i*256,800,244,t,[VR,DO,AZ,IN][i],so+i*.08)
                numero(f,'−4','SAÍRAM DA LISTA',t,so,1150,RED)
            d=ImageDraw.Draw(f); fonte(d,'FONTE: COMMANDER BRACKETS · 14/12/2026'); artes(d,*(('Artes: S. McKinnon, R. Alexander, A. Rex, C. White,','R. Swanland, V. Bağa, S. Belledin, M. Pilcerova.') if t<so else ('Artes: R. Spears, E. Peterson, M. Zug, G. Angus. © Wizards of the Coast.',)))
        topo(v,f,t); return f
    dur=round(v.fim+2.6,1); corre('s09',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(g,'thump',1),(y,'thump',1),(b,'pop',.9),(v.em('três',2),'marker',.8),(v.em('nenhuma'),'thump',.8),(v.em('Sol'),'flick',.9),(c,'pop',.9)]+[(c+.1+i*.12,'flick',.5) for i in range(8)]+[(so,'thump',.9),(fim,'pop',.9)]),[0,y+.4,b+1.7,c-.3,c+1.3,so+.7,dur-.3])
def s11():
    v=Voz('s11','Quatro títulos. *Dois mil e vinte e seis.*|Fevereiro, Richmond: *Christoffer Larsen.*|Maio, Las Vegas: *Nathan Steuer.*|Julho, Amsterdã: *Yuuki Ichikawa.*|Novembro, Atlanta: *Stefan Schütz,*|campeão *mundial.*|Três a *zero.*|Qual dessas finais *você viu?*',cps=13)
    P=[('FEV','Christoffer Larsen','PRO TOUR LORWYN ECLIPSED · RICHMOND','Fevereiro'),('MAI','Nathan Steuer','PRO TOUR SECRETS OF STRIXHAVEN · LAS VEGAS','Maio'),('JUL','Yuuki Ichikawa','PRO TOUR MARVEL SUPER HEROES · AMSTERDÃ','Julho'),('NOV','Stefan Schütz','MUNDIAL 32 · ATLANTA','Novembro')]
    T_=[v.em(p[3])-.05 for p in P]; b,c=T_[1],T_[3]; fim=v.em('Qual')-.06; z=v.em('Três')-.05
    def q(t,amp):
        if t>=fim or t<T_[0]:
            f=robo(t,fim if t>=fim else -.6,amp); topo(v,f,t)
            if t<T_[0]: selo(f,'4 CAMPEÕES',W/2,1180,t,-1 if t<.1 else .1,-4,120,PH)
            return f
        f=chuva(t); d=ImageDraw.Draw(f)
        if t<c:
            d.text((60,505),'4 TÍTULOS · 2026',font=J(46),fill=EM_,anchor='lm'); at=max([j for j in range(4) if t>=T_[j]],default=-1)
            for i in range(4):
                y=650+i*200; on=i==at; q_=ease((t-T_[i])/.25); k=t>=T_[i]
                if on: painel(d,(40,y-90,W-40,y+90),PH,5)
                d.text((74,y),P[i][0],font=J(62),fill=PH if on else CI if k else (52,66,72),anchor='lm')
                if k: x=250+60*(1-q_); d.text((x,y-26),P[i][1].upper(),font=cb(d,P[i][1].upper(),I,70,760),fill=PH if on else BRA,anchor='lm'); d.text((x,y+42),P[i][2],font=cb(d,P[i][2],J,32,760),fill=CI,anchor='lm')
                else: d.text((250,y),'· · ·',font=I(70),fill=(52,66,72),anchor='lm')
        else:
            q_=ease((t-c)/.25); painel(d,(40,500,W-40,1370),PH,5); d.text((W/2,590),'MAGIC WORLD CHAMPIONSHIP 32',font=J(46),fill=EM_,anchor='mm'); d.text((W/2,745),'STEFAN',font=I(round(170*(1.15-.15*q_))),fill=BRA,anchor='mm'); d.text((W/2,900),'SCHÜTZ',font=I(round(170*(1.15-.15*q_))),fill=BRA,anchor='mm'); d.text((W/2,1020),'ATLANTA · 13 A 15 DE NOVEMBRO DE 2026',font=J(38),fill=CI,anchor='mm')
            if t>=v.em('campeão')-.05 and t<z: selo(f,'CAMPEÃO MUNDIAL',W/2,1190,t,v.em('campeão')-.05,-3,84,PH)
            if t>=z: s=1+.4*(1-ease((t-z)/.2)); d.text((W/2,1170),'3 × 0',font=I(round(200*s)),fill=PH,anchor='mm'); d.text((W/2,1310),'NA FINAL, CONTRA EDUARDO SAJGALIK',font=J(38),fill=BRA,anchor='mm')
        d=ImageDraw.Draw(f); fonte(d,'FONTE: MAGIC.GG · CONSULTA 24/12/2026'); artes(d); topo(v,f,t); return f
    dur=round(v.fim+2.6,1); corre('s11',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1)]+[(x,'pop',.9) for x in T_]+[(v.em('campeão'),'thump',.9),(z,'thump',1.1),(fim,'pop',.9)]),[0.5,T_[0]+.8,T_[1]+1,T_[2]+1,c+1,z+.5,dur-.3])
def s13():
    v=Voz('s13','Final de *Pro Tour.* Jogo dois.|*Christoffer Larsen* fica com a mão|de *um terreno só.*|O segundo terreno *não veio.*|*Portolan* empata a final.|Quinto jogo: *Superior Spider-Man*|copia *Deceit*|e leva a última carta boa *da mão dele.*|Portolan compra *em branco.*|*Larsen* campeão.|*Você* ficava com essa mão?',cps=13)
    b,c=v.em('O')-.06,v.em('Quinto')-.06; ter=v.em('um')-.05; ch=v.em('Christoffer')-.05; nv=v.em('não')-.05; em_=v.em('Portolan')-.05; sp=v.em('Superior')-.05; dc=v.em('copia')-.05; lv=v.em('leva')-.05; br=v.em('Portolan',2)-.05; la=v.em('Larsen',2)-.05; fim=v.em('Você')-.06
    def verso(d,x,y,w,cor,txt='',s=1):
        h=w*1.4; d.rounded_rectangle((x,y,x+w,y+h),w*.08,fill=(6,18,20),outline=cor,width=6); d.text((x+w/2,y+h/2),txt,font=I(int(w*.5*s)),fill=cor,anchor='mm')
    CZE=(70,92,98)
    def q(t,amp):
        if t>=fim: f=robo(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f); d.text((60,505),['PRO TOUR LORWYN ECLIPSED · JOGO 2','FINAL · JOGO 2','FINAL · JOGO 5'][0 if t<b else 1 if t<c else 2],font=cb(d,'PRO TOUR LORWYN ECLIPSED · JOGO 2',J,46,960),fill=EM_,anchor='lm')
        if t<ch:
            poe(f,'spid',282,880,470,t,PR,-1,(0,0)); poe(f,'deceit',798,880,470,t,AZ,-1,(0,0)); selo(f,'JOGO 2',W/2,1290,t,v.em('Jogo')-.05,-4,120,PH)
        elif t<b:
            for i in range(6): on=i==0 and t>=ter; verso(d,(72,396,720)[i%3],(570,1000)[i//3]+(-14 if on else 4*math.sin(2*math.pi*(t/1.6+i/6))),284 if False else 270,PH if on else CZE,'T' if on else '?')
            if t>=ter: selo(f,'1 TERRENO',W/2,975,t,ter,-4,120,PH)
            d=ImageDraw.Draw(f); d.text((W/2,1425),'ESQUEMA: DEPOIS DE MULLIGAN, NÃO É A MÃO EXATA',font=cb(d,'ESQUEMA: DEPOIS DE MULLIGAN, NÃO É A MÃO EXATA',J,32,960),fill=CI,anchor='mm')
        elif t<c:
            verso(d,130,600,390,PH,'T'); s=1+.3*(1-ease((t-nv)/.2)) if t>=nv else 1; verso(d,560,600,390,RED if t>=nv else CZE,'×' if t>=nv else '?',s*(1.5 if t>=nv else 1))
            if t>=em_: numero(f,'1 × 1','PORTOLAN EMPATA A FINAL',t,em_,1310) if False else selo(f,'PORTOLAN EMPATA',W/2,1300,t,em_,-3,88)
            else: d.text((W/2,1290),'TURNO 2',font=I(100),fill=BRA,anchor='mm')
        else:
            if t<dc: poe(f,'spid',540,905,500,t,PR,c)
            else: poe(f,'spid',282,880,470,t,AZ,sp); poe(f,'deceit',798,880,470,t,AZ,dc,(140,0)); d=ImageDraw.Draw(f); d.ellipse((475,815,605,945),fill=FD,outline=PH,width=6); d.text((540,878),'=',font=I(100),fill=PH,anchor='mm')
            for tx,t0,t1,cor in(('LEVA A ÚLTIMA CARTA BOA',lv,br,BRA),('COMPROU EM BRANCO',br,la,RED),('LARSEN CAMPEÃO',la,99,PH)):
                if t0<=t<t1: selo(f,tx,W/2,1310,t,t0,-3,64 if len(tx)>18 else 86,cor)
        d=ImageDraw.Draw(f); fonte(d,'FONTE: MAGIC.GG · FINAL DE 02/02/2026'); artes(d,*(('Superior Spider-Man: Carlos Dattoli. Deceit: Svetlin Velinov.','© Wizards of the Coast.') if t>=c or t<ch else ())); topo(v,f,t); return f
    dur=round(v.fim+2.6,1); corre('s13',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(ter,'thump',.9),(b,'pop',.8),(nv,'thump',1),(em_,'thump',.8),(c,'pop',.8),(sp,'flick',1),(dc,'flick',1),(lv,'marker',.8),(br,'thump',.8),(la,'thump',1),(fim,'pop',.9)]),[0.5,ch+.3,ter+.6,nv+.4,c+.3,br+.5,dur-.3])
