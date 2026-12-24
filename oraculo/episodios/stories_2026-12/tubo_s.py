from motor import *
MUS=f'{R}/oraculo/musica/tubo_tema.mp3'
def leg(v,d,t,y=1215): v.legenda(d,t,y,F('geist',54),BR,AM,(110,125,140),lh=68,caixa=(9,13,26))
def titulo(f,s,t,t0,y=380,cor=BR,tam=104):
    if t<t0: return
    q=ease((t-t0)/.2); d=ImageDraw.Draw(f); rico(d,(W/2,y+24*(1-q)),s,cabe(d,s,'geist',tam,960),cor,VERDE)
def cred(d,*L):
    for i,l in enumerate(L+(CRED,)): d.text((W/2,1668+i*30),l,font=cabe(d,l,'geist',23,1010),fill=CZ,anchor='mm')
def mini(f,k,cx,cy,w,t,t0,cor,rot=None): poe(f,k,cx,cy,w,t,cor,t0)
PR,AZ,VR,IN,DO=(150,96,210),(70,150,255),(90,190,100),(180,195,205),(205,170,90)
# 9 · o que mudou no Commander
def s09():
    v=Voz('s09','O Commander *mudou.*|Catorze de dezembro.|*Griselbrand* e *Sylvan Primordial* voltaram.|No bracket três: até *três Game Changers*|e *nenhuma* mana rápida.|*Sol Ring* continua livre.|Entraram *oito* cartas na lista,|além das duas. Saíram *quatro.*|Sua mesa *já combinou?*',cps=13)
    b,c=v.em('No')-.06,v.em('Entraram')-.06; g=v.em('Griselbrand'); y=v.em('Sylvan'); fim=v.em('Sua')-.05; so=v.em('Saíram')-.05
    E8=[('entomb',PR),('dc',PR),('tp',PR),('kit',AZ),('md',AZ),('opal',IN),('amber',IN),('gem',DO)]; S4=['bio','cv','sph','pan']
    def q(t,amp):
        f=chuva(t); d=ImageDraw.Draw(f); n=1 if t<b else 2 if t<c else 3; cab_tubo(d,'',n,3)
        if n==1:
            titulo(f,'O COMMANDER *MUDOU*',t,-9); d.text((W/2,470),'14/12/2026 · fonte: magic.wizards.com',font=F('mono',31),fill=CZ,anchor='mm'); poe(f,'gris',296,780,380,t,PR,-9 if t<g else g,(0,-20)); poe(f,'sylv',784,780,380,t,VR,-9 if t<y else y,(0,-20))
            for x,t0 in((296,g),(784,y)):
                if t>=t0: s=1+.35*(1-ease((t-t0)/.2)); im=Image.new('RGBA',(300,80),(0,0,0,0)); dd=ImageDraw.Draw(im); dd.rounded_rectangle((0,0,299,79),16,fill=VERDE+(255,)); dd.text((150,40),'VOLTOU',font=F('geist',52),fill=NAVY,anchor='mm'); cola(f,im,x,1098,1,s)
        elif n==2:
            titulo(f,'BRACKET 3: *CLASH*',t,b); L=[('3','Game Changers, no máximo',AM,v.em('três',2)),('0','mana rápida',VERM,v.em('nenhuma'))]
            d=ImageDraw.Draw(f)
            for i,(a,s,cor,t0) in enumerate(L):
                if t>=t0-.05:
                    q_=ease((t-t0+.05)/.2); y0=590+i*190; d.rounded_rectangle((60,y0-80,W-60,y0+80),20,fill=(24,32,56),outline=cor,width=4); d.text((150,y0),a,font=F('geist',round(150*(1.3-.3*q_))),fill=cor,anchor='mm'); d.text((250,y0),s,font=cabe(d,s,'geist',58,740),fill=BR,anchor='lm')
            t0=v.em('Sol')-.05
            if t>=t0: poe(f,'sol',250,1010,170,t,IN,t0); d=ImageDraw.Draw(f); d.text((370,985),'SOL RING',font=F('geist',62),fill=BR,anchor='lm'); d.text((370,1045),'fora da conta da mana rápida',font=F('geist',38),fill=VERDE,anchor='lm')
        else:
            titulo(f,'*+8* GAME CHANGERS' if t<so else '*−4* GAME CHANGERS',t,c if t<so else so)
            if t<so:
                for i,(k,cor) in enumerate(E8): poe(f,k,162+(i%4)*252,620+(i//4)*338,224,t,cor,c+.1+i*.12)
            else:
                for i,k in enumerate(S4): poe(f,k,(296,784)[i%2],630+(i//2)*0+(0 if i<2 else 0),0,t,IN) if False else poe(f,k,162+i*252,790,236,t,[VR,DO,AZ,IN][i],so+i*.1)
                d=ImageDraw.Draw(f); d.text((W/2,1010),'saíram da lista',font=F('geist',46),fill=CZ,anchor='mm')
        poe_tubo(f,250,1462,.52,amp,t); d=ImageDraw.Draw(f); leg(v,d,t)
        if t>=fim: d.text((735,1330),'JÁ COMBINOU',font=F('geist',62),fill=BR,anchor='mm'); d.text((735,1396),'NA SUA MESA?',font=F('geist',62),fill=AM,anchor='mm')
        cred(d,*(('Griselbrand: Igor Kieryluk. Sylvan Primordial: Stephan Martiniere. © Wizards of the Coast.',) if n==1 else ('Sol Ring: Titus Lunter. © Wizards of the Coast. Fonte: Commander Brackets, 14/12/2026.',) if n==2 else ('Artes: S. McKinnon, R. Alexander, A. Rex, C. White, R. Swanland, V. Bağa, S. Belledin, M. Pilcerova.',) if t<so else ('Artes: R. Spears, E. Peterson, M. Zug, G. Angus. © Wizards of the Coast.',))); return f
    dur=round(v.fim+2.6,1); corre('s09',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(g,'flick',1),(y,'flick',1),(b,'zap' if False else 'pop',.9),(v.em('três',2),'marker',.8),(v.em('nenhuma'),'thump',.8),(v.em('Sol'),'flick',.9),(c,'pop',.9)]+[(c+.1+i*.12,'flick',.5) for i in range(8)]+[(so,'thump',.9)]),[0,y+.4,b+1.7,c-.3,c+1.3,so+.7,dur-.3])
# 11 · retrospectiva 2026
def s11():
    v=Voz('s11','Quatro títulos. *Dois mil e vinte e seis.*|Fevereiro, Richmond: *Christoffer Larsen.*|Maio, Las Vegas: *Nathan Steuer.*|Julho, Amsterdã: *Yuuki Ichikawa.*|Novembro, Atlanta: *Stefan Schütz,*|campeão *mundial.*|Três a *zero.*|Qual dessas finais *você viu?*',cps=13)
    P=[('FEV','Christoffer Larsen','Pro Tour Lorwyn Eclipsed · Richmond','Fevereiro'),('MAI','Nathan Steuer','Pro Tour Secrets of Strixhaven · Las Vegas','Maio'),('JUL','Yuuki Ichikawa','Pro Tour Marvel Super Heroes · Amsterdã','Julho'),('NOV','Stefan Schütz','Mundial 32 · Atlanta','Novembro')]
    T_=[v.em(p[3])-.05 for p in P]; b,c=T_[1],T_[3]; fim=v.em('Qual')-.05; z=v.em('Três')-.05
    def linha(d,i,y,t,h=190,on=True):
        q_=ease((t-T_[i])/.25)
        if t<T_[i]: d.rounded_rectangle((60,y-h/2,W-60,y+h/2),20,outline=(50,66,96),width=3); d.text((160,y),P[i][0],font=F('mono',56),fill=(60,78,110),anchor='mm'); return
        cor=VERDE if on else (60,110,95); d.rounded_rectangle((60,y-h/2,W-60,y+h/2),20,fill=(20,30,54),outline=cor,width=5 if on else 3); d.text((160,y),P[i][0],font=F('mono',56),fill=cor,anchor='mm'); x=268+60*(1-q_); d.text((x,y-26),P[i][1],font=cabe(d,P[i][1],'geist',68,730),fill=BR,anchor='lm'); d.text((x,y+40),P[i][2],font=cabe(d,P[i][2],'geist',36,730),fill=CZ,anchor='lm')
    def q(t,amp):
        f=chuva(t); d=ImageDraw.Draw(f); n=1 if t<b else 2 if t<c else 3; cab_tubo(d,'',n,3); titulo(f,'*4* CAMPEÕES DE *2026*' if n<3 else 'CAMPEÃO *MUNDIAL*',t,-9 if n<3 else c); d=ImageDraw.Draw(f)
        if n<3:
            for i in range(4): linha(d,i,540+i*174,t,156,i==max([j for j in range(4) if t>=T_[j]],default=0))
        else:
            q_=ease((t-c)/.25); d.rounded_rectangle((60,480,W-60,1080),26,fill=(20,30,54),outline=AM,width=6); d.text((W/2,585),'STEFAN SCHÜTZ',font=cabe(d,'STEFAN SCHÜTZ','geist',round(112*(1.15-.15*q_)),900),fill=BR,anchor='mm'); d.text((W/2,680),'Magic World Championship 32',font=F('geist',46),fill=CZ,anchor='mm'); d.text((W/2,740),'Atlanta · 13 a 15 de novembro de 2026',font=F('geist',38),fill=CZ,anchor='mm')
            if t>=z: s=1+.4*(1-ease((t-z)/.2)); d.text((W/2,890),'3 × 0',font=F('geist',round(190*s)),fill=AM,anchor='mm')
            if t>=z: d.text((W/2,1022),'na final, contra Eduardo Sajgalik',font=F('geist',40),fill=BR,anchor='mm')
        poe_tubo(f,250,1462,.52,amp,t); d=ImageDraw.Draw(f); leg(v,d,t)
        if t>=fim: d.text((735,1330),'QUAL FINAL',font=F('geist',66),fill=BR,anchor='mm'); d.text((735,1400),'VOCÊ VIU?',font=F('geist',66),fill=AM,anchor='mm')
        cred(d,'Fonte: magic.gg, relatos das quatro finais. Consulta: 24/12/2026.'); return f
    dur=round(v.fim+2.6,1); corre('s11',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1)]+[(x,'pop',.9) for x in T_]+[(z,'thump',1.1)]),[0,T_[0]+.8,T_[1]+1,T_[2]+1,c+1,z+.5,dur-.3])
