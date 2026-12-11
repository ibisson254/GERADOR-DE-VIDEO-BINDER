import subprocess,re,json,sys
N={'tubo':12,'burn':11,'mana':9}
out={}
for n,k in N.items():
    r=subprocess.run(['ffmpeg','-i',f'voz/{n}.mp3','-af','silencedetect=n=-38dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'voz/{n}.mp3'],capture_output=True,text=True).stdout)
    gaps=list(zip(st,en))
    # leading/trailing
    inner=[g for g in gaps if g[0]>0.05 and g[1]<dur-0.05]
    big=sorted(sorted(inner,key=lambda g:g[1]-g[0],reverse=True)[:k-1])
    lead=gaps[0][1] if gaps and gaps[0][0]<=0.05 else 0
    tail=[g for g in gaps if g[1]>=dur-0.05]; end=tail[0][0] if tail else dur
    b=[lead]; e=[]
    for g in big: e.append(g[0]+0.06); b.append(g[1]-0.06)
    e.append(end+0.05)
    segs=list(zip(b,e)); out[n]=segs
    print(n,len(segs),'min gap kept',round(min(g[1]-g[0] for g in big),2),'next',round(sorted([g[1]-g[0] for g in inner],reverse=True)[k-1],2) if len(inner)>=k else None)
    for i,(a,z) in enumerate(segs): print('  ',i,round(a,2),round(z,2),round(z-a,2))
json.dump(out,open('voz/segs.json','w'))
