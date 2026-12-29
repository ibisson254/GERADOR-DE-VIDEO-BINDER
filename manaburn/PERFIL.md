# Perfil operacional · Mana & Burn

Herda `nucleo/CONSTITUICAO_EDITORIAL_BINDER_ORIGINALS.md`. Identidade (personagens, cenário, estética, gíria, TV SAL, vozes, trilha): documento da série no Google Drive "BINDER Marketing · Série Mana & Burn" e skill `binder-mana-burn-episodio` (autoridade). Pipeline técnico: `manaburn/LEIA-ME.md`.

- **Território:** cultura e caos de Magic. Cartas polémicas, Salt Score, hype de sets e spoilers, preço noticiado, eventos sazonais, reação da comunidade, notícias da Wizards.
- **Fora do território:** análise tática de jogada ou de metagame → Meta em Curto. Crítica de ilustração → Conde. Um torneio pode entrar como *acontecimento* (reação, polémica), nunca como análise de decisão.
- **Público e necessidade:** jogador casual e de Commander no Brasil que quer rir da mesa e perceber a carta do momento.

## Classes e estratégia por defeito

| Classe | Estratégia | Prova mínima |
|---|---|---|
| Carta polémica / Salt Score | Verificação rápida | Oracle (texto da carta) + EDHREC com data |
| Notícia / anúncio | Verificação rápida com data | Wizards ou Magic.gg; secundária atribuída |
| Tendência / reação da comunidade | Investigação aprofundada | 2 fontes (ex.: EDHREC/Wargamer/MTG Rocks + Reddit), data da semana; opinião da comunidade atribuída |
| Mercado / preço | Análise de dados | Preço com fonte e data, "estimativa"; nada de dados de preço do Scryfall |
| Sazonal | Verificação rápida | Data do evento na fonte oficial |

## Regras próprias de rigor

- Opinião é do Burn e do Mana; facto tem fonte. O "Lê a carta" do Mana é sempre regra real, conferida no Oracle.
- Putômetro = Salt Score do EDHREC ÷ 4, conta e fonte no ecrã; sem dado real, sai o putômetro.
- Manchetes da TV SAL: piada sobre o meta, sem pessoas reais; facto citado numa manchete tem de ser verdadeiro.
- Tema que muda depressa: dizer o "quando" (data da fonte) na legenda ou no comentário.

## Gancho e fecho

Gancho: opinião quente do Burn com a dor da mesa e um número, sobre a carta ou o objeto já visível na TV SAL desde o quadro 0; os 7 campos vão para a ficha (`nucleo/SHOWRUNNER.md` §4.1). Fecho: pergunta do Burn (a mesma do comentário fixado) → "Comenta aí." do Mana → TV desliga e vira o ponto verde da logo → fecho do scanner.

## Luz e cenário

Luz padrão em todos os episódios novos (decisão de 07/11/2026): sala antiga com luz quente, reflexo frio da TV, primeiro plano mais escuro. Desde 08/11/2026 vem do cenário (`index.html`, sala v3), com a mesa de noite de Commander; `luz.py` só para vídeos de outro motor.

## Formato

Duração livre (constituição §6): a necessária para reter sem perder o ritmo. Referência histórica: 35–53 s nos episódios, 65 s no Giro de domingo. Bate-volta (14 falas no formato base), -14 LUFS.

Formato derivado **Giro de domingo**: três notícias da semana na TV SAL, reação da dupla a cada uma, pergunta "Comenta 1, 2 ou 3" (primeiro publicado a 01/11/2026).

### Os dois formatos da série (fundador, 08/12/2026 00:12–00:28; `nucleo/DECISOES.md`)

> **Qual usar (fundador, 14/12/2026 19:54):** «mana burn» → **Sofá** (`padroes/sofa/`); «vitrine» → **Vitrine** (`padroes/vitrine/`, só cartas + narração na VOZ IBISSON desde 29/12/2026, sem Burn nem Mana); Paradoxo só quando pedido pelo nome. Índice: `padroes/README.md`.

Cada episódio diz na ficha, no registo e na faixa da capa qual dos dois formatos usa. A numeração MB-EPNN é a mesma para os dois.

