import subprocess,json,sys,numpy as np,wave,re
sys.path.insert(0,'/home/user/gerador-de-video-binder/manaburn'); import sfx
SR=48000; V=1.07
raw=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/tmp/w/voz_bruta.mp3','-ar',str(SR),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
W=[w for w in open('palavras.txt').read().split('\n') if w]; W=[(p.split('|')[0],float(p.split('|')[1])) for p in W]
# silêncios medidos (-38 dB); os > 0,20 s encurtam para 0,15 s, menos as pausas da conta
S=[(a,b) for a,b in [(1.0146,1.1978),(2.3835,2.6908),(4.1532,4.5090),(5.4479,5.9486),(6.2119,6.5804),(8.7294,9.0990),(12.5756,12.9512),(14.2137,14.5196),(16.5646,16.9175),(17.4229,17.7152),(20.0093,20.2593),(22.8283,23.1149),(25.2188,25.5591),(28.1696,28.5212),(31.5529,31.8759),(37.8312,38.1432),(38.6995,38.9228)]]
KEEP={14.2137:.32,16.5646:.26,28.1696:.30}
out=[];cuts=[];p=0
for a,b in S:
    alvo=min(b-a,KEEP.get(a,.15)); m=(a+b)/2; c0=a+alvo/2; c1=b-alvo/2
    out.append((p,c0)); p=c1
out.append((p,len(raw)/SR))
X=np.zeros(0,np.float32); mp=[]; f=int(.006*SR)
for a,b in out:
    s=raw[int(a*SR):int(b*SR)].copy(); r=np.linspace(0,1,f); s[:f]*=r; s[-f:]*=r[::-1]; mp.append((a,b,len(X)/SR)); X=np.r_[X,s]
def T(t):
    for a,b,o in mp:
        if t<b: return (o+max(0,t-a))/V
    return (mp[-1][2]+t-mp[-1][0])/V
def wav(n,x):
    x=np.clip(x,-1,1); w=wave.open(n,'wb'); w.setnchannels(x.shape[1] if x.ndim>1 else 1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
wav('/tmp/w/v0.wav',X)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/w/v0.wav','-af',f'atempo={V},highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=3dB','-ar',str(SR),'/tmp/w/v1.wav'],check=True)
w=wave.open('/tmp/w/v1.wav'); v=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32768
D=len(v)/SR+.6; N=round(D*30); D=N/30
tm=[(x,round(T(t),3)) for x,t in W]; json.dump({'N':N,'D':D,'w':tm},open('/tmp/w/t.json','w'),ensure_ascii=False)
def t(s,k=0): return [q for x,q in tm if x==s][k]
mix=np.zeros((int(D*SR),2),np.float32); mix[:len(v)]+=v[:,None]
import cena; 
for at,ef,vol in cena.SONS(t):
    s=getattr(sfx,ef)(SR).astype(np.float32); a=int(at*SR); b=min(len(mix),a+len(s)); mix[a:b]+=(s[:b-a]*vol)[:,None]
def norma(src,dst,extra=[]):
    g=0
    for _ in range(6):
        af=f'volume={g:.2f}dB,aresample=192000,alimiter=limit=0.74:attack=2:release=60:level=false,aresample=48000'
        r=subprocess.run(['ffmpeg','-hide_banner','-i',src,'-af',af+',ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
        i=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
        if abs(i+14)<.1: break
        g+=-14-i
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',af,*extra,dst],check=True); print(dst,i)
wav('/tmp/w/mix.wav',mix); norma('/tmp/w/mix.wav','/tmp/w/trilha.wav'); norma('/tmp/w/v1.wav','/tmp/w/narracao.mp3',['-b:a','128k'])
print(N,D); print(tm)
