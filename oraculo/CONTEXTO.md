# META EM CURTO (TUBO, ex-Oráculo de Tubo) — CONTEXTO (v6, 29/10/2026)

Fonte de verdade da série. Ler inteiro antes de qualquer produção. **Desde 08/12/2026 a montagem segue `PROMPT_MESTRE_MONTAGEM.md`, que prevalece sobre este ficheiro (§0).**

Série BINDER Originals do @binder_vision. Análise competitiva de Magic: metagame, matchups, mulligan, sideboard, sequenciamento e decisões de torneio. Reels 9:16 (1080×1920, 30 fps), duração livre (constituição §6, 02/11/2026), PT-BR.

Território distinto: Mana & Burn = cultura/caos · Conde de Manaforte = estética · Meta em Curto = competição e decisão.

---

## 0. Montagem desde 08/12/2026 (prevalece sobre o resto deste ficheiro)

Regra do fundador: **`oraculo/PROMPT_MESTRE_MONTAGEM.md`** (texto integral, sem edição; `nucleo/DECISOES.md` 08/12/2026). Vale para os episódios novos; publicados e aprovados não se reabrem. As secções abaixo continuam válidas em tudo o que o prompt não muda. O que muda nelas:

- **Aposta só a pedido (fundador, 23/12/2026):** prevalece sobre os pontos abaixo. Sem pedido do fundador não há aposta, placar nem «VOLTO DIA…»; episódio de torneio mostra deck, lista e adversários e pode ir até 45 s (`nucleo/DECISOES.md`).
- **Território (§6, `PERFIL.md`):** todo Reel principal tem uma **aposta verificável do TUBO**: previsão registada em `previsoes/registo.yaml` (antes da voz, como sempre), conferência ou cobrança de uma anterior. Leitura de Carta, Relatório do Meta e torneio entram como **prova** de uma aposta. Sem aposta: `BLOQUEIO: episódio sem aposta verificável do TUBO` (o assunto pode ir para carrossel ou Stories). O feedback de 27/11 continua: quando a aposta é sobre um torneio, loja, cidade e origem do campeonato aparecem (selo de contexto ou consequência).
- **Duração (§7, §7.4 ponto 10):** **18–25 s**. Se o roteiro não couber sem perder um facto essencial, a versão mais curta possível e o excesso reportado (QC: aviso P2). Substitui os 25–35 s e os «até 45 s com listas».
- **Quadro 0 e estrutura (§7 pontos 1–3 e tabela, §7.4 ponto 1):** o primeiro quadro é o **TUBO a reagir + o veredito ou número dominante**; depois prova (2–7 s), consequência (7–15 s), nova aposta ou cobrança com o placar (15–20 s), pergunta A/B e «VOLTO DIA [DATA] PARA PRESTAR CONTAS» (20–25 s), em **loop para o primeiro quadro**. Substitui a grelha 2×2 de cartas no quadro 0, «o vídeo abre dentro do tubo» e «placar só depois da revelação».
- **Fecho (§1, §7, §11):** sem `outro_binder_916.mp4` e sem cartão de assinatura; o vídeo acaba no loop. O scanner só entra quando a carta ou o deck da aposta é parte da história (prompt §7). «Probabilidade calculada. Humanos, imprevisíveis.» deixa de ser obrigatória: entra só se o roteiro a usar como frase ritual, sempre a mesma.
- **Placar acumulado:** visível em todos os episódios e sempre tirado de `python3 -I oraculo/previsoes/ciclo.py placar` (acertos = CONFIRMADA, erros = REFUTADA, parciais, pendentes), com o placar antes/depois na ficha. Nunca escrito à mão.
- **Expressões (§4, §7.4 ponto 8):** só três, grandes: **confiante**, **erro de sistema** e **prestando contas** (a nova, feita por camadas na montagem a partir da imagem-mestra, sem gerar personagem novo). Analítico e desconfiado saem. No payoff, corte para o TUBO em plano próximo. Chassis, silhueta e proporção nunca mudam e nunca são cortados.
- **Cor (§2, §7.2 ponto 7, §7.3, §7.4):** em textos, números, barras, selos e faixas: **verde = acerto confirmado, vermelho = erro confirmado, âmbar = previsão pendente, branco/cinza = neutro**. Os «números a verde» da legenda e o foco verde da capa passam a seguir o estado. Leitura desta sessão, a confirmar pelo fundador: o ecrã fósforo, os olhos e o LED do personagem são o rosto e ficam como estão; a chuva de código deixa de ser fundo constante das cenas de dados (efeito decorativo constante é proibido).
- **Hierarquia (§7.4 pontos 3, 5 e 6):** uma família tipográfica (Inter, também nos rótulos que eram mono), um texto principal por vez, um número dominante por quadro, no máximo um selo curto + rodapé `META EM CURTO`, texto principal sempre na mesma zona segura. Fonte curta no ecrã só se couber; metodologia, créditos de carta e fonte completa vão para o comentário fixado. Caixa cinza com texto branco sobre carta grande; nada de painéis amarelos.
- **Gráficos e listas (§6.3, §6.4 «Deck citado», DECISOES 29/11/2026 10:26):** no máximo duas barras, um placar ou dois números em confronto; **nunca tabela completa no Reel**, o que inclui as páginas de lista de deck e o comparador. A lista completa vai para o comentário fixado e o carrossel derivado, com fonte; no Reel só a carta ou o deck que é objeto da aposta.
- **Movimento e som (§7.1, §7.2 ponto 1, §7.4 ponto 9):** glitch/CRT só no veredito, no erro e na cobrança; um som curto fixo de «previsão registrada» e outro de «erro de sistema», sempre os mesmos (a criar uma vez e guardar em `oraculo/assets/`); nova informação a cada 1,2–1,8 s. Trilha oficial e ducking de 20 dB continuam.
- **Capa (§7.3, §7.3.1):** TUBO a reagir, veredito ou número em até duas linhas grandes, carta ou deck só quando é o objeto da aposta, um selo curto de contexto e o rodapé `META EM CURTO`. A marca Magic e a identificação de quem o episódio trata (v3) mantêm-se quando §7.3.1 as pede; o resto do pôster não leva logos nem cartas decorativas. A capa é rejeitada se em miniatura não se lê o veredito e não se reconhece o TUBO em menos de 1 s.
- **Mantém-se:** personagem e imagem-mestra (§1–§3), voz Antonio de Jesus, «dentro do tubo = dado com fonte» (§5), rigor (§9), previsões no registo antes da voz (`CICLO_SEMANAL.md` §0), imagens de transmissão proibidas, sem corte lateral, legenda + comentário fixado + texto alternativo.
- **Motor:** `oraculo/motor/mc_render.py` ainda monta a abertura antiga. O primeiro episódio no formato novo adapta-o com chaves novas no `episodio.json`, e `python3 -I oraculo/motor/mc_render_regressao.py` tem de dar os quadros dos episódios antigos iguais. QC: `comum/qc/qc_video.py --frente tubo` já mede 18–25 s sem fecho.
- **Entrega:** o pacote e o QC de 15 pontos do prompt (§9–§10) entram na ficha do episódio, com a ficha técnica curta (duração, previsão, critério, data de conferência, placar antes/depois).