- **Mana & Burn · Sofá** (o formato com personagens, intocado): sala, sofá, TV SAL, quadro do Conde, bate-volta (molde MB-EP11/EP15), «Comenta aí». Inclui o Giro de domingo e os React.
- **Mana & Burn · Paradoxo** (o novo padrão dos Reels; referência MB-EP28 v6, `episodios/ep28_indestrutivel_tomou_5/`):
  1. 18–20 s, 9:16, 30 fps; só cartas em close (sem personagens, TV nem chassi) e as vozes do Burn (Talis) e do Mana (Erik).
  2. Quadro 0: pergunta aberta com o número escondido (ex.: «QUANTOS ENTRAM?», vida «40 −?»), pancada na primeira ação (~0,4 s).
  3. Uma carta grande de cada vez (~76 % da largura), mesma escala entre cartas; destaque do número e da palavra-chave quando são ditos.
  4. Payoff até aos 7 s; o número da resposta grande ≥ 0,7 s; a consequência (vida que cai) dentro do bloco do payoff.
  5. Regra dita uma vez. Um texto principal por vez (caixa cinza, letra branca; sem título em cima + legenda duplicada em baixo); sem painéis amarelos.
  6. Pergunta de mesa no fim com SIM/NÃO do mesmo tamanho, fora da zona da interface do Instagram.
  7. Scanner: a gravação do fecho com a carta do episódio composta na moldura (`episodios/ep28_indestrutivel_tomou_5/scan_comp.py`), a 0,9×, sem nome, preço nem Confirmar; voz «Escaneia as suas cartas no Binder e organiza a coleção.» (nunca dizer que a carta foi escaneada). Depois a parte da logo do fecho padrão (1,5–3,87 s) e **nada depois da logo**.
  8. Sons só nas batidas (bloqueio, conta, queda de vida); −14 LUFS; música ≥ 20 dB abaixo da voz.
  9. Capa: carta da pergunta à frente, a outra atrás, «?» grande, frase da pergunta; faixa «MANA & BURN · EP. NN» + «PARADOXO» à direita (`episodios/ep28_indestrutivel_tomou_5/capa_v5.py`).
  10. Legenda PT-BR com «você»; comentário fixado com a pergunta na 1.ª linha, passo a passo, regra e fontes.

**Paradoxo V3 (desde 09/12/2026, prevalece nos episódios novos):** a dupla volta a reagir em frente à TV SAL inteira; scanner só real e limpo, senão termina na carta e na pergunta; teste de 5 vídeos (MB-EP31–35). Regras e controlos: `paradoxo_v3/PROMPT.md`; motor: `paradoxo_v3/motor.py`.

O formato **Narração** (abaixo, MB-EP27) fica absorvido pelo Paradoxo: não se abre episódio novo como «Narração».

Formato derivado **Narração** (desde 05/12/2026, `nucleo/DECISOES.md` 10:24): sem sala nem TV SAL; cartas reais em tela cheia, legenda palavra a palavra com etiqueta BURN/MANA, o Mana só em voz com «Lê a carta»; fecho «curte e segue o BINDER» em vez de «Comenta aí». Revisto às 15:25: visual igual ao Reel de referência (carta grande sobre a arte desfocada, voo de entrada, zoom com texto a verde, contador com golpes nomeados, leque + «SEGUINDO», sem coração). Referência: `episodios/ep27_uma_fetch_treze/` (`build.py` + `render2.py` + `sfx.py`).

## Capa (modelo fixo desde 14/11/2026)

Todas as capas do Mana & Burn, de episódios novos ou pedidas para episódios antigos, seguem este modelo (fundador, 14/11/2026 02:57; referência: capa do MB-EP11, Numot). Gerador: `manaburn/capas/capa_mb.py`. A capa deixa de ser um quadro tirado do vídeo (`render.py` continua a gerá-lo, mas não é a capa a publicar).

