import sys,re,json,subprocess,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from dados3 import R,S,T,RAD,BM,USO,SALDO; from prompts import A
import importlib.util
E=pathlib.Path('/home/user/entrega'); META=json.load(open('/home/user/cartas_jan/meta.json')); P=pathlib.Path('/mnt/project-files')
MB_='Conteúdo de fã não oficial. Magic: The Gathering é marca da Wizards of the Coast.'
vg=lambda x:str(x).replace('.',',')
def med(v):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    I=re.findall(r'I:\s+(-[\d.]+)',e)[-1]; k=re.findall(r'Peak:\s+(-[\d.]+)',e)[-1]
    return d,f'1080×1920, 30 fps, {vg(round(d,1))} s, {vg(I)} LUFS, pico {vg(k)} dBTP, {vg(round(pathlib.Path(v).stat().st_size/1e6,2))} MB'.replace('-','−')
h=lambda:datetime.datetime.now().strftime('%H:%M')
li=lambda x:'\n'.join('- '+i for i in x)
def grava(rad,t):
    (E/f'{rad}_v1_registo.md').write_text(t); d=P/'automacao-diaria/lote-janeiro-2027-parte-2'; d.mkdir(parents=True,exist_ok=True); shutil.copy(E/f'{rad}_v1_registo.md',d)
