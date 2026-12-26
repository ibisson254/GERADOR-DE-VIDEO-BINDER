import sys,json,shutil,time,multiprocessing as mp
from pathlib import Path
K=Path('/home/claude/w/kit'); sys.path.insert(0,str(K))
def bloco(a): import render; render.capturar(a[0],a[1],K/'frames')
if __name__=='__main__':
    d=json.loads((K/'data.js').read_text()[11:-1]); N=int(d['T_SLAM']*30)+4; fr=K/'frames'; shutil.rmtree(fr,ignore_errors=True); fr.mkdir(); t=time.time(); n=3; c=[N*k//n for k in range(n+1)]
    with mp.get_context('spawn').Pool(n) as p: p.map(bloco,[(c[k],c[k+1]) for k in range(n)])
    print(N,len(list(fr.glob('*.jpg'))),round(time.time()-t))
