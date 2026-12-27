"""Registo do MB-EP72 (briefing do Muse para 16/01/2027) e entrada no repositório."""
import sys,pathlib,shutil,re,datetime,json,subprocess
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; rad='2027-01-16_2115_manaburn_mesma-carta-outra-borda_v1'; a=EP[72]
d,m=med(ENT/f'{rad}.mp4'); hora=datetime.datetime.now().strftime('%H:%M')
falas='\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''Mesma carta. Outra borda.

O Lightning Bolt dá os mesmos 3 de dano e tem a mesma arte de Christopher Rush, mas a borda entrega a edição: preta em Alpha e Beta, branca em Unlimited e Revised.

Pra quem coleciona, não é a mesma carta.

Escaneia as suas no BINDER Vision e descobre qual edição você tem. Link na bio.

#MagicTheGathering #MTG #Commander #MTGBrasil #Colecionismo #BinderVision'''
FIX='Você tem carta antiga em casa? A borda preta, B borda branca, C nem sei onde ela tá. Comenta a sua e marca quem guarda carta em caixa de sapato desde os anos noventa.'
FIX2='Você tem carta antiga em casa? Conta qual é a sua mais velha e se a borda dela é preta ou branca. E marca quem guarda carta em caixa de sapato desde os anos noventa.'
ALT='Mana e Burn comparam cópias reais de Lightning Bolt de borda preta de Alpha e Beta com cópias de borda branca de Unlimited e Revised, todas com arte de Christopher Rush e 3 de dano.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 26/12):** DhYtpqLzQ2H, parcial de ~17 h: Save rate 2,0% e Like rate 9,8% com 164 Views orgânicas; conta em 30 dias: 816 Saves em 106.570 Views. Lista pura fraca: DhC5CuNOvpT, 652 Views orgânicas em 7 dias. Amostra pequena.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 27/12 15:00):** o mesmo DhYtpqLzQ2H, a ~42 h, está em Save rate 2,3% com 201 Views orgânicas, ainda sem fechar. «Seu tio» fechou as 48 h com 235 Views orgânicas e skip rate 50,8%; a hipótese social foi refutada como motor de descoberta. Não muda este briefing, que já é de utilidade.
- **Hipótese:** utilidade de coleção em close (a borda diz a edição) gera Saves ÷ Views acima da lista pura, mesmo com menos Views.
- **Variável:** gancho de contraste visual, preto contra branco, nos primeiros 2 s, em vez de número. Está no primeiro quadro.
- **Métrica principal:** Saves ÷ Views a 7 dias. Secundárias: Views orgânicas a 48 h, % de não seguidores, skip rate, Reposts, Follows por mil Views orgânicas, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 18/01 e 23/01/2027, 21:15. Comparar com Mana & Burn de utilidade ou lista, orgânico com orgânico.
- **Limitações:** coleção antiga pode ter teto de descoberta; sábado à noite; sem telemetria do app; sem impulso nas primeiras 48 h.
- **utm_campaign:** `mesma-carta-outra-borda`'''
dev='''- **A confirmar antes de publicar:** a fala final promete que o scan diz a edição. A gravação do scanner que existe mostra a Iron Man Armor com o nome e a coleção; não há gravação do BINDER Vision a distinguir Alpha, Beta, Unlimited e Revised do mesmo Lightning Bolt. Não testei isso. Se o app não separa as quatro, a promessa do CTA e da legenda fica maior do que o produto.
- **Texto da carta:** o briefing pede zoom em «deals 3 damage», mas o impresso nas quatro é «does 3 damage to one target». Mostro o texto impresso, sem o reescrever; «deals 3 damage to any target» é o texto atual (Oracle). O sentido da fala é o mesmo.
- **Comentário fixado:** o do briefing pede A, B ou C, e as letras não são faladas no vídeo. Pela regra «CHAMADA FINAL» de 26/12, o recomendado é o «ajustado» acima, que pede a carta da pessoa. O original está logo abaixo, sem alteração.
- **Fala final:** ficou a do roteiro. «Escaneia a sua» refere-se ao Lightning Bolt do episódio, mas não diz o nome da carta.
- **«1993» na tela** acompanha só Alpha e Beta, como na fala. Unlimited (dezembro de 1993) e Revised (abril de 1994) entram sem data.
- **«BINDER VISION»** aparece no fecho, no texto do scanner e no logótipo, e não como texto por cima da fala.
- **Scanner do fecho:** é a gravação real que existe, com a Iron Man Armor. Não simula o scan do Lightning Bolt.
- Além da borda, o vídeo não afirma nada sobre moldura ou cor, como o briefing pede. Preço: não aparece.'''
T=f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «Mesma carta. Outra borda.» (MB-EP72)
- **Briefing:** `briefing-2027-01-16.md` (26/12/2026, passo das 15:00)
- **Slot:** 16/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 27/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** aos 6,5 s aparece «BORDA PRETA»; aos 11,4 s as quatro edições já estão nomeadas.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Custo {{R}}, mágica instantânea, 3 de dano; mesma arte de Christopher Rush nas quatro. Cor da borda, número, data e artista conferidos em api.scryfall.com a 27/12/2026: Alpha (05/08/1993) e Beta (04/10/1993) preta; Unlimited (01/12/1993) e Revised (11/04/1994) branca.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 27/12: o Lightning Bolt já apareceu noutras pautas (EP56, VIT04, ST01), nunca com este ângulo.

## Legenda
{LEG}

## Comentário fixado
**Recomendado (ajustado à regra de 26/12):**
{FIX2}

**Original do briefing:**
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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 431 créditos. No vídeo: take 1 dos dois.
- Conta antes desta geração: 62.476 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep72/`

## Ouvir às 19:30
«três de dano» (2,7 a 5 s), «Alpha» e «Beta» (7,2 a 8 s), «Unlimited» e «Revised» (10,7 a 12 s), «impressão» (14,5 a 15,3 s) e «Escaneia» (18,5 a 19,5 s). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.

## Desvios e conflitos
{dev}
'''
(ENT/f'{rad}_registo.md').write_text(T,encoding='utf-8')
P=pathlib.Path('/mnt/project-files/automacao-diaria/diario/2027-01-16'); P.mkdir(parents=True,exist_ok=True)
for f in ENT.glob('2027-01-16_2115*'): shutil.copy(f,P)
# repositório
k=H/'x72/kit'; q=G/'manaburn/episodios'/a['pasta']; q.mkdir(exist_ok=True)
for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{rad}_capa.jpg',q/'MB_EP72_CAPA.jpg')
w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX2); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP72\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Borda, data e artista das quatro impressões lidos na API do Scryfall a 27/12/2026.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP72 · Mesma carta. Outra borda. (MB-EP72)

