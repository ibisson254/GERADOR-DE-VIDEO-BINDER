import subprocess, numpy as np, sys
W, H, fps = 108, 192, 10
raw = subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-vf',f'fps={fps},scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(int)
ev = [0.0]; last = -9
for i in range(1, len(a)):
    if (np.abs(a[i]-a[i-1]) > 25).mean() > 0.02:
        t = i/fps
        if t - last > 0.3: ev.append(t)
        last = t
ev.append(len(a)/fps)
print('intervalos > 3 s:', [(round(x,1), round(y-x,1)) for x, y in zip(ev, ev[1:]) if y-x > 3 and x < 149.6])
print('maior:', round(max(y-x for x,y in zip(ev,ev[1:]) if x<149.6),1))
