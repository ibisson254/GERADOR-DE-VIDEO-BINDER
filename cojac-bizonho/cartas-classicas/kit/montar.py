"""Monta o carrossel «Cartas clássicas» (zero créditos). Uso: python3 montar.py <pasta de saída>
Precisa de pillow e playwright (chromium). Carta nova: uma linha em C."""
import sys,tempfile
import base64,io,os
from PIL import Image
from playwright.sync_api import sync_playwright
SAIDA=os.path.join(os.path.abspath(sys.argv[1]),'');TMP=os.path.join(tempfile.mkdtemp(),'')
os.chdir(os.path.dirname(os.path.abspath(__file__)))
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
def art(p,box=None):
    im=Image.open(p).convert('RGB')
    if box:im=im.crop(box)
    o=io.BytesIO();im.save(o,'JPEG',quality=94);return base64.b64encode(o.getvalue()).decode(),im.height/im.width
FONT=f'''<style>@font-face{{font-family:G;src:url(data:font/ttf;base64,{b('gochi-hand.ttf')})}}@font-face{{font-family:P;src:url(data:font/ttf;base64,{b('patrick-hand.ttf')})}}body{{margin:0;background:transparent}}</style>'''
INK='#21120a'
BOX='M76 1500L1122 1494L1120 1602L78 1604Z'
# n,ficheiro,corte,x,y,largura,cor1,cor2,gotas,nome,piada-nome,tipo,regra,graça,caixa,detalhe
C=[
(1,'../artes/1_tres_na_panca.jpg',None,38,60,1124,'#b5361f','#7d1f14',['#ff7a3d'],'Lightning Bolt','Três na Pança','Mágica instantânea','Causa 3 de dano a qualquer alvo.','“Relaxa, é só uma lanterna.”',
 'M76 1500L980 1495L1000 1508L1022 1500L1040 1526L1066 1520L1072 1548L1098 1552L1096 1580L1118 1586L1108 1603L78 1604Z',
 '<path d="M980 1495L1000 1508L1022 1500L1040 1526L1066 1520L1072 1548L1098 1552L1096 1580L1118 1586" stroke="#ff8a3a" stroke-width="7" fill="none"/>'),
(2,'../artes/2_nem_vem.jpg',None,38,116,1124,'#1d6f8f','#12485f',['#55bfe6']*2,'Counterspell','Nem Vem','Mágica instantânea','Anule a mágica alvo.','Cojac comeu. Não devolve.',
 'M76 1500L1006 1494A44 44 0 0 0 1050 1528A42 42 0 0 0 1084 1568A40 40 0 0 0 1122 1590L1120 1602L78 1604Z',
 '<g fill="#f6e9cb" stroke-width="5"><path d="M1076 1510l12-5 2 12z"/><path d="M1108 1548l13-3-1 12z"/></g>'),
(3,'../artes/3_cafe_da_meia_noite.jpg',None,38,128,1124,'#4d2f63','#2c1a3d',['#15101a'],'Dark Ritual','Café da Meia-Noite','Mágica instantânea','Adicione três gotas pretas.','Ele não dorme desde terça.',BOX,
 '<g fill="none" stroke="#8a5a34" opacity=".75"><ellipse cx="1016" cy="1550" rx="56" ry="38" stroke-width="8"/><ellipse cx="1020" cy="1552" rx="46" ry="30" stroke-width="2"/></g><circle cx="930" cy="1578" r="5" fill="#8a5a34" stroke="none"/><circle cx="912" cy="1562" r="3" fill="#8a5a34" stroke="none"/>'),
(4,'../artes/4_so_tres_cartinhas.jpg',None,16,160,1168,'#1f7f86','#14555e',['#55bfe6'],'Ancestral Recall','Só Três Cartinhas','Mágica instantânea','Compre três cartas.','Era para ser uma.',
 'M84 1494L1106 1488L1116 1584L92 1594Z',''),
(5,'../artes/5_faxina_na_mesa.jpg',None,38,140,1124,'#a97f35','#76541f',['#f8efd6']*4,'Wrath of God','Faxina na Mesa','Feitiço','Destrua todas as criaturas.','Menos quem está com a vassoura.',BOX,
 '<g fill="#e9d6a6" stroke-width="5"><path d="M960 1606q-10-34 24-34q10-30 42-18q26-26 50 4q34-4 34 24q16 10 8 24z"/></g>'),
(6,'../artes/6_fermento_demais.jpg',None,38,38,1124,'#3f7a3c','#28532b',['#7ccf5a'],'Giant Growth','Fermento Demais','Mágica instantânea','Criatura alvo recebe +3/+3 até o fim do turno.','A receita pedia uma pitada.',
 'M78 1504Q200 1478 360 1496Q600 1470 840 1495Q1010 1474 1122 1502Q1136 1550 1118 1600Q960 1616 780 1602Q560 1616 340 1601Q190 1614 80 1600Q62 1550 78 1504Z',''),
]
def card(c):
    n,f,box,x,y,w,c1,c2,mana,nome,sub,tipo,regra,flav,bx,det=c
    a,r=art(f,box)
    under='<path d="M70 1512L1112 1480L1128 1580L80 1598Z" fill="#dccaa0"/><path d="M78 1488L1126 1500L1112 1598L70 1588Z" fill="#eadab5"/>' if n==4 else ''
    k=len(mana);gx=[1094-74*(k-1-i) for i in range(k)]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1680" viewBox="0 0 1200 1680"><defs>
