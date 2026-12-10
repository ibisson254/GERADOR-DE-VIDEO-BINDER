# Sistema de crescimento · BINDER Originals (@binder_vision)

10/12/2026 · Missão «Sistema de crescimento, audiência e inteligência editorial» (fundador). Documento estratégico da missão: diagnóstico, funções das frentes, plano de 14 dias, plano condicionado de 30 dias e decisões pendentes.

**Estado: PROPOSTA.** Nada aqui é regra. As hipóteses estão em `comum/crescimento/experimentos.yaml` e só viram regra com padrão em 2+ semanas ou decisão do fundador registada em `nucleo/DECISOES.md` (constituição §12). As decisões que dependem do fundador estão no §12, com ficheiro, trecho, motivo e impacto.

Legenda de afirmações: **F** facto observado (com fonte) · **C** cálculo nosso sobre a fonte · **I** interpretação · **H** hipótese · **R** recomendação.

---

## 0. Resumo para o fundador

1. **Onde estamos.** A conta cresceu de 182 para 880 seguidores em ~6 semanas e tem alcance real fora dos seguidores. O ritmo de seguidores novos abrandou nas últimas 3 semanas e a mediana de plays dos Reels publicados entre 03 e 09/12 é menos de metade da semana anterior (com a ressalva da idade das peças).
2. **O que trava o crescimento** não é falta de conteúdo: são três coisas. (a) O estúdio não vê o número que interessa (seguidores e partilhas por peça): 89 de 106 publicados não têm métricas e o vidIQ da @binder_vision não está autorizado. (b) Mudam-se demasiadas variáveis ao mesmo tempo (9 decisões de formato no Mana & Burn e no TUBO entre 05 e 10/12), por isso nenhum resultado ensina nada. (c) Publica-se muito e ao mesmo tempo (1,36 Reels por dia; 9 dias com 2 ou 3 Reels; o mesmo tema três vezes no mesmo dia).
3. **As oportunidades mais fortes** são as que já deram sinais (e a análise do Muse às 5 contas de referência confirma: conflito antes da explicação, objeto amplo, payoff cedo): aposta e prestação de contas do TUBO (o Reel com mais plays públicos da amostra), situações de mesa e de gente real (collab, react, «a mesa inteira levantou»), e a próxima semana tem um gatilho perfeito: o Commander update de 14/12 responde a uma pergunta que a nossa audiência já votou no MB-EP25.
4. **Proposta para 14 dias:** 12 peças (9 Reels + 3 carrosséis), no máximo uma por dia, cada uma a testar uma hipótese. Mana & Burn faz aquisição; TUBO faz hábito e autoridade; Cojac & Bizonho faz partilha e identificação; Lambe-lambe fica como laboratório.
5. **Primeira ação, 5 minutos, sem custo:** autorizar a @binder_vision no vidIQ por OAuth. Sem isso o plano mede-se às cegas.

---

## 1. Auditoria: o que foi lido e o que faltou

Lido nesta sessão: `AGENTS.md`, `STATUS.md`, constituição, catálogo, `SHOWRUNNER.md` (secções de briefing), `DECISOES.md` (entradas de 03 a 10/12 e as de métricas), `REGISTRO_EDITORIAL.md`, `comum/insights/` (LEIA-ME, os três CSV e os seis relatórios), `binder-vision/ESTRATEGIA.md`, perfis do Mana & Burn e do Cojac & Bizonho, `PROPOSTA.md` do Cojac, painel do ciclo de vida, repositório `-Binder-Dados` (STATUS e relatórios até 01/12).

Dados novos recolhidos (15 créditos vidIQ, saldo 130 → 115): os **34 Reels públicos** publicados entre 16/11 e 10/12, com data exata, duração, plays, curtidas e comentários → `comum/insights/publico/2026-12-10_reels.csv`.

**Não foi possível:**
- **Insights privados** (alcance, seguidores, partilhas, taxa de saltos por Reel): a @binder_vision está ligada no vidIQ só como «manual», inativa (F: `vidiq_social_account_list`, 10/12). É o bloqueio número um.
- **Confirmar os números da missão** (880 seguidores, 155.855 visualizações em 28 dias, 48.958 espectadores, 10.685 interações, 3.671 visitas ao perfil): não estão em nenhum ficheiro do repositório nem do Binder Dados. Usam-se como dados do fundador, sem data exata do print.
- **Confirmar o impulso do MB-EP13**: a 22/11 o fundador confirmou a semana toda como orgânica (19.688 views, 64 seguidores). A missão diz que o Reel chegou a 44.805 e 205 seguidores **com tráfego pago**. Conclusão: o impulso veio depois de 22/11; a leitura de 22/11 é a única orgânica e é a que serve de base.
- **Análise das 5 contas de referência (377 Reels)** e leitura audiovisual: feitas pelo fundador com o Muse (Meta AI) e enviadas às 17:42; guardadas em `nucleo/auditorias/2026-12-10_analises_muse.md`. Usam-se como hipóteses (likes como proxy; correlação, não causa).