---

## 1. Personagem: TUBO (T.U.B.O.)

- **Nome:** TUBO. Sigla irónica: **Terminal Unificado de Balanço e Otimização**.
- Nasce do título da série; duas sílabas, fácil de falar e de citar nos comentários ("O Tubo ia surtar vendo o meu deck").
- **Corpo:** monitor CRT bege dos anos 90 sobre pescoço mecânico curto (placa com rebites, cabo solto), em cima de uma CPU bege com 2 botões e frisos. Sem braços, pernas, boné ou boca.
- **Personalidade:** analítico, confiante, ligeiramente arrogante, curioso, humor seco. Acredita que tudo pode ser calculado e irrita-se com a imprevisibilidade humana. Nunca inventa dados; quando os dados não chegam, admite-o de forma pouco graciosa.
- **Crença:** «Tudo pode ser calculado.»
- **Frase de fecho (todo episódio):** «Probabilidade calculada. Humanos, imprevisíveis.»
- **Assinatura rara:** «Analisa o presente. Prevê o futuro. Mas é só um CRT.»

## 2. Visual definitivo

Imagem-mestra **v2 (padrão desde 10/12/2026)**: `assets/tubo_mestra_v2_916.png` (1080×1920), feita a partir do design novo enviado pelo fundador (`assets/tubo_v2_original.webp`, 1600×1600). Geometria do ecrã, dos olhos e do LED em `assets/tubo_mestra_v2.json`. A chuva de código no ecrã e as expressões continuam as mesmas, desenhadas pelo motor por cima da mestra. Ativa-se com `"tubo": "v2"` no `episodio.json`, que já vem no `motor/episodio_modelo.json`. **Não se regenera o personagem.**
Com o v2, o LED acende e apaga com a fala (envelope da voz). **Regra permanente (fundador, 10/12/2026 01:38):** cada carta tem brilho atrás, na cor da própria carta: verde, vermelho, azul; branca = branco quente contido; preta = roxo escuro ou cinza; multicolor = dourado contido; incolor = prateado contido. É um halo atrás da carta, sem cobrir o texto, sem estourar bordas e sem competir com o título (`aposta.cores`, `luz_estilo: "borda"`). O scanner só entra com gravação limpa da carta do episódio (identificada + valor, sem estados internos como «BUSCANDO»); sem ela, o vídeo fecha em loop para o quadro 0, com logo no máximo 0,7 s. As cartas usam o brilho de borda na cor da carta, com impulso na entrada (`aposta.luz_estilo = "borda"`, `luz = "auto"`; referência do fundador de 10/12/2026).
Imagem-mestra v1 (até ao MC-PAU08): `assets/tubo_mestra_916.png`. Fica para os episódios já publicados, que não se reabrem.

