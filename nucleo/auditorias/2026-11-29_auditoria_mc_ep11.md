# Auditoria editorial forense · MC-EP11 (Ventura Games / Rodrigo) e evolução do Meta em Curto

- **Data:** 29/11/2026 (pedido às 16:55).
- **Objeto:** `MC_EP11_FINAL_v2.mp4`, o ficheiro PUBLICADO (`/mnt/project-files/tubo/mc-ep11/`), com a ficha, o `dados/episodio.json` e a voz montada na main em 54c796a.
- **Âmbito:** só leitura e medição. O episódio, a voz, o estado PUBLICADO, o motor e as regras não foram tocados. Não se gastaram créditos.
- **Propostas:** as da secção 6 são texto proposto, não aplicado. Este ficheiro vive na branch `auditoria/mc-ep11`, fora da main.
- **Evidência visual:** `MC_EP11_AUDITORIA_FOTOGRAMAS.png`, com 26 fotogramas exatos aos segundos 0 · 0,2 · 1,0 · 3,3 · 4,2 · 5,6 · 6,3 · 7,0 · 8,5 · 10,5 · 12,5 · 14,2 · 15,8 · 17,5 · 18,6 · 20,0 · 21,5 · 23,0 · 24,5 · 26,5 · 28,0 · 29,8 · 31,0 · 32,7 · 34,0 · 37,5. Está na pasta de projeto `tubo/mc-ep11/auditoria/`.

Convenção usada no texto: **[F]** = facto medido ou conferido · **[I]** = interpretação · **[H]** = hipótese a testar · **[Q]** = pergunta editorial para o fundador.

---

## 1. Diagnóstico executivo

- **Factos.** Nenhum dado falso foi encontrado. **Não há nenhum P0.** [F]
  - As datas, a loja, a cidade, os 43 e 22 jogadores, o «3 dos 4 primeiros Kinnan» e os 4 títulos em 2026 batem com o TopDeck (via cEDH Stats e edhtop16).
- **Áudio.** O áudio está tecnicamente limpo. [F]
  - −14,0 LUFS integrados, pico real −4,0 dBFS, LRA 3,3.
  - As legendas coincidem com as fronteiras das frases da voz a ±0,02 s.
  - O único silêncio é o fecho.
- **Falha principal.** A cena que motivou a v2, as listas dos decks, cumpre a regra só na letra, não na intenção. [F]
  - Cada lista de 100 cartas passa em ~3,8 s, a rolar sem parar, com corpo de 27 px e sem quantidades.
  - O CONTEXTO §6.4 pede ≥ 28 px, quantidade + nome e parada ≥ 2,5 s.
  - No telemóvel, ninguém lê 100 nomes a rolar em 3,8 s. A lista prova que existe, não informa. [I]
  - É um P1 que eu próprio deixei passar na v2: o QC automático não mede isto e eu não o conferi à mão.
- **A história perdeu o seu melhor dado.** As duas listas partilham **38 das 100 cartas**, 25 delas fora os terrenos. Entre elas está todo o pacote de interação: Force of Will, Force of Negation, Pact of Negation, Fierce Guardianship, Flusterstorm, Swan Song, Mental Misstep e Mindbreak Trap. [F]
  - «Mesmo núcleo de interação, motor diferente» seria uma leitura competitiva própria, que o vídeo não faz. Isto é a interpretação [I]; a contagem é o facto.
- **Falhas de processo.**
  - A ficha do EP11 não tem os 7 campos do gancho nem a rubrica (SHOWRUNNER §4.1–4.2), que o EP09 e o EP10 tinham. [F]
  - O `memoria.py encerramento` não apanhou a falta, porque só confere peças e secções gerais. [F]
- **Falhas sistémicas do motor**, que não são exclusivas deste episódio:
  - Quadro 0 lavado por um flash branco: luminância média 113 no quadro 0 contra 40 aos 0,2 s. O SHOWRUNNER §4.1.1.3 diz «o impacto não começa com ecrã branco».
  - Nenhum crédito de carta no ecrã (§6.4).
  - O corte seco cai depois da pergunta e não na revelação, porque os beats foram copiados do EP09.
- **Contradição documental.** A DECISOES (29/11, 10:26) já permite até 45 s para mostrar listas. O CONTEXTO §7 e o QC continuam a dizer 25–35 s. Por isso o QC marca a duração (36,5 s sem fecho) como P2, quando ela cumpre a decisão mais recente. [F]
- **Ficha de campeão.** Não há «FICHA DE CAMPEÃO» com foto. O §6.4 manda pedir a foto ao fundador, e eu não pedi. É P1 por omissão de processo, não de dados. [F]

