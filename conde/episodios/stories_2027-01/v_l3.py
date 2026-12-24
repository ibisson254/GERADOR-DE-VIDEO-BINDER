"""Vozes dos Stories do lote 3: takes ja descarregados em /home/user/jan/voz; tempos por palavra do ElevenLabs (W3.json); numeros por extenso viram algarismo na legenda."""
import json,subprocess,shutil,os
V='/home/user/jan/voz/'; W=json.load(open(V+'W3.json'))
J=[('mil novecentos e noventa e três.','1993.'),('dois mil e vinte.','2020.'),('dois mil e dois.','2002.'),('Trinta e cinco','35'),('Trezentos mil dólares.','300 mil dólares.')]
for i,k,at,t in (('s19','C07_S',1.08,2),('s20','C08_S',1.08,2),('s21','C09_S',1.08,1),('s22','T06_S',1.0,1),('s23','T07_S',1.0,1)):
    os.makedirs(i,exist_ok=True); w=[tuple(x) for x in W[f'{k}_{t}']]
    for a,b in J:
        a=a.split(); b=b.split()
        for q in range(len(w)-len(a)+1):
            if [x[0] for x in w[q:q+len(a)]]==a:
                n=len(b); s=w[q:q+len(a)]; w[q:q+len(a)]=[(b[0],s[0][1],s[-n][2] if n>1 else s[-1][2])]+[(b[z],s[-n+z][1],s[-n+z][2]) for z in range(1,n)]; break
    shutil.copy(f'{V}{k}_{t}.mp3',f'{i}/voz.mp3'); shutil.copy(f'{V}{k}_{3-t}.mp3',f'{i}/voz_alt.mp3')
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{i}/voz.mp3','-af',f'atempo={at},adelay=150:all=1','-ar','44100','-ac','1',f'{i}/voz.wav'],check=True)
    json.dump([[a/at+.15,b/at+.15] for _,a,b in w],open(f'{i}/palavras.json','w')); print(i,' '.join(x[0] for x in w),round(w[-1][2]/at,1))