- Fundo #0F172A; corpo bege levemente dessaturado; contraluz verde #10B981 na silhueta.
- Ecrã #050A10 com chuva de código fósforo (#00FF41) e scanlines; código escurecido atrás dos olhos.
- Olhos quadrados #10B981 com pupila escura.
- Placa frontal: "BINDER" pequeno + LED verde ao lado.

## 3. Fala

A voz é o LED ao lado de BINDER: o brilho segue a amplitude do áudio (ElevenLabs), com halo ~40 px na placa.
- Silêncio: verde muito escuro.
- Erro de sistema: LED vermelho, 2–3 piscadelas secas.
- Voz: ElevenLabs "Antonio de Jesus" (voice_id `MK5tXPmT83J5SUlpUo4K`), modelo eleven_v4, acelerada com atempo 1,10 (escolhida e usada no EP01).

## 4. Expressões (camadas na montagem, sem gerar imagens novas)

O monitor é recortado e rodado no pivô do pescoço.
- **Analítico** (principal): pupilas ao centro, pálpebra reta a meio, código lento.
- **Confiante:** pálpebra diagonal num olho, push-in da câmara, código rápido.
- **Desconfiado:** um olho semicerrado, pupilas de lado, monitor inclinado ~15°, código congela.
- **Erro de sistema:** olhos duplicados (separação verde/vermelho), glitch, tremor, LED vermelho.

---

## 5. Ambientação: FORA DO TUBO / DENTRO DO TUBO

Regra central da série.

- **Fora do tubo:** TUBO inteiro, como na imagem-mestra. Personalidade, gancho, opinião, revelação e pergunta. Expressões e LED visíveis.
- **Dentro do tubo:** a câmara mergulha no ecrã CRT (push-in até o vidro preencher o quadro) e a análise acontece em tela cheia 9:16 num terminal verde fósforo com scanlines. **Aqui só entram dados verificados.**
- Dentro do tubo, o LED vira HUD: `● BINDER` no rodapé, pulsando com a voz.
- O terminal é desenhado nativamente em 9:16 → nunca há corte lateral.
- Código visual que o público aprende: entrou no tubo = dado com fonte.

## 6. Tipos de episódio (conforme o material)

### 6.1 Leitura de Carta
Para carta nova, spoiler ou candidata a ban.
- Imagem oficial puxada automaticamente do Scryfall (`manaburn/` já tem a lógica).
- A carta entra no ecrã como "scan" linha a linha.
- TUBO analisa custo, formatos onde entra e o que ameaça.

### 6.2 A Jogada que Não Viste
Para uma partida de torneio.
- **Não usar imagens da transmissão** (direitos).
- Reconstruir o estado da mesa com imagens das cartas (Scryfall) num tabuleiro esquemático: vida, mão conhecida, campo, mana disponível.
- Link do VOD com o minuto exato vai no comentário fixado (é a prova).

### 6.3 Relatório do Meta
Para dados de metagame (MTGGoldfish, MTGTop8, Melee).
- Percentagens em barras de terminal.
- Fonte e data sempre visíveis no ecrã.

