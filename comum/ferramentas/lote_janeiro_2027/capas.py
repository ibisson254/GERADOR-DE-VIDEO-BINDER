import subprocess,sys
from prompts import A; from fila import rad
from PIL import Image
for n in map(int,sys.argv[1:] or range(62,71)):
    k,a,b,t=A[n]['capa']; img=A[n].get('capa_img',f'/home/user/cartas_jan/src/{k}.png'); K=f'/home/user/x{n}/kit/'
    r=subprocess.run(['python3','capas/capa_mb.py','--carta',img,'--frase',a,'--foco',b,'--ep',str(n),'--tag',t,'--saida',f'MB_EP{n}_CAPA.png'],cwd=K,capture_output=True,text=True)
    if r.returncode: print(n,r.stderr[-300:]); continue
    im=Image.open(K+f'MB_EP{n}_CAPA.png').convert('RGB'); im.save(f'/home/user/entrega/{rad(n)}_v1_capa.jpg',quality=92); im.resize((400,711)).save(f'/tmp/cp{n}.jpg')