**Decisões que só o fundador pode tomar:**
1. Como apresentar listas sem estourar a duração (proposta 6.1).
2. Se o crédito de carta no ecrã é obrigatório: pela letra do CHECKLIST, crédito em falta é P0 (6.4).
3. Se se acrescentam verificações ao encerramento (6.5).

---

## 2. Auditoria temporal

Tempos medidos no vídeo publicado (30 fps). As falas vêm de `voz_tempos`, as cenas de `seq` e os fotogramas da folha de evidência.

| Tempo (s) | Fala / áudio | Ecrã | O que funciona [F] | Problema medido [F] | Classe |
|---|---|---|---|---|---|
| 0,00–0,12 | início da 1.ª fala | grade + Kinnan, «DOIS TÍTULOS. DOIS DECKS.» | carta real e nome do jogador no quadro 0 | flash branco: luminância 113 contra 40 aos 0,2 s; o quadro 0 que a miniatura e o scroll mostram está desbotado | P1 (motor) |
| 0,12–3,43 | «O Rodrigo ganhou dois seguidos. Com decks diferentes.» | Kinnan grande; Kraum e Tymna entram aos ~0,9 s, pequenos e escurecidos à direita | revelação nos primeiros 3 s, cumpre o P0 do MC | as duas metades da promessa («decks diferentes») não têm peso visual igual: o segundo deck é uma miniatura escura | P2 narrativo |
| 3,58–6,41 | «No cEDH português, dados do TopDeck:» | TUBO, abertura e mergulho | assinatura da frente intacta | nenhum | — |
| ~6,3 | (transição) | mergulho na carta: a moldura corta a carta | transição aprovada na v4 | o §6.4 diz «arte nunca… recortada»; é tensão entre a regra e uma transição aprovada, não uma falha | Observação |
| 6,56–10,88 | «Santarém, 19 de setembro: 43 jogadores. Ganhou de Kinnan.» | cartão Vault 01 · Santarém · mapa · 43 · 5V-0D-2E | loja, cidade, data e contagem nomeadas (feedback de 27/11 cumprido) | sem ficha de campeão nem foto (§6.4); fundador não consultado | P1 (processo) |
| 11,03–13,80 | «Três dos quatro primeiros jogavam Kinnan.» | top 4 com 3 Kinnan a verde | dado certo e destacado | ~60 % inferior do painel vazio (fotograma 12,5) | P2 |
| 13,80–17,80 | sem voz (pausa de 4,0 s, só trilha ≈ −12 LUFS momentâneo) | lista Kinnan, 100 cartas, a rolar | lista existe, com fonte edhtop16 | corpo 27 px (< 28), sem quantidades, sem paragem de 2,5 s (~920 px em ~2,8 s; ~0,5 s parada no início e no fim); nomes longos encolhidos pelo `fit()`; só os comandantes a verde | **P1** |
| 17,80–20,35 | «Duas semanas depois, Ventura Games, no Barreiro:» | cartão Ventura · Barreiro · 22 | loja e cidade nomeadas, logótipo autorizado pelo fundador | nenhum | — |
| 20,50–23,20 | «Voltou ao Kraum e Tymna, o par que mais joga. E ganhou.» | Kraum + Tymna, «19 TORNEIOS COM ELE», «1.º DE 22» | par visível, número de apoio | «19 torneios» é carreira desde 2023 e o período não aparece no ecrã | P2 (precisão) |
| 23,20–27,20 | sem voz (pausa de 4,0 s) | lista Kraum + Tymna, a rolar | idem | mesmos defeitos da lista Kinnan; o vídeo não diz que 38 cartas são iguais | **P1** |
| 27,20–30,21 | «Em 2026, já são quatro títulos.» | linha do tempo com 4 datas | datas, lojas e posições conferidas | cidade de The Windmill Hangout desconhecida (não aparece; certo não inventar) | — |
| 30,56–32,53 | «Você trocaria o deck que está ganhando?» | Kinnan + chips A · TROCO / B · NUNCA | pergunta clara | mostra só um dos dois decks numa pergunta de comparação; 2 opções em vez das 3 do §11 | P2 |
| ~32,5 | corte seco | — | assinatura sonora presente | cai depois da pergunta (BEAT['DIF'] copiado do EP09) e não na revelação | P2 (motor) |
| 33,03–36,40 | «Probabilidade calculada. Humanos, imprevisíveis.» | Oráculo e fontes | fecho da frente intacto | nenhum | — |
| 36,55–40,40 | fecho BINDER | outro | — | único silêncio do ficheiro, esperado | — |