- **Carta principal do episódio** (a da TV) na largura toda, imagem «png» do Scryfall (maior resolução). A arte fica livre em cima; nada tapa a criatura nem o nome da carta. Sem personagens.
- **Frase** (2–5 palavras, branco, Bangers) e **foco** (1 palavra ou número, amarelo #FFD84A, gigante, com brilho), por cima do texto de regras escurecido. A frase repete a ideia do gancho; o foco é a palavra que a pessoa tem de ler na miniatura.
- **Selo vermelho** (opcional, 1 só) com o dado-chave do episódio (ex.: «−2 POR PANCADA»), no canto da arte, sem tapar a criatura.
- **Faixa fixa** em baixo: «MANA & BURN · EP. NN» a amarelo; à direita, o formato ou a collab a branco (ex.: «COMMANDER»).
- Tudo dentro do recorte 3:4 da grelha (y 240–1680); conferir o `*_grelha.png` em tamanho pequeno antes de entregar.
- Crédito da carta da capa na legenda (já é o crédito da carta da TV).
- Episódio sem carta principal (notícia, Giro): usar a carta mais representativa; se não houver, perguntar ao fundador.

Exemplo: `python3 capas/capa_mb.py --scryfall cmd/215 --frase "O dragão que come" --foco "terreno" --selo "−2 por pancada" --ep 11 --tag Commander --saida MB_EP11_CAPA.png`

## Episódio de combo (padrão recorrente desde 26/11/2026)

Decisão do fundador de 26/11/2026 (`nucleo/DECISOES.md`, 21:45). Um dos formatos da série, não o único: notícias, preço, cultura e o Giro continuam. Referências: MB-EP13 (desempenho), MB-EP18 e MB-EP19 (fichas com a hipótese a testar).

- **Fórmula:** carta ou par improvável → interação surpreendente → demonstração passo a passo → condição de vitória → reação do Burn → pergunta final. A estrutura de falas é referência, não guião fixo: gancho absurdo com número (Burn) → «isso funciona?» → Mana lê a 1.ª peça → Burn aponta a aparente impossibilidade → Mana traz a peça seguinte → painéis do loop → vitória na TV → reação → pergunta.
- **Escolha do combo:** 2–3 peças centrais; resultado que se vê (fichas, dano, vida, grimório); pelo menos 3 correções reais do Mana (regras que a mesa erra); diferença clara de mecânica, cores e vitória face aos combos já feitos (MB-EP13 limite de mão + descarte; MB-EP18 fichas + drenagem por entrada; MB-EP19 morte e retorno com undying). O mais famoso do formato não ganha por ser famoso: pesa surpresa, clareza e originalidade (rubrica §2.4).
- **Rigor:** Oracle e rulings (Scryfall), Commander Spellbook/EDHREC com data, Regras Completas quando há regra (ex.: 700.4, 903.7). Distinguir loop infinito de vitória automática; dizer se o loop é opcional («you may»); dizer como a mesa o interrompe (pilha, exílio, cemitério fechado). Nunca «impossível de parar». Sem lista de 100 cartas, preços ou orçamento sem fonte; números de mesa marcados «EXEMPLO».
- **Visual:** abertura de carta com a linha do motor do combo e um selo com o número; painéis do loop com contador real (marcadores, fichas, vida) na ordem exata da fala; a vitória na TV SAL (vida 40 → 0); medidor só com dado real (Salt ÷ 4 ou, sem Salt, o bracket mínimo do combo com fonte).
- **Pergunta final:** A/B de ação («mata o lagarto / mata o cavaleiro») ou de conta («primeira volta: 1 ou 2?»), sem repetir o tipo do episódio anterior de combo; resposta e passo a passo no comentário fixado.
- **Métrica:** respostas, guardados e partilhas às 48 h e aos 7 dias contra o MB-EP13, com idade e impulso equivalentes (`comum/insights/LEIA-ME.md`).

## Abertura de carta (padrão desde 21/11/2026)

Decisão do fundador de 21/11/2026, 02:51 (`nucleo/DECISOES.md`); é a versão do Mana & Burn da **abertura de objeto** de todas as frentes (`nucleo/SHOWRUNNER.md` §4.1.1, 16:31). O vídeo abre com a carta de que se fala **em tela cheia**, antes da sala, com `EP.abertura` no `episode.js` e `"abertura": {"ate": …}` no `episode.json` (o mesmo valor).
- **Quadro 0:** carta inteira (PNG do Scryfall), a linha de regra do gancho destacada (`hl`, mesmas frações do `EP.canais[].hl`) e um selo com o número do gancho sobre a arte, nunca sobre o texto nem a criatura. Legível sem som, em miniatura.
- **Impacto:** 0–0,18 s escala 1,06→1 com tremor; pancada + pop no áudio.
- **Tempo:** só o necessário. Sai quando o Burn acaba de dizer a palavra-chave ou o número do gancho (`ate` = fração da 1.ª fala; medir no texto: fim da frase com o número). Mínimo ~1 s, máximo 2,5 s. Se a 1.ª fala não diz o número cedo, reescreve-se a fala, não se estica a abertura.
- **Saída:** 0,32 s a voar para dentro da TV SAL (som de troca de canal); a tela da TV continua o assunto. A troca a meio da 1.ª tela (`meio.at`) fica depois da aterragem.
- Não conta como easter egg nem substitui a carta na TV: a TV SAL continua a mostrar a prova de cada fala.

## Carta grande com aura (padrão do Sofá desde 23/12/2026)

Decisão do fundador de 23/12/2026, 09:53 UTC (`nucleo/DECISOES.md`), a partir do MB-EP40. Prevalece sobre as medidas das duas secções seguintes; as outras regras delas mantêm-se.
- **Uma carta por assunto:** `EP.prova` com `semFlip: true, w: 680, top: 444, infoTop: 306, legendaTop: 1430, fundoTop: 0, fundoOp: 0.92` e `aura: {dir: 'cards/aura/', n: 90, fps: 15}`; em cada segmento, `aura: 'nome'` nas cores da carta (`kit/vitrine/aura_quadros.py`). A carta flutua sempre.
- **Texto:** caixa cinza acima da carta. Nome ou frase grande; quando faz falta, uma etiqueta pequena por cima («2ª REGRA», «ANTES», «HOJE»). Contas e carimbos ficam nessa faixa. Nada por cima da carta.
- **Duas cartas ao mesmo tempo** só quando a comparação é o assunto: 500 px cada, com a mesma aura e a mesma flutuação.
- **Digitalização:** a de maior resolução do Scryfall. Se a portuguesa ficar desfocada a 680 px, a inglesa, com o nome em português na caixa.
- **Fica igual:** abertura e reações na sala, TV SAL com a carta real, quadro do Conde.
- **Referências:** `episodios/ep40_seu_amigo_comandante/episode.js` (uma carta por fala, só o nome) e `episodios/ep43_tres_regras_morreram/episode.js` (títulos, contas, carimbos e duas cartas).

## Informação escrita (padrão desde 05/12/2026)

Decisão do fundador de 05/12/2026 (`nucleo/DECISOES.md`), referência: Reel do @gavinverhey. Toda informação escrita vai numa **caixa cinza translúcida, texto branco em negrito, centrado**, acima da **carta real grande** (`EP.prova`: `w: 580, top: 548, infoTop: 336, infoSize: 44`; texto no campo `info` de cada segmento, até 3 linhas). Proibido: painéis com borda amarela, títulos em Bangers sobre fundo azul, retângulos amarelos de destaque, faixas amarelas e selos sobre a carta. Na TV SAL, só a carta real (a meio de falas longas, a arte da mesma carta). Referência: `episodios/ep26_um_vira_cinco/episode.js`.

## Plano de prova e flip entre cartas (padrão desde 22/11/2026)

Decisão do fundador de 22/11/2026, 01:03 (`nucleo/DECISOES.md`), a partir do MB-EP16 v2. Substitui, nos episódios novos, a prova nos planos `tvtext` e os inserts ao lado da cabeça do Burn.
- **Hierarquia:** 1) carta em destaque quando a fala é sobre a carta ou a regra; 2) personagem quando reage, brinca ou discute; 3) texto de apoio numa faixa por baixo da carta, nunca por cima. Não mostrar tudo ao mesmo tempo.
- **Plano de prova (`EP.prova`):** carta inteira (nome, arte, texto e rodapé) a ~620 px de largura sobre a sala escurecida; primeiro inteira, depois aproximação ao texto (`zoom`) quando é preciso ler a regra. Destaque num bloco por frase (caixas sobrepostas cortam o texto). Oracle nunca redesenhado.
- **Flip:** só quando a fala passa para outra carta (mesma posição e escala, 0,32 s). Mesma carta = muda o destaque ou a aproximação. Painéis que não são carta (mesa, ruling, diagrama) entram com corte seco. Nunca como decoração.
- **Reação:** grandes planos do Burn com o rosto livre; nada de cartas, selos ou textos sobre cabeças ou rostos. A TV SAL continua a abrir e fechar o episódio (abertura de carta → TV; pergunta A/B na TV).
- **Painéis e tipografia:** no máximo 3 níveis (principal em Bangers, explicação em Geist, fonte/crédito); amarelo #FFD84A principal, vermelho alerta, verde positivo; sem fontes novas. Exemplos marcados «EXEMPLO» (p. ex. «mesa de 4»). Sem probabilidades nem estatísticas sem fonte.
- **Legenda:** `EP.legenda_paginas` (≈58): páginas de até 2 linhas, sem tapar carta nem rosto.
- **Ritmo:** renovação visual ≤ 3 s (aproximação, painel ou troca a meio contam). Referência: `episodios/ep16_alexander/v2/`.

