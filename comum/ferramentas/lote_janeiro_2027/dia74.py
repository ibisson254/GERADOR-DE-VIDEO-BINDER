"""29/12/2026: registo do MB-EP74 (briefing de 18/01/2027) e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP74
rad='2027-01-18_2115_manaburn_terrenos-virados-ainda-nao_v1'; a=EP[74]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''Terrenos virados. Ainda não.

A Force of Will custa 5 de mana no papel, mas pode sair por 1 de vida e uma carta azul exilada da mão.

Quem relaxa porque o oponente tá sem mana descobre o preço na hora da anulação.

Escaneia a sua Force of Will no BINDER Vision e guarda na sua coleção. Link na bio.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual carta você já viu anular a jogada da mesa com todos os terrenos virados? Conta a carta e o que ela anulou. Marca quem sempre relaxa cedo demais.'
ALT='Mana e Burn mostram a Force of Will real de Alliances, que custa 5 de mana mas pode ser jogada pagando 1 de vida e exilando uma carta azul da mão para anular uma mágica mesmo com os terrenos virados.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 27/12):** POVs de mesa com 6.265, 5.552 e 5.473 Views (análise de 21/12). «Tio na ceia» fechou as 48 h com 235 Views orgânicas, skip rate 50,8% e 0 Follows; a fórmula social foi refutada como motor de descoberta. Stocking Tiger: 206 orgânicas de 2.016, skip 56,0%.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 29/12 15:00):** «A comum mais vendida» fechou as 48 h: ~146 Views orgânicas de 1.780, skip 55,1% (refutou descoberta orgânica por ranking). Parciais: «7 elfos» ~41 h, 336 orgânicas, 5 Comments (14,9 por mil), skip 54,8%; «3 erros» ~17 h, 251 Views, 1 Comment, skip 55,7%. Amostra pequena; não muda este briefing.
- **Hipótese:** POV de mesa com terrenos virados nos 0–2 s gera Comments por mil Views orgânicas acima dos episódios sociais recentes (tio: 0 em 235; amigo: 1 em 201), sem impulso.
- **Variável:** abertura POV de mesa (terrenos virados) em vez de conta final na tela. Está no primeiro quadro.
- **Métrica principal:** Comments por mil Views orgânicas em 48 h. Secundárias: Views orgânicas, % de não seguidores, skip rate, Saves ÷ Views, Reposts, Follows por mil Views orgânicas, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 20/01 e 25/01/2027, 21:15. Comparar com os POVs de mesa da análise de 21/12, «tio» e «amigo», orgânico com orgânico, idade parecida.
- **Limitações:** carta antiga pode falar com nicho competitivo; segunda-feira à noite; sem telemetria do app; sem impulso nas primeiras 48 h.
- **utm_campaign:** `terrenos-virados-ainda-nao`'''
dev='''- **Fala final e legenda mudadas (correção registada no manifesto a 28/12):** o briefing pede «Escaneia a sua Force of Will e vê de qual edição é a sua.» Ficou «Escaneia a sua Force of Will e guarda na sua coleção.», e a legenda igual. O resto do texto é o do briefing.
- **Texto da carta:** o impresso de Alliances diz «remove a blue card in your hand from the game»; «exile» é o texto atual (Oracle). Mostro o texto impresso, sem o reescrever, e a palavra «EXÍLIO» na carta que sai da mão. O tipo impresso é «Interrupt», hoje mágica instantânea; o vídeo não fala do tipo.
- **Cartas de apoio, escolhidas por mim:** quatro Islands de Ice Age viradas, a Gishath como jogada anulada e a Time Warp como a carta azul exilada. O briefing não as nomeia. Todas são reais, com artista creditado na tela.
- **Vida 40 para 39:** é a vida inicial de Commander, só para mostrar o −1.
- **«SEM VIRAR TERRENO»:** os terrenos já estão virados desde o início e continuam assim; o vídeo não diz «grátis», como o briefing pede.
- **Payoff:** o custo alternativo aparece aos 8,3 s e a anulação aos 10,9 s, dentro dos prazos do briefing (10 s e 14 s), mas depois dos 7 s da regra geral. A carta e o gancho estão no primeiro quadro.
- **«BINDER VISION»** aparece no fecho, no texto do scanner e no logótipo. O fecho padrão ainda diz «organize seus decks», já anotado no manifesto como dívida comum à fila; não mexi.
- **Scanner do fecho:** é a gravação real que existe, com a Iron Man Armor. Não simula o scan da Force of Will.
- Preço: não aparece, como o briefing pede.'''
aviso='''## Para o Muse
- `briefing-2027-01-19.md` (Cabal Coffers), a produzir a 30/12: a chamada promete «binder público». O `PRODUTO.md` do BINDER Vision marca perfil e coleção públicos como «não anunciar como argumento», e o relatório de estado de 27/12 citado no manifesto diz que é seguro. Se o briefing ou o manifesto não decidirem até às 16:00 de 30/12, troco por escanear e guardar na coleção, e declaro no registo.
- Correções abertas de 28/12 (Lambe-lambe e react): dependem da escuta do Ibisson, por isso não fiz versão nova.'''
ouvir='«Force of Will» do Mana (5,1 a 6,1 s) e do Burn (17,5 a 19 s), «Cinco de mana no papel» (6,2 a 7,6 s) e «terreno nenhum» (11,7 a 12,7 s). A voz do Burn junta o take 1 (duas primeiras falas) e o take 2 (última), porque o «Will» do take 1 saiu menos claro na transcrição. Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.'
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «Terrenos virados. Ainda não.» (MB-EP74)
- **Briefing:** `briefing-2027-01-18.md` (27/12/2026, passo das 15:00)
- **Slot:** 18/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 29/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** o custo alternativo aparece aos 8,3 s; a jogada é anulada aos 10,9 s, com os terrenos ainda virados.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Force of Will {{3}}{{U}}{{U}}: pode-se pagar 1 de vida e exilar uma carta azul da mão em vez do custo de mana; anula a mágica alvo. Impressão e texto conferidos em api.scryfall.com a 29/12/2026.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 29/12: a Force of Will não aparecia.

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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 358 créditos. No vídeo: Mana take 1; Burn takes 1 e 2.
- Conta antes das gerações de hoje: 66.975 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep74/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
for dia,p in (('2027-01-18',rad),):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(74,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP74\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP74 · Terrenos virados. Ainda não. (MB-EP74)

## Identificação
- ID editorial: MB-EP74 · Formato: Sofá · Família: POV de mesa · Horário sugerido: 18/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 29/12/2026, `briefing-2027-01-18.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing, com a última fala mudada (ver Desvios).
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Quem está com os terrenos virados ainda pode dizer não: a Force of Will troca 5 de mana por 1 de vida e uma carta azul da mão.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (29/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 358 créditos. No vídeo: Mana take 1; Burn takes 1 e 2.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep74/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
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
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia74.py','capas.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia74.py' not in x: sub(F/'LEIA-ME.md',[('`dia73.py`:','`dia73.py`, `dia74.py`:')])
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP74 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP73 |'))
    L.insert(i+1,f"| MB-EP74 | «Terrenos virados. Ainda não.» Formato Sofá, POV de mesa: sem mana ainda dá para anular | Force of Will (ALL 28) | Terrenos virados. Ainda não. | TERRENOS VIRADOS. AINDA NÃO | EM PRODUÇÃO | Corrida diária de 29/12/2026, briefing do Muse para 18/01/2027 21:15; vídeo final com fecho (358 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP74' not in x: sub(S,[(mk,mk+'**Corrida diária de 29/12/2026 (16:00)**: MB-EP74 «Terrenos virados. Ainda não.» (Force of Will, 18/01/2027 21:15, 21,3 s) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-19.md` (Cabal Coffers).\n\n'),(' Próximo: `briefing-2027-01-18.md` (Force of Will).','')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP74' not in x: h.write_text(x.rstrip('\n')+'\n- 29/12/2026 · Corrida diária das 16:00: MB-EP74 (Force of Will, slot 18/01/2027), entregue para revisão no Drive. Nada publicado.\n',encoding='utf-8')