**Ritmo (P1 «máx. 3 s sem mudança visual»):** cumpre. Mesmo nas pausas, a lista está em movimento. [F]

**Duração:** 36,53 s sem fecho. Cumpre a DECISOES de 29/11 (até 45 s) e excede o CONTEXTO §7 (25–35 s). É contradição entre documentos, não defeito do vídeo. [F]

---

## 3. Matriz P0 / P1 / P2 (retrospetiva, o que o QC devia ter dito antes de publicar)

| # | Classe | Achado | Evidência | Origem | Teria sido corrigível sem créditos? |
|---|---|---|---|---|---|
| — | **P0** | nenhum | factos conferidos; quadro 0 com carta real e revelação em < 3 s; áudio sem defeito | — | — |
| 1 | P1 | listas ilegíveis: 27 px, sem quantidades, sem paragem ≥ 2,5 s, 100 cartas em ~3,8 s | fotogramas 14,2–17,5 e 24,5–26,5; parâmetros `corpo 27 / entrelinha 31` | episódio (dados) + motor (scroll sem paragem) | sim: paginação com a mesma voz, aumentando as pausas |
| 2 | P1 | quadro 0 com flash branco | luminância 113 contra 40 | motor (`cena_gancho_grade`, t < 0,12) | sim |
| 3 | P1 | sem ficha de campeão nem pedido de foto ao fundador | §6.4; ficha sem menção | processo | sim (silhueta, ou foto se o fundador a enviasse) |
| 4 | P1 | ficha sem os 7 campos do gancho nem rubrica | SHOWRUNNER §4.1–4.2; EP09 tem «Quadro 0:» e «Rubrica» | processo; o encerramento não confere | sim |
| 5 | P1 / P0 [Q] | crédito de carta (carta · coleção nº · artista) ausente no ecrã | §6.4 l.79; créditos só em `cartas/creditos.json` e Wizards na legenda | motor (nunca desenha a linha) | sim |
| 6 | P2 | duas metades da promessa com peso visual desigual no gancho | fotograma 1,0 | episódio | sim |
| 7 | P2 | painel do top 4 com ~60 % vazio | fotograma 12,5 | motor (`cena_lista`) | sim |
| 8 | P2 | pergunta de comparação com uma só carta; 2 chips em vez de 3 | fotograma 31,0; §11 | motor (`pergunta1`) + roteiro | sim |
| 9 | P2 | corte seco depois da pergunta | BEAT['DIF'] = '@7>' ≈ 32,5 s | dados copiados do EP09 | sim |
| 10 | P2 | «19 torneios» sem período; «dois seguidos» sem «registados» | perfil cEDH Stats: carreira desde 2023; 19/09 e 03/10 são torneios consecutivos registados | roteiro | sim, no ecrã (a voz ficava) |
| 11 | P2 | o QC chama P2 à duração que a DECISOES autoriza | `qc_final_v2.json` | QC/CONTEXTO desalinhados | — |

**Sobre o n.º 5:** o CHECKLIST classifica «direitos (… crédito)» como P0. O crédito existe na legenda e no ficheiro de créditos, mas falta no ecrã, que o §6.4 exige. Classifico como P1 sistémico, porque nenhum episódio do MC o tem e o fundador aprovou-os assim. A pergunta fica para o fundador [Q].

**Autocrítica:**
- Os P1 n.os 1, 3 e 4 eram visíveis antes de publicar.
- Na v2 dei prioridade a «as listas aparecem» e não medi a legibilidade contra o §6.4.
- O relatório que entreguei não os mencionou. Devia ter pedido a aceitação escrita do fundador ou corrigido.

---

## 4. Factos conferidos e o que não se pode afirmar