<filter id="w{n}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="{n*7}"/><feDisplacementMap in="SourceGraphic" scale="11"/></filter>
<clipPath id="i{n}"><rect x="42" y="42" width="1116" height="1596" rx="34"/></clipPath><linearGradient id="t{n}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="1200" height="1680" rx="66" fill="#0b0806"/><g clip-path="url(#i{n})"><rect width="1200" height="1680" fill="{c2}"/>
<image href="data:image/jpeg;base64,{a}" x="{x}" y="{y}" width="{w}" height="{w*r:.0f}"/>
<g filter="url(#w{n})" stroke="{INK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round">
<path d="M20 20H1180V170Q900 186 600 172T20 178Z" fill="url(#t{n})"/><path d="M20 1424Q300 1408 620 1420T1180 1412V1700H20Z" fill="url(#t{n})"/>{under}
<path d="{bx}" fill="#f6e9cb"/>{det}</g>
<g font-family="G" fill="#fff6df"><text x="84" y="136" font-size="92">{nome}</text><text x="84" y="1477" font-size="54">{sub}</text></g>
<g font-family="P"><text x="1112" y="1472" font-size="38" fill="#fff6df" text-anchor="end">{tipo}</text>
<text x="108" y="1547" font-size="50" fill="{INK}">{regra}</text><text x="108" y="1587" font-size="34" fill="#7a3f20">{flav}</text>
<text x="84" y="1631" font-size="27" letter-spacing=".6" fill="#fff6df">{n}/6 · Cojac &amp; Bizonho · @binder_vision</text></g>'''+''.join(f'<g transform="translate({q} 112) scale({1.35 if k<3 else 1.15})" filter="url(#w{n})"><path d="M0-34Q26 0 22 15Q13 34-4 31Q-26 26-22 6Q-15-11 0-34Z" fill="{m}" stroke="{"#b98be0" if m=="#15101a" else INK}" stroke-width="6"/><path d="M-10 9q0 11 9 13" stroke="{"#c9a86a" if m=="#f8efd6" else "#fff6df"}" stroke-width="5" fill="none" stroke-linecap="round"/></g>' for q,m in zip(gx,mana))+'</g></svg>'
logo=b('../../../comum/marcas/binder_simbolo.png')
HEAD=f'''<image href="data:image/png;base64,{logo}" x="64" y="36" width="44" height="44"/><text x="126" y="67" font-family="P" font-size="26" letter-spacing="7" fill="#1a1a1a">COJAC &amp; BIZONHO</text>'''
def page(body,blot,dy=0):
    return FONT+f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350"><defs><filter id="p"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 .25 0 0 0 0 .18 0 0 0 0 .1 0 0 0 .13 0"/></filter>
<filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="4" seed="5"/><feDisplacementMap in="SourceGraphic" scale="120"/></filter><filter id="s" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#21120a" flood-opacity=".42"/></filter></defs>
<rect width="1080" height="1350" fill="#F4EFE3"/><path transform="translate(0 {dy})" filter="url(#bl)" d="M-60 330Q300 190 620 290T1160 250V1120Q820 1270 500 1170T-60 1200Z" fill="{blot}"/><rect width="1080" height="1350" filter="url(#p)"/>{HEAD}{body}</svg>'''
def img(n,cx,cy,w,ang):
    h=w*1.4;return f'<g transform="translate({cx} {cy}) rotate({ang})" filter="url(#s)"><image href="data:image/png;base64,{b(f"{TMP}card{n}.png")}" x="{-w/2}" y="{-h/2}" width="{w}" height="{h}"/></g>'
os.makedirs(SAIDA,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch();pg=br.new_page(viewport={'width':1200,'height':1680})
    for c in C:
        pg.set_content(FONT+card(c));pg.wait_for_timeout(500);pg.screenshot(path=f'{TMP}card{c[0]}.png',omit_background=True)
    pg.set_viewport_size({'width':1080,'height':1350})
    def go(k,h):pg.set_content(h);pg.wait_for_timeout(500);pg.screenshot(path=f'{SAIDA}{k}.png')
    t=lambda x,y,s,tx,f='G',col='#1a1a1a':f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{f}" font-size="{s}" fill="{col}">{tx}</text>'
    go('01_capa',page(t(540,222,114,'6 mágicas clássicas.')+t(540,338,114,'2 péssimas ideias.')+img(1,235,905,500,-13)+img(6,845,905,500,13)+img(2,540,890,590,-1),'#1d6f8f',150))
    for c,a in zip(C,(-1.4,1.2,-1.1,1.4,-1.3,1.1)):
        go(f'0{c[0]+1}_{c[10].lower().replace(" ","_").replace("ç","c").replace("ã","a").replace("é","e").replace("ó","o").replace("ê","e")}',page(img(c[0],540,722,826,a),c[6]))
    g=''
    for i in range(6):
        cx=200+(i%3)*340;cy=515+(i//3)*478
        g+=img(i+1,cx,cy,304,(-2,1.5,-1,1.8,-1.5,2)[i])+f'<circle cx="{cx+122}" cy="{cy+176}" r="38" fill="#F4EFE3" stroke="#1a1a1a" stroke-width="6"/>'+t(cx+122,cy+194,54,i+1)
    go('08_escolha',page(t(540,208,94,'Qual entra no seu deck?')+g+t(540,1286,44,'Comente só o número.','P')+t(540,1328,20,'@binder_vision · Conteúdo de fã não oficial. Magic: The Gathering é marca da Wizards of the Coast.','P'),'#3f7a3c'))
    br.close()
F=sorted(os.listdir(SAIDA));m=Image.new('RGB',(2160,1350))
for i,f in enumerate(F):m.paste(Image.open(SAIDA+f).convert('RGB').resize((540,675)),((i%4)*540,(i//4)*675))
m.save(TMP+'prova.jpg',quality=90);print(F)