## 2. Onde estamos

### Factos observados

| Indicador | Valor | Fonte |
|---|---|---|
| Seguidores | 182 (31/10) → 611 (21/11) → 880 (missão, ~10/12) | `registo_conta.csv`; missão |
| Visualizações / espectadores (28 dias) | 155.855 / 48.958 | missão (fundador) |
| Interações / visitas ao perfil (28 dias) | 10.685 / 3.671 | missão (fundador) |
| Reels públicos 16/11–10/12 | 34 em 25 dias; 9 dias com 2 ou 3 Reels | snapshot público de 10/12 |
| Reels públicos sem ID no registo | 9 (incluindo um de Pokémon TCG e dois do mesmo tema do MB-EP30 no mesmo dia) | `crescimento.py lacunas` |
| Publicados sem números | 89 de 106 | `memoria.py painel` |
| Contas novas no app | 4 na semana de 16/11 (última consulta) | `registo_app.csv` |

### Cálculos (nossos, sobre os dados acima)

- Seguidores líquidos por dia: ~20 (31/10 → 21/11) e ~14 (21/11 → ~10/12). O crescimento continua, mas abranda.
- Visitas ao perfil por espectador: 3.671 ÷ 48.958 = **7,5 %**. Visualizações por espectador: 3,2.
- Mediana de plays públicos por semana de publicação: 1.800 (19–25/11, 6 Reels) · 1.550 (26/11–02/12, 12 Reels) · **608** (03–09/12, 13 Reels). As peças de 03–09/12 tinham 1–7 dias na leitura e as de 26/11–02/12 tinham 8–14 dias: parte da diferença é idade, não desempenho.
- Medianas por frente (peças com ≥ 7 dias): Mana & Burn 1.350 plays (n = 10), Meta em Curto 1.600 (n = 7). Comentários por 1.000 plays: Mana & Burn 5,9, Meta em Curto 2,4.

### Interpretação

A conta já sabe chegar a quem não a segue (é o que diz a missão e o que confirmam 3,2 visualizações por espectador). O que se perde é a passagem de espectador a seguidor, e essa etapa não é medida por peça. A queda da última semana tem pelo menos três explicações compatíveis com os dados, que não se separam sem o Insights: (1) o fim do tráfego pago do MB-EP13 tira volume à janela de 28 dias; (2) a semana de 03–09/12 teve mais especiais, peças repetidas e formatos em transição; (3) idade das peças. **Não reagir com mais volume.**

## 3. O que está a impedir o crescimento

Por ordem de impacto estimado (I/H):

1. **Cegueira de medição (F + I).** Sem seguidores, partilhas e taxa de saltos por peça, o estúdio otimiza o que vê (plays e gosto próprio). A missão pede seguidores por alcance: hoje não existe para 89 dos 106 publicados.
2. **Variáveis demais ao mesmo tempo (F + I).** Entre 05 e 10/12 houve 9 decisões de formato: Mana & Burn caixa cinza em vez de painéis (05/12), «Narração» (05/12), dois formatos com nome (08/12), Paradoxo V3 (09/12), «na sala» (09/12); TUBO prompt mestre (08/12), regresso ao estilo antigo (09/12), design v2 (10/12), brilho por cor (10/12). Cada peça muda várias coisas; nenhum resultado é atribuível a uma delas.
3. **Volume e colisões (F + H).** 1,36 Reels por dia e 9 dias com 2–3 Reels. A 08/12, o MB-EP30 fez 3,1 mil e duas peças do mesmo tema 375 e 324. H: duas peças no mesmo dia dividem a mesma janela de distribuição; a segunda raramente compensa.
4. **Muito «explicar», pouco «mandar a um amigo» (F + I).** As peças explicativas (combos, regras) são guardadas (MB-EP13: 25,8 guardados por 1.000), mas o que mais circula tem gente real, mesa, aposta ou notícia: prestação de contas do Mundial (8,3 mil), react em collab com criador (5,4 mil), «Pagou 3. A mesa inteira levantou.» (5,2 mil), torneio em collab com organizador (3,3 mil), notícia Star Wars (3,1 mil). A análise do Muse às 5 contas de referência chega ao mesmo sítio (conflito ou consequência antes da explicação, objeto amplo de Commander, payoff demonstrável) e acrescenta um dado interno: nos 28 MB, abrir com número quase não mudou a taxa de saltos (42,1 % com número contra 44,9 % sem). Nas contas brasileiras pequenas que estouraram nos últimos 90 dias (vidIQ, 10/12) o padrão é o mesmo: arquétipos e situações sociais («deck para a parceira», «o cara pro que fica 0-2 e para na tua mesa», «ensinando Magic para pessoas aleatórias»).
5. **Ponte do app em quase todas as legendas (F + H).** Pelo menos 11 das 34 legendas públicas (as que o excerto público mostra até ao segundo parágrafo) pedem para escanear no BINDER Vision a meio do texto, além do fecho obrigatório. O único post de produto da amostra (LL-ECO01) teve 4,1 curtidas por 1.000 plays, contra 30–40 nos outros (n = 1). H: na fase de audiência, a ponte a meio da legenda faz a conta parecer anúncio e não ajuda a seguir.
6. **Registo incompleto (F).** 9 Reels públicos sem ID: não entram em nenhuma comparação, e um deles (Pokémon TCG) está fora do território da conta.

