"""Stories do Conde, lote de janeiro de 2027: o processo de One with Nothing, Chimney Imp e Storm Crow. Mesmo desenho do lote de dezembro."""
from conde_s import *
def s14():
    v=Voz('s14','Meus caros apreciadores do *duvidoso…*|uma mana *preta.*|E um só efeito:|descarte *a sua mão.*|A sua. *Não a do outro.*|O réu alega *filosofia:*|quando nada resta,|tudo é *igualmente possível.*|O tribunal *escuta:*|*culpado,* ou *inocente?*')
    BG=cab_conde('réu da semana  ·  Saviors of Kamigawa, 2005'); a,b,c,e=v.em('descarte')-.05,v.em('A',1)-.05,v.em('O')-.05,v.em('O',2)-.05; o=v.em('culpado'); u=v.em('uma')-.05; m=v.em('E')-.05
    HL=[(a,c,(66,722,402,782)),(c,e,(66,780,670,868))]
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'one',1+.05*ease(t/2) if t<u else 1.1+.05*ease((t-u)/1.6),.5,.3); med(f,'desconfiado',amp); bate(f,carimbo('RÉU · 2005',420,150,68),830,1110,t,0,-7)
        elif t<e:
            grande(f,'one',t,(150,90,200),[r for x,y,r in HL if x<=t<y][0],a); med(f,'indignado' if t<b else 'neutro' if t<c else 'admirado',amp,868,600,280)
            if t<b: etq(f,'Mão: 0','nada sobra',862,960,t,v.em('mão')-.05)
            elif t<c: etq(f,'A sua','não a do outro',862,960,t,b)
            else: etq(f,'Filosofia','impressa na carta',862,960,t,v.em('filosofia')-.05)
        else: arte(f,'one',1.02+.08*ease((t-e)/4),.5,.3); med(f,'desconfiado',amp,150,1060); bate(f,carimbo('CULPADO?',600,190,100),560,640,t,o,-6); bate(f,carimbo('INOCENTE?',600,190,96,(62,92,70)),640,880,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Vote. O tribunal acata.' if t>v.fim-.5 else 'Uma carta contra o próprio dono.' if t<a else ''); base(d,'Na tela: One with Nothing (Saviors of Kamigawa, 2005), nº 84.\nArte: Jim Nelson. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.8,1); corre('s14',v,q,dur,dict(musica=MUS,ini=6,db_musica=24,sons=[(0,'thump',1),(u,'flick',.6),(a,'flick',.8),(b,'marker',.6),(c,'flick',.7),(o,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,u+.5,a+1,b+.8,c+1.6,e+.3,dur-.3])
def s15():
    v=Voz('s15','Segundo processo do *ano.*|*Chimney Imp.* Mirrodin.|*Cinco* manas.|Um de *ataque.*|Dois de *resistência.*|Só incomoda alguém *quando morre.*|Veredito: *culpado.*|Por *duas* manas,|existe *um corvo* igual.|Sexta-feira, *ele depõe.*')
    BG=cab_conde('o tribunal volta a reunir  ·  Mirrodin, 2003'); a,b,e,g=v.em('Cinco')-.05,v.em('Só')-.05,v.em('Veredito')-.05,v.em('Por')-.05; at=v.em('Um')-.05; dr=v.em('Dois')-.05; ch=v.em('Chimney')-.05; tc=v.em('culpado'); sx=v.em('Sexta-feira')-.05
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'imp',1+.05*ease(t/1.5) if t<ch else 1.1+.05*ease((t-ch)/1.4)); med(f,'desconfiado',amp); bate(f,carimbo('RÉU · 2003',420,150,68),830,1110,t,0,-7)
        elif t<e:
            hl=(585,50,714,108) if t<at else (560,925,692,1000) if t<b else (62,740,684,910); grande(f,'imp',t,(150,170,60),hl,a); med(f,'admirado' if t<at else 'desconfiado' if t<b else 'indignado',amp,868,600,280)
            if t<at: etq(f,'5 manas','para entrar',862,960,t,a)
            elif t<b: etq(f,'1 / 2','um de ataque' if t<dr else 'dois de resistência',862,960,t,at)
            else: etq(f,'Ao morrer','um incômodo',862,960,t,v.em('morre')-.05)
        elif t<g: arte(f,'imp',1.02+.08*ease((t-tc)/2)); med(f,'desconfiado',amp); bate(f,carimbo('CULPADO',760,250,140),W/2+40,CY,t,tc,8)
        else:
            arte(f,'crow',1.02+.1*ease((t-g)/4)); med(f,'neutro' if t<sx else 'desconfiado',amp); bate(f,carimbo('TESTEMUNHA',660,170,80,INK),620,620,t,v.em('corvo'),-5); bate(f,carimbo('SEXTA-FEIRA',560,160,78),700,1090,t,sx,4)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Que carta você levaria ao tribunal?' if t>v.fim-.4 else 'Cinco manas por isto.' if t<a else ''); base(d,'Na tela: Chimney Imp (Mirrodin, 2003), nº 59.\nArte: Christopher Moeller. © Wizards of the Coast.' if t<g else 'Na tela: Storm Crow (Ninth Edition, 2005), nº 100.\nArte: John Matson. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.6,1); corre('s15',v,q,dur,dict(musica=MUS,ini=18,db_musica=24,sons=[(0,'thump',1),(ch,'flick',.6),(a,'flick',.8),(at,'marker',.6),(b,'flick',.7),(tc,'thump',1.3),(g,'flick',.8),(v.em('corvo'),'thump',.9),(sx,'thump',1)]),[0,a+.5,at+.8,b+1.8,tc+.4,v.em('corvo')+.3,dur-.3])