## Quadro do Conde (padrão desde 21/11/2026)

Decisão do fundador de 21/11/2026 (`nucleo/DECISOES.md`), a partir do MB-EP13. Em todos os episódios novos, o retrato do Conde de Manaforte fica na parede da sala, no lugar do quadro torto, e reage à conversa: `EP.quadroDir: 'kit/v3/conde/'` e `EP.quadro` com uma expressão por fala (`neutro`, `desconfiado`, `indignado`, `admirado`; o `medalhao` não é expressão). A expressão só muda no início de cada plano, nunca com o quadro à vista. Mapa pela emoção da fala do plano: dúvida → desconfiado; exagero ou desdém → indignado; revelação → admirado; abertura e fecho → neutro. Não conta como easter egg.

## Feedback visual em cada fala (padrão desde 15/11/2026)

Decisão do fundador de 15/11/2026 (`nucleo/DECISOES.md`). O seguidor tem de perceber de que se fala só a olhar para o ecrã.

- **Uma imagem real por fala.** Cada fala de prova tem a imagem do que está a ser dito no plano de prova (desde 22/11, secção acima) ou na TV SAL; as falas de reação curtas (≤ 3 s) ficam com o rosto do Burn, sem insert sobre a cabeça. Produto → foto oficial com crédito; carta → PNG do Scryfall; episódio da casa → capa ou quadro real; comunidade → print real do comentário; número → o número gigante na tela, com a fonte.
- **Leitura de regra = carta com a linha destacada** (`tvtext`), sempre.
- **Quadro 0 com Magic:** abertura de carta em tela cheia (secção «Abertura de carta»); depois, a primeira tela da TV tem a carta ou o objeto de Magic.
- **Ritmo:** troca de imagem a cada ≤ 3 s; fala longa sem troca leva insert ou destaque a meio.
- **Sem imagem real, não há fala sobre isso.** Se a sessão não consegue a imagem, pede-se ao fundador antes do render final; a prévia sai com a moldura «FOTO EM FALTA» e não se publica.
- Ferramenta de referência: `manaburn/giro/2026-11-15/telas_visuais.py` (gerador de telas com foto, carta, carimbo, número gigante e miniaturas numeradas).