## 4. Oportunidades mais fortes

| # | Oportunidade | Porquê agora | Frente |
|---|---|---|---|
| 1 | **Commander update de 14/12** como resposta a uma votação que a audiência já fez (A/B do MB-EP25 «Rhystic cai ou fica?», 27 comentários, a melhor taxa de conversa da amostra) | A data foi confirmada por Gavin Verhey para segunda, 14/12 (MTG Rocks); o MB-EP25 deixou a pergunta aberta | Mana & Burn |
| 2 | **Aposta → prestação de contas** do TUBO em ciclos curtos (quinta → segunda) | O Reel com mais plays públicos da amostra é uma prestação de contas (MC-EP08, 8,3 mil); o ciclo semanal já existe (`oraculo/CICLO_SEMANAL.md`) | Meta em Curto |
| 3 | **Arquétipos de mesa em tira** (Cojac & Bizonho) | Custo zero de créditos, lote T01–T05 pronto à espera de aprovação; o padrão de partilha das contas BR é este | Cojac & Bizonho |
| 4 | **Trial Reels aos 1.000 seguidores** | O Instagram abre os Trial Reels a contas públicas com 1.000+ seguidores (SocialPilot); faltam ~120. Permite testar ganchos com não seguidores sem sujar o feed | Todas |
| 5 | **Collabs com organizadores e criadores** | MC-PAU08 (organizador, 3,3 mil) e MB-EP17 (criador, 5,4 mil) estão no topo; collab com loja deu 10,2 seguidores por 1.000 (MB-ESP05, n = 1) | TUBO, Mana & Burn |
| 6 | **Nauctis em janeiro** | Pré-lançamento de 29/01 a 04/02 e lançamento a 05/02/2027 (Wizards); as prévias começam em janeiro | Expedição, TUBO (previsões), Mana & Burn |
| 7 | **Portugal local** | Pauper em Castelo Branco (2,1 mil plays, SEM-ID) e cEDH em Portugal (MC-EP09, MC-EP11) | Meta em Curto |

Contexto da plataforma (fontes externas, não dados nossos): o Instagram diz que tempo de visualização, envios por alcance e curtidas por alcance são os sinais que mais pesam, e que os envios por DM pesam mais para chegar a quem não segue a conta (Buffer, resumo das declarações de Adam Mosseri). Por isso a métrica 2 do modelo de acompanhamento é «partilhas por 1.000».

## 5. Função de cada frente nesta fase

| Frente | Função no crescimento | Hipótese principal | Ritmo nos 14 dias | Métrica que decide |
|---|---|---|---|---|
| **Mana & Burn** | Aquisição: trazer quem não conhece a conta | Paradoxo V3 (H5), reação que fecha votação (H4), depois conflito social (H1) | 3 por semana | Taxa de saltos e seguidores/1.000 |
| **Meta em Curto (TUBO)** | Autoridade e hábito: dar um motivo para voltar («será que acertou?») | Aposta → prestação de contas (H7) | 1 par por semana | Seguidores/1.000 do par |
| **Cojac & Bizonho** | Identificação e partilha: «isto é a minha mesa» | Arquétipos (H2) e continuidade (H6) | 3 tiras em 14 dias (depois da aprovação) | Partilhas/1.000 e visitas ao perfil/1.000 |
| **Lambe-lambe** | Laboratório e utilidade: agenda, chamadas à comunidade, experiências baratas | — (não é série; não se transforma) | 1 peça (LL-CMD01) | Guardados/1.000 |
| Conde de Manaforte | Mantém-se como série; fora dos 14 dias até haver Insights que mostrem a sua função | — | 0 (decisão D2) | — |
| Vince, Lisa Marie, Órbita, Expedição | Fora dos 14 dias (em desenvolvimento ou sazonais); a Expedição volta com as prévias de Nauctis | — | 0 | — |

