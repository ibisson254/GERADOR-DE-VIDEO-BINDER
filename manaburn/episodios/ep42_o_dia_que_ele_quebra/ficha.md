# Ficha · Mana & Burn · EP42 · «Não compro carta. Até quando?» (MB-EP42 · Sofá; v1: «O dia que ele quebra»)

## Identificação
- ID editorial: MB-EP42
- Formato: Mana & Burn · Sofá, com as exceções de `nucleo/DECISOES.md` 23/12/2026.
- Estado no registo: PUBLICADO pela regra de 28/11 (vozes autorizadas no pedido, 23/12/2026); por publicar no Instagram, só depois da aprovação da versão exata.
- Pedido: pacote fechado do fundador (23/12/2026 01:20 UTC), com roteiro, direção, critérios e hipóteses.
- Publicação sugerida no pedido: segunda, 28/12/2026, 21:15 Lisboa (18:15 Brasília). Limite útil: 31/12.
- Aprovação final: pendente.

## v2 · uma só pauta (fundador, 23/12/2026 09:58, Lisboa) · é esta a versão a publicar
- Pedido: «Corre a parte do náutics e jurei e já reservei o meu e uma pauta só por vídeo corte as partes que não são realmente importantes». Leitura feita: «Corte a parte do Nauctis […]».
- Saíram: a data e o calendário de Nauctis (fala 11), «E você, jurou? / Jurei. E já reservei o meu.» (13 e 14), «Eu já sei o dia que ele quebra» (sem a data, ficava uma promessa por cumprir) e a promessa do deck (5 e 6, as que o pacote dava como dispensáveis).
- Ficaram 9 falas com as mesmas vozes, 0 créditos novos: pergunta, três promessas com três cartas, «É a regra que manda!» e «Marca ele! Quero ver jurar aqui!».
- A última promessa é riscada em «É a regra que manda». A marca fica na TV na última fala.
- Easter egg: relógio da TV «02:00» = as duas da manhã da fala 4 (na v1 era «00:28»).
- As duas falas finais são do Burn: chave opcional `"ordem_livre": true` no `episode.json` (`manaburn/LEIA-ME.md`).
- Tudo o que está abaixo sobre a data, os 28 dias, o calendário e as 14 falas descreve a v1, guardada em `v1_com_data/`.

| Critério | Alvo | v2 A (publicar) | v2 B (reserva) |
|---|---|---|---|
| Duração | curta, só o essencial (pedido) | 21,97 s | 26,67 s |
| Resolução / fps | 1080×1920, 30 | sim | sim |
| Loudness / pico | −14 ± 0,5 LUFS / < −1 dBTP | −14,0 / −1,8 | −14,2 / −2,6 |
| Fecho do scanner | A sem, B com | ausente (P0 esperado: exceção registada) | presente aos 22,80 s |
| `bordas.py` / `check_quadro.py` | OK | OK / trocas do Conde só em cortes | igual |

- Voz no som final (Whisper local, fala a fala): 8 das 9 falas certas. Por ouvir: «Lê a carta» (leu «Plie a carta»; na v1 a mesma gravação saiu certa).
- Loop: três voltas montadas; acaba em silêncio nos últimos ~0,3 s. Conferido por medição, não por escuta.
- `qc.json`, `qc_fecho.json` e a folha de contacto desta pasta são da v2.

## Classificação
- Classe: cultura do jogador. Complexidade: baixa. Estratégia: marcar alguém nos comentários.
- Público: quem namora ou mora com um jogador, e o próprio jogador. Percebe-se sem conhecer o jogo.
- Tese: as quatro promessas de Ano-Novo do namorado que joga Magic caem uma a uma, e a última já tem data: 29/01/2027.

## Originalidade
- Objeto: quatro promessas e uma data. `memoria.py pauta` (23/12/2026) → LIVRE para o tema e as quatro cartas. Com «Nauctis» como objeto acusa o EX-01; aqui Nauctis é só a data. Pauta aprovada pelo fundador no pedido.
- Relações: MB-EP39 e MB-EP40 falam de tipos de pessoa; aqui são promessas, com uma data guardada para o fim e o Burn apanhado.