| Afirmação | Estado | Nota |
|---|---|---|
| «Ganhou dois seguidos» | [F] com reserva | 19/09 (Santarém) e 03/10 (Barreiro) são torneios consecutivos no perfil cEDH Stats e etapas seguidas do circuito cEDH PT. Não se exclui um evento não registado no TopDeck entre as duas datas. Redação mais exata: «duas etapas seguidas» ou «dois torneios seguidos registados». |
| «Com decks diferentes» | [F] | Kinnan; Kraum + Tymna. |
| 43 jogadores / 22 jogadores | [F] | TopDeck. |
| «3 dos 4 primeiros jogavam Kinnan» | [F] | Não se sabe a percentagem de Kinnan entre os 43, por isso **não** se pode dizer «Kinnan domina o meta». O vídeo não o diz (correto). |
| «O par que mais joga», «19 torneios» | [F] no perfil | Contagem da carreira (desde 2023); período fora do ecrã. |
| 4 títulos em 2026 | [F] | cEDH Stats; cidade da The Windmill Hangout desconhecida e não mostrada. |
| As listas partilham 38/100 cartas | [F] calculado | Grupos Kinnan 1/28/21/5/16/5/24 · Kraum 2/17/30/9/11/6/25 (comandante/criaturas/instantâneas/feitiços/artefactos/encantamentos/terrenos). |
| «Trocou de deck porque…» | **não afirmável** | Não há declaração do jogador. Qualquer razão é [H]. |

**Métricas do MC-EP09** (1 455 visualizações, 13 s de tempo médio, 47 gostos, 13 guardados, 5 seguidores) [F]:
- Não explicam o EP11 nem provam que um formato funciona.
- Não há ainda métricas do EP11.
- «As listas aumentam a retenção» e «as lojas nomeadas trazem seguidores portugueses» são hipóteses [H] a medir no `registo_posts.csv`, não conclusões.

---

## 5. Padrão reutilizável: «dois decks / dois torneios / dois resultados»

Serve para qualquer pauta com um jogador (ou loja) e duas vitórias ou dois resultados comparáveis. Não está preenchido com nenhuma pauta inventada.

| Bloco | Tempo alvo | Conteúdo | Regra que o sustenta |
|---|---|---|---|
| 0. Gancho | 0–3 s | as duas cartas-assunto lado a lado com **o mesmo tamanho** + afirmação com número («2 títulos · 2 decks») + nome do jogador | P0 MC quadro 0; SHOWRUNNER §4.1.1.3 (sem flash branco) |
| 1. Fonte | 3–6 s | TUBO + «dados do TopDeck» | §7 |
| 2. Evento A | ~4 s | cartão de evento: loja · cidade · data · jogadores · campanha; ficha de campeão (foto autorizada ou silhueta) | feedback 27/11; §6.4 |
| 3. Lista A | ≥ 2,5 s por página | impressão paginada ≥ 28 px, quantidade + nome, cartas-chave a verde | §6.4; DECISOES 29/11 |
| 4. Evento B | ~4 s | idem A | idem |
| 5. Lista B | ≥ 2,5 s por página | idem A | idem |
| 6. **Comparador** | ~4 s | «X cartas iguais · Y diferentes», com as 4–6 cartas partilhadas mais citáveis e as 4–6 que mudam | proposta (6.1); é o dado próprio |
| 7. Contexto | ~3 s | linha do tempo ou contagem com período explícito | §7 grandezas com denominador |
| 8. Pergunta | ~3 s | as duas cartas + 3 chips (§11) | §11 |
| 9. Fecho | — | «Probabilidade calculada…» + corte seco **na revelação** | §7.1 |

**Portões antes da voz:**
1. Há duas listas públicas e verificáveis? Sem elas, o padrão não serve.
2. A sobreposição foi calculada?
3. A ficha tem «Quadro 0:» e «Rubrica»?
4. O fundador foi consultado sobre a foto do campeão?

**Duração esperada:** 38–45 s sem fecho com uma página por lista, 45 s+ com duas. Por isso a proposta 6.1 tem de ser decidida antes de reutilizar o padrão.

---

## 6. Propostas documentais (não aplicadas; precisam de autorização do fundador)

### 6.1 Apresentação das listas compatível com a duração

- **Ficheiro:** `oraculo/CONTEXTO.md` §6.4, linha 78.
- **Trecho atual:**
  > - **Deck citado** → «impressão» da lista principal completa no terminal: agrupada por tipo, quantidade + nome, 2 colunas, letra com ≥ 28 px de corpo, parada ≥ 2,5 s, cartas-chave a verde #10B981 e o resto em fósforo esmaecido. A mesma lista vai em texto no comentário fixado e no carrossel derivado, sempre com a linha de fonte.