**Cada personagem com uma função fixa em cena** (Muse; coincide com as bíblias): o Mana corrige («Lê a carta»), o Burn acusa, o TUBO aposta e presta contas, o Conde julga. Sem essa função a personagem vira apresentadora. Não muda identidade: é critério de revisão do roteiro.

Territórios que competiam entre si: notícias e anúncios oficiais apareciam no Mana & Burn, no Lambe-lambe e em peças sem ID no mesmo dia (Star Wars ×3 a 08/12). R: uma notícia = uma peça, na frente dona do território (notícia/reação → Mana & Burn; competição → TUBO).

## 6. O que deve mudar na produção (procedimento, não identidade)

1. **Máximo um Reel por dia no feed**; nunca duas peças do mesmo tema no mesmo dia (teste P1).
2. **Uma variável por peça.** Durante os 14 dias, nenhuma regra nova de formato no Mana & Burn nem no TUBO, salvo correção de erro; ideias novas vão para a fila de hipóteses (`experimentos.yaml`).
3. **Toda peça publicada tem ID e ficha antes de sair**, incluindo as feitas fora do repositório (9 sem ID em 25 dias).
4. **Cada ficha diz que hipótese testa** (campo novo e opcional em `nucleo/modelos/FICHA_EPISODIO.md`).
5. **Leitura a 24 h e 7 dias** com a ficha de `comum/crescimento/ACOMPANHAMENTO.md` §3.
6. **Fase de audiência na legenda** (decisão D5): a última linha continua «baixe o BINDER Vision» (constituição §10); sai a frase «Escaneie X no BINDER Vision…» do meio da legenda durante os 14 dias.

## 7. O que deve continuar exatamente igual

Identidades, vozes, músicas e visuais de todas as frentes; a decisão «na sala» do MB-EP32; o design v2 do TUBO e o brilho por cor; a regra do scanner só real e limpo; o fecho padrão onde se aplica; o rigor factual e as fontes; nunca inventar funções do app; nunca publicar nem mandar mensagens a terceiros; autorização para cada geração de voz; o teste de 5 do Paradoxo V3 tal como foi decidido a 09/12.

## 8. Experiências prioritárias (matriz de hipóteses)

Detalhe completo, com controlo, critérios de repetir/melhorar/abandonar e estado: `comum/crescimento/experimentos.yaml` (`python3 comum/ferramentas/crescimento.py experimentos`).

| ID | Teste da missão | Variável única | Controlo | Métrica principal | Estado |
|---|---|---|---|---|---|
| H5-PARADOXO | 5 (e 3) | fórmula Paradoxo V3 | mediana dos 28 MB (saltos 43,5 %) | taxa de saltos | aprovada (09/12) |
| H4-REACAO-CONTINUA | 4 (e 6) | reação que fecha uma votação anterior | MB-EP24, MB-EP30 | comentários/1.000 | proposta |
| H2-ARQUETIPOS | 2 | tira com arquétipo de mesa | mediana de MB | partilhas/1.000 | proposta |
| H6-CONTINUIDADE-TIRAS | 6 | tira que continua a anterior | CB-T01 | visitas ao perfil/1.000 | proposta |
| H7-APOSTA-PRESTACAO | 7 (e 6) | par aposta → conferência | MC-EP09, MC-EP10 | seguidores/1.000 | proposta |
| H1-CONFLITO-SOCIAL | 1 | abertura com conflito de mesa | mediana do teste de 5 | partilhas/1.000 | proposta (30 dias) |
| P1-UM-POR-DIA | método | máx. 1 Reel/dia | 16/11–10/12 | mediana por Reel aos 7 dias | proposta |

O teste 1 (conflito social) era para depois do teste de 5. **Com a análise do Muse sobe de prioridade**: o número sozinho mexeu pouco na taxa de saltos (42,1 % × 44,9 %) e o conflito primeiro é o padrão mais repetido nas contas fortes. Proposta D12: dentro do teste de 5, o EP31 e o EP32 abrem com número (já produzidos) e o EP33 a EP35 abrem com conflito ou arquétipo, com o resto igual. Fica um A/B limpo de abertura (2 × 3) sem peças extra.

