"""Stories do Conde, terceiro lote (11, 13 e 15/01/2027): Shahrazad, Great Wall e Goblin Game. Mesmo desenho publicado."""
from conde_s import *
from conde_s import _arte
@lru_cache(None)
def _quadro_arte(k,w):
    im=_arte(k); h=round(w*AH/W); s=min(im.width/W,im.height/AH); x,y=(im.width-W*s)/2,(im.height-AH*s)/2
    o=im.resize((w,h),Image.LANCZOS,box=(x,y,x+W*s,y+AH*s)); ImageDraw.Draw(o).rectangle((0,0,w-1,h-1),outline=PAPER,width=8); ImageDraw.Draw(o).rectangle((8,8,w-9,h-9),outline=INK,width=4); return o
def dentro(f,k,t,ts):
    """a partida dentro da partida: a mesma arte oficial, inteira, repetida cada vez menor"""
    for i,t0 in enumerate(ts):
        if t>=t0:
            q=ease((t-t0)/.25); w=round(W*(.74,.5,.3)[i]*(1.25-.25*q)); cola(f,_quadro_arte(k,w-w%4).convert('RGBA'),W/2,CY,q)
def s19():
    v=Voz('s19','O próximo réu *se multiplica.*|*Shahrazad,* 1993.|*Duas* manas.|Ela abre *outra partida…*|dentro *da sua partida.*|Quem não vence a segunda,|perde *metade da vida* na primeira.|Está *banida* em Commander.|O tribunal *escuta:*|*culpada,* ou *inocente?*')
    BG=cab_conde('réu da semana  ·  Arabian Nights, 1993'); a,b,c,e,g=v.em('Duas')-.05,v.em('Ela')-.05,v.em('Quem')-.05,v.em('Está')-.05,v.em('O',2)-.05; sh=v.em('Shahrazad')-.05; de=v.em('dentro')-.05; me=v.em('metade')-.05; o=v.em('culpada')
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'shah',1+.05*ease(t/1.5) if t<sh else 1.1+.05*ease((t-sh)/1.4)); med(f,'desconfiado',amp); bate(f,carimbo('RÉU · 1993',420,150,68),830,1110,t,0,-7)
        elif t<b: grande(f,'shah',t,(225,215,190),(600,36,680,88),a); med(f,'admirado',amp,868,600,280); etq(f,'2 manas','para entrar',862,960,t,a)
        elif t<c: arte(f,'shah',1.02); dentro(f,'shah',t,(b+.15,de,de+.45)); med(f,'indignado',amp,150,1090)
        elif t<e: grande(f,'shah',t,(225,215,190),(90,786,660,856),-1); med(f,'indignado',amp,868,600,280); etq(f,'− metade','da vida, na primeira',862,960,t,me)
        elif t<g: arte(f,'shah',1.04+.06*ease((t-e)/2)); med(f,'desconfiado',amp); bate(f,carimbo('BANIDA\nEM COMMANDER',840,300,86),W/2+40,CY,t,v.em('banida'),6)
        else: arte(f,'shah',1.02+.08*ease((t-g)/4)); med(f,'desconfiado',amp,150,1060); bate(f,carimbo('CULPADA?',600,190,100),560,640,t,o,-6); bate(f,carimbo('INOCENTE?',600,190,96,(62,92,70)),640,880,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Vote. O tribunal acata.' if t>v.fim-.5 else 'A carta que abre outra partida.' if t<a else ''); base(d,'Na tela: Shahrazad (Arabian Nights, 1993), nº 10.\nArte: Kaja Foglio. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.8,1); corre('s19',v,q,dur,dict(musica=MUS,ini=6,db_musica=24,sons=[(0,'thump',1),(sh,'flick',.6),(a,'flick',.8),(b+.15,'thump',.8),(de,'thump',.8),(de+.45,'thump',.8),(c,'flick',.7),(me,'marker',.7),(v.em('banida'),'thump',1.2),(o,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,sh+.6,a+.5,de+.9,me+.6,v.em('banida')+.4,dur-.3])
P4=('pw3','pw4','pw2','pw1')
def s20():
    v=Voz('s20','Veredito de hoje: *Great Wall.*|A *Grande Muralha.*|*Três* manas.|Ela faz uma coisa:|anula a *travessia de planícies.*|Em mais de *trinta anos,*|*quatro criaturas* nasceram com isso.|*Quatro.*|Uma muralha *inteira…*|contra quatro *visitantes.*|*Culpada.*|Por *excesso de zelo.*')
    BG=cab_conde('leitura do veredito  ·  Legends, 1994'); a,b,c,e,g=v.em('Três')-.05,v.em('Ela')-.05,v.em('Em')-.05,v.em('Uma')-.05,v.em('Culpada')-.02; an=v.em('anula')-.05; n=v.em('quatro')-.05; Q=v.em('Quatro')-.05; vi=v.em('contra')-.05; gm=v.em('A')-.05
    def quatro(f,t,t0,y=CY-40,w=246):
        for i,k in enumerate(P4): poe(f,k,150+i*260,y,w,t,(225,205,150),t0+i*.14,(0,90))
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'wall',1+.05*ease(t/2) if t<gm else 1.1+.05*ease((t-gm)/1.4),.3,.4); med(f,'neutro',amp); bate(f,carimbo('RÉ · 1994',400,150,68),830,1110,t,0,-7)
        elif t<c:
            grande(f,'wall',t,(225,215,190),(560,36,680,90) if t<b else None if t<an else (90,668,650,824),a); med(f,'admirado' if t<b else 'neutro' if t<an else 'desconfiado',amp,868,600,280)
            if t<b: etq(f,'3 manas','para entrar',862,960,t,a)
            elif t>=an: etq(f,'Só isto','e mais nada',862,960,t,an)
        elif t<e:
            quatro(f,t,n); med(f,'desconfiado' if t<Q else 'indignado',amp,160,1080)
            d=ImageDraw.Draw(f)
            if t<n: d.text((W/2,CY-60),'1994 a 2026',font=F('lora',130),fill=INK,anchor='mm')
            else: bate(f,carimbo('QUATRO',560,190,104),W/2+60,1080,t,Q,-5)
        elif t<g:
            arte(f,'wall',1.02+.06*ease((t-e)/3),.3,.4)
            if t>=vi: quatro(f,t,vi,CY+60,200)
            med(f,'indignado',amp,160,1110)
        else: arte(f,'wall',1.02+.08*ease((t-g)/3),.3,.4); med(f,'desconfiado',amp); bate(f,carimbo('CULPADA',760,250,140),W/2+40,CY-60,t,v.em('Culpada'),8); bate(f,carimbo('EXCESSO DE ZELO',620,130,60,INK),W/2+70,CY+180,t,v.em('excesso'),-3)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Que carta trabalha demais por nada?' if t>v.fim-.4 else 'Uma muralha inteira para quê?' if t<a else '')
        base(d,'Na tela: Righteous Avengers, Graceful Antelope (Heather Hudson),\nZodiac Rooster (Ai Desheng), Boggart Arsonists (Jesper Ejsing). © Wizards of the Coast.' if c<=t<e or vi<=t<g else 'Na tela: Great Wall (Legends, 1994), nº 17.\nArte: Sandra Everingham. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.6,1); corre('s20',v,q,dur,dict(musica=MUS,ini=18,db_musica=24,sons=[(0,'thump',1),(gm,'flick',.6),(a,'flick',.8),(an,'marker',.7)]+[(n+i*.14,'flick',.6) for i in range(4)]+[(Q,'thump',1),(vi,'flick',.8),(v.em('Culpada'),'thump',1.3),(v.em('excesso'),'thump',.9)]),[0,a+.5,an+1.2,c+.8,Q+.4,vi+1,v.em('excesso')+.5,dur-.3])
def s21():
    v=Voz('s21','O réu trouxe *a própria plateia.*|*Goblin Game.*|*Sete* manas.|Cada jogador *esconde objetos.*|Todos mostram *juntos.*|Cada objeto custa *um ponto de vida.*|E quem mostrar *menos…*|perde *metade* do que restou.|Carta de Magic,|ou *festa infantil?*|*Culpado,* ou *inocente?*')
    BG=cab_conde('réu da semana  ·  Planeshift, 2001'); a,b,to,c,e,g,k=v.em('Sete')-.05,v.em('Cada')-.05,v.em('Todos')-.05,v.em('Cada',2)-.05,v.em('E')-.05,v.em('Carta')-.05,v.em('Culpado')-.05; gg=v.em('Goblin')-.05; fe=v.em('festa')-.05; me=v.em('metade')-.05
    HL=[(a,b,(568,40,688,94)),(b,to,(86,646,650,676)),(to,c,(86,676,480,708)),(c,e,(86,708,660,772)),(e,g,(86,756,680,836))]
    def q(t,amp):
        f=BG.copy()
        if t<a: arte(f,'ggame',1+.05*ease(t/1.6) if t<gg else 1.1+.05*ease((t-gg)/1.4),.5,.25); med(f,'desconfiado',amp); bate(f,carimbo('RÉU · 2001',420,150,68),830,1110,t,0,-7)
        elif t<g:
            grande(f,'ggame',t,(220,90,60),[r for x,y,r in HL if x<=t<y][0],a); med(f,'admirado' if t<b else 'neutro' if t<c else 'desconfiado' if t<e else 'indignado',amp,868,600,280)
            if t<b: etq(f,'7 manas','para entrar',862,960,t,a)
            elif t<to: etq(f,'Esconder','pelo menos um',862,960,t,b)
            elif t<c: etq(f,'Mostrar','ao mesmo tempo',862,960,t,to)
            elif t<e: etq(f,'− 1 de vida','por objeto',862,960,t,c)
            else: etq(f,'− metade','quem mostrou menos',862,960,t,me)
        else:
            arte(f,'ggame',1.02+.08*ease((t-g)/5),.5,.25); med(f,'desconfiado' if t<k else 'indignado',amp,150,1060)
            if t<k: bate(f,carimbo('FESTA INFANTIL?',860,190,86,INK),W/2+20,640,t,fe,-4)
            else: bate(f,carimbo('CULPADO?',600,190,100),560,640,t,k,-6); bate(f,carimbo('INOCENTE?',600,190,96,(62,92,70)),640,880,t,v.em('inocente'),5)
        d=ImageDraw.Draw(f); leg(v,d,t); gancho(d,'Vote. O tribunal acata.' if t>v.fim-.5 else 'Sete manas para brincar de esconder.' if t<a else ''); base(d,'Na tela: Goblin Game (Planeshift, 2001), nº 61.\nArte: DiTerlizzi. © Wizards of the Coast.'); return f
    dur=round(v.fim+2.8,1); corre('s21',v,q,dur,dict(musica=MUS,ini=30,db_musica=24,sons=[(0,'thump',1),(gg,'flick',.6),(a,'flick',.8),(b,'marker',.6),(to,'flick',.7),(c,'marker',.6),(me,'thump',1),(fe,'thump',1),(k,'thump',1.1),(v.em('inocente'),'thump',1.1)]),[0,a+.5,b+.8,c+1,me+.5,fe+.5,dur-.3])