## Base do episódio: o que o MB-EP11 (Numot) ensinou

O MB-EP11 é o post mais visto do canal (7.138 views, 71 guardados, 73 seguidores; `comum/insights/semanas/2026-11-13.md`, branch `insights/2026-11-13-numot`). Repetir:

1. Gancho com a dor real da mesa e um número, numa frase do Burn.
2. Burn exagera → Mana corrige com o Oracle (mínimo 2 leituras no Giro, 3 no episódio base); cada correção ensina uma regra que vale guardar.
3. A carta aparece com a linha que prova a correção destacada; cartas citadas entram em insert no momento em que são ditas.
4. Reação do Burn em grande plano com tremor.
5. Pergunta de escolha no fim, igual à primeira linha do comentário fixado.
6. Par de publicação: carrossel do app no dia seguinte, com pedido de instalação (o carrossel de 12/11 teve 43 toques no link).

**Auditoria de 19/11/2026 (o que os números permitem e não permitem dizer):**
- Facto observado (snapshot de 13/11): das 7.138 visualizações, 4.050 vieram do anúncio (≈57 %), mas só 17 dos 73 seguidores; no anúncio, 2.000 reproduções de 3 s em 4.050 (metade do público frio saiu antes dos 3 s). O snapshot de 14/11 marca o mesmo post como impulso `A CONFIRMAR` e devia dizer `SIM` (confirmado a 13/11).
- Facto observado: os dois snapshots e o pacote do episódio (`manaburn/episodios/ep10_numot/`) estão em branches não integradas (`insights/2026-11-13-numot`, `insights/2026-11-14`, `manaburn/ep10-numot`); a `main` não tem linha MB-EP11 no registo editorial.
- Interpretação: o recorde de views não prova o gancho (é sobretudo alcance pago); o que distingue o EP11 é a parte orgânica (≈36 guardados e ≈56 seguidores) e o tema de leitura de regras.
- Hipótese: o padrão «dor da mesa + número na 1.ª fala + carta na TV» segura nos 3 s o público de Commander, não o público frio. Testar com um episódio sem impulso (`comum/insights/LEIA-ME.md`, «Testes comparáveis»).
- Recomendação: a base continua (decisão de 15/11); não se torna regra nova sem padrão em 2+ semanas. Não importar a grelha nem o terminal do TUBO: o equivalente aqui é a TV SAL e a reação do Burn.

