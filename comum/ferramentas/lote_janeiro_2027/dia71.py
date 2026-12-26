"""Registo do MB-EP71 (briefing do Muse para 15/01/2027) e entrada no repositório."""
import sys,pathlib,shutil,re,datetime,json,subprocess
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; rad='2027-01-15_2115_manaburn_um-mana-doze-doze_v1'; a=EP[71]
d,m=med(ENT/f'{rad}.mp4'); hora=datetime.datetime.now().strftime('%H:%M')
falas='\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''1 de mana. 12/12 com atropelar.

O Phyrexian Dreadnought parece erro de impressão até você ler o resto: quando ele entra, ou você sacrifica criaturas somando 12 de poder, ou ele se sacrifica sozinho.

Ele não entra de graça. Ele come o seu exército pra entrar.

Escaneia suas cartas antigas no BINDER Vision e organiza a coleção com a edição certa. Link na bio.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Pergunta séria: você pagaria 1 de mana e sacrificaria 12 de poder pra ter um 12/12 com atropelar, ou isso é só um jeito caro de perder a mesa? A eu pago, B nunca. Marca o amigo que sempre lê só a primeira linha da carta.'
FIX2='Pergunta séria: você pagaria 1 de mana e sacrificaria 12 de poder pra ter um 12/12 com atropelar? Conta qual criatura do seu deck ia pro sacrifício primeiro. E marca o amigo que sempre lê só a primeira linha da carta.'
ALT='Mana e Burn mostram o Phyrexian Dreadnought real de Mirage, um 12/12 com atropelar que custa 1 de mana, mas exige sacrificar criaturas somando 12 de poder ao entrar, senão se sacrifica sozinho.'
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica:** «Comprou 64 cartas» com 14.033 Views orgânicas (leitura de 21/12) e MB-EP13 com 19.688 em 2 d 9 h (leitura de 21/11). O Stocking Tiger, 48 h: 206 orgânicas em 2.016, skip rate 56,0%.
- **Hipótese:** um número absurdo com a conta final nos primeiros 2 s (1 de mana = 12/12) mantém o skip rate abaixo de 40% em 48 h, sem impulso.
- **Variável:** a conta final na tela antes de explicar a carta. «1 DE MANA» e «12/12» já estão no primeiro quadro.
- **Métrica principal:** skip rate e Average watch ÷ duração, a 48 h. Secundárias: Views orgânicas, % de não seguidores, Saves ÷ Views, Reposts, Follows por mil, toques no link da bio (proxy).
- **Leituras:** 17/01 e 22/01/2027, 21:15. Comparar com MB-EP13 e «Comprou 64 cartas».
- **Limitações:** carta antiga pode falar só com quem já joga; janeiro depois das festas; sem telemetria do app; sem impulso nas primeiras 48 h.
- **utm_campaign:** `dreadnought-1-mana-1212`'''
dev='''- **Final em conflito com a regra «CHAMADA FINAL» de 26/12 (15:55):** o briefing foi escrito às 15:02, antes da regra. A fala final ficou exatamente a do roteiro («Escaneia a sua carta antiga e vê qual edição você tem»), porque o roteiro é texto final: já dá um motivo para escanear, mas não diz o nome da carta.
- **Comentário fixado, mesma regra:** o texto do briefing termina em «A eu pago, B nunca», e A/B não é falado no vídeo. Pela regra mais restritiva, o recomendado é o «ajustado» acima, que pede a carta da pessoa. O original está logo abaixo dele, sem alteração.
- O endereço da carta no briefing (`3b4ea413…`) é a impressão italiana, que no Scryfall só tem imagem provisória. Usei a mesma carta em inglês: Mirage, nº 315, arte de Pete Venters, digitalização em alta resolução.
- As criaturas sacrificadas são cartas reais escolhidas para a conta fechar em 12: Colossal Dreadmaw (6) + Serra Angel (4) + Grizzly Bears (2).
- O texto impresso em 1996 diz «bury»; o texto atual (Oracle) diz «sacrifice it unless you sacrifice any number of creatures with total power 12 or greater». O sentido da fala é o mesmo nos dois.
- O scanner do fecho é a gravação real que existe, com a Iron Man Armor. Não simula o scan do Dreadnought.
- «BINDER VISION» aparece no logótipo do fecho, não como texto por cima da fala.
- Preço: não aparece em nenhum lugar.'''
T=f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «1 de mana. 12/12. E ele se mata.» (MB-EP71)
- **Briefing:** `briefing-2027-01-15.md` (26/12/2026 15:02)
- **Slot:** 15/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 26/12/2026 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** aos 6,8 s aparece a conta do sacrifício.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Custo {{1}}, Criatura Artefato, 12/12, atropelar; ao entrar, sacrifica-se a menos que se sacrifiquem criaturas com poder total 12 ou mais. Conferido em api.scryfall.com a 26/12/2026.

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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 461 créditos. No vídeo: take 1 dos dois.
- Conta antes desta geração: 61.107 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep71/`

## Ouvir às 19:30
«Doze, doze», «se sacrifica sozinho» e «atropelar». Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos.

## Desvios e conflitos
{dev}
'''
(ENT/f'{rad}_registo.md').write_text(T,encoding='utf-8')
P=pathlib.Path('/mnt/project-files/automacao-diaria/diario/2027-01-15'); P.mkdir(parents=True,exist_ok=True)
for f in list(ENT.glob('2027-01-15_2115*'))+list(ENT.glob('2027-01-1[45]_1900*_v2*')): shutil.copy(f,P)
# repositório
k=H/'x71/kit'; q=G/'manaburn/episodios'/a['pasta']; q.mkdir(exist_ok=True)
for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{rad}_capa.jpg',q/'MB_EP71_CAPA.jpg')
w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX2); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP71\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Texto Oracle do Phyrexian Dreadnought lido na API do Scryfall a 26/12/2026.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP71 · 1 de mana. 12/12. E ele se mata. (MB-EP71)

