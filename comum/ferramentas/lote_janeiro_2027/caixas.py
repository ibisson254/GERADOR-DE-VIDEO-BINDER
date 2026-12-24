"""Story «caixa de perguntas» de cada episódio: a sala do Sofá, a dupla, a carta com brilho e o espaço do sticker."""
import sys,io,re,glob
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from playwright.sync_api import sync_playwright
from fontTools.ttLib import TTFont
f=TTFont('/home/user/x54/kit/node_modules/geist/dist/fonts/geist-sans/Geist-Bold.woff2'); f.flavor=None; f.save('/tmp/GeistB.ttf'); F=lambda s: ImageFont.truetype('/tmp/GeistB.ttf',s)
COR=dict(cradle=(60,190,110),scute=(60,190,110),gish=(230,120,60),fare=(240,232,205),reani=(140,90,200),bolt=(235,80,60),aeth=(170,200,215),greav=(180,200,215),sol=(200,205,212),tree=(140,90,200),chains=(140,90,200),solp=(200,205,212),herd=(240,232,205),tithe=(240,225,180),kaalia=(235,80,60),slaver=(180,195,210),trisk=(70,150,240),dseason=(60,190,110),phage=(140,90,200),auction=(235,80,60))
# n: (carta, pergunta, pose mana, pose burn, zona)
C={52:('cradle','Qual foi o *“deckzinho”* mais mentiroso da sua mesa?',('burn','v','closed','arms'),('cam','up','open','shrug'),'CAIXA'),
53:('scute','10 terrenos com Scute Swarm. *Quantos insetos?*',('cam','flat','smirk','finger'),('other','up','open','arms_up'),'CAIXA'),
54:('gish','Você já *morreu errado* no Commander?',('cam','v','closed','finger'),('cam','sad','open','shrug'),'ENQUETE'),
55:('fare','Qual foi a sua desculpa pra *não sair da loja?*',('burn','flat','closed','arms'),('cam','up','open','arms_up'),'CAIXA'),
56:('bolt','Qual era a *carta favorita* do seu ex?',('cam','flat','smirk','finger'),('cam','sad','open','shrug'),'CAIXA'),
57:('aeth','Quantas mágicas você já fez *num turno só?*',('cam','flat','smirk','finger'),('cam','up','open','arms_up'),'CAIXA'),
58:('greav','Qual regra você descobriu *tarde demais?*',('burn','flat','closed','arms'),('cam','sad','open','shrug'),'CAIXA'),
59:('sol','Qual carta você já comprou *repetida?*',('burn','v','closed','arms'),('cam','up','open','shrug'),'CAIXA'),
60:('tree','A árvore entrou na mesa. *Corta ou joga com ela?*',('cam','flat','smirk','finger'),('cam','up','open','arms_up'),'ENQUETE'),
61:('chains','Qual carta você lê três vezes e *ainda não entende?*',('burn','flat','closed','arms'),('cam','up','open','shrug'),'CAIXA'),
62:('solp','Qual é a sua *desculpa* pra passar na loja hoje?',('burn','flat','closed','arms'),('cam','up','open','arms_up'),'CAIXA'),
63:('herd','40 cavalos com Coat of Arms. *Quanto de dano?*',('cam','flat','smirk','finger'),('other','up','open','arms_up'),'CAIXA'),
64:('tithe','Qual frase *a ameaça da mesa* sempre diz?',('burn','v','closed','arms'),('cam','up','open','shrug'),'CAIXA'),
65:('kaalia','Quanto você já pagou *a mais* no seu comandante?',('cam','flat','smirk','finger'),('cam','sad','open','shrug'),'CAIXA'),
66:('slaver','Qual carta de Magic é *a cara do seu chefe?*',('cam','flat','smirk','finger'),('other','up','open','shrug'),'CAIXA'),
67:('trisk','Qual foi a vitória *mais estranha* que você já viu?',('burn','flat','closed','arms'),('cam','up','open','arms_up'),'CAIXA'),
68:('dseason','Qual carta você *perdeu por um minuto* na loja?',('burn','v','closed','arms'),('cam','sad','open','shrug'),'CAIXA'),
69:('phage','Qual carta já *matou o próprio dono* na sua mesa?',('cam','flat','smirk','finger'),('cam','up','open','arms_up'),'CAIXA'),
70:('auction','Qual carta faria você *levantar da mesa?*',('burn','flat','closed','arms'),('cam','up','open','shrug'),'CAIXA')}
def linhas(d,txt,fo,mw):
    W=[]; on=False
    for p in re.split(r'(\*)',txt):
        if p=='*': on=not on; continue
        W+=[(w,on) for w in p.split()]
    L=[[]]
    for w in W:
        if L[-1] and d.textlength(' '.join(x for x,_ in L[-1]+[w]),font=fo)>mw: L.append([])
        L[-1].append(w)
    return L