## Rubrica de seleção (SHOWRUNNER §4.2)
- Pauta e roteiro do fundador (`nucleo/SHOWRUNNER.md` §4.3); não se refaz a ideação.

## Gancho visual (7 campos)
1. Quadro 0: Mana olha para a câmera sob «Ele prometeu não comprar carta em 2027».
2. Objeto: a caixa com a promessa; a Divinação pequena na TV SAL.
3. Ação: aos 0,6 s entra «ATÉ QUANDO?».
4. Som: música de abertura e a pergunta do Mana.
5. Até 3 s: «Seu namorado prometeu não comprar carta em 2027?» (dito e escrito).
6. Promessa: saber o dia em que ele quebra. A data não aparece antes da fala 11, nem na capa nem na legenda.
7. Pagamento: o calendário risca 28 dias e faz um círculo no 29, aos ~29 s.

## Roteiro (14 falas, o Mana abre; `episode.json`)
| N.º | Quem | Fala | Ecrã | Conde |
|---|---|---|---|---|
| 1 | Mana | Seu namorado prometeu não comprar carta em 2027? Eu já sei o dia que ele quebra. | sala + caixa; TV: Divinação, depois «O DIA ?» | neutro |
| 2 | Burn | Ele mudou! Fez até lista! | rosto do Burn | desconfiado |
| 3 | Mana | «Só uma partida e volto pra casa.» Um turno extra. | Distorção Temporal | neutro |
| 4 | Burn | Ele falou isso às dez. São duas da manhã! | braços no ar; promessa riscada | neutro |
| 5 | Mana | «Esse ano, um deck só.» Essa dobra as fichas. Ele dobra os decks. | Temporada da Multiplicação | neutro |
| 6 | Burn | O segundo é reserva! O terceiro é reserva do segundo! | TV: uma, duas, três caixas; promessa riscada | neutro |
| 7 | Mana | «Vou vender o que não uso.» Essa traz de volta pra mão. | Testemunha Eterna | neutro |
| 8 | Burn | Vendeu. Deu saudade. Comprou de volta! | rosto do Burn; promessa riscada | desconfiado |
| 9 | Mana | E não comprar carta? Lê a carta. «Compre dois cards.» | Divinação, aproximação ao texto | neutro |
| 10 | Burn | Tá vendo? É a regra que manda! | Burn aponta para a TV | indignado |
| 11 | Mana | Vinte e nove de janeiro. Pré-lançamento de Nauctis. Ele aguenta vinte e oito dias. | calendário em ecrã cheio; 4.ª promessa riscada | admirado (tapado) |
| 12 | Burn | Marca ele! Quero ver jurar aqui! | aponta para a câmera | neutro |
| 13 | Mana | E você, jurou? | olha para o Burn; 0,42 s de silêncio depois | desconfiado |
| 14 | Burn | Jurei. E já reservei o meu. | grande plano, olhar a fugir; TV: BINDER → volta ao início | desconfiado |

### Alterações ao roteiro de origem
Nenhuma palavra mudou. Só a grafia para a voz: «dois mil e vinte e sete», «Náuctis».
Direção: a TV troca para um calendário com «?» no fim da fala 1, para a imagem não ficar parada mais de 3 s.

## Fontes e evidências
Afirmação a afirmação (confirmada, interpretação, piada) em `fontes.md`.

## Hipóteses e métricas (preencher a 48 h e a 7 dias, orgânico separado do pago)
Referência MB-EP39 (dados do fundador, 23/12): 9.810 visualizações, 7.697 orgânicas em ~3 h, skip 28,3 %. O motivo do resultado é hipótese, não facto.

| Hipótese | Alvo | 48 h orgânico | 48 h pago | 7 dias orgânico | 7 dias pago |
|---|---|---|---|---|---|
| H1 · abertura | skip ≤ 30 % e ≥ 65 % ainda a ver aos 3 s | | | | |
| H2 · comentários (métrica principal, com partilhas) | ≥ 3 comentários de terceiros por 1.000 visualizações; os que marcam alguém contam-se à parte | | | | |
| H3 · fim | queda ≤ 10 pontos nos últimos 3 s | | | | |