## Método permanente de pauta orientado por desempenho (desde 21/11/2026)

Decisão do fundador de 21/11/2026 (`nucleo/DECISOES.md`). Toda nova pauta do Mana & Burn começa pela análise comparativa dos episódios de melhor desempenho da série; é a camada da série sobre a pesquisa de pauta geral (`nucleo/SHOWRUNNER.md` §2.4).

1. Selecionar pelo menos dois episódios de referência, considerando visualizações, alcance, retenção, partilhas, guardados e comentários disponíveis.
2. Comparar publicações com idade, duração, formato e estado de impulsionamento equivalentes. Não misturar alcance pago e orgânico; o que não se sabe fica `A CONFIRMAR`.
3. Identificar os elementos comuns: objeto, comandante, mecânica, conflito de mesa, surpresa, número, clareza, recompensa e potencial de discussão.
4. Separar facto observado, interpretação, hipótese e recomendação. Visualizações não demonstram causalidade.
5. Transformar os padrões encontrados numa hipótese editorial testável, escrita na ficha do episódio.
6. Pesquisar pelo menos três candidatos diferentes, ou dois ângulos quando o fundador já definiu o tema (§2.4).
7. Escolher pela rubrica de seleção, sem privilegiar automaticamente o candidato mais parecido com um sucesso anterior.
8. Preservar os padrões técnicos aprovados da série: abertura de carta, TV SAL, evidência visual, personagens, vozes e fecho.
9. Depois da publicação, avaliar às 48 h e aos 7 dias e atualizar a aprendizagem com os Insights.

Este método orienta a seleção; não autoriza repetir temas, mecânicas ou episódios já publicados, não altera conteúdos aprovados e não substitui a auditoria de originalidade. Primeira aplicação: MB-EP16 (`manaburn/episodios/ep16_alexander/ficha.md`, secção «Análise comparativa»).

## Entrega ao fundador

No fim de cada conteúdo: a capa como ficheiro e, na mensagem, a **legenda** e o **comentário fixado** em blocos separados, prontos a copiar e colar (sem títulos dentro dos blocos).

## Ponte para o BINDER

Ligada à carta do episódio, entre as funções confirmadas (ex.: escanear e ver o valor de referência). CTA da legenda não repete o do post anterior.

## Métrica principal

Respostas à pergunta do comentário fixado (o histórico de 26/10 mostra comentários quase a zero: testar pergunta A/B ou de número). Secundária: partilhas.

## Critérios de aceitação próprios

- [ ] Gíria: máx. 2 por fala, entendida no Brasil inteiro, sem palavrão; bordões intactos.
- [ ] Carta inteira na TV, também nos zooms; destaques alinhados ao texto.
- [ ] TV SAL sem cortes nos zooms; putômetro com conta e fonte.
- [ ] "Comenta aí" na parada seca da música.
- [ ] Vozes geradas no plano com licença comercial.

## Lacunas conhecidas

- Kit v2 no repositório desde 02/11/2026 (`manaburn/LEIA-ME.md`); a skill ainda aponta para o projeto claude.ai. O motor do Giro de domingo foi feito noutro chat e não está no repositório.
- O fecho com logo próprio da série + fecho do scanner: confirmar no próximo episódio que os dois não se sobrepõem.
