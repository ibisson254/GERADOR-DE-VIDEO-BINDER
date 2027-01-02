import json,subprocess,sys,multiprocessing as mp,shutil,time
from pathlib import Path
REP='/home/user/ibisson254/gerador-de-video-binder/'; V='/home/user/jan/voz/'; ENT='/home/user/entrega/'
S={52:('2026-12-31_2115','era-so-um-deckzinho'),53:('2027-01-01_2115','dez-terrenos-mil-insetos'),54:('2027-01-02_2115','vinte-e-um-de-dano-e-vivo'),55:('2027-01-03_2115','a-loja-fecha-em-cinco-minutos'),56:('2027-01-04_2115','seu-ex-pela-carta-favorita'),57:('2027-01-05_2115','cinco-magicas-cinquenta-de-dano'),58:('2027-01-06_2115','a-bota-que-protege-ate-de-voce'),59:('2027-01-07_2115','tres-vezes-o-mesmo-sol-ring'),60:('banco-evergreen-01','uma-arvore-sobraram-treze'),61:('banco-evergreen-02','posso-ler-a-carta'),
62:('2027-01-08_2115','a-loja-esta-dando-sol-ring'),63:('2027-01-09_2115','quarenta-cavalos-1600-de-dano'),64:('2027-01-10_2115','eu-nao-sou-a-ameaca'),65:('2027-01-11_2115','quatro-ou-oito-de-mana'),66:('2027-01-12_2115','seu-chefe-pela-carta-favorita'),67:('2027-01-13_2115','treze-cartas-ele-ganhou'),68:('2027-01-14_2115','uma-carta-dois-clientes'),69:('banco-evergreen-03','conjurou-o-comandante-e-perdeu'),70:('banco-evergreen-04','ele-leiloou-a-mesa'),71:('2027-01-15_2115','um-mana-doze-doze'),72:('2027-01-16_2115','mesma-carta-outra-borda'),73:('2027-01-17_2115','13-de-dano-por-1'),74:('2027-01-18_2115','terrenos-virados-ainda-nao'),75:('2027-01-19_2115','pagou-2-recebeu-8'),76:('2027-01-20_2115','1-de-vida-1-fada'),78:('2027-01-21_2115','10-permanentes-10-de-vida'),79:('2027-01-22_2115','1-ficha-entraram-2'),51:('2026-12-26_2115','mais-vendidos-ligamagic')}
VS={51:'_v3',53:'_v2',72:'_v2',75:'_v2'}
def rad(n): return f'{S[n][0]}_manaburn_{S[n][1]}'
def bloco(a):
    K,i,z=a; sys.path.insert(0,K); import render; from pathlib import Path; render.capturar(i,z,Path(K)/'frames')
def sh(c,K): 
    r=subprocess.run(c,cwd=K,shell=True,capture_output=True,text=True); return r.stdout+r.stderr[-600:]
def fecho_cmd(E):
    o=REP+'comum/outro/outro_binder_916.mp4'
    if not E.get('sala'): return f"python3 fecho_legenda.py {o} fecho_legenda.mp4 2.6 '{E['fecho']}'"
    return f"python3 /home/user/jan/fecho_sala.py {o} fecho_sem_decks.mp4 && "+("cp fecho_sem_decks.mp4 fecho_legenda.mp4" if E.get('cta_sala') else f"python3 fecho_legenda.py fecho_sem_decks.mp4 fecho_legenda.mp4 2.6 '{E['fecho']}'")
def faz(n):
    from prompts import A; from vozes import USO
    E=A.get(n) or dict(fecho='Escaneia a sua coleção|no BINDER Vision. *Link na bio*.'); K=f'/home/user/x{n}/kit' if n!=51 else '/home/user/x51b/kit'; v=VS.get(n,'_v1'); d=json.loads(open(K+'/data.js').read()[11:-1]); N=int((d['T_SLAM']+.52)*30)+6
    fr=Path(K)/'frames'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir(); t=time.time()
    c=[N*k//4 for k in range(5)]
    with mp.get_context('spawn').Pool(4) as p: p.map(bloco,[(K,c[k],c[k+1]) for k in range(4)])
    e=ENT+rad(n)+v; O=f'/mnt/project-files/manaburn/ep{n}'; Path(O).mkdir(parents=True,exist_ok=True)
    print(n,'quadros',N,round(time.time()-t),flush=True)
    log=sh(f"""ffmpeg -y -loglevel error -framerate 30 -i frames/%05d.jpg -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -r 30 kit.mp4
{fecho_cmd(E)}
python3 juntar_fecho.py kit.mp4 fecho_legenda.mp4 saida.mp4; python3 {REP}comum/qc/qc_video.py saida.mp4 | tail -8
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 saida.mp4); B=$(python3 -c "print(min(2600,int(6.2*8000/$D-205)))"); cp saida.mp4 {O}/MB_EP{n}_{S[n][1]}{v}_original.mp4
ffmpeg -v error -y -i saida.mp4 -an -c:v libx264 -preset slow -b:v ${{B}}k -passlogfile /tmp/plj{n} -pass 1 -f null /dev/null
ffmpeg -v error -y -i saida.mp4 -c:v libx264 -preset slow -b:v ${{B}}k -passlogfile /tmp/plj{n} -pass 2 -pix_fmt yuv420p -c:a copy -movflags +faststart {e}.mp4
ffmpeg -v error -y -i {e}.mp4 -vf "fps=1,scale=270:-1,tile=8x4" -frames:v 1 {e}_contact-sheet.jpg
ffmpeg -v error -i {e}.mp4 -f null - && echo decodifica; ffprobe -v error -show_entries format=duration,size -of csv=p=0 {e}.mp4; ffmpeg -hide_banner -i {e}.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):" """,K)
    if n==51:
        shutil.copy(K+'/burn.mp3',e+'_voz_burn.mp3'); shutil.copy(K+'/mana.mp3',e+'_voz_mana.mp3'); shutil.copy(V+'51_H_2.mp3',e+'_voz_mana_gancho_take-alternativo.mp3'); print(n,round(time.time()-t),log,flush=True); shutil.rmtree(fr); return
    b,m=USO[n]; alt={1:2,2:1,3:2}
    shutil.copy(K+'/burn.mp3',e+'_voz_burn.mp3'); shutil.copy(K+'/mana.mp3',e+'_voz_mana.mp3')
    shutil.copy(V+f'{n}_B_{alt[b]}.mp3',e+'_voz_burn_take-alternativo.mp3'); shutil.copy(V+f'{n}_M_{alt[m]}.mp3',e+'_voz_mana_take-alternativo.mp3')
    print(n,round(time.time()-t),log,flush=True); shutil.rmtree(fr)
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        try: faz(n)
        except Exception as x: print(n,'FALHOU',repr(x)[:900],flush=True)