Sem impulso nas primeiras 24 h.

## Produção
- Vozes: autorizadas no pedido (até 600 créditos). eleven_v4, uma geração por personagem, 484,5 créditos (Burn 204,5, Mana 280). Textos e conferência em `faixas_elevenlabs.txt`.
- Corte: `processar_vozes_cortes.py` (silêncios medidos; a música sai na fala 13). Riscos, pancada e versão A: `montar_ab.py`. Telas: `telas_promessas.py`.
- Motor: chaves opcionais `data-risca` e `data-some` (`manaburn/LEIA-ME.md`). Regressão: 13 quadros iguais ao motor anterior sem as chaves.
- Os tempos dos riscos e do calendário estão em dois sítios e têm de bater: `episode.js` (`promessa(...)`, `CAL`) e `episode.json` (`riscos`, `calendario`).
- Auras: `kit/vitrine/aura_quadros.py`, azul, verde, verde, azul; sementes 11, 19, 23 e 7; 90 quadros.
- Easter egg: relógio da TV «00:28» = os 28 dias que ele aguenta.
- Sem putômetro (não há Salt no episódio).

## Controlo de qualidade
Medido nos ficheiros finais (`qc.json` = versão A, `qc_fecho.json` = versão B).

| Critério | Alvo | Versão A (publicar) | Versão B (reserva) |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | sim | sim |
| Duração | A 34–40 s | 37,50 s | 42,13 s |
| Loudness / pico | −14 ± 0,5 LUFS / < −1 dBTP | −14,0 / −1,7 | −14,3 / −2,2 |
| Fecho do scanner | A sem, B com | ausente (P0 do QC, esperado: exceção registada) | presente aos 38,27 s |
| «Compre dois cards» em grande | ≥ 1 s | ~1,3 s | igual |
| Data no ecrã | ≥ 1,2 s, nunca antes da fala 11 | ~3,2 s, a partir dos ~28,9 s | igual |
| `bordas.py` / `check_quadro.py` | OK | OK / trocas do Conde só em cortes | igual |

- Quadros conferidos a olho: 0, 1, 2, 3, 5, 10, 20 s, fala 11, ponto do loop e folha de contacto a 1 por segundo.
- Loop: três voltas montadas (112,5 s); o som acaba em silêncio nos últimos ~0,4 s e recomeça sem salto medido. Conferido por medição e quadros, não por escuta.
- Voz: transcrição independente das faixas e do som final (Whisper local). As 14 falas percebem-se; a fala 14 está ao nível das outras. Três palavras por ouvir: «jurou» (leu «Juro» na faixa, certo no final), «Jurei» (certo na faixa, «Furei» no final) e «Nauctis» (certo na faixa, «Naukes» no final).
- Dois ciclos de render. O segundo aproximou o plano final do Burn, encurtou o silêncio antes do fecho da versão B e corrigiu a quebra de «Pré-lançamento» na legenda.

## Ficheiros finais (não se versionam; pasta `/mnt/project-files/manaburn/ep42/`)
- v2 A, a publicar: `v2/ManaBurn_Ep42_Ate_Quando_v2_916.mp4`; v2 B, reserva: `v2/ManaBurn_Ep42_Ate_Quando_v2_fecho_916.mp4`
- v1 A (substituída): `ManaBurn_Ep42_O_Dia_Que_Ele_Quebra_916.mp4`
- v1 B (substituída): `ManaBurn_Ep42_O_Dia_Que_Ele_Quebra_fecho_916.mp4`
- Capa: `MB_EP42_CAPA.png` (também nesta pasta, com o recorte 3:4)

Recomendação A ou B: sem leitura do MB-EP41 (ainda não publicado), fica a A. Se essa leitura mostrar uma queda nos últimos 3 s igual ou maior do que a do MB-EP13 (~23 pontos), publicar a B.

## Pendências
- O fundador aprova a v2 exata e publica. As palavras por ouvir da v1 saíram todas.

## Handoff
- 23/12/2026 · Claude. Feito: factos, vozes, montagem, duas versões, QC, capa e textos. Falta: aprovação e publicação pelo fundador; leitura a 48 h e 7 dias.
