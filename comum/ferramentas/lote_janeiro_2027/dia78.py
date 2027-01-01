"""01/01/2027: registo do MB-EP78 (briefing de 21/01/2027) e entrada no repositório."""
import sys,pathlib,shutil,datetime
sys.path.insert(0,'/home/user/jan'); from regs3 import med,META; from e4 import E as EP
H=pathlib.Path('/home/user'); G=H/'ibisson254/gerador-de-video-binder'; ENT=H/'entrega'; hora=datetime.datetime.now().strftime('%H:%M')
DI=pathlib.Path('/mnt/project-files/automacao-diaria/diario')
tab=lambda a:'\n'.join(f"| {i} | {dict(B='Burn',M='Mana')[f[0]]} | {f[2].replace('*','')} |" for i,f in enumerate(a['falas'],1))
# ---------- MB-EP78
rad='2027-01-21_2115_manaburn_10-permanentes-10-de-vida_v1'; a=EP[78]; d,m=med(ENT/f'{rad}.mp4'); falas=tab(a)
cs='\n'.join(f"- {c['name']}, {c['set_name']}, nº {c['n']}, arte de {c['artist']}: {c['uri']}" for c in (META[k] for k in a['cartas']))
LEG='''10 permanentes. 10 de vida. A mesa toda.

Virar a Bolas's Citadel e sacrificar dez permanentes que não sejam terrenos faz cada oponente perder 10 de vida. E o resto do texto ainda deixa jogar do topo pagando vida.

Escaneia a tua Bolas's Citadel e guarda ela na tua coleção no BINDER Vision. Link na bio.

Carta: Bolas's Citadel (War of the Spark, 2019), arte de Jonas De Ro. © Wizards of the Coast. Conteúdo de fã não oficial.

#MagicTheGathering #MTG #Commander #EDH #MTGBrasil #BinderVision'''
FIX='Qual carta da tua coleção tem uma última linha que ninguém lê até ser tarde? Conta a carta e o que ela fez na mesa.'
ALT="Mana e Burn mostram a Bolas's Citadel real de War of the Spark: sacrificar dez permanentes que não sejam terrenos faz cada oponente perder 10 de vida, e a carta também permite jogar do topo do grimório pagando vida."
ev='''- **Classificação:** HIPÓTESE (a do briefing).
- **Evidência histórica (do briefing, 29/12):** «Seu namorado pelo deck dele», 7 dias: 10.807 Views (8.685 orgânicas e 2.122 pagas), skip rate 28,5%, 23 Follows. «7 elfos», parcial: 336 Views orgânicas, 5 Comments, skip 54,8%. «Amigo» e «tio», 48 h: 223 e 235 orgânicas.
- **Leitura mais recente (`resumo-metricas-48h-7d.md`, 01/01 15:00):** «2/2 contra 2/2» (iniciativa), 48 h fechada e orgânica: 1.294 Views, skip 39,3%, 1 Comment (0,8 por mil). Hexproof, parcial a ~28 h e orgânico: 3.311 Views, skip 31,6%, 1 Comment (0,3 por mil). Os que têm mais alcance conversam pouco, e este episódio mede justamente Comments. APNAP foi impulsionado: não entra na comparação. Amostra pequena.
- **Hipótese:** a conta final do sacrifício nos 0–2 s gera Comments por mil Views orgânicas acima dos sociais recentes (amigo: 1 em 223; tio: 0 em 235), sem impulso nas primeiras 48 h.
- **Variável:** payoff de mesa em grupo (três oponentes) em vez de dano a um jogador.
- **Métrica principal:** Comments por mil Views orgânicas em 48 h. Secundárias: Views orgânicas, % de não seguidores, skip rate, Saves por mil, Reposts, Follows por mil, toques no link da bio (proxy da conta). Shares: ausente na fonte.
- **Leituras:** 23/01 e 28/01/2027, 21:15. Comparar orgânico com orgânico.
- **Limitações:** amostra pequena; carta conhecida de Commander; sem telemetria. O enquadramento da sala mudou em relação aos episódios comparados.
- **utm_campaign:** `10-permanentes-10-de-vida`'''
dev='''- **Roteiro:** as cinco falas são as do briefing, palavra por palavra, incluindo «Tu vais» e «a tua».
- **«Fecha a mesa» (tese do briefing):** não aparece no vídeo. Em Commander, 10 de vida não elimina quem está com 40. A tela mostra os três oponentes a descer de 40 para 30.
- **Texto da carta:** o impresso diz «You may play the top card of your library» e «converted mana cost»; mostro o impresso. O Oracle atual diz «play lands and cast spells from the top» e «mana value». O efeito é o mesmo.
- **Cartas de apoio, escolhidas por mim (o briefing não as nomeia):** as fichas oficiais Zombie e Servo, cinco de cada, para somar dez permanentes que não são terrenos; e Liliana, Dreadhorde General no topo do grimório, com valor de mana 6, para mostrar «−6 de vida». Todas de War of the Spark, com artistas creditados na tela.
- **Cena dos 12,5 aos 15,5 s:** durante a pergunta do Burn a tela já dá a resposta (valor de mana 6, paga 6 de vida). Não diz «grátis».
- **Tempos:** a promessa está no primeiro quadro; as dez são contadas até aos 5,8 s e os três oponentes perdem 10 entre os 11,3 e os 12,1 s. O briefing pedia até 12 s. Acelerei as vozes 12% para caber, sem mudar o tom.
- **Chamada na sala:** a última fala é dita com a Bolas's Citadel inteira na tela, antes do scanner.
- **Scanner do fecho:** é a gravação real da fila, com a Iron Man Armor e o valor de referência que o app mostrou (R$ 15,00). A tela avisa: «Demonstração real do app, com outra carta». Não simula o scan da Bolas's Citadel. O fecho não fala de decks.
- **ID:** MB-EP78. O MB-EP77 é a Winota, de hoje de manhã.
- Preço da carta: não aparece, como o briefing pede.'''
aviso='''## Para o Muse
- `briefing-2027-01-22.md` (Parallel Lives) é o próximo, a 02/01.
- Não havia correção nova no manifesto: 19/01 v2 e 20/01 v1 estão aprovados na revisão de 31/12.'''
ouvir="«Bolas's Citadel» (6,6 a 7,5 s e na última fala, aos 16,1 s; a transcrição automática escreveu «Bola Citadel»), «Tu vais» (4,6 a 4,9 s) e «Dez?» (3,8 a 4,4 s). Não ouço o áudio como uma pessoa: conferi o texto por transcrição automática, o volume e os tempos."
(ENT/f'{rad}_registo.md').write_text(f'''# Registo · {rad}

- **Ficheiro e versão:** `{rad}.mp4` · v1
- **Frente · formato · título:** Mana & Burn · Sofá, Reel 9:16 · «10 permanentes. 10 de vida. A mesa toda.» (MB-EP78)
- **Briefing:** `briefing-2027-01-21.md`
- **Slot:** 21/01/2027 21:15 (Lisboa)
- **Estado:** `pronto-revisao` · entregue a 01/01/2027 às {hora} (Lisboa)
- **Medidas:** {m}. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto vista a olho.
- **Payoff:** a conta (10 permanentes, −10 de vida) está no primeiro quadro; os três oponentes perdem 10 até aos 12,1 s.
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg`, `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Evidência e teste
{ev}

## Cartas, factos e fontes
{cs}
- Regra: vire a Bolas's Citadel e sacrifique dez permanentes que não sejam terrenos; cada oponente perde 10 de vida. Você pode jogar terrenos e conjurar mágicas do topo do grimório; para conjurar assim, paga vida igual ao valor de mana em vez do custo. Impressão, texto e legalidade em Commander conferidos em api.scryfall.com a 01/01/2027.
- Pauta conferida em `comum/REGISTRO_EDITORIAL.md` e `STATUS.md` a 01/01: a Bolas's Citadel não aparecia.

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
- Mana: Erik - Calmo e Introspectivo. Burn: Talis - Natural, Descontraído, Real. `eleven_v4`, dois takes de cada: 722 créditos (o desconto de 50% que valia até ontem já não foi aplicado). No vídeo: take 1 do Mana e take 2 do Burn.
- Conta antes das gerações de hoje: 73.822 de 120.130 créditos usados. Renova a 13/01/2027.

## Original
- `/mnt/project-files/manaburn/ep78/`

## Ouvir às 19:30
{ouvir}

## Desvios e conflitos
{dev}

{aviso}
''',encoding='utf-8')
for dia,p in (('2027-01-21',rad),):
    (DI/dia).mkdir(parents=True,exist_ok=True)
    for f in ENT.glob(p+'*'): shutil.copy(f,DI/dia)