def faz(pg,n,rad):
    k,q,m,b,z=C[n]
    pg.evaluate("""([m,b])=>{render(20.4); document.getElementById('mana').innerHTML=manaHeadBack()+manaTorso()+manaHead({look:m[0],brow:m[1],mouth:m[2]})+manaArms(m[3],false);
      document.getElementById('burn').innerHTML=burnTorso()+burnHead({look:b[0],brow:b[1],mouth:b[2]})+burnArms(b[3]);
      document.getElementById('cam').setAttribute('transform','translate(540 1420) scale(1.7) translate(-349 -650)');
      for(const i of ['bug','abertura','cartazes','prova','ins','sub','gancho','cred']) document.getElementById(i).style.display='none';}""",[list(m),list(b)])
    im=Image.open(io.BytesIO(pg.screenshot())).convert('RGBA'); W,H=im.size
    sh=Image.new('RGBA',im.size); d=ImageDraw.Draw(sh)
    for y in range(0,1000): d.line((0,y,W,y),fill=(16,14,12,int(150*(1 if y<800 else (1000-y)/200))))
    im.alpha_composite(sh); d=ImageDraw.Draw(im)
    s=74
    while True:
        fo=F(s); L=linhas(d,q,fo,930)
        if len(L)<=3: break
        s-=2
    lh=int(s*1.22); y0=262; d.rectangle((40,y0-26,1040,y0+lh*len(L)+14),fill=(58,58,64,255))
    for i,l in enumerate(L):
        x=(W-d.textlength(' '.join(w for w,_ in l),font=fo))/2; y=y0+lh*i+lh/2-4
        for w,on in l: d.text((x,y),w,font=fo,fill=(255,216,74) if on else (255,255,255),anchor='lm'); x+=d.textlength(w+' ',font=fo)
    y1=y0+lh*len(L)+14+36; ch=min(480,985-y1); cw=int(ch*744/1040)
    c=Image.open(glob.glob(f'/home/user/cartas_jan/src/{k}.png')[0]).convert('RGBA').resize((cw,ch),Image.LANCZOS)
    g=Image.new('RGBA',im.size); g.paste(Image.new('RGBA',c.size,COR[k]+(255,)),(52,y1),c); g1=g.filter(ImageFilter.GaussianBlur(26)); 
    for _ in range(2): im.alpha_composite(g1)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(9))); im.alpha_composite(c,(52,y1))
    X0,X1=52+cw+44,1034; d=ImageDraw.Draw(im); zz=Image.new('RGBA',im.size); dz=ImageDraw.Draw(zz); hy0=y1+30; hy1=y1+ch-30; dz.rounded_rectangle((X0,hy0,X1,hy1),34,fill=(20,18,16,120)); im.alpha_composite(zz); d=ImageDraw.Draw(im)
    for a in range(X0+34,X1-34,34): d.line((a,hy0,min(a+18,X1-34),hy0),fill=(255,255,255,230),width=5); d.line((a,hy1,min(a+18,X1-34),hy1),fill=(255,255,255,230),width=5)
    for a in range(hy0+34,hy1-34,34): d.line((X0,a,X0,min(a+18,hy1-34)),fill=(255,255,255,230),width=5); d.line((X1,a,X1,min(a+18,hy1-34)),fill=(255,255,255,230),width=5)
    d.text(((X0+X1)/2,(hy0+hy1)/2),f'STICKER: {z}',font=F(34),fill=(255,255,255,200),anchor='mm')
    d.text((W/2,1878),'© Wizards of the Coast',font=F(20),fill=(255,255,255,190),anchor='mm',stroke_width=2,stroke_fill=(20,16,12))
    d.text((60,196),'MANA & BURN',font=F(34),fill=(255,255,255),anchor='lm',stroke_width=3,stroke_fill=(20,16,12))
    im.convert('RGB').save(f'/home/user/entrega/{rad}_v1_caixa-perguntas.png'); im.convert('RGB').resize((432,768)).save(f'/tmp/cx{n}.jpg')
if __name__=='__main__':
    from fila import rad
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file:///home/user/x54/kit/index.html'); pg.wait_for_function('window.READY()'); pg.wait_for_timeout(300)
        for n in map(int,sys.argv[1:] or C): faz(pg,n,rad(n))
        b.close()