Fila para os 30 dias (do Muse): lista curta quantificada de Commander em 25–35 s; pergunta A/B antes do scanner × só no comentário; horário (teste nosso, nunca cópia).

## 9. Plano de 14 dias (11 a 24/12/2026)

**Capacidade (porque 12 peças e não mais nem menos).** O estúdio publicou 34 Reels em 25 dias, por isso a capacidade de produção não é o limite. Os limites reais são: (1) as autorizações de voz do fundador e os créditos ElevenLabs (cada Mana & Burn custou 450–1.250 créditos entre 24/11 e 09/12; o MC-PAU03 custou 212); (2) o tempo de leitura das métricas; (3) a regra de um Reel por dia. Com 2 dias sem feed (15 e 20/12) para Stories e leitura, cabem 12 peças: os 5 do teste de Paradoxo (já decididos), 1 reação de oportunidade, 1 par do TUBO, 3 tiras (mínimo para ler continuidade) e 1 Lambe-lambe que já está pronto. Estimativa de créditos de voz: ~3.900–4.400 no total, cada geração só com autorização.

| Dia | Peça | Frente | Objetivo | Hipótese | Ângulo · gancho (provisório) | Payoff | CTA (uma) | Métrica principal | Compara com | Estado de produção |
|---|---|---|---|---|---|---|---|---|---|---|
| Sex 11/12 | MB-EP31 «Vida -10. Vivo?» | Mana & Burn | Aquisição | H5 #1 | Platinum Angel: vida negativa e ainda vivo | aos 6,75 s | A/B no comentário | taxa de saltos | mediana dos 28 MB | prévia pronta; falta vozes (~550) e confirmar «sala» |
| Sáb 12/12 | LL-CMD01 «Commander: duas datas pra anotar.» | Lambe-lambe | Utilidade | — | agenda de 14 e 15/12 | datas no quadro | guardar | guardados/1.000 | LL-DECK01 (quando houver Insights) | pronto; falta conferir datas, música e publicar até 13/12 |
| Dom 13/12 | CB-T01 | Cojac & Bizonho | Identificação | H2 | arquétipo de mesa do lote | virada no 4.º quadro | marcar quem é assim | partilhas/1.000 | mediana de MB | lote EM ANÁLISE: falta aprovação |
| Seg 14/12 (noite) | MB-EP36* «A mesa votou. A Wizards respondeu.» | Mana & Burn | Conversa + aquisição | H4 | resultado do update para a Rhystic, com os comentários reais do MB-EP25 (print, foto, @) | o veredito da Wizards frente ao placar da audiência até 7 s | A/B novo | comentários/1.000 | MB-EP24, MB-EP30 | pauta BLOQUEADA por objeto (MB-EP25): falta liberação do fundador; vozes no próprio dia |
| Ter 15/12 | Sem feed | — | Stories: enquete sobre a live de 15/12; leitura de 24 h | — | — | — | — | — | — | — |
| Qua 16/12 | MB-EP32 «40 de vida. Morto?» | Mana & Burn | Aquisição | H5 #2 | Blightsteel: 11 de veneno num ataque | aos 7,07 s | A/B | taxa de saltos | mediana dos 28 MB | prévia na sala pronta; falta vozes |
| Qui 17/12 | MC-PAU04* «A aposta do TUBO» | Meta em Curto | Hábito | H7 (1/2) | uma aposta verificável com objeto amplo (Commander de preferência, ex.: ranking semanal de comandantes do EDHREC, a confirmar que a fonte mostra a semana com data; Pauper como alternativa), registada em `registo.yaml` | a aposta e o placar 3-1 no quadro 0 | «aposte você também» (A/B) | seguidores/1.000 (par) | MC-EP09, MC-EP10 | pauta BLOQUEADA por palavra (MC-EP03): falta liberação; voz ~200–300 |
| Sex 18/12 | CB-T02 | Cojac & Bizonho | Identificação | H6 | continua a T01 | consequência nova | ver a anterior | visitas ao perfil/1.000 | CB-T01 | falta aprovação e ajuste do texto |
| Sáb 19/12 | MB-EP33 «4 jogadores. 0 vencedores.» | Mana & Burn | Aquisição | H5 #3 | Earthquake empata a mesa | ≤ 7 s | A/B | taxa de saltos | mediana dos 28 MB | IDEIA: produzir |
| Dom 20/12 | Sem feed | — | Rotina de domingo (Insights da semana) | — | — | — | — | — | — | — |
| Seg 21/12 | MC-PAU05* «Acertei? Errei?» | Meta em Curto | Hábito | H7 (2/2) | conferência pública da aposta de 17/12 | veredito no quadro 0 | segue para a próxima | seguidores/1.000 (par) | MC-EP09, MC-EP10 | depende do resultado do fim de semana |
| Ter 22/12 | MB-EP34 «30 terrenos. Uma cor.» | Mana & Burn | Aquisição | H5 #4 | Blood Moon | ≤ 7 s | A/B | taxa de saltos | mediana dos 28 MB | IDEIA: produzir |
| Qua 23/12 | CB-T03 | Cojac & Bizonho | Identificação | H2 #2 / H6 | tira 3 do lote | virada | marcar | partilhas/1.000 | CB-T01, CB-T02 | falta aprovação |
| Qui 24/12 | MB-EP35 «Custa 15. Pagou 0.» | Mana & Burn | Aquisição | H5 #5 | Omniscience + Emrakul | ≤ 7 s | A/B | taxa de saltos | mediana dos 28 MB | IDEIA: produzir |