### 6.4 Evidência visual (regra de todos os tipos, desde o EP02)
Tudo o que o TUBO cita aparece no ecrã.
- **Deck citado** → «impressão» da lista no terminal em **páginas paradas** (desde 29/11/2026, auditoria do MC-EP11; fundador: «aplique as melhorias»): agrupada por tipo, quantidade + nome, 2 colunas, letra com ≥ 28 px de corpo, **cada página parada ≥ 2,5 s** (sem rolagem durante a leitura), cartas-chave a verde #10B981 e o resto em fósforo esmaecido. Cabem ~45 linhas por página; numa lista de 100 cartas mostram-se as cartas que não são terrenos (normalmente 2 páginas) e o rodapé «+ N terrenos · lista completa nos comentários». Quando o episódio compara dois decks, entra também a cena **«comparador»** (cartas iguais · cartas que só um tem, contagens calculadas das listas). Motor: `decklist` com `paginas` e `rodape`; `comparador`. A lista completa vai em texto no comentário fixado (ou nas respostas) e no carrossel derivado, sempre com a linha de fonte.
- **Carta citada** → imagem oficial do Scryfall (impressão usada no torneio quando se sabe), entrada «scan» linha a linha, ≥ 60 % da largura quando é o assunto, arte nunca alterada nem recortada. Crédito no ecrã: carta · coleção nº · artista + «Cartas © Wizards of the Coast · imagens via Scryfall». Motor (desde 29/11/2026): chave `creditos` (lista de chaves de `cartas/creditos.json`) em `grade`, `combo` e `pergunta1` desenha uma linha por carta no rodapé. Só entram cartas efetivamente citadas.
- **Campeão do torneio** → «FICHA DE CAMPEÃO» com foto real (padrão desde o EP04, fundador, 02/11/2026): foto à esquerda com entrada «scan» e cantos verdes, dados à direita (nome, posição, deck, campanha, final), sem a silhueta. Foto da cobertura ou divulgação oficial do evento, de preferência com o troféu, enviada ou aprovada pelo fundador; crédito no ecrã, na legenda e em `*_fontes.txt`. Identificar a pessoa pela fonte, nunca pelo rosto. **Antes da voz**, a ficha regista «Foto do campeão: pedida ao fundador em <data> → enviada / não há». Sem foto, a ficha de campeão sai com silhueta e a nota «sem foto autorizada» (cena `campeao`; MC-EP11 v3, 29/11/2026).
- **Outros jogadores citados** → «FICHA DE JOGADOR» no terminal: nome, deck, seed, campanha, títulos verificados; avatar = silhueta pixelizada em fósforo.
- Sem foto oficial do campeão: usar a silhueta e dizer isso ao fundador.
- O @ oficial do jogador vai no comentário fixado só se confirmado num perfil verificável; senão, omite-se.
- Imagens de transmissão continuam proibidas (6.2).

## 7. Estrutura do Reel (25–35 s) · abertura padrão desde 16/11/2026

> **Substituída para episódios novos a 08/12/2026** (18–25 s, quadro 0 = TUBO + veredito, loop sem fecho): §0 e `PROMPT_MESTRE_MONTAGEM.md`. Fica como referência dos episódios até ao MC-EP12 e do motor atual.

**Regra fixa (fundador, 16/11/2026, depois do MC-EP08: 7 s de tempo médio em 59 s; os episódios do TUBO que funcionaram abriam com cartas):**
1. **Quadro 0 = abertura modelo do MC-ESP01** (vídeo de referência enviado pelo fundador a 16/11): grelha 2×2 em ecrã inteiro sobre o TUBO escurecido, com cartas reais ligadas ao pagamento e, quando o episódio fala de um jogador, **a foto dele como um dos quatro quadros** (com autorização registada). Cabeçalho em mono («CAMPEÃO DO MUNDO · MAGIC», «MESA DE 4 · COMMANDER») e linha de fonte por baixo; um selo em cada quadro (vida, cópias, país). Destaque = contorno verde a brilhar + o resto escurece + caixa com o número grande («25% · 1 em 4», «1,6% · 2 em 128»). Depois os quadros sobem para uma fila por cima do TUBO, o ecrã dele mostra o número ou a carta e o vídeo mergulha nele. Nunca o TUBO sozinho, nunca só texto. Código de referência: desde 19/11/2026 `oraculo/motor/mc_render.py` (§7.4; antes, `hook()` em `oraculo/esp01/esp01_render.py` e `oraculo/episodios/ep08b_render.py`).
2. **O pagamento mais forte entra nos primeiros 3 s** (o campeão, o número, a carta). O vídeo abre **dentro do tubo** e o TUBO aparece depois, ao sair.
3. **Nada no gancho depende de um episódio anterior.** Previsões, placar e `ARQUIVO` vêm depois da revelação, nunca antes.
4. A revelação principal nunca passa dos 10 s.
5. Controlo: a ficha guarda a linha «Quadro 0: <cartas mostradas>». Se o quadro 0 não tiver carta, o vídeo não sai.
6. **Quando o episódio fala de um deck, a lista do deck entra na edição** (dentro do tubo, logo depois do mergulho), com a carta citada destacada a verde e em insert.

