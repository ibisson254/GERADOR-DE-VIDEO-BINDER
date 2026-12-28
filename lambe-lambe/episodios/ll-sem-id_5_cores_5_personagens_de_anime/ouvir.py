import sherpa_onnx as so, soundfile as sf, sys, numpy as np
from scipy.signal import resample_poly
from voz import F
d=__import__('os').environ['ASR_DIR']+'/turbo-'
r=so.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='pt',num_threads=4)
def asr(x,sr):
    s=r.create_stream(); s.accept_waveform(16000,resample_poly(x,2,3).astype(np.float32) if sr==24000 else resample_poly(x,16000,sr).astype(np.float32)); r.decode_stream(s); return s.result.text
if __name__=='__main__':
    for p in sys.argv[1:]:
        # grupos por cena, para dar contexto
        for g in 'hnsltqgc':
            xs=[]
            for i,*_ in F:
                if i[0]==g: x,sr=sf.read(f'{p}/{i}.wav'); xs+= [x,np.zeros(int(.2*sr))]
            print(p,g,asr(np.concatenate(xs),sr))
