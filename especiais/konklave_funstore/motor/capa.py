import sys, pathlib
sys.argv=['render.py','none']
import importlib.util
D=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('r',D/'render.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
from PIL import Image, ImageDraw
t=(R.lin(21)['t0']+R.lin(21)['t1'])/2
im=R.palco(t).convert('RGB')
d=ImageDraw.Draw(im,'RGBA')
ov=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(ov).rectangle((0,0,1080,600),fill=(0,0,0,120)); im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB'); d=ImageDraw.Draw(im,'RGBA')
def txt(s,y,tam,cor):
    f=R.F(tam,'ExtraBold'); d.text((543,y+4),s,font=f,fill=(0,0,0,200),anchor='mm'); d.text((540,y),s,font=f,fill=cor,anchor='mm')
txt('A BAIXADA TAMBÉM',330,92,R.BRANCO); txt('TEM SUA MESA',430,112,R.AMARELO)
d.rounded_rectangle((90,500,990,580),20,fill=(28,30,36,235))
d.text((540,540),'MANA & BURN × TUBO · ESPECIAL KONKLAVE',font=R.F(38,'ExtraBold'),fill=R.BRANCO,anchor='mm')
im=im.convert('RGB'); im.save(D/'MB_ESP07_CAPA.jpg',quality=92)
g=im.copy(); dg=ImageDraw.Draw(g,'RGBA'); dg.rectangle((0,0,1080,240),fill=(255,0,0,70)); dg.rectangle((0,1680,1080,1920),fill=(255,0,0,70))
g.resize((270,480)).save(D/'out/capa_grelha_mini.jpg')
