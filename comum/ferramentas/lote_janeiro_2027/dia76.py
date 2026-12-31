"""31/12/2026: registo do MB-EP76 (briefing de 20/01/2027), v2 do MB-EP75 e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP76
rad='2027-01-20_2115_manaburn_1-de-vida-1-fada_v1'; a=EP[76]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''1 de vida. 1 fada. Todo turno.

A Bitterblossom cobra 1 de vida na sua manutenção e entrega uma Fada Ladina 1/1 com voar: em 5 turnos, 5 de vida por 5 fadas, se ela ficar em campo.

Escaneia a sua Bitterblossom e guarda ela na sua coleção no BINDER Vision. Link na bio.

Carta: Bitterblossom (Morningtide, 2008), arte de Rebecca Guay. © Wizards of the Coast. Conteúdo de fã não oficial.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual carta da sua coleção cobra um preço todo turno e você paga sorrindo? Conta a carta e o que ela já te custou numa partida.'
ALT='Mana e Burn mostram a Bitterblossom real de Morningtide, arte de Rebecca Guay: no início da manutenção, perder 1 de vida cria uma Fada Ladina preta 1/1 com voar, e em 5 turnos são 5 de vida por 5 fadas se a carta ficar em campo.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing):** «Seu namorado pelo deck dele», 7 dias: 10.807 Views (8.685 orgânicas), skip rate 28,5%, 150 Saves, 23 Follows. «Amigo»: 223 orgânicas, skip 44,4%, 3 Saves. «Tio»: 235 orgânicas, skip 50,8%, 3 Saves.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 31/12 15:00):** «7 elfos», número acumulado, fechou as 48 h com 351 Views orgânicas, 6 Saves (17,1 por mil), skip 54,6%. «21 de dano», parcial a ~16 h: 223 Views, 5 Saves (22,4 por mil), skip 53,7%. É o comparável mais próximo em Saves; a retenção dos dois é fraca. Amostra pequena.
- **Hipótese:** a conta acumulada turno a turno, com carta e arte nomeadas, gera Saves por mil Views orgânicas acima dos sociais recentes, sem impulso nas primeiras 48 h.
- **Variável:** conta acumulada turno a turno, em vez de conta instantânea.
- **Métrica principal:** Saves por mil Views orgânicas em 48 h. Secundárias: Views orgânicas, % de não seguidores, skip rate, Comments por mil, Reposts, Follows por mil, toques no link da bio. Shares: ausente na fonte.
- **Leituras:** 22/01 e 27/01/2027, 21:15. Comparar orgânico com orgânico.
- **Limitações:** carta antiga e de nicho; quarta à noite; sem telemetria por episódio. O enquadramento novo da sala também muda em relação aos episódios comparados.
- **utm_campaign:** `1-de-vida-1-fada`'''
dev='''- **Enquadramento:** segue a correção do manifesto de 30/12 ao MB-EP75. A dupla e a TV aparecem inteiras na metade de baixo (na pergunta do Burn o plano fecha só na dupla), a carta e a conta ficam na parede, e não há vazio roxo.
- **Chamada na sala:** a última fala é dita com a Bitterblossom inteira na tela, antes do scanner. Assim o nome da carta não cai sobre a gravação de outra carta.
- **Fecho:** cópia do fecho padrão com «Escaneie suas cartas e organize sua coleção.» no lugar da linha dos decks. O fecho original do estúdio não foi alterado.
- **Scanner do fecho:** é a única gravação real que existe, com a Iron Man Armor e o valor de referência que o app mostrou (R$ 15,00). O vídeo avisa na tela: «Demonstração real do app, com outra carta». Não simula o scan da Bitterblossom.
- **Texto da carta:** o impresso de Morningtide diz «put a 1/1 black Faerie Rogue creature token with flying into play» e «Tribal Enchantment»; mostro o impresso. O Oracle atual diz «create» e «Kindred». O efeito é o mesmo.
- **Carta de apoio, escolhida por mim:** a ficha oficial Faerie Rogue de Morningtide (arte de Jim Nelson), creditada na tela. O briefing não a nomeia.
- **Tese:** a tela diz «SE ELA FICAR EM CAMPO» junto dos 5 turnos. O vídeo não diz que as 5 fadas sobrevivem nem que é de graça. O episódio não fala de preço da Bitterblossom.
- **Tempos:** a promessa está no primeiro quadro; a regra fecha aos 11,2 s e a conta dos 5 turnos aos 13 s, dentro dos prazos do briefing (12 s e 18 s).'''
aviso='''## Para o Muse
- Vai junto a v2 do MB-EP75 (19/01), com as três correções de 30/12.
- `briefing-2027-01-21.md` (Bolas's Citadel) é o próximo, a 01/01.'''
ouvir='«Bitterblossom» (5,7 a 6,5 s e na última fala, aos 15,8 s), «um, um» lido para 1/1 (10 a 10,4 s) e «aluguel» (4,4 a 4,8 s). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.'
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «1 de vida. 1 fada. Todo turno.» (MB-EP76)
- **Briefing:** `briefing-2027-01-20.md`
- **Slot:** 20/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 31/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** a troca (−1 de vida, +1 fada) está no primeiro quadro; a regra fecha aos 11,2 s e os 5 turnos aos 13 s.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Regra: no início da sua manutenção, você perde 1 de vida e cria uma ficha de criatura Fada Ladina preta 1/1 com voar. 5 turnos: 5 de vida e 5 fadas (cálculo). Impressão e texto conferidos em api.scryfall.com a 31/12/2026.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 31/12: a Bitterblossom não aparecia.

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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 330 créditos. No vídeo: take 1 dos dois.
- Conta antes das gerações de hoje: 71.451 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep76/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
# ---------- MB-EP75 v2
r1='2027-01-19_2115_manaburn_pagou-2-recebeu-8_v1'; r2=r1[:-2]+'v2'; b=EP[75]; d2,m2=med(ENT/f'{r2}.mp4')
T=(ENT/f'{r1}_registo.md').read_text(encoding='utf-8')
def tr(o,n):
    global T
    assert T.count(o)==1,(T.count(o),o); T=T.replace(o,n)
T=T.replace(r1,r2)
tr('.mp4` · v1','.mp4` · v2 (a v1 fica como está)')
i=T.index('- **Estado:**'); j=T.index('- **Payoff:**')
MUDOU='''- **Correções pedidas no manifesto (30/12) e o que foi feito:**
  1. **Fecho:** saiu «organize seus decks»; ficou «Escaneie suas cartas e organize sua coleção.» Como o scanner mostra outra carta, a tela avisa «Demonstração real do app, com outra carta».
  2. **Dupla e sala:** todas as cenas foram refeitas. Mana, Burn e a TV aparecem grandes na metade de baixo (na primeira fala do Burn o plano fecha só na dupla); a carta e a conta ficam na parede. Não há vazio roxo.
  3. **Capa:** nova, com o Cabal Coffers inteiro à vista e o título fora da carta.
- **Ponto ainda aberto, o benefício do fecho:** o manifesto aceita o do briefing («binder público») ou uma decisão registada do Ibisson. Não encontrei essa decisão, e a fonte do produto (`PRODUTO.md`) diz para não anunciar perfil e coleção públicos. Mantive «guarda na sua coleção». Se houver decisão, muda só a última fala e as legendas.
- **Vozes:** as mesmas da v1, 0 créditos.'''
T=T[:i]+f'- **Estado:** `pronto-revisao` · v2 entregue a 31/12/2026 às {hora} (Lisboa)\n- **Medidas:** {m2}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.\n{MUDOU}\n'+T[j:]
i=T.index('- **Scanner do fecho:**'); j=T.index('- Preço: não aparece')
T=T[:i]+'- **Scanner do fecho:** é a gravação real que existe, com a Iron Man Armor, e a tela diz que é outra carta. Não simula o scan do Cabal Coffers. O fecho é uma cópia com a linha dos decks trocada; o original do estúdio não mudou.\n'+T[j:]
i=T.index('## Para o Muse'); T=T[:i]+'## Para o Muse\n- As três correções estão no topo deste registo, com o ponto do «binder público» em aberto.\n'
(ENT/f'{r2}_registo.md').write_text(T,encoding='utf-8')
for dia,p in (('2027-01-20',rad),('2027-01-19',r2)):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(76,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP76\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP76 · 1 de vida. 1 fada. Todo turno. (MB-EP76)

## Identificação
- ID editorial: MB-EP76 · Formato: Sofá · Família: conta acumulada · Horário sugerido: 20/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 31/12/2026, `briefing-2027-01-20.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing.
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- A Bitterblossom cobra 1 de vida por turno e entrega uma fada 1/1 com voar: em 5 turnos, 5 de vida por 5 fadas, se ficar em campo.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (31/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 330 créditos. No vídeo: take 1 dos dois.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep76/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
- Cenas geradas por `comum/ferramentas/lote_janeiro_2027/e4.py`.

## Pendências
- Ouvir as palavras acima, rever e publicar; métricas a 48 h e 7 dias.
''')
def sub(p,ps):
    x=p.read_text(encoding='utf-8')
    for o,n in ps:
        assert o in x,(p.name,o); x=x.replace(o,n,1)
    p.write_text(x,encoding='utf-8')
q=kit(75,b,r2)
if 'v2 (31/12/2026)' not in (q/'ficha.md').read_text(encoding='utf-8'):
    x=(q/'ficha.md').read_text(encoding='utf-8'); i=x.index('## Controlo de qualidade'); j=x.index('## Ficheiros finais'); x=x[:i]+f'## v2 (31/12/2026)\n{MUDOU}\n\n## Controlo de qualidade (`qc.json`)\n- v2: {m2}\n\n'+x[j:]; (q/'ficha.md').write_text(x,encoding='utf-8')
    sub(q/'ficha.md',[(f'radical `{r1}`',f'radical `{r2}` (vale esta; a v1 fica guardada)'),(' O fecho padrão ainda diz «organize seus decks», dívida já anotada no manifesto; não mexi.',' Na v2, o fecho é uma cópia com «organize sua coleção».')])
F=G/'comum/ferramentas/lote_janeiro_2027'
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia76.py','capa_sala.py','fecho_sala.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia76.py' not in x:
    sub(F/'LEIA-ME.md',[('`dia75.py`:','`dia75.py`, `dia76.py`:')]); x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
    (F/'LEIA-ME.md').write_text(x.rstrip('\n')+'\n- `sala=True` em `e4.py` (desde o MB-EP75 v2): dupla e TV inteiras em baixo, carta e conta na parede. `capa_sala.py` faz a capa com a carta inteira; `fecho_sala.py` faz a cópia do fecho sem «decks».\n',encoding='utf-8')
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP76 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP75 |')); o='(362 créditos, dois takes); falta rever e publicar'; assert o in L[i]
    L[i]=L[i].replace(o,'(362 créditos, dois takes); v2 a 31/12 com sala, capa e fecho refeitos (0 créditos); falta rever e publicar')
    L.insert(i+1,f"| MB-EP76 | «1 de vida. 1 fada. Todo turno.» Formato Sofá, conta acumulada: um encantamento que cobra vida e paga em fadas | Bitterblossom (MOR 58) | 1 de vida. 1 fada. Todo turno. | 1 DE VIDA. 1 FADA | EM PRODUÇÃO | Corrida diária de 31/12/2026, briefing do Muse para 20/01/2027 21:15; vídeo final com fecho (330 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP76' not in x: sub(S,[(mk,mk+'**Corrida diária de 31/12/2026 (16:00)**: MB-EP76 «1 de vida. 1 fada. Todo turno.» (Bitterblossom, 20/01/2027 21:15, 24,0 s) e v2 do MB-EP75 (sala, capa e fecho refeitos) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-21.md` (Bolas\'s Citadel).\n\n'),(' Próximo: `briefing-2027-01-20.md` (Bitterblossom).',' Vale a v2 de 31/12.')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP76' not in x: h.write_text(x.rstrip('\n')+'\n- 31/12/2026 · Corrida diária das 16:00: MB-EP76 (Bitterblossom, slot 20/01/2027) e v2 do MB-EP75, entregues para revisão no Drive. Nada publicado.\n',encoding='utf-8')