## Identificação
- ID editorial: MB-EP72 · Formato: Sofá · Família: coleção · Horário sugerido: 16/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 27/12/2026, `briefing-2027-01-16.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing, sem alterações.
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- O mesmo Lightning Bolt muda de edição pela borda: preta em Alpha e Beta, branca em Unlimited e Revised.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (27/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 431 créditos. No vídeo: take 1 dos dois.
- A ouvir: «três de dano» (2,7 a 5 s), «Alpha» e «Beta» (7,2 a 8 s), «Unlimited» e «Revised» (10,7 a 12 s), «impressão» (14,5 a 15,3 s) e «Escaneia» (18,5 a 19,5 s).

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep72/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
- Cenas geradas por `comum/ferramentas/lote_janeiro_2027/e4.py`.

## Pendências
- Ouvir as palavras acima, rever e publicar; métricas a 48 h e 7 dias.
''')
F=G/'comum/ferramentas/lote_janeiro_2027'
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia72.py','capas.py']: shutil.copy(H/'jan'/f,F/f)
p=F/'LEIA-ME.md'; x=p.read_text(encoding='utf-8')
if 'dia72.py' not in x: p.write_text(x.rstrip('\n').replace('`dia71.py`: registo da entrega e ficha.','`dia71.py`, `dia72.py`: registo da entrega e ficha de cada dia.')+'\n',encoding='utf-8')
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP72 |') for l in L):
    i=max(i for i,l in enumerate(L) if l.startswith('| MB-EP71 |')); L.insert(i+1,f"| MB-EP72 | «Mesma carta. Outra borda.» Formato Sofá, coleção: a borda diz a edição | Lightning Bolt (LEA 161, LEB 162, 2ED 162, 3ED 162) | Mesma carta. Outra borda. | MESMA CARTA. OUTRA BORDA | EM PRODUÇÃO | Corrida diária de 27/12/2026, briefing do Muse para 16/01/2027 21:15; vídeo final com fecho (431 créditos, dois takes); falta confirmar que o app distingue as quatro edições, rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | MB-VIT04, MB-EP56 e MB-ST01 (Lightning Bolt noutros ângulos) | pauta do briefing |")
R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP72' not in x: S.write_text(x.replace(mk,mk+'**Corrida diária de 27/12/2026 (16:00)**: MB-EP72 «Mesma carta. Outra borda.» (Lightning Bolt, 16/01/2027 21:15, 22,5 s) no Drive (`02_prontos-revisao/`). **Falta** confirmar que o BINDER Vision distingue Alpha, Beta, Unlimited e Revised (a fala final promete a edição), ouvir, rever e publicar. Próximo: `briefing-2027-01-17.md` (Blasphemous Act).\n\n',1).replace(' Próximo: `briefing-2027-01-16.md` (Lightning Bolt).',''),encoding='utf-8')
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP72' not in x: h.write_text(x.rstrip('\n')+'\n- 27/12/2026 · Corrida diária das 16:00: MB-EP72 (Lightning Bolt, slot 16/01/2027), entregue para revisão no Drive. Nada publicado.\n',encoding='utf-8')