def s16():
    v=Voz('s16','O tribunal chama *o corvo.*|*Storm Crow.* Duas manas.|O *mesmo corpo* do Imp,|por três *a menos.*|Voa. *E mais nada.*|A internet fez dele *uma lenda.*|Meu caro, meme *não é prova.*|*Culpado,* ou *inocente?*')
    BG=cab_conde('réu da semana  ·  o caso do corvo'); a,b,c,e,g=v.em('Storm')-.05,v.em('O',2)-.05,v.em('Voa')-.05,v.em('A')-.05,v.em('Culpado')-.05; pr=v.em('Meu')-.05
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'crow',1+.06*ease(t/1.5)); med(f,'desconfiado',amp); bate(f,carimbo('RÉU',340,150,90),850,1110,t,0,-7)
        elif t<b: grande(f,'crow',t,(80,130,220),(585,54,712,116),a); med(f,'admirado',amp,868,600,280); etq(f,'2 manas','para entrar',862,960,t,v.em('Duas')-.05)
        elif t<c:
            poe(f,'imp',290,CY-40,470,t,(150,170,60),b); poe(f,'crow',790,CY-40,470,t,(80,130,220),b+.12); m=v.em('três')-.05
            d=ImageDraw.Draw(f)
            for x,s in((290,'1/2 · voa · 5 manas'),(790,'1/2 · voa · 2 manas')): d.text((x,CY+345),s,font=F('lora',40),fill=INK,anchor='mm')
            bate(f,carimbo('− 3 MANAS',520,170,86),W/2,CY-40,t,m,-6)
        elif t<e: grande(f,'crow',t,(80,130,220),(62,712,684,816),-1); med(f,'neutro',amp,868,600,280); etq(f,'Voa','e mais nada',862,960,t,v.em('mais')-.05)
        else:
            arte(f,'crow',1.02+.08*ease((t-e)/5)); med(f,'desconfiado' if t<g else 'indignado',amp,150,1060)
            if t<g: bate(f,carimbo('LENDA' if t<pr else 'MEME NÃO É PROVA',560 if t<pr else 860,180,110 if t<pr else 80,INK),W/2+20,640,t,v.em('lenda') if t<pr else v.em('meme'),-4)
            else: bate(f,carimbo('CULPADO?',600,190,100),560,640,t,g,-6); bate(f,carimbo('INOCENTE?',600,190,96,(62,92,70)),640,880,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Vote. O tribunal acata.' if t>v.fim-.5 else 'O corvo mais famoso do Magic.' if t<a else ''); base(d,'Na tela: Storm Crow (Ninth Edition, 2005) e Chimney Imp (Mirrodin, 2003).\nArtes: John Matson e Christopher Moeller. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.8,1); corre('s16',v,q,dur,dict(musica=MUS,ini=30,db_musica=24,sons=[(0,'thump',1),(a,'flick',.8),(b,'flick',.7),(b+.12,'flick',.7),(v.em('três'),'thump',1),(c,'flick',.6),(v.em('lenda'),'thump',.9),(v.em('meme'),'thump',1),(g,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,a+.9,b+.6,c-.2,c+1,pr+1.2,dur-.3])
