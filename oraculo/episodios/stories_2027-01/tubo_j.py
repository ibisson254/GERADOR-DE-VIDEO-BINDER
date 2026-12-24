"""Stories do TUBO, lote de janeiro de 2027: o Mundial de 1994 e o Lightning Helix de Honolulu. Mesmo desenho do lote de dezembro."""
from tubo_s import *
BRC=(225,215,185)
def s17():
    v=Voz('s17','O *primeiro* campeão mundial.|Milwaukee, *1994.*|*Zak Dolan,* com Serra Angel e *Stasis.*|Perdeu o primeiro jogo: *ficou a zero.*|Ganhou *o segundo.*|No terceiro, terminou com *trinta e cinco* de vida.|*Dois a um.* Campeão.|Com que deck *você começou?*',cps=13)
    b,c,g=v.em('Perdeu')-.06,v.em('No')-.06,v.em('Dois')-.06; z=v.em('Zak')-.05; st=v.em('Stasis')-.05; se=v.em('Serra')-.05; se2=v.em('Ganhou')-.05; tr=v.em('trinta')-.05; fim=v.em('Com')-.06; ml=v.em('Milwaukee')-.05
    def q(t,amp):
        if t>=fim: f=robo(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f)
        if t<b:
            if t<z: poe(f,'serra',282,860,470,t,BRC,-1); poe(f,'stasis',798,860,470,t,AZ,-1); selo(f,'1994',W/2,1290,t,ml,-4,150,PH)
            else:
                d.text((W/2,555),'ZAK DOLAN',font=I(110),fill=BRA,anchor='mm'); poe(f,'serra',282,960,450,t,BRC,z if t<se else -1); poe(f,'stasis',798,960,450,t,AZ,st)
        else:
            d.text((60,505),'FINAL · 1994 · MILWAUKEE',font=J(46),fill=EM_,anchor='lm')
            for i,(a,x,y_,s,t0) in enumerate((('JOGO 1','0','13','PERDEU',b),('JOGO 2','12','0','GANHOU',se2),('JOGO 3','35','10','GANHOU',tr if t>=c else c))):
                y=665+i*225; on=t>=t0; cor=(RED if i==0 else PH) if on else (40,60,64); painel(d,(60,y-100,W-60,y+100),cor,5 if on else 3); d.text((100,y),a,font=J(44),fill=BRA if on else (70,92,98),anchor='lm')
                if on: k=ease((t-t0)/.2); d.text((560,y),x+' × '+y_,font=I(round(120*(1.25-.25*k))),fill=cor,anchor='mm'); d.text((980,y),s,font=I(44),fill=cor,anchor='rm')
                else: d.text((560,y),'? × ?',font=I(110),fill=(70,92,98),anchor='mm')
            d.text((W/2,1252),'VIDA NO FIM: DOLAN × LESTRÉE',font=J(36),fill=CI,anchor='mm')
            if t>=g: selo(f,'2 × 1',W/2,1368,t,g,-3,96,PH)
        d=ImageDraw.Draw(f); fonte(d,'FONTE: MTG.WIKI, MUNDIAL DE 1994 · 24/12/2026'); artes(d,*(('Serra Angel: Douglas Shuler. Stasis: Fay Jones.','© Wizards of the Coast. Impressões da Revised, 1994.') if t<b else ())); topo(v,f,t); return f
    dur=round(v.fim+2.6,1); corre('s17',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(ml,'thump',1),(z,'pop',.8),(st,'flick',1),(b,'thump',1),(se2,'pop',.9),(tr,'thump',1),(g,'thump',1.1),(fim,'pop',.9)]),[0,ml+.5,st+.5,b+1.2,tr+.5,g+.6,dur-.3])
