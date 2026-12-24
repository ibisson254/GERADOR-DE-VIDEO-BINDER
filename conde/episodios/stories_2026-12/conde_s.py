"""Stories do Conde, v2 no design publicado (CM-EP007/008): cabeçalho do Tribunal, arte da carta a toda a largura com o medalhão, carta inteira em grande, créditos por baixo e legenda serifada."""
from motor import *
MUS=f'{R}/conde/musica/tema.mp3'; AY,AH=386,850; CY=AY+AH//2; LY=1432
def base(d,cred):
    for i,l in enumerate(cred.split('\n')+[CRED]): d.text((W/2,AY+AH+34+i*30),l,font=cabe(d,l,'lorar',23,1000),fill=GREY,anchor='mm')
    d.text((W/2,1872),'@binder_vision',font=F('lorar',24),fill=GREY,anchor='mm')
def leg(v,d,t): v.legenda(d,t,LY,F('lora',62),INK,BORDO,(190,184,172),lh=74,maxw=980)
def gancho(d,s,y=1572): d.text((W/2,y),s,font=cabe(d,s,'lorai',50,980),fill=INK,anchor='mm')
@lru_cache(None)
def _arte(k):
    im=Image.open(f'arte/{k}.jpg').convert('RGB'); s=max(W*1.16/im.width,AH*1.16/im.height); return im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
def arte(f,k,z,px=.5,py=.5):
    """arte a toda a largura; z de 1 a 1,16 aproxima"""
    im=_arte(k); s=1.16/z; w,h=W*s/1.16*1.16,AH*s; w=W*s; x,y=(im.width-w)*px,(im.height-h)*py
    f.paste(im.resize((W,AH),Image.BICUBIC,box=(x,y,x+w,y+h)),(0,AY)); d=ImageDraw.Draw(f); d.line((0,AY,W,AY),fill=INK,width=4); d.line((0,AY+AH,W,AY+AH),fill=INK,width=4)