- **Texto proposto (opção A, recomendada):**
  > - **Deck citado** → «impressão» da lista no terminal em **páginas paradas**: agrupada por tipo, quantidade + nome, 2 colunas, letra com ≥ 28 px, **cada página parada ≥ 2,5 s** (sem rolagem durante a leitura), cartas-chave a verde #10B981 e o resto em fósforo esmaecido. Cabem ~40 linhas por página; uma lista de 100 cartas pode mostrar **a página das cartas que não são terrenos** e indicar «+ N terrenos · lista completa no comentário». Quando o episódio compara dois decks, entra também a página **«comparador»** (cartas iguais · cartas diferentes). A lista completa vai em texto no comentário fixado e no carrossel derivado, sempre com a linha de fonte.
- **Opção B:** manter «lista completa» e aceitar 45–55 s sem fecho nos episódios de duas listas.
- **Justificação:**
  - No EP11, 100 cartas a rolar em 3,8 s não se leem (fotogramas 14,2–17,5).
  - A regra de 10:26 pediu a lista «legível»; o §6.4 já pedia a paragem de 2,5 s.
  - A opção A cumpre as duas dentro dos 45 s.
- **Impacto:** motor (`cena_decklist` passa a paginar), QC (medir px e tempo por página), roteiros (pausas de voz por página).

### 6.2 Alinhar a duração do Meta em Curto com a DECISOES de 29/11

- **Ficheiro:** `oraculo/CONTEXTO.md` §7, linha 163 (e o limiar correspondente em `comum/qc/qc_video.py --frente tubo`).
- **Trecho atual:**
  > 10. **Duração** 25–35 s sem o fecho; se a voz não couber, encurta-se o texto antes de gravar, não se gravam frases soltas depois.
- **Texto proposto:**
  > 10. **Duração** 25–35 s sem o fecho; **até 45 s quando o episódio mostra listas de deck** (DECISOES, 29/11/2026). Se a voz não couber, encurta-se o texto antes de gravar, não se gravam frases soltas depois.
- **Justificação:** os documentos contradizem-se e o QC marca como problema o que o fundador autorizou.
- **Impacto:** só documento e limiar do QC; nenhum episódio muda.

### 6.3 Motor: quatro correções pequenas, por dados, sem reconstruir nada

Tudo atrás de chaves em `episodio.json`. A regressão dos episódios antigos fica idêntica.

| Peça | Hoje | Proposta | Necessidade demonstrada |
|---|---|---|---|
| `cena_gancho_grade` | flash branco α 90 em t < 0,12 | chave `gancho.sem_flash: true` (sem flash ou flash começando em t ≥ 0,12) | luminância 113 contra 40; §4.1.1.3 |
| `cena_decklist` | rolagem contínua | chave `decklist.paginas` com paragem ≥ 2,5 s por página, corpo ≥ 28 px, prefixo de quantidade | §6.4; fotogramas 14,2–17,5 |
| `pergunta1` | uma carta | aceitar duas cartas e 3 chips | fotograma 31,0; §11 |
| linha de crédito | inexistente | linha «carta · coleção nº · artista» lida de `cartas/creditos.json`, por baixo da carta-assunto | §6.4 l.79 |

Não se propõe ferramenta nova. O BEAT['DIF'] já é configurável, por isso basta pô-lo na revelação nos próximos `episodio.json`; é regra de preenchimento, não de código.

### 6.4 Crédito de carta: esclarecer a classe

- **Ficheiro:** `nucleo/CHECKLIST_QUALIDADE.md`, linha 9 (P0, «direitos (licença, autorização, crédito)»).
- **Pergunta [Q]:** o crédito no ecrã exigido pelo §6.4 é P0 (bloqueia) ou basta o crédito na legenda?
- **Texto proposto, se o fundador escolher «legenda basta»:** acrescentar ao fim da linha P0: «… crédito (no Meta em Curto, o crédito de carta na legenda cumpre o mínimo; no ecrã é P1)».
- **Impacto:** classifica de forma coerente os episódios já publicados.

### 6.5 Encerramento: conferir o gancho e a rubrica

- **Ficheiro:** `comum/ferramentas/memoria.py`, `verificar_encerramento`.
- **Trecho atual:**
  ```python
  for marca, nome in (('Controlo de qualidade', 'controlo de qualidade na ficha'),
                      ('Ficheiros finais', 'localização do vídeo e da capa na ficha')):
  ```