def s18():
    v=Voz('s18','*Dezesseis mil dólares* numa compra.|Honolulu, *2006.* Semifinal, *jogo cinco.*|*Craig Jones* está quase morto.|Na mão, *Char:* quatro de dano.|Na criatura, ou *na cara?*|Ele escolhe *a cara.*|E compra *do topo…*|*Lightning Helix.*|*Três* de dano. Está *na final.*|Você miraria *onde?*',cps=13)
    h=v.em('Honolulu')-.05; cj=v.em('Craig')-.05; n=v.em('Na')-.06; cr=v.em('Na',2)-.05; el=v.em('Ele')-.05; tp=v.em('E')-.06; lh=v.em('Lightning')-.05; td=v.em('Três')-.05; ff=v.em('final')-.3; fim=v.em('Você')-.06; ca=v.em('cara',2)-.05
    def verso(f,cx,cy,w,s=1): cola(f,VB(w),cx,cy,1,s)
    def q(t,amp):
        if t>=fim: f=robo(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f); d.text((60,505),'PRO TOUR HONOLULU 2006 · SEMIFINAL',font=cb(d,'PRO TOUR HONOLULU 2006 · SEMIFINAL',J,46,960),fill=EM_,anchor='lm')
        if t<cj:
            verso(f,W/2,905,460,1+.02*math.sin(t*5)); selo(f,'US$ 16.000' if t<h else 'JOGO 5',W/2,1290,t,.15 if t<h else v.em('jogo')-.05,-4,120,PH)
        elif t<n:
            d.text((W/2,700),'CRAIG',font=I(170),fill=BRA,anchor='mm'); d.text((W/2,870),'JONES',font=I(170),fill=BRA,anchor='mm'); selo(f,'QUASE MORTO',W/2,1120,t,v.em('quase')-.05,-4,84,RED)
        elif t<tp:
            poe(f,'char',300,895,430,t,(230,80,50),n)
            d=ImageDraw.Draw(f)
            for i,(s,t0) in enumerate((('CRIATURA',cr),('CARA',v.em('cara')-.05))):
                y=740+i*240; on=t>=t0; win=t>=ca and i==1; cor=PH if win else (EM_ if on else (40,60,64)); 
                if t>=ca and i==0: cor=(40,60,64); 
                painel(d,(570,y-95,W-40,y+95),cor,8 if win else 4); d.text((805,y),s if on else '?',font=cb(d,s,I,76,430),fill=PH if win else BRA if on and not(t>=ca) else (70,92,98),anchor='mm')
            if t<cr: selo(f,'4 DE DANO',W/2,1290,t,v.em('quatro')-.05,-4,110,PH)
            elif t>=ca: numero(f,'7 − 4 = 3','VIDA DO OLIVIER RUEL',t,ca,1330)
        elif t<lh: k=(t-tp)/max(.1,lh-tp); verso(f,W/2,1200-300*ease(k),470,1+.03*math.sin(t*18))
        else:
            poe(f,'helix',W/2,905,480,t,(235,180,80),lh,(0,40))
            if t>=td: numero(f,'3 − 3 = 0','JONES ESTÁ NA FINAL' if t>=ff else 'EXATAMENTE',t,td,1330)
        d=ImageDraw.Draw(f); fonte(d,'FONTE: CRAIG JONES, STARCITYGAMES, 2006',1488); artes(d,*(('Char: Adam Rex. Lightning Helix: Kev Walker.','© Wizards of the Coast.') if n<=t<tp or t>=lh else ('© Wizards of the Coast.',) if t<cj or tp<=t<lh else ())); topo(v,f,t); return f
    dur=round(v.fim+2.6,1); corre('s18',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(.15,'thump',1),(v.em('jogo'),'thump',.9),(v.em('quase'),'thump',.9),(n,'flick',1),(cr,'pop',.8),(ca,'thump',1),(tp,'flick',1),(lh,'thump',1.2),(td,'marker',.8),(fim,'pop',.9)]),[0.4,cj-.3,cj+.9,cr+.9,ca+.5,lh+.5,ff+.6,dur-.3])
@lru_cache(None)
def VB(w): return carta('verso',w)
