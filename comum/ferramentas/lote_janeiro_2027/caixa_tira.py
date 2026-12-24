import sys; sys.argv=['x']
from pecas import peca
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda n:ImageFont.truetype('/home/user/st2/fontes/PatrickHand.ttf',n)
INK=(26,26,26)
def cx(d,y,t,f,**k):
    for l in t.split('\n'): d.text((540,y),l,font=f,fill=INK,anchor='mm',stroke_width=k.get('s',1),stroke_fill=INK); y+=int(f.size*1.06)
    return y
def P(k,h):
    p=peca(k); p=p.resize((p.width*5,p.height*5),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,60,2)); return p.resize((round(p.width*h/p.height),h),Image.LANCZOS)
def faz(tira,rad,fundo,q,arte):
    im=Image.open(f'out/{tira}/{tira[:3].upper()}_1_final.png').convert('RGB'); pg=Image.new('RGB',(1080,1920)); papel=im.crop((400,1,900,30)).resize((1080,1920)); papel=papel.filter(ImageFilter.GaussianBlur(20)); pg.paste(papel)
    pg.paste(im.crop((40,20,460,100)),(40,250)); d=ImageDraw.Draw(pg); d.rectangle((40,340,1040,1600),fill=fundo,outline=INK,width=9)
    n=q.count('\n')+1; f=F(98); h=n*114+110; d.ellipse((75,375,1005,375+h+60),fill=(250,246,234),outline=INK,width=6); cx(d,405+h/2-(n-1)*57,q.upper(),f,s=2)
    y0=375+h+60; d=ImageDraw.Draw(pg); y1=y0+50; y2=y1+330
    for x in range(80,690,34):
        for y in(y1,y2): d.line((x,y,min(x+20,690),y),fill=INK,width=5)
    for y in range(y1,y2,34):
        for x in(80,690): d.line((x,y,x,min(y+20,y2)),fill=INK,width=5)
    d.text((385,(y1+y2)//2),'cola o sticker aqui',font=F(46),fill=INK,anchor='mm')
    d.line((60,1560,1020,1560),fill=INK,width=5)
    c=P(arte[0],300); b=P('BS',500); pg.paste(c,(130,1562-300),c); pg.paste(b,(745,1562-500),b)
    cx(d,1650,'@binder_vision · conteúdo de fã não oficial',F(30),s=0); cx(d,1690,'Magic: The Gathering é marca da Wizards of the Coast',F(30),s=0)
    pg.save(f'/home/user/entrega/{rad}_v1_caixa-perguntas.png')
if __name__=='__main__':
    faz('t13_sleeves_novas','2027-01-10_1300_tirinha_sleeves-novos',(242,212,121),'O que você\ncomprou pro deck\ne não ajudou?',['CM'])
    faz('t14_acordo_de_paz','2027-01-17_1300_tirinha_acordo-de-paz',(197,204,134),'Qual foi o pior\nacordo que você\nfez na mesa?',['CW1'])
    faz('t15_quem_esta_anotando','2027-01-24_1300_tirinha_quem-esta-anotando',(168,198,214),'Quem anota\na vida na\nsua mesa?',['CM'])
    faz('t16_pode_cortar','2027-01-31_1300_tirinha_pode-cortar',(239,169,74),'Qual foi a sua\npior mão inicial?',['CW1'])
