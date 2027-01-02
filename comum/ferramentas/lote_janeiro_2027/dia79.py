"""02/01/2027: registo do MB-EP79 (briefing de 22/01/2027), v2 do MB-EP53 e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP79
rad='2027-01-22_2115_manaburn_1-ficha-entraram-2_v1'; a=EP[79]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''1 ficha. Entraram 2.

A Parallel Lives faz cada efeito que criaria fichas pra você criar o dobro: 1 vira 2, 3 viram 6.

Escaneia a tua Parallel Lives e guarda ela na tua coleção no BINDER Vision. Link na bio.

Carta: Parallel Lives (Innistrad, 2011), arte de Steve Prescott. © Wizards of the Coast. Conteúdo de fã não oficial.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual carta da tua coleção transforma uma ficha só num problema pra mesa inteira? Conta a carta e quantas fichas já entraram de uma vez.'
ALT='Mana e Burn mostram a Parallel Lives real de Innistrad, arte de Steve Prescott: efeitos que criariam fichas sob o seu controle criam o dobro, de modo que 1 ficha vira 2 e 3 viram 6.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 29/12):** «Seu namorado pelo deck dele», 7 dias: 10.807 Views (8.685 orgânicas e 2.122 pagas), skip rate 28,5%, 23 Follows. «7 elfos», parcial a ~41 h: 336 Views orgânicas, 6 Saves, 5 Comments, skip 54,8%. «Amigo» e «tio», 48 h: 223 e 235 orgânicas, 3 Saves cada um.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 02/01 15:00):** Hexproof, 48 h fechada e orgânica: 3.433 Views, 17 Saves (5,0 por mil), skip 31,9%, 1 Comment (0,3 por mil). «2/2 contra 2/2» (iniciativa), 48 h orgânica: 1.294 Views, skip 39,3%. Nos dois, uma regra simples com a conta cedo trouxe descoberta; este episódio usa o mesmo princípio. APNAP foi impulsionado e com collab: não entra na comparação. Amostra pequena, sem falar de causa.
- **Hipótese:** a duplicação visual simples gera Saves por mil Views orgânicas acima dos sociais recentes (amigo: 3 em 223; tio: 3 em 235), sem impulso nas primeiras 48 h.
- **Atenção à comparação:** 3 Saves em 223 e em 235 são cerca de 13 por mil, mais do que os 5,0 por mil do Hexproof. Com números tão pequenos, a taxa dos sociais pode enganar; ler também os Saves em número absoluto.
- **Variável:** conta visual de duplicação (1 vira 2, 3 viram 6) em vez de conta de dano ou de vida.
- **Métrica principal:** Saves por mil Views orgânicas em 48 h. Secundárias: Views orgânicas, % de não seguidores, skip rate, Comments por mil, Reposts, Follows por mil, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 24/01 e 29/01/2027, 21:15. Comparar orgânico com orgânico.
- **Limitações:** amostra pequena; carta conhecida de Commander; sem telemetria. O enquadramento da sala mudou em relação aos episódios comparados.
- **utm_campaign:** `1-ficha-entraram-2`'''
dev='''- **Roteiro:** as cinco falas são as do briefing, palavra por palavra. A primeira aparece escrita «1 ficha. Entraram 2.» e é dita «Uma ficha. Entraram duas.», porque ficha é feminino.
- **Texto da carta:** o impresso de 2011 diz «put … tokens onto the battlefield»; mostro o impresso. O Oracle atual diz «create». O efeito é o mesmo.
- **Ficha de apoio, escolhida por mim (o briefing não a nomeia):** a ficha oficial Wolf 2/2 verde, também de Innistrad, com o artista creditado na tela.
- **Cena dos 9,7 aos 12,7 s:** o contador passa de «criaria 1, entram 2» até «criaria 8, entram 16», sempre o dobro exato.
- **Tempos:** a conta 1 para 2 está no primeiro quadro; a segunda ficha entra aos 1,3 s; 3 viram 6 aos 9,1 s. O briefing pedia até 12 s. Vozes sem aceleração.
- **Chamada na sala:** a última fala é dita com a Parallel Lives inteira na tela, antes do scanner.
- **Scanner do fecho:** é a gravação real da fila, com a Iron Man Armor e o valor de referência que o app mostrou (R$ 15,00). A tela avisa: «Demonstração real do app, com outra carta». Não simula o scan da Parallel Lives. O fecho não fala de decks.
- Preço da carta: não aparece, como o briefing pede.'''
aviso='''## Para o Muse
- Com esta entrega vai a v2 de «10 terrenos. 1.024 insetos.» (Scute Swarm), com as três correções da revisão de 01/01.
- `briefing-2027-01-23.md` (Dark Confidant) é o próximo, a 03/01.'''
ouvir="«Parallel Lives» (5,0 a 6,2 s e na última fala, perto dos 13,5 s), «duas» (perto dos 2 s) e «Escaneia» (12,8 s; no outro take a transcrição ouviu «Escaneie»). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos."
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «1 ficha. Entraram 2.» (MB-EP79)
- **Briefing:** `briefing-2027-01-22.md`
- **Slot:** 22/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 02/01/2027 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** a conta (1 ficha, entraram 2) está no primeiro quadro; 3 viram 6 aos 9,1 s.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Regra: se um efeito criaria uma ou mais fichas sob o seu controle, cria o dobro dessas fichas. Só fichas, não marcadores. Duas cópias dão quatro vezes (ruling de 01/09/2023). Impressão, texto, rulings e legalidade em Commander conferidos em api.scryfall.com a 02/01/2027.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 02/01: a Parallel Lives só aparecia como próximo briefing desta corrida.

## Legenda
{LEG}

## Comentário fixado
{FIX}

## Texto alternativo
{ALT}

## CTA e scanner
- Um só CTA, dito pelo Mana na sala; a gravação real do scanner vem a seguir, sem fala.

## Caixa de perguntas (Story)
Não pedida no briefing.

## Música e sons
- `midnight_throttle` (faixa da série, do Ibisson) e efeitos sintetizados.

## Vozes e créditos ElevenLabs
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 622 créditos. No vídeo: take 2 do Mana e take 1 do Burn.
- Conta antes das gerações de hoje: 78.382 de 120.130 créditos usados; depois, 79.004. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep79/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
# ---------- MB-EP53 v2
r1='2027-01-01_2115_manaburn_dez-terrenos-mil-insetos_v1'; r2=r1[:-2]+'v2'; b=EP[53]; d2,m2=med(ENT/f'{r2}.mp4')
T=(ENT/f'{r1}_registo.md').read_text(encoding='utf-8')
def tr(o,n):
    global T
    assert T.count(o)==1,(T.count(o),o); T=T.replace(o,n)
T=T.replace(r1,r2).replace(r2+'_caixa',r1+'_caixa')
tr('.mp4` · v1, já no design publicado da série (o das v2 e v3)','.mp4` · v2 (a v1 fica como está)')
MUDOU='''- **Correções pedidas no manifesto (01/01) e o que foi feito:**
  1. **Fecho:** saiu «organize seus decks»; ficou «Escaneie suas cartas e organize sua coleção.» O scanner mostra outra carta, e a tela avisa «Demonstração real do app, com outra carta».
  2. **Dupla e sala:** todas as cenas foram refeitas. Mana, Burn e a TV aparecem grandes na metade de baixo (em três falas do Burn o plano fecha na dupla); a carta, a conta e a grelha dos insetos ficam na parede. Não há vazio roxo.
  3. **Capa:** nova, com a Scute Swarm inteira à vista e o título fora da carta.
- **Também mudou:** a última fala é dita na sala, com a carta, antes do scanner (por isso a v2 é 1,4 s mais longa). Na fala «Eu só queria baixar um terreno» entra uma Forest (Foundations, nº 280, arte de Rebecca Guay).
- **Vozes e roteiro:** os mesmos da v1, 0 créditos.
- **Slot:** o de 01/01 já passou. Não escolhi outro; o manifesto dá a v2 como candidata a um slot vago, por decisão do Ibisson.'''
i=T.index('- **Estado:**'); j=T.index('- **Payoff:**')
T=T[:i]+f'- **Estado:** `pronto-revisao` · v2 entregue a 02/01/2027 às {hora} (Lisboa)\n- **Medidas:** {m2}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.\n{MUDOU}\n'+T[j:]
tr('- **Slot sugerido:** 01/01/2027 21:15 (Lisboa)','- **Slot:** por definir (o original, 01/01/2027 21:15, já passou)')
tr('`_contact-sheet.jpg`, `_caixa-perguntas.png`, ','`_contact-sheet.jpg`, '); tr('na voz do Mana, sobre o fecho:','na voz do Mana, dito na sala antes do fecho:')
tr('- **Horário:** 01/01/2027 20:00 (Lisboa). Porquê: 20:00, uma hora antes:','- **Horário:** uma hora antes do novo slot:'); tr('- **Arte:** ','- **Arte (a da v1, já no Drive):** ')
tr('insetos_v1_original.mp4','insetos_v2_original.mp4') if 'insetos_v1_original.mp4' in T else None
T=T.rstrip('\n')+'\n\n## Para o Muse\n- A legenda e o comentário fixado são os da v1, de 24/12, anteriores à regra da chamada final (26/12), que pede a carta da pessoa no fixado. A revisão de 01/01 não os apontou e não os mudei.\n'
(ENT/f'{r2}_registo.md').write_text(T,encoding='utf-8')
for dia,p in (('2027-01-22',rad),('2027-01-01',r2)):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(79,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP79\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP79 · 1 ficha. Entraram 2. (MB-EP79)

## Identificação
- ID editorial: MB-EP79 · Formato: Sofá · Família: conta de fichas · Horário sugerido: 22/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 02/01/2027, `briefing-2027-01-22.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing.
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Se um efeito criaria fichas sob o seu controle, a Parallel Lives cria o dobro: 1 vira 2, 3 viram 6.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (02/01/2027)
- ElevenLabs `eleven_v4`, dois takes de cada: 622 créditos. No vídeo: take 2 do Mana e take 1 do Burn.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep79/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
- Cenas geradas por `comum/ferramentas/lote_janeiro_2027/e4.py`.

## Pendências
- Ouvir as palavras acima, rever e publicar; métricas a 48 h e 7 dias.
''')
def sub(p,ps):
    x=p.read_text(encoding='utf-8')
    for o,n in ps:
        assert o in x,(p.name,o); x=x.replace(o,n,1)
    p.write_text(x,encoding='utf-8')
F=G/'comum/ferramentas/lote_janeiro_2027'
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia79.py','capa_sala.py','fecho_sala.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia79.py' not in x: sub(F/'LEIA-ME.md',[('`dia78.py`:','`dia78.py`, `dia79.py`:')])
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP79 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP53 |')); o='(526 créditos, dois takes); falta'; assert o in L[i]
    L[i]=L[i].replace(o,'(526 créditos, dois takes); v1 reprovada pelo Muse a 01/01; v2 a 02/01/2027 com sala, capa e fecho refeitos (0 créditos); falta')
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP78 |'))
    L.insert(i+1,f"| MB-EP79 | «1 ficha. Entraram 2.» Formato Sofá, conta de fichas: o encantamento que duplica cada ficha | Parallel Lives (ISD 199) | 1 ficha. Entraram 2. | 1 FICHA. ENTRARAM 2 | EM PRODUÇÃO | Corrida diária de 02/01/2027, briefing do Muse para 22/01/2027 21:15; vídeo final com fecho (622 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP79 «' not in x: sub(S,[(mk,mk+"**Corrida diária de 02/01/2027 (16:00)**: MB-EP79 «1 ficha. Entraram 2.» (Parallel Lives, 22/01/2027 21:15, 21,7 s) e v2 do MB-EP53 «10 terrenos. 1.024 insetos.» (28,6 s, correções do Muse) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-23.md` (Dark Confidant).\n\n"),(" Próximo: `briefing-2027-01-22.md` (Parallel Lives).",''),('Próximo ID livre: MB-EP79.','Próximo ID livre: MB-EP80.')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP79' not in x: h.write_text(x.rstrip('\n')+"\n- 02/01/2027 · Corrida diária das 16:00: MB-EP79 (Parallel Lives, slot 22/01/2027) e v2 do MB-EP53 (Scute Swarm), entregues para revisão no Drive. Nada publicado.\n",encoding='utf-8')
q=kit(53,b,r2); x=(q/'ficha.md').read_text(encoding='utf-8')
if 'v2 (02/01/2027)' not in x:
    i=x.index('## Controlo de qualidade'); j=x.index('## Ficheiros finais'); x=x[:i]+f'## v2 (02/01/2027)\n{MUDOU}\n\n## Controlo de qualidade (`qc.json`)\n- v2: {m2}\n\n'+x[j:]; (q/'ficha.md').write_text(x,encoding='utf-8')
    sub(q/'ficha.md',[(f'radical `{r1}`',f'radical `{r2}` (vale esta; a v1 fica guardada)')])
