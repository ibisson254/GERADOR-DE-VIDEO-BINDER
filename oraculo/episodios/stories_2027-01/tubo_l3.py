"""Stories do TUBO, terceiro lote (14 e 19/01/2027): final do Mundial XXVI, Brasil x Portugal, e Carlos Romão em 2002.
O fecho deixou o azul/bege: o TUBO inteiro aparece sobre a chuva verde, no preto da série."""
from tubo_s import *
from tubo_s import _full
VERMC=(255,92,60)
@lru_cache(None)
def _solto():
    im=_full(); a=np.asarray(im).astype(int); luz=a[...,0]*.5+a[...,1]*.5   # o fundo é azul-marinho: quase sem vermelho nem verde
    m=np.clip((luz-34)/26,0,1); m[:round(H*.225)]=0; m[round(H*.80):]=0; m=Image.fromarray((m*255).astype('uint8'))
    s=m.resize((W//4,H//4)).point(lambda v:255 if v>90 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(13)).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(2))
    m=ImageChops.lighter(m,s); g=np.asarray(im).astype(np.float32)*np.array([.80,.96,.84],np.float32); o=Image.fromarray(np.clip(g,0,255).astype('uint8')).convert('RGBA'); o.putalpha(m)
    h=Image.new('RGBA',(W,H),(0,255,90,0)); h.putalpha(m.resize((W//6,H//6)).filter(ImageFilter.GaussianBlur(9)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.42))); return o,h
def robo2(t,t0,amp):
    f=chuva(t); o,h=_solto(); z=1.12-.1*ease((t-t0)/.5)+.006*math.sin(2*math.pi*t/2.2); w_,h_=W/z,H/z; bx=((W-w_)/2,(H-h_)*.45,(W+w_)/2,(H-h_)*.45+h_)
    for im in (h,o): r=im.resize((W,H),Image.BILINEAR,box=bx); f.paste(r,(0,0),r)
    a=1+.35*amp; ex=lambda x,y:((x-bx[0])*z,(y-bx[1])*z); x0,y0=ex(480,555); x1,y1=ex(745,800); b=tuple(map(round,(x0,y0,x1,y1))); f.paste(f.crop(b).point(lambda v:min(255,int(v*a))),b[:2]); return f
def nome(f,n1,n2,sub,y,t,t0,cor=EM_):
    if t<t0: return
    q=ease((t-t0)/.22); d=ImageDraw.Draw(f); x=60*(1-q); painel(d,(40,y-150,W-40,y+150),cor,5); d.text((80+x,y-88),n1,font=J(40),fill=CI,anchor='lm'); d.text((80+x,y-5),n2,font=cb(d,n2,I,118,900),fill=BRA,anchor='lm'); d.text((80+x,y+95),sub,font=cb(d,sub,J,46,900),fill=PH,anchor='lm')
def s22():
    v=Voz('s22','*Final* do Mundial:|*Brasil* contra *Portugal.*|Honolulu, *2020.*|*Paulo Vitor* contra *Márcio Carvalho.*|*300 mil* dólares.|Carvalho *fica com a mão:*|dois *Fires of Invention.*|Falta *o vermelho.*|O vermelho *não vem.*|*Paulo Vitor,* campeão mundial.|*Você* ficava com essa mão?',cps=13)
    ho=v.em('Honolulu')-.06; pv=v.em('Paulo')-.05; mc=v.em('Márcio')-.05; di=v.em('300')-.06; ca=v.em('Carvalho',2)-.06; do=v.em('dois')-.05; fa=v.em('Falta')-.06; nv=v.em('não')-.05; ch=v.em('Paulo',2)-.06; fim=v.em('Você')-.06; br=v.em('Brasil')-.05
    def mana(f,cx,cy,r,t,t0,x=False):
        if t<t0: return
        q=ease((t-t0)/.2); r=round(r*(1.3-.3*q)); d=ImageDraw.Draw(f); d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(70,22,16),outline=VERMC,width=8); d.text((cx,cy),'R',font=I(round(r*1.2)),fill=VERMC,anchor='mm')
        if x: d.line((cx-r*.8,cy-r*.8,cx+r*.8,cy+r*.8),fill=BRA,width=14); d.line((cx-r*.8,cy+r*.8,cx+r*.8,cy-r*.8),fill=BRA,width=14)
    def q(t,amp):
        if t>=fim: f=robo2(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f); s='MUNDIAL XXVI · HONOLULU · 2020'; d.text((60,505),s,font=cb(d,s,J,46,960),fill=EM_,anchor='lm')
        if t<pv:
            poe(f,'foi',282,880,470,t,VERMC,-1); poe(f,'foi',798,880,470,t,VERMC,-1); selo(f,'BRASIL × PORTUGAL',W/2,1290,t,br if t<ho else -1,-3,86,PH)
        elif t<di: nome(f,'BRASIL','PAULO VITOR','AZORIUS CONTROL',730,t,pv); nome(f,'PORTUGAL','MÁRCIO CARVALHO','JESKAI FIRES',1110,t,mc)
        elif t<ca:
            d.text((W/2,800),'US$',font=I(150),fill=EM_,anchor='mm'); k=ease((t-di)/.45); d.text((W/2,985),f'{int(300*k)}.000',font=I(230),fill=PH,anchor='mm'); d.text((W/2,1160),'PARA O CAMPEÃO',font=J(52),fill=BRA,anchor='mm')
        elif t<ch:
            if t<do:
                for i in range(7): cola(f,VB(250),180+i*120,900+abs(i-3)*14,ease((t-ca-i*.04)/.2),1,(3-i)*5)
            else:
                poe(f,'foi',282,880,450,t,VERMC,do); poe(f,'foi',798,880,450,t,VERMC,do+.18)
                if t>=fa: mana(f,W/2-230,1330,80,t,fa,t>=nv)
                if t>=nv: d=ImageDraw.Draw(f); d.text((W/2-110,1330),'NÃO VEIO',font=I(80),fill=RED,anchor='lm')
            d=ImageDraw.Draw(f); s='ESQUEMA: NÃO É A MÃO EXATA'; d.text((W/2,1440),s,font=J(28),fill=CI,anchor='mm')
        else:
            d.text((W/2,745),'PAULO',font=I(190),fill=BRA,anchor='mm'); d.text((W/2,930),'VITOR',font=I(190),fill=BRA,anchor='mm'); s='DAMO DA ROSA · BRASIL'; d.text((W/2,1070),s,font=J(48),fill=CI,anchor='mm'); selo(f,'CAMPEÃO MUNDIAL',W/2,1240,t,v.em('campeão')-.05,-3,90,PH)
        d=ImageDraw.Draw(f); fonte(d,'FONTE: MAGIC.GG, FINAL DO MUNDIAL XXVI · 16/02/2020',1500); artes(d,*(('Fires of Invention (Throne of Eldraine): Stanton Feng.','© Wizards of the Coast.') if t<pv or do<=t<ch else ('© Wizards of the Coast.',) if ca<=t<do else ())); topo(v,f,t); return f
    dur=round(v.fim+2.8,1); corre('s22',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(0,'thump',1),(br,'thump',1),(pv,'pop',.9),(mc,'pop',.9),(di,'thump',1),(ca,'shuffle',.8),(do,'flick',1),(do+.18,'flick',1),(fa,'pop',.9),(nv,'thump',1.1),(v.em('campeão'),'thump',1.1),(fim,'pop',.9)]),[0,br+.6,mc+.6,di+.6,ca+.7,nv+.5,v.em('campeão')+.5,dur-.3])
def s23():
    v=Voz('s23','*Um brasileiro* ganhou *o Mundial.*|Sydney, *2002.*|*Carlos Romão,* de São Paulo.|O deck: *Psychatog.*|Ele *descarta a mão…*|e *cresce.*|*35 mil* dólares.|O *primeiro sul-americano*|a vencer *um Pro Tour.*|Ninguém *esperava.* Nem *ele.*|Qual deck *te representa?*',cps=13)
    sy=v.em('Sydney')-.06; cr=v.em('Carlos')-.06; dk=v.em('O')-.06; de=v.em('Ele')-.06; c=v.em('e')-.05; di=v.em('35')-.06; pr=v.em('O',2)-.06; ni=v.em('Ninguém')-.06; fim=v.em('Qual')-.06; ne=v.em('Nem')-.05
    def q(t,amp):
        if t>=fim: f=robo2(t,fim,amp); topo(v,f,t); return f
        f=chuva(t); d=ImageDraw.Draw(f); s='MUNDIAL 2002 · SYDNEY'; d.text((60,505),s,font=J(46),fill=EM_,anchor='lm')
        if t<cr: poe(f,'tog',W/2,925,490,t,(120,150,220),-1); selo(f,'CAMPEÃO MUNDIAL' if t<sy else '2002',W/2,1290,t,.1 if t<sy else sy,-4,92 if t<sy else 130,PH)
        elif t<dk: d.text((W/2,745),'CARLOS',font=I(190),fill=BRA,anchor='mm'); d.text((W/2,930),'ROMÃO',font=I(190),fill=BRA,anchor='mm'); selo(f,'SÃO PAULO',W/2,1150,t,v.em('São')-.05,-3,96,PH)
        elif t<di:
            poe(f,'tog',330,905,520,t,(120,150,220),dk)
            n=0 if t<de else min(7,int((t-de)/max(.1,(c+.5-de))*7.99))
            d=ImageDraw.Draw(f); painel(d,(630,600,W-40,860),PH if n else EM_,6); s=1+.12*max(0,math.sin((t-de)*18)) if 0<n<7 else 1; d.text(((630+W-40)/2,730),f'{1+n}/{2+n}',font=I(round(130*s)),fill=PH if n else BRA,anchor='mm')
            if t>=de:
                for i in range(7-n): cola(f,VB(120),690+i*46,1040,1,1,(3-i)*4)
                d=ImageDraw.Draw(f); d.text(((630+W-40)/2,1180),f'MÃO: {7-n}',font=J(50),fill=BRA,anchor='mm'); d.text(((630+W-40)/2,1240),'+1/+1 POR CARTA',font=J(36),fill=CI,anchor='mm')
        elif t<pr:
            d.text((W/2,800),'US$',font=I(150),fill=EM_,anchor='mm'); k=ease((t-di)/.45); d.text((W/2,985),f'{int(35*k)}.000',font=I(250),fill=PH,anchor='mm'); d.text((W/2,1160),'PARA O CAMPEÃO',font=J(52),fill=BRA,anchor='mm')
        elif t<ni: d.text((W/2,740),'1º',font=I(round(330*(1.2-.2*ease((t-pr)/.25)))),fill=PH,anchor='mm'); d.text((W/2,1000),'SUL-AMERICANO',font=I(112),fill=BRA,anchor='mm'); d.text((W/2,1130),'A VENCER UM PRO TOUR',font=J(58),fill=CI,anchor='mm')
        else: poe(f,'tog',W/2,925,490,t,(120,150,220),ni-.2); selo(f,'NINGUÉM ESPERAVA' if t<ne else 'NEM ELE',W/2,1290,t,ni if t<ne else ne,-4,86 if t<ne else 130,PH)
        d=ImageDraw.Draw(f); fonte(d,'FONTE: STARCITYGAMES, ENTREVISTA COM ROMÃO' if t>=ni else 'FONTE: MTG.WIKI · CONSULTA 24/12/2026',1500); artes(d,*(('Psychatog (Odyssey, 2001): Edward P. Beard, Jr.','© Wizards of the Coast.') if t<cr or dk<=t<di or t>=ni else ())); topo(v,f,t); return f
    dur=round(v.fim+2.8,1); corre('s23',v,q,dur,dict(musica=MUS,ini=0,db_musica=20,sons=[(.1,'thump',1),(sy,'thump',.9),(cr,'pop',.9),(dk,'flick',1),(de,'shuffle',.8),(c+.45,'thump',1),(di,'thump',1),(pr,'thump',1),(ni,'flick',.8),(ne,'thump',1.1),(fim,'pop',.9)]),[0.3,sy+.5,v.em('São')+.5,c+.2,di+.6,pr+1,ne+.4,dur-.3])
@lru_cache(None)
def VB(w): return carta('verso',w)