def reel(n):
    r=R[n]; a=A[n]; rad=RAD[n]; v=E/f'{rad}_v1.mp4'; d,m=med(v); b,mm=BM[n]; dia=r['dia']
    cs='\n'.join(f"- {c['name'].split(' //')[0]}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in r['cartas']))
    ev=lambda x:f"{dia[:10]} {x} (Lisboa)" if dia else f'{x} (Lisboa), no dia em que o Reel sair'
    falas='\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1)); orig=next((P/f'manaburn/ep{n}').glob('*_v1_original.mp4')).name
    tit=a['titulo']; t=f"""# Registo · {rad}_v1

- **Ficheiro e versão:** `{rad}_v1.mp4` · v1, já no design publicado da série (o das v2 e v3)
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «{tit}» (MB-EP{n}) · família {r['fam']}
- **Slot sugerido:** {dia+' (Lisboa)' if dia else 'sem data: banco evergreen'}
- **Estado:** `pronto-revisao` · entregue a 24/12/2026 às {h()} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** {r['pay']}
- **Evidência histórica:** {r['ev'][0]}
- **Aprendizagem:** {r['ev'][1]}
- **Hipótese:** {r['hip']}.
- **Variável:** {r['var']}.
- **Métrica principal:** visualizações de não seguidores e percentagem que salta no início, a 48 h e 7 dias.
- **Limitações:** {r['ev'][2]}
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_caixa-perguntas.png`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Cartas, factos e fontes
{cs}
- Imagem oficial conferida no Scryfall a 24/12/2026. A carta entra em grande com brilho na cor dela.
{li(r['fatos'])}

## CTA e scanner
- Um só CTA, na voz do Mana, sobre o fecho: «{a['fecho'].replace('|',' ').replace('*','')}»
- O fecho oficial é a gravação real do scanner. Mostra Iron Man Armor, a única gravação que existe.

## Música e sons
- `midnight_throttle`: faixa da série, feita pelo Ibisson no Gemini. Efeitos sintetizados pelo kit da série.

## Vozes e créditos ElevenLabs
- Burn: Talis `E9a8LlXPNWtyvvSoZzrb` · Mana: Erik `nfiLpQ54jEQninp3nNqL` · `eleven_v4`, dois takes de cada. No vídeo: {USO[n]}.
- Consumo deste episódio: {vg(2*(b+mm))} créditos (Burn 2 × {vg(b)}, Mana 2 × {vg(mm)}).
- {SALDO}

## Caixa de perguntas (Story)
- **Arte:** `{rad}_v1_caixa-perguntas.png`, 1080×1920. O tracejado marca onde cola o sticker: tape-o todo.
- **Horário:** {ev(r['hora'])}. Porquê: {r['pq']}.
- **Sticker:** `{r['st']}`{' · opções: '+r['op'] if 'op' in r else ''}
- **Texto para colar:** {r['q']}
- **Respostas modelo:**
  - {r['rs'][0]}
  - {r['rs'][1]}
- **Respostas → briefing seguinte:** guardar as três melhores respostas, sem nome nem foto de quem escreveu, e pô-las no próximo briefing como ponto de partida.
- **Hipótese do rodízio:** {r['hip']}. Medir respostas ÷ visualizações do Story e visitas ao Reel.

## Original
- Arquivos do projeto: `manaburn/ep{n}/{orig}`

## Ouvir às 19:30
{r['ouvir']}. Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume, os picos e os tempos. A sincronia labial só foi conferida pela imagem.

## Desvios e avisos
{li(r['desv']) if r['desv'] else 'Sem desvio.'}

## Legenda (sugestão)
{r['leg']}

{MB_}

{r['tag']}

## Comentário fixado (sugestão)
{r['com']}

## Texto alternativo
Mana e Burn no sofá, em frente à TV. Na TV e em grande na sala passa a história «{tit}»{', com '+('a carta ' if len(r['cartas'])==1 else 'as cartas ')+', '.join(META[k]['name'].split(' //')[0] for k in r['cartas'])}. No fim, a gravação do scanner do BINDER.
"""
    grava(rad,t); print(n,m)
def story(i):
    s=S[i]; rad=s['rad']; v=E/f'{rad}_v1.mp4'; d,m=med(v); c=s['s']=='conde'; pasta=('conde' if c else 'tubo')+'/stories/'+rad[:10]
    voz='Conde: `bbnQVGWT7UMdmoK4URLr`' if c else 'TUBO: Antonio de Jesus `MK5tXPmT83J5SUlpUo4K`'
    t=f"""# Registo · {rad}_v1

- **Ficheiro e versão:** `{rad}_v1.mp4` · v1, já no design publicado da série
- **Frente · formato · título:** {'Conde de Manaforte' if c else 'TUBO (Meta em Curto)'} · Story 9:16 · «{s['t']}» ({s['id']})
- **Slot sugerido:** {s['dia']} (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 24/12/2026 às {h()} (Lisboa)
- **Medidas:** {m}. O ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz.mp3`, `_voz_take-alternativo.mp3`

## Cartas, factos e fontes
{li(s['f'])}

## Evidência e hipótese
- **Evidência histórica:** SEM EVIDÊNCIA HISTÓRICA SUFICIENTE para Stories desta série.
- **Aprendizagem:** nenhuma ainda.
- **Hipótese:** {s['st'].split()[0]} no fecho do Story rende mais resposta do que a pergunta solta.
- **Variável:** tipo de sticker. **Métrica principal:** respostas ÷ visualizações do Story.
- **Limitações:** sem Story anterior com métrica conferida.

## CTA e scanner
- Pergunta: {s['cta']}
- Sem chamada para o app e sem scanner: em Story só entra quando couber sem forçar.

## Sticker
- **Tipo:** {s['st']}, colado na faixa livre do fundo da tela, por cima do próprio vídeo. Porquê: {s['pq']}.
- **Horário:** o do Story, {s['dia'][-5:]}.
- **Texto para colar:** {s['q']}
- **Respostas modelo:**
  - {s['rs'][0]}
  - {s['rs'][1]}
- **Respostas → briefing seguinte:** {s['lig']}, sem nome nem foto de quem respondeu.

## Música e sons
- {'«Verdict in Varnish and Vellum», tema da série, feito pelo Ibisson no ElevenLabs Music' if c else '«Paper Thin Alibi» (`tubo_tema.mp3`), composição do Ibisson'}. Efeitos sintetizados pelo kit.

## Vozes e créditos ElevenLabs
- {voz}, `eleven_v4`, dois takes: {vg(2*s['cr'])} créditos (2 × {vg(s['cr'])}). No vídeo: take {s['tk']}.
- {SALDO}

## Original
- Arquivos do projeto: `{pasta}/video.mp4`

## Ouvir às 19:30
{s['ouvir']}. Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.

## Desvios
{s.get('desv','Sem desvio.')}
"""
    grava(rad,t); print(i,m)
def tira(k):
    s=T[k]; rad=s['rad']; ro=json.load(open(f"/home/user/tir/out/../arte/{s['pasta']}/roteiro.json")); alt='\n'.join(f"{j}. {ce}. Falas: "+' '.join(f"«{b['texto']}»" for b in q['baloes']) for j,(q,ce) in enumerate(zip(ro['quadros'],s['cenas']),1))
    av={13:'\n- **Slot repetido:** a CB-T11 («Me empresta uma carta?»), do lote anterior, também está marcada para 10/01 às 13:00. Só uma pode sair; a outra serve para fevereiro.',14:'\n- **Slot repetido:** a CB-T12 («O plano do deck»), do lote anterior, também está marcada para 17/01 às 13:00. Só uma pode sair; a outra serve para fevereiro.'}.get(k,'')
    t=f"""# Registo · {rad}_v1

- **Ficheiros e versão:** `{rad}_v1_1.png` a `_v1_5.png` · v1 (quatro quadros e a tira inteira)
- **Frente · formato · título:** Cojac & Bizonho · carrossel 4:5, modelo A do `MODELO_CARROSSEL.md` · «{s['t']}» (CB-T{k})
- **Slot sugerido:** {s['dia']} (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 24/12/2026 às {h()} (Lisboa)
- **Medidas:** cinco imagens de 1080×1350. Vistas uma a uma.
- **Junto:** `_capa.png` (o quadro 1, que é a capa do carrossel segundo o §1 do modelo), `_contact-sheet.jpg`, `_caixa-perguntas.png`

## Personagens, factos e fontes
- Bizonho e Cojac são os recortes da folha sépia do Ibisson, sem redesenho. As cartas são formas simples, sem arte real.
- {s['conta']}
- Marca BINDER só no cabeçalho, como no §3 do modelo.

## Evidência e hipótese
- **Evidência histórica:** SEM EVIDÊNCIA HISTÓRICA SUFICIENTE: as tirinhas ainda não têm métrica conferida.
- **Aprendizagem:** nenhuma ainda.
- **Hipótese:** a piada de mesa casual com a virada no último quadro rende partilha. **Variável:** o tema ({s['base']}).
- **Métrica principal:** partilhas e quadros vistos até ao quinto. **Limitações:** sem comparação anterior.

## CTA e scanner
- Sem chamada para o app: a tira vive da piada.

## Caixa de perguntas (Story)
- **Arte:** `{rad}_v1_caixa-perguntas.png`, 1080×1920. O tracejado marca onde cola o sticker: tape-o todo.
- **Horário:** {s['dia'][:10]} 20:00 (Lisboa). Porquê: {s['pq']}.
- **Sticker:** `caixa-de-perguntas`
- **Texto para colar:** {s['q']}
- **Respostas modelo:**
  - {s['rs'][0]}
  - {s['rs'][1]}
- **Respostas → briefing seguinte:** as melhores respostas viram a próxima tira, sem nome nem foto de quem escreveu.
- **Hipótese do rodízio:** {s['hip']}.

## Vozes, música e créditos
- Nenhuma. 0 créditos.

## Original
- Arquivos do projeto: `quadrinhos/prontas_para_postar/T{k}_{s['pasta'][4:]}/`

## Ouvir às 19:30
Não tem áudio. Reler os textos: são do Claude, por aprovar.

## Desvios
Os desenhos são recortes de poses que já existem: não há pose nova.{av}

## Legenda (sugestão)
{s['leg']}

Magic: The Gathering visto da mesa. {MB_}

#mtg #magicthegathering #mtgbrasil #commander #tirinha #cojacebizonho

## Comentário fixado (sugestão)
{s['com']}

## Texto alternativo
{alt}
5. A tira inteira em quatro quadros.
"""
    grava(rad,t); print('T',k)
if __name__=='__main__':
    for x in sys.argv[1:]: (reel if int(x)>=50 else story if int(x)>=19 else tira)(int(x))
