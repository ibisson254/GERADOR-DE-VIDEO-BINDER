import sys; sys.argv=['x','n']; from video import *
F2=lambda s:F(s,'bangers'); INK=(14,10,20); YEL=(255,216,74)
im=Image.new('RGBA',(W,H),INK+(255,)); g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).ellipse((90,150,990,1300),fill=(107,63,160,220)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(120)))
im=im.convert('RGB'); pon(im,'tree',30,640,712,600,0); d=ImageDraw.Draw(im)
def T(y,s,p):
    while sum(F2(s).getlength(a) for a,_ in p)>930: s-=2
    x=540-sum(F2(s).getlength(a) for a,_ in p)/2
    for a,_ in p: d.text((x,y),a,font=F2(s),fill=INK,anchor='lm',stroke_width=20,stroke_fill=INK); x+=F2(s).getlength(a)
    x=540-sum(F2(s).getlength(a) for a,_ in p)/2
    for a,c in p: d.text((x,y),a,font=F2(s),fill=c,anchor='lm'); x+=F2(s).getlength(a)
T(1222,236,[('40 DE VIDA.',(250,246,236))]); T(1440,262,[('PERDEU ',(250,246,236)),('54.',YEL)])
d.rounded_rectangle((72,300,318,470),18,fill=(58,58,62),outline=(250,246,236),width=5)
for y,x in((348,'NINGUÉM'),(424,'ATACOU')): d.text((195,y),x,font=F2(68),fill=(255,255,255),anchor='mm')
d.rectangle((0,1572,W,H),fill=INK); d.line((0,1572,W,1572),fill=YEL,width=6); d.text((72,1624),'REACT',font=F2(66),fill=YEL,anchor='lm'); d.text((1008,1624),'COMMANDER',font=F2(66),fill=(250,246,236),anchor='rm'); d.text((540,1730),'BINDER ORIGINALS',font=F2(44),fill=(250,246,236),anchor='mm')
im.save('/tmp/w/capa.png'); o=Image.new('RGB',(900,820),'#fff'); o.paste(im.resize((450,800),Image.LANCZOS),(5,5)); c=im.crop((0,240,W,1680)); o.paste(c.resize((150,200),Image.LANCZOS),(500,5)); o.paste(c.resize((300,400),Image.LANCZOS),(500,230)); o.save('/tmp/w/capav.jpg')