\* IDs provisórios: confirmar o próximo ID livre no registo ao abrir a pauta. O tema exato da reação de 14/12 depende do anúncio real (pode ser «ficou»: a pergunta do MB-EP25 é paga na mesma). A véspera de Natal (24/12) é uma variável de contexto: anotar na leitura do MB-EP35.

**Critério geral para cada peça:** repetir, melhorar ou abandonar pelos critérios da hipótese em `experimentos.yaml`; uma peça isolada nunca muda uma regra.

## 10. Como será medido o sucesso

Modelo completo: `comum/crescimento/ACOMPANHAMENTO.md`. Ordem: (1) seguidores por 1.000 visualizadores, (2) partilhas por 1.000, (3) taxa de saltos e tempo médio ÷ duração, (4) guardados, (5) comentários, (6) visitas ao perfil, (7) % de não seguidores, (8) seguidores líquidos por semana, (9) contas novas no app (secundária nesta fase). Linhas de base do nosso histórico no §2 do modelo. Sem limiares universais.

Sucesso dos 14 dias, no conjunto (H, a confirmar com o fundador): seguidores líquidos por dia de volta a ≥ 20 (o ritmo de 31/10–21/11) sem impulso pago, com pelo menos duas hipóteses lidas com dados completos.

## 11. Os 30 dias seguintes (25/12/2026 a 23/01/2027), condicionados aos resultados

| Se… | Então… |
|---|---|
| H5 passa (critérios de 09/12) | Paradoxo vira formato padrão do Mana & Burn (decisão do fundador) e entra o H1 (conflito social) como próxima variável, com Trial Reels se a conta passar os 1.000 |
| H5 falha em 2+ elementos | Cada elemento que falhou duas vezes sai (regra de 09/12); volta-se ao melhor formato com Insights (MB-EP13 e reacts com collab) e testa-se o H1 sobre ele |
| H7 (aposta → conferência) bate os controlos | O TUBO passa a viver do ciclo semanal aposta/conferência; em janeiro, apostas de pré-lançamento de Nauctis pelo protocolo existente |
| H7 não bate | O TUBO volta a torneios com collab de organizador (melhor sinal público) |
| H2/H6 (tiras) passam | Cojac & Bizonho com 2 tiras por semana e um arco de continuidade |
| H2/H6 falham | 1 tira por semana como laboratório, sem continuidade |
| H4 passa | Toda notícia grande de janeiro (prévias de Nauctis) passa a fechar uma votação anterior da audiência |
| A conta passa de 1.000 seguidores | Trial Reels para testar ganchos (A × B do mesmo episódio) antes de publicar para os seguidores |
| Parcerias pendentes fechadas | Uma collab nova por vez (regra de 16/11): criador ou organizador com histórico em comum (ex.: @magic_dequinta, já parceiro do MB-EP23) |
| Janeiro (prévias de Nauctis) | Expedição BINDER volta (formato de lançamento, já aprovado) |

## 12. Decisões que exigem aprovação do fundador