| Tempo | Bloco | Onde | Expressão |
|---|---|---|---|
| 0–3 s | Gancho visual: cartas + revelação (número, campeão, carta) | Dentro | HUD `● BINDER` |
| 3–12 s | Prova: lista, gráfico, carta com a linha destacada | Dentro | — |
| 12–20 s | Sai do tubo: leitura do TUBO, placar ou contexto | Fora | Confiante ou Erro de sistema |
| 20–25 s | Pergunta competitiva + frase de fecho | Fora | Analítico |
| fim | `comum/outro/outro_binder_916.mp4` | — | — |

- Easter egg (máx. 1) escondido na chuva de código; registar em `comum/easter_eggs.md`.

## 7.1 Trilha: jazz de precisão

Tema oficial: `musica/tubo_tema.mp3` (40,6 s). Composição própria do Ibisson ("Paper Thin Alibi"); original completo em `musica/tubo_tema_original.mp3` (62 s).
- Conceito: big band tensa à la Whiplash — o TUBO é o maestro implacável; qualquer desvio é erro humano. Tom menor (Fá menor).
- Edição (`editar_tema.py`): dois cortes nas batidas mais parecidas (12,6→26,7 s e 49,1→54,3 s do original), EQ a puxar bombo e caixa (+3,5 dB 70 Hz, +2,5 dB 3,5 kHz, −2 dB 800 Hz), −16 LUFS.
- Mapa no vídeo:
  - 0–6 s: abertura quase em silêncio com batidas soltas → gancho.
  - ~12,6 s: banda entra cheia → mergulho no tubo / análise.
  - **29,0–30,2 s: corte seco (silêncio) → revelação.** Assinatura sonora da série: o silêncio anuncia a jogada.
  - 30,2 s: banda volta → pergunta e frase de fecho; termina em 40,6 s e passa ao outro.
- Montagem: baixar a trilha **~20 dB** enquanto o TUBO fala (ducking; `ducking_db: 20` no `episodio.json`) e subir nas pausas. Era ~12 dB até 28/11/2026; mudou para o Instagram conseguir traduzir a voz (o MC-EP10 não foi traduzido: «música de fundo muito alta»; `nucleo/DECISOES.md` 28/11). Alinhar o corte seco à revelação: o silêncio segue a revelação, não um segundo fixo (no EP01 ficou entre 23,0 e 24,9 s). Desde 14/11/2026: corte seco curto (~0,6 s) e com movimento (aproximação lenta), nunca pausa morta; quando o TUBO erra, «Erro de sistema» com som de glitch (`nucleo/DECISOES.md`, 14/11 02:22).

## 7.2 Identidade extra (aprovada 27/10/2026)

**Personagem**
1. **Som de arranque:** "tum" de desmagnetização de CRT ao ligar + chiado curto de modem no mergulho para dentro do tubo. A série reconhece-se em 1 s pelo som.
2. **Contador de erros humanos:** número no canto do terminal (`ERROS HUMANOS: 007`) que sobe a cada episódio com jogada imprevisível. Contagem real de episódios, nunca inventada.
3. **Limite do humor:** a arrogância visa decisões e probabilidades, nunca jogadores reais pelo nome em tom de deboche.

**Episódios**
4. **Previsões registadas:** antes de um torneio grande, o TUBO faz uma previsão marcada como opinião. Depois do evento, volta a ela e mostra acerto ou erro (erro = "Erro de sistema"). Registar cada previsão em `previsoes/registo.yaml` antes da voz (decisões de 09/11 e 10/11; `CICLO_SEMANAL.md` §0). Previsões de pré-release (coleção nova, Sealed/Limited) seguem `PROTOCOLO_PRE_RELEASE.md`.
5. **"O TUBO julga o teu deck":** seguidores deixam a lista nos comentários; uma é analisada por semana. Pedir autorização ao autor e citar o @.
6. **Crossovers:** TUBO vs Conde ("carta feia, mas presença real no meta", com número verificado) ou o TUBO a aparecer na TV do sofá de Mana & Burn. Um universo BINDER partilhado.

