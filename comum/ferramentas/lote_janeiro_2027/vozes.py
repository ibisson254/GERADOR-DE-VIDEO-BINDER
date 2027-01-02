import json,subprocess,shutil,sys,os
from prompts import A
V='/home/user/jan/voz/'; R=json.load(open(V+'R.json'))
if not os.path.exists(V+'52_M_3.mp3'):
    subprocess.run(['ffmpeg','-v','error','-y','-i',V+'52_M_2.mp3','-i',V+'52_M_1.mp3','-filter_complex','[0:a]atrim=0:2.3,asetpts=PTS-STARTPTS[a];[1:a]atrim=2.3,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1','-b:a','192k',V+'52_M_3.mp3'],check=True)
R['52_M_3']=dict(c=[R['52_M_2']['c'][0]]+R['52_M_1']['c'][1:],p=[R['52_M_2']['p'][0]]+R['52_M_1']['p'][1:])
R['53_M_2']['c']=[[.1,3.25],[3.5,8.3],[8.42,14.1],[14.17,15.55],[15.75,19.05],[19.13,21.2]]
USO={52:(1,3),53:(2,2),54:(1,2),55:(1,1),56:(2,2),57:(1,2),58:(1,1),59:(1,2),60:(2,2),61:(1,1),62:(1,2),63:(1,1),64:(1,1),65:(1,1),66:(2,1),67:(1,1),68:(2,2),69:(2,1),70:(1,1),71:(1,1),72:(3,1),73:(1,1),74:(3,1),75:(1,1),76:(1,1),78:(2,1),79:(1,2)}
W3=json.load(open(V+'W3.json'))
# lote 3: tempos por palavra do proprio ElevenLabs, quando a legenda tem as mesmas palavras da fala
def exato(k,L,r):
    w=W3.get(k)
    if not w: return
    n=[len(l.split()) for l in L]
    if sum(n)!=len(w): print(k,'palavras',sum(n),len(w),'-> fica o alinhamento'); return
    i=0
    for f,c in enumerate(n): r['p'][f]=[x[1] for x in w[i:i+c]]; i+=c
    for f,(a,b) in enumerate(r['c']): r['c'][f]=[min(a,r['p'][f][0]-.03) if a>=0 else r['p'][f][0]-.05, b]
FIX={53:{(0,'Mil'):1.52,(1,'cada'):6.28,(1,'dobra'):7.28,(2,'Quatro.'):9.36,(2,'Oito.'):10.12,(2,'Dezesseis.'):10.88,(2,'décimo,'):12.12},
54:{(0,'você'):2.28,(1,'Catorze'):4.72,(1,'Sete'):6.32,(2,'mesmo'):8.88,(3,'dezenove'):11.44},
57:{(0,'Cinquenta'):1.52,(1,'Aetherflux'):4.107,(2,'dois.'):7.12,(2,'quinta,'):8.08,(3,'cinquenta'):10.88,(3,'alguém'):11.92},
60:{(0,'Uma'):1.52,(0,'treze'):3.12,(1,'Ela'):5.44,(1,'resistência'):6.88,(2,'quarenta'):9.04}}
for n in (map(int,sys.argv[1:] or range(62,71)) if __name__=="__main__" else []):
    b,m=USO[n]; K=f'/home/user/x{n}/kit/'; rb,rm=R[f'{n}_B_{b}'],R[f'{n}_M_{m}']
    shutil.copy(V+f'{n}_B_{b}.mp3',K+'burn.mp3'); shutil.copy(V+f'{n}_M_{m}.mp3',K+'mana.mp3')
    L={q:[x[2].replace('*','') for x in A[n]['falas'] if x[0]==q] for q in 'BM'}
    for q,r_,t_ in (('B',rb,b),('M',rm,m)): exato(f'{n}_{q}_{t_}',L[q],r_)
    for (f,e),t in FIX.get(n,{}).items(): tx=L['M'][f]; rm['p'][f][len(tx[:tx.index(e)].split())]=t
    json.dump(dict(B=rb['c'],M=rm['c']),open(K+'cortes_falas.json','w')); 
    json.dump({q:[[[w,t] for w,t in zip(l.split(),p)] for l,p in zip(L[q],r['p'])] for q,r in (('B',rb),('M',rm))},open(K+'palavras.json','w'),ensure_ascii=False)
    for c in (['python3','processar_vozes.py','burn.mp3','mana.mp3'],['python3','sons.py']):
        r=subprocess.run(c,cwd=K,capture_output=True,text=True)
        if r.returncode: print(n,c,'ERRO',r.stderr[-900:]); break
    else:
        D=json.loads(open(K+'data.js').read()[11:-1]); print(n,D.get('total') or D.get('dur'),[round(l['start'],1) for l in D['lines']],D['m'])
