"""v2 de Stories pedidas no manifesto de 26/12/2026: s21 (silêncio no fim) e s22 (valor do prêmio)."""
import subprocess,pathlib,shutil,re,datetime
E=pathlib.Path('/home/user/entrega'); L=pathlib.Path('/mnt/project-files/automacao-diaria/lote-janeiro-2027-parte-2/entrega')
def sh(*a): subprocess.run(list(map(str,a)),check=True)
M={21:('2027-01-15_1900_conde_goblin-game','conde',"- O fim ficou mais curto: a v1 tinha 3,0 s sem som depois da última fala (de 20,4 a 23,4 s); na v2 são 1,3 s (de 20,4 a 21,7 s), o tempo de ler «CULPADO? / INOCENTE?» e votar.\n- A trilha subiu 4 dB sob a voz."),
22:('2027-01-14_1900_tubo_final-brasil-portugal','tubo',"- O prêmio aparece logo como **US$ 300.000**, igual à fala e à frase do topo. Na v1 o número subia de 0 a 300.000 em animação, e «264.000» era um quadro dessa contagem, não um dado: por isso os dois valores apareciam na mesma tela.\n- US$ 300.000 é o prêmio do campeão (não o total do torneio), com «PARA O CAMPEÃO» escrito por baixo. Fonte: magic.gg e https://mtg.wiki/page/2019_World_Championship.")}
for i,(rad,fr,mud) in M.items():
    v=pathlib.Path(f'/home/user/st2/s{i}/video.mp4'); r=E/f'{rad}_v2'; dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    b=int(6.1e6*8/dur/1000-200)
    for p in(1,2): sh('ffmpeg','-y','-v','error','-i',v,'-c:v','libx264','-preset','medium','-b:v',f'{b}k','-pass',p,'-passlogfile',f'/tmp/w{i}',*(['-an','-f','null','-'] if p==1 else ['-c:a','copy','-movflags','+faststart',f'{r}.mp4']))
    sh('ffmpeg','-v','error','-i',f'{r}.mp4','-f','null','-'); sh('ffmpeg','-y','-v','error','-i',v,'-vf',f'fps=16/{dur},scale=270:-1,tile=8x2:padding=6','-frames:v','1',f'{r}_contact-sheet.jpg')
    sh('convert',f'/home/user/st2/s{i}/capa_base.png','-quality','90',f'{r}_capa.jpg')
    shutil.copy(L/f'{rad}_v1_voz.mp3',f'{r}_voz.mp3')
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f'{r}.mp4','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-[\d.]+)',e)[-1]; k=re.findall(r'Peak:\s+(-[\d.]+)',e)[-1]; n=lambda x:str(x).replace('.',',').replace('-','−')
    med=f"1080×1920, 30 fps, {n(round(dur,1))} s, {n(I)} LUFS, pico {n(k)} dBTP, {n(round(pathlib.Path(f'{r}.mp4').stat().st_size/1e6,2))} MB"
    t=(L/f'{rad}_v1_registo.md').read_text().replace(f'{rad}_v1',f'{rad}_v2').replace('.mp4` · v1','.mp4` · v2 (correção pedida no manifesto de 26/12/2026). A v1 continua na pasta, sem alteração')
    t=re.sub(r'entregue a 24/12/2026 às \d\d:\d\d',f'entregue a 26/12/2026 às {datetime.datetime.now():%H:%M}',t); t=re.sub(r'- \*\*Medidas:\*\*[^\n]*',f'- **Medidas:** {med}. O ficheiro descodifica inteiro; folha de contacto vista a olho.',t)
    t=re.sub(r'- \*\*Junto:\*\*[^\n]*',f'- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz.mp3`. O take alternativo é o da v1.\n\n## O que mudou da v1 para a v2\n{mud}\n- Falas, voz e dados são os da v1. Nenhuma geração de voz nova, 0 créditos.',t)
    t=re.sub(r'(- Arquivos do projeto: `[^`]*)video\.mp4`',r'\1video_v2.mp4`',t); (E/f'{rad}_v2_registo.md').write_text(t)
    P=pathlib.Path('/mnt/project-files')/fr/'stories'/rad[:10]; print(sorted(x.name for x in P.iterdir())); shutil.copy(v,P/'video_v2.mp4'); print(med)
