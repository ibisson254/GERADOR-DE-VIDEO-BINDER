"""Recorta personagens da arte oficial (isnet-anime, Apache-2.0). Cada entrada: ficheiro, caixa (l,t,r,b)."""
import onnxruntime as ort, numpy as np, cv2
from PIL import Image
S=ort.InferenceSession(__import__('os').environ.get('ISNET','m/isnet-anime.onnx'),providers=['CPUExecutionProvider']); N=S.get_inputs()[0].name
def masc(im):
    w,h=im.size; k=1024/max(w,h); a=im.resize((int(w*k),int(h*k)),Image.LANCZOS); b=Image.new('RGB',(1024,1024)); b.paste(a,(0,0))
    x=np.asarray(b,np.float32)/255; x=(x-np.array([.485,.456,.406],np.float32)); x=x.transpose(2,0,1)[None].astype(np.float32)
    m=S.run(None,{N:x})[0][0,0]; m=(m-m.min())/(m.max()-m.min()); m=m[:a.size[1],:a.size[0]]
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_LINEAR).clip(0,1)
C=dict(naruto=('nv1.webp',(180,600,1010,1500)),naruto2=('ni1.webp',(0,0,766,432)),senku=('ds06.jpg',(0,0,1200,1692)),light=('c/l2.img',(1250,0,2000,800)),goku=('c/m4162_22.img',(330,60,900,840)),goku2=('c/m313_16.img',(0,0,1919,1700)))
if __name__=='__main__':
    W=Image.new('RGB',(2100,1500),'#c040c0')
    for k,(n,(f,b)) in enumerate(C.items()):
        im=Image.open(f).convert('RGB').crop(b); m=masc(im); o=im.convert('RGBA'); o.putalpha(Image.fromarray((m*255).astype(np.uint8))); o.save(f'cut_{n}.png')
        for j,z in enumerate((im,o)):
            t=z.copy(); t.thumbnail((345,700)); W.paste(t,(k*350,j*740),t if j else None)
    W.save('/tmp/s.png')