- **Texto proposto:**
  ```python
  for marca, nome in (('Controlo de qualidade', 'controlo de qualidade na ficha'),
                      ('Ficheiros finais', 'localização do vídeo e da capa na ficha'),
                      ('Quadro 0', 'campos do gancho na ficha (SHOWRUNNER §4.1)'),
                      ('Rubrica', 'rubrica de seleção na ficha (SHOWRUNNER §4.2)')):
  ```
- **Justificação:** o EP11 fechou sem os dois e o encerramento deu OK. É uma necessidade concreta, não uma ferramenta nova.
- **Impacto:** os episódios antigos sem estes campos passam a falhar no encerramento. Antes de aplicar, é preciso listar quantos são e decidir se a regra vale só daqui para a frente (por data na ficha).

### 6.6 Ficha de campeão: pergunta obrigatória ao fundador

- **Ficheiro:** `oraculo/CONTEXTO.md` §6.4, linha 80.
- **Texto proposto (acrescentar no fim):**
  > Antes da voz, a ficha regista «Foto do campeão: pedida ao fundador em <data> → enviada / não há → silhueta aceite».
- **Justificação:** no EP11 a foto não foi pedida e não ficou registo.
- **Impacto:** só a ficha.

---

## 7. Plano de evolução do Meta em Curto (por ordem, cada passo depende de autorização)

1. **Decisão 6.1 + 6.2** (fundador): forma das listas e duração. Sem isto, qualquer episódio com lista repete o P1 n.º 1.
2. **Motor 6.3** numa branch, com regressão idêntica para os episódios antigos e um episódio de teste em stills (0 créditos). Merge só com autorização.
3. **Encerramento 6.5** e **ficha 6.6**, para fechar as falhas de processo deste episódio.
4. **Medir** o MC-EP11 quando houver números: tempo médio, retenção aos 3 s, guardados. Comparar com o MC-EP09 (13 s, 13 guardados) **sem** atribuir causa à lista antes de haver pelo menos 3 episódios com e sem lista ([H] «listas aumentam guardados»).
5. **Próxima pauta com o padrão da secção 5**, só se houver dois decks com listas públicas. O comparador (cartas iguais / diferentes) é o diferencial a testar.

**O que não se faz:**
- Não se re-renderiza o EP11.
- Não se reconstrói o motor: as quatro correções cabem nas cenas existentes.
- Não se cria ferramenta nova.
- Não se gastam créditos: a voz atual chega para episódios futuros com pausas mais longas.

---

## 8. Handoff

```
HANDOFF · 29/11/2026 ~17h30 (Europe/Lisbon) · Claude
Repositório: ibisson254/GERADOR-DE-VIDEO-BINDER · branch auditoria/mc-ep11 · último commit <ver git log da branch> (conferido no remoto: ver relatório na conversa)

Objetivo atual: auditoria forense do MC-EP11 publicado e proposta de evolução do Meta em Curto (só leitura).

Conteúdos tocados (comum/REGISTRO_EDITORIAL.md):
- MC-EP11 · PUBLICADO → PUBLICADO (não alterado)

Encerramento: não se aplica (nenhum episódio terminou nesta sessão).

Decisões tomadas nesta sessão:
- nenhuma regra nova; propostas 6.1–6.6 à espera do fundador (não registadas em DECISOES.md)

Documentos consultados:
- oraculo/CONTEXTO.md §6.4, §7, §11 · nucleo/SHOWRUNNER.md §4.1–4.2 · nucleo/CHECKLIST_QUALIDADE.md · nucleo/DECISOES.md (29/11 10:26)
- oraculo/episodios/ep11_ventura_rodrigo/ (ficha, episodio.json, qc_final_v2.json, cartas/creditos.json)
- oraculo/motor/mc_render.py · comum/ferramentas/memoria.py

Alterações realizadas:
- nucleo/auditorias/2026-11-29_auditoria_mc_ep11.md · relatório novo · branch auditoria/mc-ep11 (sem merge)

Insights (domingo): semana 2026-11-29 já registada antes; MC-EP11 sem métricas ainda.

Tarefas pendentes:
- decidir 6.1 (listas) e 6.2 (duração) · depende de fundador
- decidir 6.4 (classe do crédito de carta) · depende de fundador
- autorizar 6.3 (motor) e 6.5/6.6 (processo) · depende de fundador
- registar métricas do MC-EP11 em comum/insights/registo_posts.csv · depende de fundador (prints)

Próximo passo concreto: com a escolha do fundador sobre 6.1, abrir branch de motor para `decklist.paginas` e testar em stills com o episodio.json do EP11 copiado para uma pasta de ensaio (0 créditos).
```
