"""28/12/2026: registo do MB-EP73 (briefing de 17/01/2027), v2 do MB-EP72 e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP73
rad='2027-01-17_2115_manaburn_13-de-dano-por-1_v1'; a=EP[73]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''13 de dano. Por 1 de mana.

O Blasphemous Act custa 9 no papel, mas fica 1 mais barato por cada criatura na mesa. Com 8 criaturas em campo, ele sai por 1 mana vermelha e dá 13 de dano em cada uma.

A mesa cheia pagou a própria limpeza.

Escaneia o seu Blasphemous Act no BINDER Vision e guarda na sua coleção. Link na bio.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual foi a maior mesa que você já viu ser limpa de uma vez? Conta quantas criaturas tinha e qual carta fez a limpeza. Marca quem sempre enche a mesa e acha que tá protegido.'
ALT='Mana e Burn mostram o Blasphemous Act real de Innistrad, que dá 13 de dano a cada criatura e custa 1 de mana a menos por cada criatura na mesa, saindo por 1 mana vermelha com 8 criaturas em campo.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 27/12):** «Comprou 64 cartas» 14.033 Views orgânicas; MB-EP13 «97 terrenos» 19.688 Views orgânicas em 2d9h. «Tio na ceia» fechou as 48 h com 235 Views orgânicas, skip rate 50,8% e 0 Follows: refutada como motor de descoberta.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 28/12 15:00):** «namorado» a 7 dias: 10.807 Views, 8.685 orgânicas, skip rate 28,5%, 13 Follows orgânicos. «Amigo» a 48 h: 223 orgânicas, skip 44,4%. «A comum mais vendida», parcial e impulsionada: 137 orgânicas de 1.767, skip 55,6%. «7 elfos», parcial de ~17 h: 290 Views, 5 Comments. Amostra pequena; não muda este briefing.
- **Hipótese:** número absurdo novo (13 por 1), com a conta das criaturas na tela nos 0–10 s, mantém o skip rate abaixo de 40% em 48 h sem impulso.
- **Variável:** contador visual do custo a cair criatura a criatura antes do payoff.
- **Métrica principal:** retenção (skip rate e tempo médio ÷ duração) em 48 h. Secundárias: Views orgânicas, % de não seguidores, Saves ÷ Views, Reposts, Comments e Follows por mil Views orgânicas, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 19/01 e 24/01/2027, 21:15. Comparar com MB-EP13 e «Comprou 64 cartas», orgânico com orgânico, idade parecida.
- **Limitações:** carta de limpeza pode falar só com quem joga Commander; domingo à noite; sem telemetria do app; sem impulso nas primeiras 48 h.
- **utm_campaign:** `13-de-dano-por-1`'''
dev='''- **Fala final e legenda mudadas:** o briefing pede «Escaneia o seu Blasphemous Act e vê de qual edição é o seu.» É a mesma promessa que o manifesto mandou corrigir no episódio de 16/01. O `PRODUTO.md` do BINDER Vision diz que o scan lê o título, compara a imagem e que é a pessoa quem confirma a impressão. Ficou «Escaneia o seu Blasphemous Act e guarda na sua coleção.», e a legenda igual. O resto do texto é o do briefing.
- **Carta:** o endereço Scryfall do briefing não é o da impressão inglesa. Usei a inglesa da mesma edição e número (Innistrad nº 130, Daarken).
- **As oito criaturas** da contagem são cartas reais, com artistas creditados na tela. O briefing não as nomeia, a escolha é minha. Nenhuma tem mais de 13 de resistência, por isso os 13 de dano limpam mesmo a mesa.
- **Texto na tela a mais:** «CUSTO: 9 → 1», «8 + 1 = 9», «−1 POR CRIATURA» e «9 − 8 = 1» são a conta do briefing à vista.
- **«BINDER VISION»** aparece no fecho, no texto do scanner e no logótipo.
- **Scanner do fecho:** é a gravação real que existe, com a Iron Man Armor. Não simula o scan do Blasphemous Act.
- Preço: não aparece, como o briefing pede.'''
aviso='''## Para o Muse
- `briefing-2027-01-19.md` (Cabal Coffers): a chamada promete «binder público». No `PRODUTO.md`, perfil e coleção públicos estão como «não anunciar como argumento». Se o briefing não mudar até à corrida, troco por escanear e guardar na coleção, e declaro no registo.
- `briefing-2027-01-18.md` (Force of Will): faço a chamada e a legenda com «guardar na coleção», como o manifesto pede.'''
ouvir='«Treze de dano» (0,3 a 1,5 s), «tava» e «exército» (12,3 a 14 s) e «Blasphemous Act» (17 a 18,5 s; a transcrição automática falhou o nome em inglês, confirmar de ouvido). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.'
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «13 de dano. Por 1 de mana.» (MB-EP73)
- **Briefing:** `briefing-2027-01-17.md` (27/12/2026, passo das 15:00)
- **Slot:** 17/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 28/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** «CUSTO: 9 → 1» aparece aos ~2 s; a conta chega a 1 aos ~9,3 s; a mesa esvazia entre 10 e 12 s.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Blasphemous Act {{8}}{{R}}, feitiço: custa {{1}} a menos por cada criatura no campo e dá 13 de dano a cada criatura; a redução não baixa de {{R}}. Impressão conferida em api.scryfall.com a 28/12/2026.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 28/12: o Blasphemous Act não aparecia.

## Legenda
{LEG}

## Comentário fixado
{FIX}

## Texto alternativo
{ALT}

## CTA e scanner
- Um só CTA, dito pelo Burn sobre o fecho com a gravação real do scanner.

## Caixa de perguntas (Story)
Não pedida no briefing.

## Música e sons
- `midnight_throttle` (faixa da série, do Ibisson) e efeitos sintetizados.

## Vozes e créditos ElevenLabs
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 388 créditos. No vídeo: take 1 dos dois.
- Conta antes das gerações de hoje: 64.986 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep73/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
# ---------- MB-EP72 v2
r1='2027-01-16_2115_manaburn_mesma-carta-outra-borda_v1'; r2=r1[:-2]+'v2'; b=EP[72]; d2,m2=med(ENT/f'{r2}.mp4')
T=(ENT/f'{r1}_registo.md').read_text(encoding='utf-8')
def tr(o,n):
    global T
    assert T.count(o)==1,(T.count(o),o); T=T.replace(o,n)
T=T.replace(r1,r2)
tr('.mp4` · v1','.mp4` · v2 (a v1 fica como está)')
i=T.index('- **Estado:**'); j=T.index('- **Payoff:**')
T=T[:i]+f'- **Estado:** `pronto-revisao` · v2 entregue a 28/12/2026 às {hora} (Lisboa)\n- **Medidas:** {m2}. QC automático sem problemas; o ficheiro descodifica inteiro; fotogramas da parte nova vistos a olho.\n- **O que mudou da v1:** só a última fala do Burn, a legenda dela na tela e a frase da legenda do post. O resto do corte, a capa e as outras vozes são os mesmos.\n- **Correção pedida no manifesto (28/12):** a fala «descobre qual edição você tem» prometia uma identificação não confirmada no app.\n'+T[j:]
tr('Escaneia a sua e descobre qual edição você tem. |',b['falas'][-1][2].replace('*','')+' |')
tr('Escaneia as suas no BINDER Vision e descobre qual edição você tem.','Escaneia o seu Lightning Bolt no BINDER Vision e escolhe a edição certa.')
tr('No vídeo: take 1 dos dois.','No vídeo: take 1 dos dois. Na v2, a última fala foi regravada (dois takes, 65 créditos): entra o take 1, e o `_voz_burn_take-alternativo.mp3` é o take 2 só dessa fala.')
tr('e «Escaneia» (18,5 a 19,5 s)','e a fala nova, «Escaneia o seu Lightning Bolt e escolhe a edição certa» (18,5 a 22 s)')
i=T.index('- **A confirmar antes de publicar:**'); j=T.index('- **Texto da carta:**')
T=T[:i]+'- **Resposta à dúvida da edição:** o `PRODUTO.md` do BINDER Vision diz que o scan lê o título, compara a imagem e que é a pessoa quem confirma a impressão; «Escolha da impressão» está na lista do que se pode anunciar. A fala nova promete só isso. Não testei o app com estas quatro cartas.\n'+T[j:]
i=T.index('- **Fala final:**'); j=T.index('- **«1993» na tela**')
T=T[:i]+'- **Fala final:** a do briefing era «Escaneia a sua e descobre qual edição você tem.» A nova diz o nome da carta, como pede a regra «CHAMADA FINAL».\n'+T[j:]
(ENT/f'{r2}_registo.md').write_text(T,encoding='utf-8')
for dia,p in (('2027-01-17',rad),('2027-01-16',r2)):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(73,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP73\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP73 · 13 de dano. Por 1 de mana. (MB-EP73)

## Identificação
- ID editorial: MB-EP73 · Formato: Sofá · Família: número absurdo · Horário sugerido: 17/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 28/12/2026, `briefing-2027-01-17.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing, com a última fala mudada (ver Desvios).
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Com 8 criaturas na mesa, o Blasphemous Act sai por uma mana vermelha: a mesa cheia paga a própria limpeza.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (28/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 388 créditos. No vídeo: take 1 dos dois.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep73/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
- Cenas geradas por `comum/ferramentas/lote_janeiro_2027/e4.py`.

## Pendências
- Ouvir as palavras acima, rever e publicar; métricas a 48 h e 7 dias.
''')
q=kit(72,b,r2)
def sub(p,ps):
    x=p.read_text(encoding='utf-8')
    for o,n in ps:
        assert o in x,(p.name,o); x=x.replace(o,n,1)
    p.write_text(x,encoding='utf-8')
if 'v2' not in (q/'ficha.md').read_text(encoding='utf-8'):
    sub(q/'legenda.txt',[('Escaneia as suas no BINDER Vision e descobre qual edição você tem.','Escaneia o seu Lightning Bolt no BINDER Vision e escolhe a edição certa.')])
    x=(q/'ficha.md').read_text(encoding='utf-8'); i=x.index('- **A confirmar antes de publicar:**'); j=x.index('- **Texto da carta:**'); (q/'ficha.md').write_text(x[:i]+x[j:],encoding='utf-8')
    sub(q/'ficha.md',[('Roteiro do briefing, sem alterações.','Roteiro do briefing; na v2 (28/12/2026) mudou a última fala.'),
     ('Escaneia a sua e descobre qual edição você tem. |',b['falas'][-1][2].replace('*','')+' |'),
     ('No vídeo: take 1 dos dois.','No vídeo: take 1 dos dois. Última fala regravada a 28/12 para a v2: 65 créditos.'),
     ('- **Fala final:** ficou a do roteiro. «Escaneia a sua» refere-se ao Lightning Bolt do episódio, mas não diz o nome da carta.','- **Fala final (v2, pedida no manifesto a 28/12):** a do briefing, «descobre qual edição você tem», prometia mais do que o app faz: no BINDER Vision é a pessoa quem confirma a impressão. Ficou «escolhe a edição certa», com o nome da carta.'),
     (f'radical `{r1}`',f'radical `{r2}` (vale esta; a v1 fica guardada)')])
    x=(q/'ficha.md').read_text(encoding='utf-8'); i=x.index('## Controlo de qualidade'); j=x.index('## Ficheiros finais'); (q/'ficha.md').write_text(x[:i]+f'## Controlo de qualidade (`qc.json`)\n- v2: {m2}\n\n'+x[j:],encoding='utf-8')
F=G/'comum/ferramentas/lote_janeiro_2027'
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia73.py','capas.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia73.py' not in x: sub(F/'LEIA-ME.md',[('`dia72.py`:','`dia72.py`, `dia73.py`:')])
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP73 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP72 |')); o='falta confirmar que o app distingue as quatro edições, rever e publicar'; assert o in L[i]
    L[i]=L[i].replace(o,'v2 a 28/12 com a última fala corrigida (65 créditos); falta rever e publicar')
    L.insert(i+1,f"| MB-EP73 | «13 de dano. Por 1 de mana.» Formato Sofá, número absurdo: a mesa cheia paga a própria limpeza | Blasphemous Act (ISD 130) | 13 de dano. Por 1 de mana. | 13 DE DANO. POR 1 DE MANA | EM PRODUÇÃO | Corrida diária de 28/12/2026, briefing do Muse para 17/01/2027 21:15; vídeo final com fecho (388 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP73' not in x: sub(S,[(mk,mk+f'**Corrida diária de 28/12/2026 (16:00)**: MB-EP73 «13 de dano. Por 1 de mana.» (Blasphemous Act, 17/01/2027 21:15, 20,7 s) e v2 do MB-EP72 (última fala corrigida, 22,4 s) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-18.md` (Force of Will).\n\n'),
 (' **Falta** confirmar que o BINDER Vision distingue Alpha, Beta, Unlimited e Revised (a fala final promete a edição), ouvir, rever e publicar. Próximo: `briefing-2027-01-17.md` (Blasphemous Act).',' Vale a v2 de 28/12.')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP73' not in x: h.write_text(x.rstrip('\n')+'\n- 28/12/2026 · Corrida diária das 16:00: MB-EP73 (Blasphemous Act, slot 17/01/2027) e v2 do MB-EP72, entregues para revisão no Drive. Nada publicado.\n',encoding='utf-8')
