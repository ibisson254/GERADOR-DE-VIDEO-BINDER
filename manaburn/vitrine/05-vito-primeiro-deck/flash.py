import cv2,glob,numpy as np
f=sorted(glob.glob('frames/*.jpg')); X=[cv2.resize(cv2.imread(p),(108,192)).astype('f4') for p in f]
D=lambda a,b: float(np.abs(a-b).mean())
for i in range(1,len(X)-1):
    a,b,c=D(X[i-1],X[i]),D(X[i],X[i+1]),D(X[i-1],X[i+1])
    if min(a,b)>6: print(i,round(a,1),round(b,1),round(c,1))
