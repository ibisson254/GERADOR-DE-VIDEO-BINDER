"""30/12/2026: registo do MB-EP75 (briefing de 19/01/2027) e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP73
rad='2027-01-19_2115_manaburn_pagou-2-recebeu-8_v1'; a=EP[75]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''Pagou 2. Recebeu 8.

Com 8 Pântanos em campo, o Cabal Coffers devolve 1 mana preta por cada um: líquido +6 numa ativação só.

Escaneia o seu Cabal Coffers no BINDER Vision e guarda na sua coleção. Link na bio.

Carta: Cabal Coffers (Torment, 2002), arte de Don Hazeltine. © Wizards of the Coast. Conteúdo de fã não oficial.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual terreno da sua coleção já pagou a jogada inteira da mesa? Conta a carta e quanta mana ela gerou. Marca quem sempre relaxa quando vê só Pântano.'
ALT='Mana e Burn mostram o Cabal Coffers real de Torment: com 8 Pântanos em campo, pagar 2 e virar o terreno adiciona 8 manas pretas, líquido +6. No fim, o scanner do BINDER Vision guarda uma carta na coleção.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 28/12):** «Seu namorado pelo deck dele», 7 dias: 10.807 Views (8.685 orgânicas e 2.122 pagas), skip rate 28,5%, 23 Follows. «Amigo», 48 h: 223 orgânicas, skip 44,4%, 1 Follow. «Tio», 48 h: 235 orgânicas, skip 50,8%, 0 Follows. «Comum mais vendida», parcial impulsionada: 137 orgânicas de 1.767, skip 55,6%.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 30/12 15:00):** «7 elfos», também número absurdo, fechou as 48 h (leitura a ~65 h) com 351 Views orgânicas, 5 Comments (14,2 por mil), skip 54,6% e 0 Follows: inconclusivo em descoberta, com sinal de comentários. É o comparável mais próximo deste episódio. Amostra pequena.
- **Hipótese:** número absurdo com a conta nos 0–2 s e um só benefício no fecho gera Comments por mil Views orgânicas acima dos sociais recentes (amigo: 1 em 223; tio: 0 em 235), sem impulso.
- **Variável:** fecho de propaganda com um benefício único. O briefing pedia «binder público»; o vídeo usa «guardar na coleção» (ver Desvios). A leitura tem de contar com esta troca.
- **Métrica principal:** Comments por mil Views orgânicas em 48 h. Secundárias: Views orgânicas, % de não seguidores, skip rate, Saves ÷ Views, Reposts, Follows por mil, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 21/01 e 26/01/2027, 21:15. Comparar com número absurdo orgânico da conta, «amigo» e «tio», orgânico com orgânico.
- **Limitações:** primeira terça de propaganda, sem comparável direto; carta antiga; sem telemetria por episódio; sem impulso nas primeiras 48 h.
- **utm_campaign:** `pagou-2-recebeu-8`'''
dev='''- **Benefício do fecho trocado, com impacto no teste.** O briefing pede: «Escaneia o seu Cabal Coffers e deixa ele no seu binder público, pra mesa ver sua coleção sem você abordar ninguém.» Ficou: «Escaneia o seu Cabal Coffers e guarda na sua coleção.» Motivo: o `PRODUTO.md` do BINDER Vision marca perfil e coleção públicos como «não anunciar como argumento», e o relatório de estado de 27/12 diz que é seguro. O manifesto registou o conflito a 28/12 e, até às 16:00 de 30/12, não havia decisão. Usei a promessa que as duas fontes aceitam, como avisei nos registos de 17 e 18/01. A fala original também passava dos 3,5 s do CTA.
- **Legenda e texto alternativo:** mudei só a frase do binder público, pelo mesmo motivo. O comentário fixado é o do briefing.
- **Duração:** 22,3 s, contra os 26 a 30 s pedidos no briefing. As falas são as do briefing e não estiquei pausas; cumpre a regra geral de 20 a 29 s.
- **Texto da carta:** o impresso de Torment diz «Add {B} to your mana pool for each swamp you control»; mostro esse texto, sem o reescrever.
- **Cartas de apoio, escolhidas por mim:** os quatro Swamps de Odyssey (nº 339 a 342), repetidos para somar 8. São reais, com os artistas creditados na tela. O símbolo de mana preta é um recorte do próprio Swamp.
- **«Não gera mana» (fala do Burn):** é piada do briefing; a tela mostra «+8 PRETAS» antes e «LÍQUIDO +6» na mesma cena. O vídeo não diz «mana grátis».
- **Tempos:** a promessa «PAGOU 2 / RECEBEU 8» está no primeiro quadro e as 8 manas aparecem aos 1,6 a 2,2 s; a conta dos 8 Pântanos fecha aos 5 s, a explicação aos 9,7 s e o líquido +6 aos 12,1 s, dentro dos prazos do briefing (12 s e 18 s).
- **Scanner do fecho:** é a gravação real que existe, com a Iron Man Armor. Não simula o scan do Cabal Coffers. O fecho padrão ainda diz «organize seus decks», dívida já anotada no manifesto; não mexi.
- Preço: não aparece, como o briefing pede.'''
aviso='''## Para o Muse
- Se ficar decidido que «binder público» se pode anunciar, basta pedir a v2 no manifesto: muda só a última fala do Burn, a legenda do fecho e a legenda do post.
- `briefing-2027-01-20.md` (Bitterblossom) é o próximo, a 31/12.
- Correções abertas de 28/12 (Lambe-lambe e react): dependem da escuta do Ibisson, por isso não fiz versão nova.'''
ouvir='«Cabal Coffers» do Mana (5,5 a 6,6 s) e do Burn (18,5 a 20 s), «vira» (7,7 a 8,1 s) e «com juros» (12,9 a 13,6 s). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.'
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «Pagou 2. Recebeu 8.» (MB-EP75)
- **Briefing:** `briefing-2027-01-19.md` (28/12/2026, passo das 15:00)
- **Slot:** 19/01/2027 21:15 (Lisboa), terça de propaganda disfarçada
- **Estado:** `pronto-revisao` · entregue a 30/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** as 8 manas pretas aparecem aos 2 s; a explicação fecha aos 9,7 s e o líquido +6 aos 12,1 s.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Cabal Coffers, terreno: {{2}}, {{T}}: adicione {{B}} por cada Pântano que você controla. Com 8 Pântanos: paga 2, recebe 8, líquido +6 (cálculo). Impressão e texto conferidos em api.scryfall.com a 30/12/2026.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 30/12: o Cabal Coffers não aparecia.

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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 362 créditos. No vídeo: take 1 dos dois.
- Conta antes das gerações de hoje: 67.541 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep75/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
for dia,p in (('2027-01-19',rad),):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(75,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP75\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP75 · Pagou 2. Recebeu 8. (MB-EP75)

## Identificação
- ID editorial: MB-EP75 · Formato: Sofá · Família: número absurdo, terça de propaganda · Horário sugerido: 19/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 30/12/2026, `briefing-2027-01-19.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing, com a última fala mudada (ver Desvios).
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Com 8 Pântanos em campo, o Cabal Coffers custa 2 e devolve 8 manas pretas: líquido +6.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (30/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 362 créditos. No vídeo: take 1 dos dois.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep75/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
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
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia75.py','capas.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia75.py' not in x: sub(F/'LEIA-ME.md',[('`dia74.py`:','`dia74.py`, `dia75.py`:')])
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP75 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP74 |'))
    L.insert(i+1,f"| MB-EP75 | «Pagou 2. Recebeu 8.» Formato Sofá, número absurdo: um terreno que devolve quatro vezes o que custou ativar | Cabal Coffers (TOR 139) | Pagou 2. Recebeu 8. | PAGOU 2. RECEBEU 8 | EM PRODUÇÃO | Corrida diária de 30/12/2026, briefing do Muse para 19/01/2027 21:15; vídeo final com fecho (362 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP75' not in x: sub(S,[(mk,mk+'**Corrida diária de 30/12/2026 (16:00)**: MB-EP75 «Pagou 2. Recebeu 8.» (Cabal Coffers, 19/01/2027 21:15, 22,3 s) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-20.md` (Bitterblossom).\n\n'),(' Próximo: `briefing-2027-01-19.md` (Cabal Coffers).','')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP75' not in x: h.write_text(x.rstrip('\n')+'\n- 30/12/2026 · Corrida diária das 16:00: MB-EP75 (Cabal Coffers, slot 19/01/2027), entregue para revisão no Drive. Nada publicado.\n',encoding='utf-8')