**Produção e conversão**
7. **Legendas:** desde 19/11/2026, legenda da narração no topo em Inter Black (números a verde), frase a frase, sincronizada com a voz (§7.4); a mono verde fica para o terminal e os rótulos. A maioria vê sem som.
8. **Ponte honesta para o app:** o "scan" da carta a entrar no tubo ecoa o scanner real do outro. Nunca mostrar ou inventar outras funcionalidades.
9. **Carrossel derivado:** cada "Relatório do Meta" também sai como carrossel com os mesmos dados e fontes.

## 7.3 Capa (modelo fixo desde 14/11/2026)

Todas as capas do Meta em Curto seguem este modelo (fundador, 14/11/2026 02:43; referência: capa v3 do ESP02, `oraculo/esp02/esp02_render.py <kit> capa`). Um ponto focal por capa, pensado para a grelha do perfil.

- **Formato:** 1080×1920; tudo o que importa dentro do recorte 3:4 da grelha (y 240–1680). Gerar também a pré-visualização do recorte (`*_CAPA_grelha.png`) e conferi-la em tamanho pequeno.
- **Ordem de leitura, de cima para baixo:**
  1. **Frase** numa linha (Inter Bold, branca, ~110 px): a tese em 2–4 palavras («QUEM COMEÇA VENCE»).
  2. **Foco:** um número ou palavra gigante (~400 px, verde fósforo com brilho): o dado do episódio («66%»). Nada lhe toca.
  3. **TUBO a reagir** à tese, na expressão do episódio (Erro de sistema quando ele erra, Confiante quando acerta), com bordas esbatidas. Um único elemento de apoio ao lado dele, quando houver (ex.: a previsão errada, riscada a vermelho).
  4. **Faixa fixa da série** em baixo (y 1572–1662): «META EM CURTO · EP. NN» (ou «ESP. NN») a verde à esquerda; à direita, a collab («× PRECONAUTA») a âmbar ou nada.
- **Fundo:** as cartas reais do episódio, desfocadas e escurecidas (dizem «Magic» sem competir com o texto).
- **Fora da capa:** números de apoio, fontes, perguntas e créditos (vão para a legenda e o comentário fixado). Máximo de 3 blocos de texto (frase, foco, faixa) e 1 elemento de apoio.
- Capas já publicadas não se refazem.
- **Variante «comunidade»** (fundador, 14/11/2026 10:44; referência: `ESP02_CAPA_COMUNIDADE.png`, `esp02_render.py <kit> capa_comunidade`): quando o episódio nasce de comentários de contas relevantes (criadores, lojas, ligas), o foco passa a ser os **prints reais** desses comentários, empilhados como cartas (máx. 3, de quem tiver mais peso para quem tiver menos), com as fotos e os @ visíveis. Frase em duas linhas por cima (branco + verde), um selo de apoio por cima da linha de ações do último print (sem tapar texto de ninguém) e a faixa fixa da série. Serve de prova social na grelha e valoriza os parceiros da collab.

## 7.3.1 Sistema de capas v3: marca Magic e identificação de quem o episódio trata (desde 03/12/2026)

Pedido do fundador de 03/12/2026 (`nucleo/DECISOES.md`). Mantém o modelo §7.3 (frase, foco, unidade e faixa nos mesmos sítios) e muda só a zona de baixo. Motor: `mc_render.py ... capa` com `"capa_sistema": 3` no `episodio.json`; sem a chave sai a capa v2, por isso as capas antigas não mudam.

**Ordem de leitura:** 1) frase + foco (o gancho do episódio); 2) marca Magic: The Gathering; 3) equipa, loja, organização ou criador, quando o episódio trata dele; 4) TUBO, faixa e fundo. A capa vende o episódio, não a marca de ninguém.

**Posições fixas (1080×1920, tudo dentro do recorte da grelha y 240–1680):**
- TUBO à esquerda (x −10, y 1010), mesmo recorte e expressão da v2.
- Coluna da direita (x 640–1030), com uma sombra suave por trás para ler sobre a arte e a chuva:
  1. **Logótipo Magic: The Gathering**, sempre no mesmo sítio: caixa de 380×118 px com centro em (845, 1105). Ficheiro original do fundador (`comum/marcas/magic_logo_oficial.png`; enquanto não existir, `magic_logo_recortado.png`), só redimensionado com a proporção intacta. Sem recolorir, rodar, recortar, contornar, brilho nem sombra na própria marca. Nunca maior do que a frase nem a tocar no foco.
  2. **Quem o episódio trata** (chave `capa_parceiro`): imagem oficial ou autorizada em círculo de 230 px (centro 845, 1310) com anel fino na cor da marca, nome em Inter Black (y 1462) e @ do perfil na cor da marca (y 1518). Dois criadores: dois círculos de 170 px lado a lado, nome e @ por baixo de cada um. Máximo de 2.