# 13 · uma decisão, um erro, uma virada
def s13():
    v=Voz('s13','Final de *Pro Tour.* Jogo dois.|*Christoffer Larsen* fica com a mão|de *um terreno só.*|O segundo terreno *não veio.*|*Portolan* empata a final.|Quinto jogo: *Superior Spider-Man*|copia *Deceit*|e leva a última carta boa *da mão dele.*|Portolan compra *em branco.*|*Larsen* campeão.|*Você* ficava com essa mão?',cps=13)
    b,c=v.em('O')-.06,v.em('Quinto')-.06; ter=v.em('um')-.05; nv=v.em('não')-.05; em_=v.em('Portolan')-.05; sp=v.em('Superior')-.05; dc=v.em('copia')-.05; lv=v.em('leva')-.05; br=v.em('Portolan',2)-.05; la=v.em('Larsen',2)-.05; fim=v.em('Você')-.05
    def verso(d,x,y,w,cor=(60,74,110),txt=''):
        h=w*1.4; d.rounded_rectangle((x,y,x+w,y+h),w*.08,fill=(24,32,56),outline=cor,width=5); d.text((x+w/2,y+h/2),txt,font=F('geist',int(w*.42)),fill=cor,anchor='mm')
    def q(t,amp):
        f=chuva(t); d=ImageDraw.Draw(f); n=1 if t<b else 2 if t<c else 3; cab_tubo(d,'',n,3)
        titulo(f,['','A *DECISÃO*','O *PREÇO*','A *VIRADA*'][n],t,[0,-9,b,c][n]); d=ImageDraw.Draw(f); d.text((W/2,470),['','Pro Tour Lorwyn Eclipsed · final, jogo 2','final, jogo 2','final, jogo 5'][n],font=F('geist',40),fill=CZ,anchor='mm')
        if n==1:
            for i in range(6):
                on=i==0; x=76+i*158; verso(d,x,640+(0 if not(on and t>=ter) else -34),138,VERDE if on else (90,104,140),'T' if on else '?')
            d.text((W/2,930),'1 TERRENO' if t>=ter else 'A MÃO DE LARSEN',font=F('geist',92 if t>=ter else 64),fill=AM if t>=ter else BR,anchor='mm'); d.text((W/2,1010),'depois de mulligan (esquema, não é a mão exata)',font=F('geist',36),fill=CZ,anchor='mm')
        elif n==2:
            verso(d,250,560,250,VERDE,'T'); 
            if t<nv: verso(d,580,560,250,(90,104,140),'?')
            else: s=1+.3*(1-ease((t-nv)/.2)); verso(d,580,560,250,VERM,''); d.text((705,735),'×',font=F('geist',round(260*s)),fill=VERM,anchor='mm')
            if t>=em_: d.rounded_rectangle((60,945,W-60,1085),20,fill=(20,30,54),outline=AM,width=5); d.text((W/2,1015),'PORTOLAN EMPATA A FINAL',font=cabe(d,'PORTOLAN EMPATA A FINAL','geist',70,880),fill=AM,anchor='mm')
            else: d.text((W/2,1000),'turno 2',font=F('geist',64),fill=BR,anchor='mm')
        else:
            poe(f,'spid',296 if t>=dc else 540,770,376,t,PR if t<dc else AZ,sp); poe(f,'deceit',784,770,376,t,AZ,dc,(140,0)); d=ImageDraw.Draw(f)
            if t>=dc: d.ellipse((492,742,588,838),fill=AM); d.text((540,788),'=',font=F('geist',80),fill=NAVY,anchor='mm')
            tx,t0=(('LARSEN CAMPEÃO',la) if t>=la else ('COMPROU EM BRANCO',br) if t>=br else ('LEVA A ÚLTIMA CARTA BOA',lv) if t>=lv else ('',9e9))
            if t>=t0: s=1+.15*(1-ease((t-t0)/.2)); im=Image.new('RGBA',(960,92),(0,0,0,0)); dd=ImageDraw.Draw(im); dd.rounded_rectangle((0,0,959,91),20,fill=(VERDE if t>=la else AM)+(255,)); dd.text((480,46),tx,font=cabe(dd,tx,'geist',64,900),fill=NAVY,anchor='mm'); cola(f,im,W/2,1098,1,s)
        poe_tubo(f,250,1462,.52,amp,t); d=ImageDraw.Draw(f); leg(v,d,t)
        if t>=fim: d.text((735,1330),'VOCÊ FICAVA',font=F('geist',62),fill=BR,anchor='mm'); d.text((735,1398),'COM A MÃO?',font=F('geist',62),fill=AM,anchor='mm')
        cred(d,*(('Superior Spider-Man: Carlos Dattoli. Deceit: Svetlin Velinov. © Wizards of the Coast.',) if n==3 else ()),'Fonte: magic.gg, final do Pro Tour Lorwyn Eclipsed (02/02/2026).'); return f
    dur=round(v.fim+2.6,1); corre('s13',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(ter,'marker',.8),(b,'pop',.8),(nv,'thump',1),(em_,'pop',.8),(c,'pop',.8),(sp,'flick',1),(dc,'flick',1),(lv,'marker',.8),(la,'thump',1)]),[0,ter+.6,nv+.4,em_+.5,dc+.5,br+.5,dur-.3])