| # | Ficheiro | Trecho exato a mudar | Motivo | Impacto esperado |
|---|---|---|---|---|
| D1 | `binder-vision/ESTRATEGIA.md` §0, item 4 | «Métrica que manda: **contas novas com a primeira carta**, por semana. Views servem para alimentar, não para julgar.» → acrescentar: «De 11/12/2026 a 23/01/2027 (fase de audiência, missão de crescimento): a métrica que manda no Instagram é **seguidores por 1.000 visualizadores**; contas novas e primeira carta passam a métrica secundária.» | A missão define que primeiro se conquista audiência e confiança | As peças passam a ser julgadas por audiência qualificada, não por instalações |
| D2 | `binder-vision/ESTRATEGIA.md` §4, Camada 1 | «A programação semanal continua (Mana & Burn 3, TUBO 2, Conde 1, Vince 1).» → «De 11 a 24/12/2026: Mana & Burn 3, TUBO 1 par (aposta + conferência), Cojac & Bizonho até 2 tiras, Lambe-lambe até 1; Conde e Vince fora da grade nestes 14 dias (Conde continua série; volta com Insights).» | Foco: menos frentes, uma variável por peça, um Reel por dia | ~12 peças em 14 dias; leitura limpa de 5 hipóteses |
| D3 | `nucleo/DECISOES.md` (entrada nova) | «Teste de 14 dias (11–24/12/2026): no máximo um Reel por dia no feed; nada de duas peças do mesmo tema no mesmo dia.» | 9 dias com 2–3 Reels; Star Wars ×3 a 08/12 | Leitura sem colisões (teste P1) |
| D4 | `nucleo/DECISOES.md` (entrada nova) | «Durante os 14 dias, nenhuma regra nova de formato no Mana & Burn e no TUBO, salvo correção de erro; ideias novas entram em `comum/crescimento/experimentos.yaml`.» | 9 decisões de formato em 6 dias tornam os resultados ilegíveis | Resultados atribuíveis |
| D5 | `binder-vision/ESTRATEGIA.md` §5 | acrescentar: «De 11/12/2026 a 23/01/2027 a legenda não leva a frase de ponte "Escaneie … no BINDER Vision" a meio; mantém a última linha "baixe o BINDER Vision" (constituição §10).» | Fase de audiência; o post de produto da amostra teve 1/8 das curtidas dos outros (n = 1) | Legendas menos «anúncio»; o fecho e a última linha continuam a levar ao app |
| D6 | `comum/REGISTRO_EDITORIAL.md` | Liberar as pautas bloqueadas: reação ao update de 14/12 (objeto Rhystic Study, MB-EP25) e aposta do TUBO para o Pauper (palavra «fim de semana», MC-EP03) | Continuidade deliberada com o MB-EP25; o bloqueio do MC-EP03 é por palavra comum | As duas peças do plano podem ser produzidas |
| D7 | `cojac-bizonho/PROPOSTA.md` §3 | Aprovar o modelo de carrossel, a fonte e as tiras T01–T03 (e se a T02 pode virar continuação da T01) | Sem isto não há H2 nem H6 | 3 peças a zero créditos |
| D8 | — (ação) | Autorizar as vozes do MB-EP31 e MB-EP32 (~550 créditos cada) e confirmar se a «sala» vale para EP31 e EP33–35 | Teste de 5 já decidido, parado à espera de voz | O teste começa a 11/12 |
| D9 | — (ação, 5 min) | Autorizar a @binder_vision no vidIQ por OAuth (link na resposta desta sessão) | Desbloqueia seguidores, partilhas e saltos por peça | Fim da cegueira de medição |
| D10 | — (dados) | Identificar os 9 Reels sem ID (`crescimento.py lacunas`), dizer o que foi o Reel de Pokémon TCG e confirmar MC-EP08 × MC-EP08B e MB-EP26 | Sem ID, as peças não entram em comparação | Registo completo |
| D12 | `nucleo/DECISOES.md` (entrada nova) + fichas MB-EP33 a 35 | «No teste de 5 do Paradoxo V3, EP31–32 abrem com número e EP33–35 abrem com conflito ou arquétipo social; o resto do formato fica igual.» | Análise do Muse: número quase não mexeu na taxa de saltos; conflito primeiro é o padrão das contas fortes | A/B de abertura sem produzir peças a mais |
| D13 | `nucleo/DECISOES.md` 09/12 | Escolher o critério de sucesso do teste de 5: o registado a 09/12 (≥ 3 vídeos com seguidores > 0) ou o do scorecard citado pelo Muse (seguidores total ≥ 50 e plays medianos ≥ 2.500) | Os dois documentos divergem; o Muse diz que o segundo ainda depende de aprovação | Leitura do teste sem ambiguidade |
| D14 | — (identidade, só o fundador) | «Cortar moldura» e «personagem pequeno a reagir» (Muse) chocam com «na sala» (09/12 16:42) e «proibido cortar a TV» (preferência do fundador). Nada muda sem decisão | Evitar que uma recomendação externa altere a identidade | — |
| D15 | — (pacotes de 11/12) | Onde estão o TUBO das 16:15 e o Mana & Burn das 21:15? O ajuste do Muse («2 DE VIDA. NÃO MORREU.» + Burn «Esse jogador não morre nunca!») é texto (0 créditos) + 1 fala nova (voz: autorização) | Os pacotes não estão no repositório | Aplicar o ajuste a tempo das 21:15 |
| D11 | — (perfil) | Bio e 3 Reels fixados: um Mana & Burn com payoff rápido, a prestação de contas do TUBO (MC-EP08) e a primeira tira Cojac | 3.671 visitas ao perfil em 28 dias: é aí que o espectador decide seguir | Mais seguidores por visita (H; medir antes/depois) |

