from PIL import Image
im=Image.open('/home/user/ibisson254/gerador-de-video-binder/cojac-bizonho/kit/personagens/REFERENCIA_FIXA_dupla_sepia.jpg').convert('RGB'); im.crop((0,867,1080,1533)).save('/tmp/sep/sheet.png')
import json,os
def q(f,d,*b): return dict(fundo=f,descricao=d,baloes=[dict(quem=w,texto=t,x=(0.36 if w=='C' else 0.64) if len(b)>1 else 0.5,alvo=[.5,.5]) for w,t in b])
R={'t09_so_um_deckzinho':dict(id='T09',titulo='É só um deckzinho',estado='EM ANÁLISE (24/12/2026)',quadros=[
 q('amarelo','Bizonho com cartas na mão; Cojac de frente',('B','Relaxa. É só um deckzinho.')),
 q('laranja','Cojac de lado olha para o Bizonho',('C','Ele é fraco?'),('B','É pequeno. São coisas diferentes.')),
 q('verde','Mesa com cartas; Cojac e Bizonho',('C','Você ganhou no turno quatro.'),('B','Ele acordou animado.')),
 q('rosa','Cojac em plano próximo',('C','Diminutivo é aviso. Anotado.'))]),
't10_voltar_a_jogada':dict(id='T10',titulo='Posso voltar a jogada?',estado='EM ANÁLISE (24/12/2026)',quadros=[
 q('azul','Mesa vista do lugar do Cojac; Bizonho em plano próximo com cartas',('B','Posso voltar a jogada?')),
 q('amarelo','Cojac na mesa; Bizonho do outro lado',('C','Qual delas?'),('B','A de três turnos atrás.')),
 q('laranja','Cojac de lado; Bizonho',('C','Já aconteceu tanta coisa.'),('B','Por isso mesmo.')),
 q('verde','Cojac de costas, a ir embora; Bizonho',('C','Eu também quero voltar uma.'),('C','A de sentar aqui.'))])}
for k,v in R.items():
    os.makedirs('src/'+k,exist_ok=True); json.dump(v,open(f'src/{k}/roteiro.json','w'),ensure_ascii=False,indent=1)
s=open('compor_novas.py').read(); a=s.index("T={\n"); b=s.index("SRC='"); c=s.index("for tira,qs")
novo='''T={
't09_so_um_deckzinho':[
 [('chao',),('C','CM',L,CHAO,1,False),('B','BS',R,CHAO,1,False),('cartasB',)],
 [('chao',),('C','CW1',L,CHAO,1,False),('B','BS',R,CHAO,1,False),('cartasB',)],
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CM',L-60,CHAO-470,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-300,CHAO-445,95),(L+260,CHAO-445,85),(R+180,CHAO-445,85)])],
 [('C','CM',W/2,CHAO+200,2.4,False)],
],
't10_voltar_a_jogada':[
 [('Bclose','BS',W/2,1250,0.42),('cartas',[(1240,1640,-25),(1290,1625,-8),(1340,1635,8)])],
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CM',L-60,CHAO-470,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-300,CHAO-445,95),(L+260,CHAO-445,85),(R+180,CHAO-445,85)])],
 [('B','BS',R-60,CHAO-20,1,False),('mesa',40,W-40,CHAO-430,40),('C','CW1',L-60,CHAO-470,0.95,False),('cartas',[(R-420,CHAO-445,80),(R-300,CHAO-445,95),(L+260,CHAO-445,85),(R+180,CHAO-445,85)])],
 [('chao',),('C','CW3',L-120,CHAO,1,False),('B','BB',R,CHAO,1,False)],
],
}
SRC='src'; OUT='arte'
'''
open('compor.py','w').write(s[:a]+novo+s[c:])