## Identificação
- ID editorial: MB-EP71 · Formato: Sofá · Família: a conta · Horário sugerido: 15/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 26/12/2026, `briefing-2027-01-15.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing, sem alterações.
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Um 12/12 por 1 de mana, e o preço está no texto: o seu exército.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (26/12/2026)
- ElevenLabs `eleven_v4`, dois takes de cada: 461 créditos. No vídeo: take 1 dos dois.
- A ouvir: «Doze, doze», «se sacrifica sozinho» e «atropelar».

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep71/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
- Cenas geradas por `comum/ferramentas/lote_janeiro_2027/e4.py`.

## Pendências
- Ouvir as palavras acima, rever e publicar; métricas a 48 h e 7 dias.
''')
F=G/'comum/ferramentas/lote_janeiro_2027'
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia71.py']: shutil.copy(H/'jan'/f,F/f)
p=F/'LEIA-ME.md'; x=p.read_text(encoding='utf-8')
if 'e4.py' not in x: p.write_text(x.rstrip('\n')+'\n\n## Corrida diária (desde 26/12/2026)\n\nUm episódio por briefing, com os mesmos motores. `e4.py`: roteiro, cenas e sons (MB-EP71 em diante). `dia71.py`: registo da entrega e ficha. `ent_v2.py`: v2 dos Stories de 14 e 15/01 pedidas no manifesto.\n',encoding='utf-8')
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP71 |') for l in L):
    i=max(i for i,l in enumerate(L) if l.startswith('| MB-EP70 |')); L.insert(i+1,f"| MB-EP71 | «1 de mana. 12/12. E ele se mata.» Formato Sofá, a conta | Phyrexian Dreadnought (MIR 315), Colossal Dreadmaw (J25 646), Serra Angel (DOM 33), Grizzly Bears (10E 268) | Um de mana. Doze, doze. | 1 DE MANA. 12/12 | EM PRODUÇÃO | Corrida diária de 26/12/2026, briefing do Muse para 15/01/2027 21:15; vídeo final com fecho (461 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | MB-EP28 (Colossal Dreadmaw nas duas) | pauta do briefing |")
for i,l in enumerate(L):
    if l.startswith('| MC-ST06 |') and 'v2' not in l: L[i]=l.replace('; falta rever e publicar','; **v2 de 26/12** com US$ 300.000 fixo na tela; falta rever e publicar',1)
    if l.startswith('| CM-ST09 |') and 'v2' not in l: L[i]=l.replace('; falta rever e publicar','; **v2 de 26/12** com o silêncio do fim encurtado; falta rever e publicar',1)
R.write_text('\n'.join(L),encoding='utf-8')
for f,o in (('conde/episodios/stories_2027-01','conde_l3.py'),('oraculo/episodios/stories_2027-01','tubo_l3.py')): shutil.copy(H/'st2'/o,G/f/o)
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP71' not in x: S.write_text(x.replace(mk,mk+'**Corrida diária de 26/12/2026 (16:00)**: MB-EP71 «1 de mana. 12/12. E ele se mata.» (15/01/2027 21:15, 22,2 s) no Drive (`02_prontos-revisao/`), com a v2 do MC-ST06 (14/01) e a v2 do CM-ST09 (15/01), correções pedidas no manifesto. Regra nova «CHAMADA FINAL» (26/12): o fim liga o gancho à carta escaneada, e o comentário fixado pede a carta, a frase ou o deck da pessoa. **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-16.md` (Lightning Bolt).\n\n',1),encoding='utf-8')
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP71' not in x: h.write_text(x.rstrip('\n')+'\n- 26/12/2026 · Corrida diária das 16:00: MB-EP71 (Phyrexian Dreadnought, slot 15/01/2027) e v2 dos Stories MC-ST06 e CM-ST09, entregues para revisão no Drive. Nada publicado.\n',encoding='utf-8')