# ---------- repositório
def kit(n,e,capa):
    k=H/f'x{n}/kit'; q=G/'manaburn/episodios'/e['pasta']; q.mkdir(exist_ok=True)
    for f in ['episode.js','episode.json','data.js','cortes_falas.json','palavras.json','sons.json','sons.py','processar_vozes.py','juntar_fecho.py','fecho_legenda.py','cartas_ep.py']: shutil.copy(k/f,q/f)
    shutil.copy(k/'qc_saida/qc.json',q/'qc.json'); shutil.copy(ENT/f'{capa}_capa.jpg',q/f'MB_EP{n}_CAPA.jpg'); return q
q=kit(78,a,rad); w=lambda f,x:(q/f).write_text(x.rstrip('\n')+'\n',encoding='utf-8')
w('legenda.txt',LEG); w('comentario_fixado.txt',FIX); w('texto_alternativo.txt',ALT)
w('fontes.md',f"# Fontes · MB-EP78\n\n{cs}\n- Imagens: PNG oficiais do Scryfall, © Wizards of the Coast. O texto da carta não é redesenhado.\n- Fecho: gravação real do scanner de 24/10/2026 (Iron Man Armor).\n- Música `midnight_throttle` (faixa da série, do fundador) e efeitos sintetizados.")
w('ficha.md',f'''# Ficha · Mana & Burn · EP78 · 10 permanentes. 10 de vida. A mesa toda. (MB-EP78)

## Identificação
- ID editorial: MB-EP78 · Formato: Sofá · Família: POV de mesa com conta final · Horário sugerido: 21/01/2027 21:15 (Lisboa)
- Origem: corrida diária de 01/01/2027, `briefing-2027-01-21.md` do Muse (Drive, `00_radar-metricas/`). Roteiro do briefing.
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.

## Tese e gancho
- Virar a Bolas's Citadel e sacrificar dez permanentes que não sejam terrenos faz cada oponente perder 10 de vida.

## Evidência e teste
{ev}

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
{falas}

## Vozes (01/01/2027)
- ElevenLabs `eleven_v4`, dois takes de cada: 722 créditos. No vídeo: take 1 do Mana e take 2 do Burn.
- A ouvir: {ouvir}

## Desvios
{dev}

## Controlo de qualidade (`qc.json`)
- {m}

## Ficheiros finais (não se versionam)
- Original: `/mnt/project-files/manaburn/ep78/`. Entrega: Drive, `02_prontos-revisao/`, radical `{rad}`.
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
for f in ['J.py','e4.py','prompts.py','vozes.py','fila.py','ent_v2.py','dia78.py','capa_sala.py','fecho_sala.py']: shutil.copy(H/'jan'/f,F/f)
x=(F/'LEIA-ME.md').read_text(encoding='utf-8')
if 'dia78.py' not in x: sub(F/'LEIA-ME.md',[('`dia76.py`:','`dia76.py`, `dia78.py`:')])
R=G/'comum/REGISTRO_EDITORIAL.md'; L=R.read_text(encoding='utf-8').split('\n')
if not any(l.startswith('| MB-EP78 |') for l in L):
    i=next(i for i,l in enumerate(L) if l.startswith('| MB-EP77 |'))
    L.insert(i+1,f"| MB-EP78 | «10 permanentes. 10 de vida. A mesa toda.» Formato Sofá, POV de mesa com conta final: a última linha da carta atinge os três oponentes | Bolas's Citadel (WAR 79) | 10 permanentes. 10 de vida. A mesa toda. | 10 PERMANENTES. −10 DE VIDA | EM PRODUÇÃO | Corrida diária de 01/01/2027, briefing do Muse para 21/01/2027 21:15; vídeo final com fecho (722 créditos, dois takes); falta rever e publicar | — | — | manaburn/episodios/{a['pasta']}/ficha.md | — | pauta do briefing |")
    R.write_text('\n'.join(L),encoding='utf-8')
S=G/'STATUS.md'; x=S.read_text(encoding='utf-8'); mk='## Última sessão\n\n'
if 'MB-EP78 «' not in x: sub(S,[(mk,mk+"**Corrida diária de 01/01/2027 (16:00)**: MB-EP78 «10 permanentes. 10 de vida. A mesa toda.» (Bolas's Citadel, 21/01/2027 21:15, 23,8 s) no Drive (`02_prontos-revisao/`). **Falta** ouvir, rever e publicar. Próximo: `briefing-2027-01-22.md` (Parallel Lives).\n\n"),(" Próximo: `briefing-2027-01-21.md` (Bolas's Citadel).",''),('Próximo ID livre: MB-EP78.','Próximo ID livre: MB-EP79.')])
h=G/'comum/historico.md'; x=h.read_text(encoding='utf-8')
if 'MB-EP78' not in x: h.write_text(x.rstrip('\n')+"\n- 01/01/2027 · Corrida diária das 16:00: MB-EP78 (Bolas's Citadel, slot 21/01/2027), entregue para revisão no Drive. Nada publicado.\n",encoding='utf-8')
