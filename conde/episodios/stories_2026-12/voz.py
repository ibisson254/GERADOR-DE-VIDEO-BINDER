import json,subprocess,sys
def faz(id,url,atempo,ini):
    """ini = instantes de início das palavras; fim = início seguinte ou fim dado"""
    subprocess.run(['curl','-sSf','-o',f'{id}/voz.mp3',url],check=True)
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{id}/voz.mp3','-af',f'atempo={atempo},adelay=150:all=1','-ar','44100','-ac','1',f'{id}/voz.wav'],check=True)
    P=[[a/atempo+.15,b/atempo+.15] for a,b in ini]; json.dump(P,open(f'{id}/palavras.json','w'))