## 13. Melhorias técnicas implementadas nesta sessão

| Melhoria | Problema que resolve | Evidência | Risco | Como se sabe que funcionou |
|---|---|---|---|---|
| `comum/ferramentas/crescimento.py` (`publico`, `lacunas`, `scorecard`, `experimentos`, `validar`) + 12 testes + passos no workflow `validar` | Comparar peças com normalização (idade, frente, formato), ver colisões no mesmo dia, Reels sem ID e taxas por 1.000 sem gravar cálculos no CSV | Pedido da missão §7; 89/106 sem números | Baixo (só lê ficheiros) | CI verde; a leitura de 24/12 sai em minutos |
| `comum/insights/publico/` (snapshot de 34 Reels + LEIA-ME) | Primeira fotografia por Reel desde 16/11, com datas exatas | Insights privados indisponíveis | Confundir plays públicos com Insights (documentado no LEIA-ME) | — |
| Datas exatas de publicação de 21 conteúdos no registo (antes «por confirmar») | Idade das peças para comparar | Link público de cada Reel | Erro de correspondência: só os de confiança alta; texto antigo preservado | `memoria.py validar` OK |
| `comum/crescimento/experimentos.yaml` | Matriz de hipóteses com uma variável, controlo e critérios | Missão §6 | Virar regra sem decisão (cabeçalho diz que não é) | Validação no CI |
| `comum/crescimento/ACOMPANHAMENTO.md` | Modelo de leitura 24 h / 7 dias, linhas de base e orçamento vidIQ | Missão §7 | — | Fichas com a secção «Resultados» preenchida |
| Campo opcional «Teste de crescimento» em `nucleo/modelos/FICHA_EPISODIO.md` | Cada peça diz o que testa | Missão §6 | — | Fichas novas com o campo |

## 14. Melhorias ainda propostas

1. **Leitura automática semanal** (tarefa agendada ao domingo) que puxa o Insights por vidIQ, acrescenta linhas ao `registo_posts.csv` e corre `crescimento.py scorecard` — depois do OAuth (D9). Custo ~10 créditos vidIQ por semana.
2. **UTM por peça no link da bio** (já previsto em `ESTRATEGIA.md` §6) para medir a etapa app quando a fase de audiência acabar.
3. **Coluna `hipotese` no `registo_posts.csv`** quando houver 2+ semanas de testes (hoje basta a ficha).
4. **Trial Reels** aos 1.000 seguidores para testar ganchos sem gastar o feed.

## 15. Riscos e dependências

| Risco | Efeito | Mitigação |
|---|---|---|
| OAuth do vidIQ não autorizado | Nenhuma hipótese é lida com seguidores/partilhas | Prints do Insights por peça (rotina existente) |
| Vozes não autorizadas a tempo | Teste de 5 atrasa | O calendário desliza sem trocar a ordem; nada de peça de substituição sem hipótese |
| Lote Cojac não aprovado | H2/H6 caem | Os dias ficam sem feed (Stories), não se enche com outra coisa |
| O update de 14/12 não traz nada sobre a Rhystic | H4 perde força | A pergunta do MB-EP25 paga-se com «ficou»; se o tema não existir, a peça não se faz |
| Natal | Audiência atípica a 24/12 | Anotar na leitura; não comparar o MB-EP35 sem essa nota |
| Impulso pago no meio do teste | Mistura de pago e orgânico | Nenhum impulso nos 14 dias ou, se houver, marcado e fora das medianas |
| Números da missão sem print | Diagnóstico de conta com dados não verificados | Guardar o print da Visão geral (30 dias) no domingo |

## 16. Handoff

Ver `STATUS.md` (última sessão) e o handoff no fim da resposta desta sessão.