def med(f,q,amp,cx=150,cy=1060,w=236): cola(f,conde(q,w,round(w*268/236)),cx,cy,1,1+.03*amp)
def etq(f,g,p,cx,cy,t,t0):
    if t<t0: return
    q=ease((t-t0)/.22); im=Image.new('RGBA',(360,210),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((3,3,356,206),12,fill=PAPER+(255,),outline=INK+(255,),width=5); d.text((180,84),g,font=cabe(d,g,'lora',80,320),fill=BORDO,anchor='mm'); d.text((180,162),p,font=cabe(d,p,'lorai',40,320),fill=INK,anchor='mm'); cola(f,im,cx,cy+40*(1-q),q)
CW,CX=590,344
def grande(f,k,t,cor,hl,t0):
    poe(f,k,CX,CY,CW,t,cor,t0-.2,(0,60)); s=CW/744; dx,dy=CX-CW/2,CY-round(CW*1040/744)/2
    if hl: ImageDraw.Draw(f).rectangle((dx+hl[0]*s,dy+hl[1]*s,dx+hl[2]*s,dy+hl[3]*s),outline=BORDO,width=7)
def s08():
    v=Voz('s08','Meus caros apreciadores do *duvidoso…*|um bolo de frutas.|*Indestrutível.*|No fim do seu turno, *sete de dano…*|em *você.*|Por três manas, passa-se *ao próximo.*|Veredito: *culpado.*|Como todo presente *repassado.*')
    BG=cab_conde('processo de Natal  ·  o presente que ninguém quer'); a,b,c,e=v.em('Indestrutível')-.05,v.em('No')-.05,v.em('Por')-.05,v.em('Veredito')-.05; tc=v.em('culpado'); u=v.em('um')-.05
    HL=[(a,b,(62,653,560,692)),(b,c,(62,693,662,758)),(c,e,(62,761,632,830))]
    def q(t,amp):
        f=BG.copy()
        if t<a:
            arte(f,'cake',1+.05*ease(t/2.5) if t<u else 1.1+.05*ease((t-u)/1.2),.5,.35); med(f,'neutro' if t<u else 'desconfiado',amp); bate(f,carimbo('RÉU · 2006',380,140,62),850,1120,t,-1,-6)
        elif t<e:
            grande(f,'cake',t,(98,170,96),[r for x,y,r in HL if x<=t<y][0],a); med(f,'indignado' if t<c else 'desconfiado',amp,868,600,280)
            if t<b: etq(f,'Indestrutível','o bolo e a carta',862,960,t,a)
            elif t<v.em('você')-.05: etq(f,'7 de dano','no fim do turno',862,960,t,v.em('sete')-.05)
            elif t<c: etq(f,'7 de dano','em quem o tem',862,960,t,-1)
            else: etq(f,'3 manas','e muda de dono',862,960,t,c)
        else:
            arte(f,'cake',1.02+.08*ease((t-tc)/3),.5,.35); med(f,'desconfiado',amp); bate(f,carimbo('CULPADO',760,250,140),W/2+40,CY,t,tc,8)
        d=ImageDraw.Draw(f); leg(v,d,t)
        gancho(d,'E você, qual carta devolveria?' if t>v.fim-.3 else 'Ninguém quer este presente.' if t<a else '')
        base(d,'Na tela: Fruitcake Elemental (Happy Holidays, 2006), nº 6.\nArte: Darrell Riche. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.6,1); corre('s08',v,q,dur,dict(musica=MUS,ini=0,db_musica=24,sons=[(u,'flick',.6),(a,'flick',.8),(b,'marker',.6),(c,'flick',.8),(tc,'thump',1.3)]),[0,a+.3,b+1.4,c-.2,c+1,tc+.4,dur-.3])
def s10():
    v=Voz('s10',"Réu da semana: *Sorrow's Path,*|mil novecentos e noventa e *quatro.*|Um terreno que *não dá mana.*|Só serve para trocar *bloqueadores.*|E, a cada vez que vira, fere *o próprio dono*|e todas as *criaturas dele.*|O tribunal *escuta:*|*culpado,* ou *inocente?*")
    BG=cab_conde('réu da semana  ·  The Dark, 1994'); a,b,c,e=v.em('Um')-.05,v.em('Só')-.05,v.em('E')-.05,v.em('O')-.05; o=v.em('culpado'); m=v.em('mil')-.05
    HL=[(a,b,None),(b,c,(98,668,640,770)),(c,e,(98,771,652,872))]
    def q(t,amp):
        f=BG.copy()
        if t<a:
            arte(f,'path',1+.05*ease(t/2) if t<m else 1.1+.05*ease((t-m)/1.6)); med(f,'desconfiado',amp); bate(f,carimbo('RÉU · 1994',420,150,68),830,1110,t,0,-7)
        elif t<e:
            grande(f,'path',t,(150,120,84),[r for x,y,r in HL if x<=t<y][0],a); med(f,'admirado' if t<b else 'neutro' if t<c else 'indignado',amp,868,600,280)
            if t<b: etq(f,'0 mana','é um terreno',862,960,t,v.em('não')-.05)
            elif t<c: etq(f,'Trocar','dois bloqueadores',862,960,t,v.em('trocar')-.05)
            else: etq(f,'2 de dano','no dono' if t<v.em('todas')-.05 else 'no dono e nas criaturas',862,960,t,v.em('fere')-.05)
        else:
            arte(f,'path',1.02+.08*ease((t-e)/4)); med(f,'desconfiado',amp,150,1060); bate(f,carimbo('CULPADO?',600,190,100),560,640,t,o,-6); bate(f,carimbo('INOCENTE?',600,190,96,(62,92,70)),640,880,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Vote. O tribunal acata.' if t>v.fim-.5 else 'Um terreno que fere o dono.' if t<a else '')
        base(d,"Na tela: Sorrow's Path (The Dark, 1994).\nArte: Randy Asplund-Faith. © Wizards of the Coast."); return f
    dur=round(v.fim+2.8,1); corre('s10',v,q,dur,dict(musica=MUS,ini=12,db_musica=24,sons=[(0,'thump',1),(m,'flick',.5),(a,'flick',.7),(b,'flick',.7),(v.em('fere'),'thump',.8),(o,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,a+1,b+1.4,c+1.7,e-.3,o+.4,dur-.3])
def s12():
    v=Voz('s12','Primeiro processo do *ano.*|O réu *não está aqui.*|Está *no seu deck.*|A carta que você *jurou tirar*|em dois mil e *vinte e seis.*|O tribunal *tem memória.*|Diga *o nome dela.*')
    BG=cab_conde('processo de Ano Novo  ·  1º de janeiro de 2027'); a,b,c,e,g=v.em('O')-.05,v.em('Está')-.05,v.em('A')-.05,v.em('O',2)-.05,v.em('Diga')-.05
    @lru_cache(None)
    def mold():
        w,h=860,650; im=Image.new('RGBA',(w+80,h+150),(0,0,0,0)); d=ImageDraw.Draw(im); X=40; Y=130
        d.line((X+w/2,8,X+130,Y),fill=INK+(255,),width=6); d.line((X+w/2,8,X+w-130,Y),fill=INK+(255,),width=6); d.ellipse((X+w/2-11,0,X+w/2+11,22),fill=INK+(255,))
        d.rectangle((X,Y,X+w,Y+h),fill=(232,226,212,255),outline=INK+(255,),width=16); d.rectangle((X+42,Y+42,X+w-42,Y+h-42),fill=PAPER+(255,),outline=INK+(255,),width=4); return im
    def q(t,amp):
        f=BG.copy(); im=mold(); im2=im.rotate(2.2*math.sin(2*math.pi*t/2.4)*math.exp(-t/9),resample=Image.BICUBIC,center=(im.width/2,8)); f.paste(im2,(W//2-im.width//2,400),im2); d=ImageDraw.Draw(f); my=400+130+325
        if t<a: d.text((W/2,my),'?',font=F('lora',round(400*(1+.03*math.sin(2*math.pi*t/1.1)))),fill=(200,194,180),anchor='mm')
        else: bate(f,carimbo('AUSENTE',600,200,118),W/2,my if t<c else my-150,t,v.em('não'),-7)
        if t>=c:
            bate(f,carimbo('JUROU TIRAR',620,170,80,INK),W/2,my+50,t,v.em('jurou'),4); d=ImageDraw.Draw(f)
            if t>=v.em('dois'): d.text((W/2+60,my+215),'em 2026',font=F('lora',92),fill=INK,anchor='mm')
        med(f,'neutro' if t<a else 'desconfiado' if t<e else 'indignado' if t<g else 'desconfiado',amp,160,1100,250); d=ImageDraw.Draw(f); leg(v,d,t)
        gancho(d,'Qual carta você jurou tirar?' if t>v.fim-.4 else 'O réu não está aqui.' if t<b else 'Está no seu deck.'); base(d,'O Conde de Manaforte é um personagem do BINDER.'); return f
    dur=round(v.fim+2.8,1); corre('s12',v,q,dur,dict(musica=MUS,ini=24,db_musica=24,sons=[(v.em('não'),'thump',1.2),(b,'flick',.8),(v.em('jurou'),'thump',1),(v.em('dois'),'marker',.6)]),[0,b-.2,b+.8,c+1.3,e-.2,g-.1,dur-.3])