- Faixa fixa «META EM CURTO · EP. NN» igual. O «× NOME» à direita só aparece com `"parceria_confirmada": true` (collab aceite e registada em `oraculo/autorizacoes/`).

**Aplicação por tipo de episódio:**

| Episódio | `capa_magic` | `capa_parceiro` | Resultado |
|---|---|---|---|
| Magic, sem ninguém em destaque | `true` (defeito) | — | Proposta A: TUBO + Magic |
| Sobre uma equipa ou organização | `true` | equipa (logo do perfil) | Proposta B: TUBO + Magic + equipa |
| Sobre uma loja | `true` | loja (logo ou foto da fachada autorizada) | Proposta B |
| Colaboração entre criadores | `true` | lista com 2 criadores (fotos de perfil) | Proposta B com dois círculos |
| Outro universo ou assunto (ex.: só Star Trek sem cartas de Magic) | `false` | — | Composição v2 (TUBO ao centro), sem marca Magic, para não criar associação falsa |

**Exceções e limites:**
- Identificar não é anunciar parceria: nunca «parceiro oficial», «patrocínio» nem «×» sem collab confirmada. Uma menção de passagem (ex.: cartão de 4 s) não chega para pôr alguém na capa: só quem é parte relevante da história.
- Imagem de terceiros só oficial ou enviada/autorizada (origem em `terceiros/LEIA-ME.md` do episódio); não usar imagens genéricas quando há material oficial; não tapar nada importante da imagem nem do logo.
- Máximo de marcas na capa: Magic + 2 identificações. A variante «comunidade» (§7.3) continua válida para episódios feitos de comentários.
- Conferir sempre `CAPA_grelha_mini.png`: o nome de quem o episódio trata tem de se ler e a imagem reconhecer-se no tamanho da grelha.
- Capas publicadas ou aprovadas não se refazem com a v3 sem autorização do fundador.
- Política de conteúdo de fãs da Wizards: o uso do logótipo Magic assenta na autorização declarada pelo fundador (16/11 e 23/11/2026); a legenda mantém a nota «Conteúdo de fã não oficial. © Wizards of the Coast».

## 7.4 Edição padrão (desde 19/11/2026)

Padrão aprovado pelo fundador no MC-ESP03 (v4, com vídeo de referência; `nucleo/DECISOES.md` 19/11/2026 23:13). Motor: `oraculo/motor/mc_render.py`; voz: `oraculo/motor/mc_voz.py`; guia e modelo: `oraculo/motor/LEIA-ME.md`, `episodio_modelo.json`.

1. **Ordem de abertura:** cartas no quadro 0 (com a prova real e a pergunta) → o TUBO aparece **a falar** (LED a pulsar com a voz) → a carta citada a seguir **voa para o ecrã do TUBO** e o vídeo mergulha → a carta sai grande do ecrã. Sempre que o vídeo volta do TUBO aos dados, mergulha no ecrã; sempre que entra no TUBO, sai do ecrã (zoom-out).
2. **Voz desde o 0 s, e a primeira fala diz a fonte** («No portal X, do Y:»). Sem segundos mudos no início.
3. **Hierarquia de cada plano de dados:** legenda da narração grande no topo (Inter Black, números a verde, caixa escura) · carta grande e inteira ao centro · número em caixa logo por baixo (entra depois da troca de carta) · selo de fonte em baixo. A legenda acompanha cada frase da voz (tempos de `mc_voz.py`).
4. **Troca de carta em rotação 3D** (eixo Y, ~0,3 s); a caixa do número nunca aparece com a carta errada.
5. **Prova real quando a voz cita o número:** a captura da página da fonte entra por baixo da carta (que encolhe), com rótulo «PRINT · <página> · <data>».
6. **Fundo das cenas de dados = chuva de código verde estilo Matrix**, visível (cabeça clara, cauda a desvanecer); painéis com números leem-se sobre fundo escuro translúcido.
7. **Grandezas separadas:** popularidade, desempenho e diferença em planos próprios, cada um com unidade e denominador; a conclusão estatística aparece ao lado da margem de erro que a sustenta.
8. **TUBO só onde tem função:** leitura (meio) e fecho; expressão pelo veredito (Confiante = evidência firme; Desconfiado = dentro da margem; Erro de sistema = o modelo falhou).
9. **Som:** trilha oficial com ducking sob a voz, corte seco na revelação, e **a trilha continua por baixo do fecho do scanner** até ao fim (o fecho não tem áudio). **Vídeos com mais de ~40 s** (o `tubo_tema.mp3` tem 40,6 s): a trilha sai do tema original completo (`musica/tubo_tema_original.mp3`, 62 s) editada a compasso (3,43 s, a partir de 0,11 s) e com o final natural no fim do fecho: chave `trilha` no `episodio.json` (segmentos + `fim_natural`; o motor acerta o andamento até ±6 %, sem mudar o tom). A música nunca acaba antes do vídeo (fundador, 30/11/2026, MC-EP11). Loudness acertado a −14 LUFS no ficheiro final.
10. **Duração** 25–35 s sem o fecho; **até 45 s quando o episódio mostra listas de deck** (`nucleo/DECISOES.md`, 29/11/2026); se a voz não couber, encurta-se o texto antes de gravar, não se gravam frases soltas depois.
11. **Capa:** §7.3 com o fundo feito da **arte** das cartas (sem o texto de regras), chuva de código por cima, frase em duas cores e a unidade por baixo do número (`mc_render.py ... capa`).

