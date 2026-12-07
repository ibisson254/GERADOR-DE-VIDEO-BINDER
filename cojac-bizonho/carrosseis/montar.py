"""Monta um carrossel Cojac & Bizonho (PROPOSTA) segundo cojac-bizonho/MODELO_CARROSSEL.md.
Uso:
  python3 -I montar.py <pasta_tira> <saida> prova|final [--marca SIMBOLO.png] [--fonte FONTE.ttf] [--modelo A|B]
A pasta da tira tem roteiro.json e, quando existirem, q1.png..q4.png (arte sem texto).
- prova: quadros sem arte mostram a descrição.
- final: exige as 4 artes e o símbolo do BINDER (comum/marcas/binder_simbolo.png, nunca redesenhado, recolorido nem gerado).
Cabeçalho fixo: símbolo do BINDER (44 px) + «COJAC & BIZONHO» em versaletes finos, em cima à esquerda, no papel.
O texto dos balões é aplicado exatamente como está no roteiro.json."""
import sys, os, json, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ap=argparse.ArgumentParser()
ap.add_argument('tira'); ap.add_argument('saida'); ap.add_argument('modo',choices=['prova','final'])
ap.add_argument('--marca',default=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','comum','marcas','binder_simbolo.png')); ap.add_argument('--fonte',default='PatrickHand.ttf'); ap.add_argument('--modelo',default='A',choices=['A','B'])
a=ap.parse_args()
R=json.load(open(os.path.join(a.tira,'roteiro.json'),encoding='utf-8'))
S=2; W,H=1080*S,1350*S
INK=(26,26,26); PAPER=(0xF4,0xEF,0xE3); BAL=(0xFA,0xF6,0xEA)
COR={'amarelo':'#F2D479','laranja':'#EFA94A','verde':'#C5CC86','azul':'#A8C6D6','rosa':'#E9B7A8'}
FX0,FY0,FX1,FY1=40*S,112*S,1040*S,1294*S          # moldura
MARCA=(64*S,36*S,44*S)                             # x, y, lado do símbolo do BINDER
rng=np.random.default_rng(3)

if a.modo=='final':
    if not os.path.exists(a.marca): sys.exit('final: falta o símbolo do BINDER (comum/marcas/binder_simbolo.png)')
    for i in range(1,5):
        if not os.path.exists(os.path.join(a.tira,f'q{i}.png')): sys.exit(f'final: falta q{i}.png')
def F(px): return ImageFont.truetype(a.fonte,int(px))

def wrap(t,font,maxw,d):
    if '|' in t: return [x.strip() for x in t.split('|')]
    def w_(mw):
        out=[];cur=''
        for p in t.split():
            s=(cur+' '+p).strip()
            if d.textlength(s,font=font)<=mw: cur=s
            else: out.append(cur); cur=p
        out.append(cur); return out
    n=len(w_(maxw)); m=maxw
    while m>200 and len(w_(m-10))==n: m-=10
    return w_(m)

def balao(d,t,cx,top,alvo,pw,x0l,x1l,size):
    font=F(size); lines=wrap(t.upper(),font,pw*(0.80 if len(t.split())>7 else 0.62),d); lh=int(size*1.08)
    tw=max(d.textlength(l,font=font) for l in lines); th=lh*len(lines)
    bw=min(tw*1.25+70*S,x1l-x0l); bh=th*1.3+60*S
    x0=max(min(max(cx-bw/2,x0l),x1l-bw),x0l); x1,y1=x0+bw,top+bh
    bx=min(max(alvo[0],x0+bw*0.3),x1-bw*0.3); tip=(alvo[0]*0.5+bx*0.5,max(min(alvo[1],y1+120*S),y1+30*S))
    tri=[(bx-22*S,y1-14*S),tip,(bx+22*S,y1-14*S)]
    d.polygon(tri,fill=BAL); d.line(tri,fill=INK,width=5*S)
    d.ellipse((x0,top,x1,y1),fill=BAL,outline=INK,width=5*S)
    d.polygon([(bx-19*S,y1-20*S),(bx+19*S,y1-20*S),(bx,y1+1*S)],fill=BAL)
    for i,l in enumerate(lines):
        d.text(((x0+x1)/2-d.textlength(l,font=font)/2,top+(bh-th)/2+i*lh-4*S),l,font=font,fill=INK,stroke_width=int(1.4*S),stroke_fill=INK)
    return y1

def quadro(q,w,h):
    """Desenha um quadro (arte + balões) num retângulo w×h e devolve a imagem."""
    im=Image.new('RGB',(w,h),COR[q['fundo']]); d=ImageDraw.Draw(im)
    arte=os.path.join(a.tira,f"q{q['n']}.png")
    if os.path.exists(arte):
        art=Image.open(arte).convert('RGBA'); k=min(w/art.width,h/art.height)
        art=art.resize((int(art.width*k),int(art.height*k)),Image.LANCZOS); im.paste(art,((w-art.width)//2,h-art.height),art)
    else:
        f=F(34*S); lines=wrap('ARTE POR GERAR · '+q['descricao'],f,w*0.8,d)
        y=h*0.55
        for l in lines: d.text((w/2-d.textlength(l,font=f)/2,y),l,font=f,fill=(90,90,90)); y+=40*S
    top=50*S; n=sum(len(b['texto'].split()) for b in q['baloes']); size=q.get('corpo',88 if n<=12 else 76)*S
    for b in q['baloes']:
        sz=size*0.75 if b.get('pequeno') else size
        top=balao(d,b['texto'],w*b['x'],top,(w*b['alvo'][0],h*b['alvo'][1]),w,40*S,w-40*S,sz)+24*S
    return im

def pagina(conteudo,ultimo,moldura=True):
    pg=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(pg)
    pg.paste(conteudo,(FX0,FY0))
    if moldura: d.rectangle((FX0,FY0,FX1,FY1),outline=INK,width=9*S)
    x,y,L=MARCA
    if os.path.exists(a.marca):
        lg=Image.open(a.marca).convert('RGBA'); k=L/max(lg.width,lg.height)
        lg=lg.resize((int(lg.width*k),int(lg.height*k)),Image.LANCZOS)          # proporção e cores mantidas
        pg.paste(lg,(x,y),lg)
    else:
        d.rectangle((x,y,x+L,y+L),outline=INK,width=2*S)
    f=F(26*S); t='C O J A C   &   B I Z O N H O'
    d.text((x+L+18*S,y+L/2-15*S),t,font=f,fill=INK)
    f=F(20*S)
    if ultimo:
        s='@binder_vision · conteúdo de fã não oficial · Magic: The Gathering é marca da Wizards of the Coast'
        d.text(((W-d.textlength(s,font=f))/2,FY1+16*S),s,font=f,fill=INK)
    a_=np.asarray(pg).astype(float); a_+=rng.normal(0,4,a_.shape[:2])[...,None]
    return Image.fromarray(np.clip(a_,0,255).astype(np.uint8)).resize((1080,1350),Image.LANCZOS)

qs=R['quadros']
for i,q in enumerate(qs,1): q['n']=i
fw,fh=FX1-FX0,FY1-FY0
def grade():
    gc,gr=14*S,28*S; cw,ch=(fw-gc)//2,(fh-gr)//2
    g=Image.new('RGB',(fw,fh),PAPER); dg=ImageDraw.Draw(g)
    for i,q in enumerate(qs):
        r,c=divmod(i,2); big=quadro(q,fw,fh).resize((cw,ch),Image.LANCZOS)
        x,y=c*(cw+gc),r*(ch+gr); g.paste(big,(x,y)); dg.rectangle((x,y,x+cw-1,y+ch-1),outline=INK,width=6*S)
    return g
os.makedirs(a.saida,exist_ok=True); tid=R['id']
if a.modelo=='A':
    for i,q in enumerate(qs,1): pagina(quadro(q,fw,fh),False).save(f"{a.saida}/{tid}_{i}_{a.modo}.png")
    pagina(grade(),True,False).save(f"{a.saida}/{tid}_5_{a.modo}.png")
else:
    pagina(grade(),True,False).save(f"{a.saida}/{tid}_B_{a.modo}.png")
print('ok',tid,a.modelo,a.modo)
