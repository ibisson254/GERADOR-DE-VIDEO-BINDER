"""Capa do MB-VIT05: Vito inteiro com a aura dele, duas linhas grandes, um destaque amarelo, selo e rodapé da série."""
import sys; sys.path.insert(0,'kit/vitrine')
from aura_carta import AuraCarta
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont, ImageFilter
f=TTFont('node_modules/@fontsource/bangers/files/bangers-latin-400-normal.woff2'); f.flavor=None; f.save('/tmp/Bangers.ttf'); F=lambda s: ImageFont.truetype('/tmp/Bangers.ttf',s)
W,H=1080,1920; INK=(14,10,20); YEL=(255,216,74); BR=(250,246,236)
im=Image.new('RGBA',(W,H),INK+(255,))
g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse((180,180,1180,1280),fill=(107,63,160,210)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(130)))
a=AuraCarta('cards/src/vito.png','preto',largura=606,margem=190); c=a.camada(2.0,1.0); im.alpha_composite(c,((W-c.width)//2+140,280-190))
d=ImageDraw.Draw(im)
def T(y,s,t,cor): 
    while d.textlength(t,font=F(s))>990: s-=2
    d.text((W/2,y),t,font=F(s),fill=cor,anchor='mm',stroke_width=12,stroke_fill=INK)
T(1228,210,'1 COMANDANTE.',BR); T(1434,250,'2 VERBOS.',YEL)
s=F(76); d.rounded_rectangle((44,300,334,500),18,fill=YEL,outline=INK,width=6); d.text((189,352),'VITRINE',font=s,fill=INK,anchor='mm'); d.text((189,444),'BINDER',font=s,fill=INK,anchor='mm')
d.rectangle((0,1572,W,H),fill=INK); d.line((0,1572,W,1572),fill=YEL,width=6); d.text((60,1624),'MANA & BURN',font=F(66),fill=YEL,anchor='lm'); d.text((W-60,1624),'COMMANDER',font=F(66),fill=BR,anchor='rm')
im=im.convert('RGB'); im.save('MB_VIT05_CAPA.png'); im.save('capa.jpg',quality=92)
x=Image.new('RGB',(900,820),'#fff'); x.paste(im.resize((450,800)),(5,5)); x.paste(im.crop((0,240,W,1680)).resize((150,200)),(500,5)); x.paste(im.crop((0,240,W,1680)).resize((300,400)),(500,230)); x.save('/tmp/capa.jpg')