## 8. Pilares

1. A Jogada que Não Viste.
2. Manual de Sobrevivência ao Meta.
3. O Meta Não Mente.
4. Erro de Sistema.

## 9. Rigor

- Confirmar torneio, formato, data, jogadores, decks e estado da partida.
- Distinguir facto de interpretação.
- Nunca inventar win rates, partidas, jogadas ou citações.
- Nada de conclusões universais a partir de uma única partida.

## 10. Entrega

- Legenda limpa terminando com "baixe o BINDER Vision".
- Comentário fixado: pergunta fácil + complemento (fonte/VOD/detalhe técnico) + "Tem um detalhe escondido. Diga o segundo."
- Conferir enquadramento 9:16 sem corte lateral antes de entregar.
- Commit: roteiro, legenda e histórico. Nunca vídeos renderizados.

## 11. Elementos fixados no EP01 (29/10/2026)

Usados no EP01 e mantidos como identidade da série:
- **Medidor "GRAU DE CERTEZA"** (5 segmentos) fora do tubo, sempre que a amostra é pequena ou a conclusão é incerta. É a forma visual de separar dado de opinião.
- **Pergunta com 3 opções em chips** (ex.: matchup · chaveamento · pilotagem), respondida com uma letra no comentário fixado.
- **Cartão de assinatura** antes do fecho: "META EM CURTO · com TUBO · BINDER Originals".
- **Rodapé do terminal:** `● BINDER` à esquerda e `META EM CURTO · EPnn` à direita; linha de fontes por cima.
- **Fecho:** quadros reais de `comum/outro/scan/` + logótipo, entrada com transição de 0,4 s.

Ficha completa e controlo de qualidade: `episodios/ep01_ac13_ficha.md`.

## 11.1 Estreado no EP02 (29/10/2026)

- **Erro de sistema**: olhos duplicados (separação verde/vermelho), fatias deslocadas no ecrã, tremor, LED vermelho a piscar e caixa «MODELO TUBO» com o erro a vermelho. Usado quando o modelo do TUBO falha (ex.: «vencedor provável = mesa maior → Ott»).
- **Fichas de jogador** e **impressão da lista** (6.4).
- **Leitura da Final** (Modo B): quando não há VOD analisável, explica a final só com o relato do organizador + texto Oracle, sem reconstruir jogadas. Fica entre o 6.2 e o 6.3.
- Linha de fontes com corpo 34 (≥ 24 px de altura de letra), acima das legendas; mix a −14,0 LUFS.

Ficha: `episodios/ep02_hartford_ficha.md`.

## 12. Pendente

1. Primeiro episódio «A Jogada que Não Viste» com jogada real verificada no VOD. EP01 e EP02 caíram por VODs de 8–11 h sem legendas. Pedir à cobertura (ou ao Ibisson) o minuto da final, ou escolher eventos com VOD da final em vídeo próprio.
2. Contador `ERROS HUMANOS` ainda não estreado.
3. Fecho `comum/outro/outro_binder_916.mp4` continua fora do repositório (fecho reconstruído com os quadros do scanner).
4. Melee.gg inacessível nas sessões de produção: resultados jogo a jogo e listas só pela SCG/magic.gg.
