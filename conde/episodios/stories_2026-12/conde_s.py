from motor import *
C={}
MUS=f'{R}/conde/musica/tema.mp3'
def base(d,cred):
    for i,l in enumerate(cred.split('\n')+[CRED]): d.text((W/2,1668+i*30),l,font=cabe(d,l,'lorar',23,1000),fill=GREY,anchor='mm')
def leg(v,d,t,y=1290): v.legenda(d,t,y,F('lora',56),INK,BORDO,(190,184,172),lh=68)
# 8 · 25/12 Fruitcake Elemental
def s08():
    v=Voz('s08','Meus caros apreciadores do *duvidoso…*|um bolo de frutas.|*Indestrutível.*|No fim do seu turno, *sete de dano…*|em *você.*|Por três manas, passa-se *ao próximo.*|Veredito: *culpado.*|Como todo presente *repassado.*')
    BG=cab_conde('processo de Natal  ·  o presente que ninguém quer'); a,b,c,e=v.em('Indestrutível')-.05,v.em('No')-.05,v.em('Por')-.05,v.em('Veredito')-.05; tc=v.em('culpado')
    HL=[(a,b,(62,653,560,692)),(b,c,(62,693,662,758)),(c,e,(62,761,632,830))]
    def q(t,amp):
        f=BG.copy(); d=ImageDraw.Draw(f); d.text((W/2,436),'Ninguém quer este presente.',font=F('lorai',52),fill=INK,anchor='mm')
        cx,cy=(W/2-150),826; poe(f,'cake',cx,cy,500,t,(98,170,96))
        cola(f,conde('neutro' if t<a else 'desconfiado' if t<b else 'indignado' if t<e else 'desconfiado'),884,640,1,1+.03*amp)
        if v.em('você')-.05<=t<c: poe_etq(f,'7 de dano','em quem o tem',884,930,t,v.em('sete')-.05)
        elif b<=t<c: poe_etq(f,'7 de dano','no fim do turno',884,930,t,v.em('sete')-.05)
        if t<b and t>=a: poe_etq(f,'Indestrutível','o bolo e a carta',884,930,t,a)
        if c<=t<e: poe_etq(f,'3 manas','e muda de dono',884,930,t,c)
        for x,y,r in HL:
            if x<=t<y: s=500/744; dx,dy=cx-250,cy-round(500*1040/744)/2; ImageDraw.Draw(f).rectangle((dx+r[0]*s,dy+r[1]*s,dx+r[2]*s,dy+r[3]*s),outline=BORDO,width=6)
        bate(f,carimbo('CULPADO',560,190,100),cx,cy+20,t,tc,8)
        d=ImageDraw.Draw(f); leg(v,d,t,1262)
        if t>v.fim-.3: d.text((W/2,1392),'E você, qual carta devolveria?',font=F('lorai',48),fill=INK,anchor='mm')
        base(d,'Na tela: Fruitcake Elemental (Happy Holidays, 2006), nº 6.\nArte: Darrell Riche. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.6,1); corre('s08',v,q,dur,dict(musica=MUS,ini=0,db_musica=24,sons=[(a,'flick',.8),(b,'marker',.6),(c,'flick',.8),(tc,'thump',1.3)]),[0,a+.3,b+1.4,c-.2,c+1,tc+.4,dur-.3])
def poe_etq(f,g,p,cx,cy,t,t0):
    if t<t0: return
    q=ease((t-t0)/.22); im=Image.new('RGBA',(340,190),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((3,3,336,186),12,fill=PAPER+(255,),outline=INK+(255,),width=4); d.text((170,76),g,font=cabe(d,g,'lora',72,300),fill=BORDO,anchor='mm'); d.text((170,146),p,font=cabe(d,p,'lorai',36,300),fill=INK,anchor='mm'); cola(f,im,cx,cy+40*(1-q),q)
# 10 · 30/12 Sorrow's Path
def s10():
    v=Voz('s10',"Réu da semana: *Sorrow's Path,*|mil novecentos e noventa e *quatro.*|Um terreno que *não dá mana.*|Só serve para trocar *bloqueadores.*|E, a cada vez que vira, fere *o próprio dono*|e todas as *criaturas dele.*|O tribunal *escuta:*|*culpado,* ou *inocente?*")
    BG=cab_conde('réu da semana  ·  The Dark, 1994'); a,b,c,e=v.em('Um')-.05,v.em('Só')-.05,v.em('E')-.05,v.em('O')-.05; o=v.em('culpado')
    HL=[(0,0,()),(b,c,(98,668,640,770)),(c,e,(98,771,652,872))]
    def q(t,amp):
        f=BG.copy(); d=ImageDraw.Draw(f); d.text((W/2,436),'Um terreno que fere o dono.',font=F('lorai',52),fill=INK,anchor='mm')
        cx,cy=W/2-150,826; poe(f,'path',cx,cy,500,t,(150,120,84)); cola(f,conde('desconfiado' if t<a else 'admirado' if t<b else 'neutro' if t<c else 'indignado' if t<e else 'desconfiado'),884,640,1,1+.03*amp)
        if a<=t<b: poe_etq(f,'0 mana','é um terreno',884,930,t,v.em('não')-.05)
        if b<=t<c: poe_etq(f,'Trocar','dois bloqueadores',884,930,t,v.em('trocar')-.05)
        if c<=t<e: poe_etq(f,'2 de dano','no dono' if t<v.em('todas')-.05 else 'no dono e nas criaturas',884,930,t,v.em('fere')-.05)
        for x,y,r in HL[1:]:
            if x<=t<y: s=500/744; dx,dy=cx-250,cy-349; ImageDraw.Draw(f).rectangle((dx+r[0]*s,dy+r[1]*s,dx+r[2]*s,dy+r[3]*s),outline=BORDO,width=6)
        bate(f,carimbo('RÉU',300,140,86),884,930,t,.0 if t<a else 99,-7)
        if t>=e: bate(f,carimbo('CULPADO?',330,124,54),874,900,t,o,-6); bate(f,carimbo('INOCENTE?',330,124,51,(62,92,70)),874,1052,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t,1262)
        if t>v.fim-.5: d.text((W/2,1392),'Vote. O tribunal acata.',font=F('lorai',48),fill=INK,anchor='mm')
        base(d,"Na tela: Sorrow's Path (The Dark, 1994). Arte: Randy Asplund-Faith. © Wizards of the Coast."); return f
    dur=round(v.fim+2.8,1); corre('s10',v,q,dur,dict(musica=MUS,ini=12,db_musica=24,sons=[(0,'thump',1),(a,'flick',.7),(b,'flick',.7),(v.em('fere'),'thump',.8),(o,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,a+1,b+1.4,c+1.7,e-.3,o+.4,dur-.3])
# 12 · 01/01 o réu ausente
def s12():
    v=Voz('s12','Primeiro processo do *ano.*|O réu *não está aqui.*|Está *no seu deck.*|A carta que você *jurou tirar*|em dois mil e *vinte e seis.*|O tribunal *tem memória.*|Diga *o nome dela.*')
    BG=cab_conde('processo de Ano Novo  ·  1º de janeiro de 2027'); a,b,c,e,g=v.em('O')-.05,v.em('Está')-.05,v.em('A')-.05,v.em('O',2)-.05,v.em('Diga')-.05
    def moldura(f,cx,cy,rot):
        w,h=560,480; im=Image.new('RGBA',(w+80,h+120),(0,0,0,0)); d=ImageDraw.Draw(im); X=40; Y=100
        d.line((X+w/2,8,X+90,Y),fill=INK+(255,),width=5); d.line((X+w/2,8,X+w-90,Y),fill=INK+(255,),width=5); d.ellipse((X+w/2-9,0,X+w/2+9,18),fill=INK+(255,))
        d.rectangle((X,Y,X+w,Y+h),fill=(232,226,212,255),outline=INK+(255,),width=12); d.rectangle((X+30,Y+30,X+w-30,Y+h-30),fill=PAPER+(255,),outline=INK+(255,),width=3); im2=im.rotate(rot,resample=Image.BICUBIC,center=(X+w/2,8)); f.paste(im2,(round(cx-im.width/2),round(cy-im.height/2)),im2)
    def q(t,amp):
        f=BG.copy(); d=ImageDraw.Draw(f); d.text((W/2,440),'O réu não está aqui.' if t<b else 'Está no seu deck.',font=F('lorai',62),fill=INK if t<b else BORDO,anchor='mm')
        moldura(f,W/2,800,2.2*math.sin(2*math.pi*t/2.4)*math.exp(-t/9)); d=ImageDraw.Draw(f)
        if t<a: d.text((W/2,850),'?',font=F('lora',250),fill=(200,194,180),anchor='mm')
        if a<=t: bate(f,carimbo('AUSENTE',420,150,80),W/2,740 if t<c else 700,t,v.em('não'),-7)
        if t>=c:
            bate(f,carimbo('JUROU TIRAR',440,120,54,INK),W/2,850,t,v.em('jurou'),4); d=ImageDraw.Draw(f)
            if t>=v.em('dois'): d.text((W/2,960),'em 2026',font=F('lora',60),fill=INK,anchor='mm')
        cola(f,conde('neutro' if t<a else 'desconfiado' if t<e else 'indignado' if t<g else 'desconfiado',200,228),900,1080,1,1+.03*amp)
        d=ImageDraw.Draw(f); leg(v,d,t,1262)
        if t>v.fim-.4: d.text((W/2,1392),'Qual carta você jurou tirar?',font=F('lorai',50),fill=INK,anchor='mm')
        base(d,'O Conde de Manaforte é um personagem do BINDER.'); return f
    dur=round(v.fim+2.8,1); corre('s12',v,q,dur,dict(musica=MUS,ini=24,db_musica=24,sons=[(v.em('não'),'thump',1.2),(b,'flick',.8),(v.em('jurou'),'thump',1),(v.em('dois'),'marker',.6)]),[0,b-.2,b+.8,c+1.3,e-.2,g-.1,dur-.3])
