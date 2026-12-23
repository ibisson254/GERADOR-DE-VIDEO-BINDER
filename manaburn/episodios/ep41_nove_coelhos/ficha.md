# Ficha · Mana & Burn · EP41 · «Nove coelhos matam a mesa inteira» (MB-EP41 · Sofá)

## Identificação
- ID editorial: MB-EP41
- Formato: Mana & Burn · Sofá, molde «Impossível», com as exceções de `nucleo/DECISOES.md` 23/12/2026.
- Estado no registo: PUBLICADO pela regra de 28/11 (vozes autorizadas no pedido, 23/12/2026); por publicar no Instagram, só depois da aprovação da versão exata.
- Pedido: pacote fechado do fundador (23/12/2026 00:48 UTC), com roteiro, direção, critérios e hipóteses.
- Aprovação final: pendente.

## Classificação
- Classe: jogada. Complexidade: média. Estratégia: guardar para montar depois.
- Público: quem joga Commander e gosta de contas absurdas com cartas comuns.
- Tese: uma criatura comum de duas manas, repetida nove vezes, chega para 45 de dano em cada oponente.

## Originalidade
- Objeto: Hare Apparent. `memoria.py pauta` (23/12/2026) → PAUTA LIVRE.
- Relações: MB-EP13 (modelo de gancho com número absurdo) e MB-EP18 (infinito). **Diferença do MB-EP18:** aqui não há combo infinito; é uma conta finita, com número certo (45), que falha por um coelho.

## Rubrica de seleção (SHOWRUNNER §4.2)
- Pauta e roteiro do fundador (`nucleo/SHOWRUNNER.md` §4.3); não se refaz a ideação.

## Gancho visual (7 campos)
1. Quadro 0: carta Hare Apparent inteira sob «9 COELHOS. MESA MORTA?».
2. Objeto: a carta oficial, com o coelho e a família atrás.
3. Ação: a carta flutua e voa para a TV.
4. Som: música de abertura e grito do Burn.
5. Até 3 s: «Nove coelhos matam a mesa inteira!» (dito e escrito até aos 2,4 s).
6. Promessa: explicar como nove coelhos matam a mesa. O método não aparece no gancho.
7. Pagamento: a tabela chega a 45 aos ~22 s.

## Roteiro (12 falas, Burn começa; `episode.json`)
| N.º | Quem | Fala | Ecrã | Conde |
|---|---|---|---|---|
| 1 | Burn | Nove coelhos matam a mesa inteira! | carta + caixa do gancho | neutro |
| 2 | Mana | Cada um custa duas manas. | TV: carta, depois o custo | neutro |
| 3 | Burn | Nove iguais? Commander é uma de cada! | rosto do Burn | desconfiado |
| 4 | Mana | Lê a carta. Quantos quiser. E cada coelho traz uma ficha por coelho igual que já tá na mesa. | prova, duas linhas acesas | neutro |
| 5 | Burn | Grande coisa. Um monte de 1/1. | TV: 1, 2, 3 coelhos com fichas | neutro |
| 6 | Mana | Impact Tremors. Cada criatura que entra, um de dano. Em cada oponente. | prova | neutro |
| 7 | Burn | Nove coelhos, nove de dano. Acabou? | TV: «9?» | desconfiado |
| 8 | Mana | O nono chega com oito fichas. Soma tudo: quarenta e cinco. | tabela da conta | admirado |
| 9 | Burn | Mentira! De onde sai mana pra isso? | grande plano, tremor | indignado |
| 10 | Mana | Baylen. Vira duas fichas, uma mana. Do quinto em diante, um paga o próximo. | prova | indignado |
| 11 | Burn | Isso devia ser banido! Eu varro a mesa no oitavo! | TV: 36 | indignado |
| 12 | Mana | Aí sobram quatro de vida. Faltou um coelho. | TV: VIDA 4 → volta ao início | neutro |

### Alterações ao roteiro de origem
Nenhuma palavra cortada. Só a grafia para a voz muda (`tts`: Comânder, um barra um, Ímpact Trémors, Bêilen).

## A conta (`conta.py`)
Fichas por coelho 0, 1, 2… 8; total 1, 3, 6, 10, 15, 21, 28, 36, **45**. Depois do oitavo: 40 − 36 = 4 de vida.

### Condições (também no comentário fixado)
- Impact Tremors na mesa antes do primeiro coelho; os coelhos continuam na mesa; ninguém ganhou vida.
- Baylen na mesa antes do Impact Tremors. Se entrar depois soma 1: oito coelhos dão 37, ainda não chega.
- «Do quinto em diante, um paga o próximo» exige o Baylen na mesa e outro coelho na mão. O vídeo não diz que tudo acontece num turno.
- Resposta: Torpor Orb trava o coelho e o Impact Tremors.

## Fontes e evidências
Afirmação a afirmação (confirmada, interpretação, piada) em `fontes.md`. Limitação: as regras 903.x foram lidas no mtg.wiki, não no PDF da Wizards (veio truncado).

## Hipóteses e métricas (preencher a 48 h e a 7 dias, orgânico separado do pago)
Hipótese de partida, não fórmula provada: número absurdo + três passos + fim em loop. Referência MB-EP13 (dados do fundador): 46.891 visualizações, 30.000 orgânicas, skip 27,8 %, 630 guardados.

| Hipótese | Alvo | 48 h orgânico | 48 h pago | 7 dias orgânico | 7 dias pago |
|---|---|---|---|---|---|
| H1 · abertura | ≥ 65 % ainda a ver aos 3 s e skip ≤ 35 % | | | | |
| H2 · fim | queda ≤ 10 pontos nos últimos 3 s (MB-EP13 ~23) | | | | |
| H3 · guardados (métrica principal) | ≥ 13 por 1.000 visualizações (MB-EP13 13,4) | | | | |

Sem impulso nas primeiras 24 h.

## Produção
- Vozes: autorizadas no pedido (até 700 créditos). eleven_v4, uma geração por personagem, 427 créditos (Burn 182,5, Mana 244,5). Textos e conferência em `faixas_elevenlabs.txt`.
- Corte: `processar_vozes_cortes.py` (silêncios medidos). Sons da conta e versão A: `montar_ab.py`. Telas da TV: `telas_coelhos.py`. O motor não foi alterado.
- Os tempos da tabela estão em dois sítios e têm de bater: `DEG`, `NONO` e `TOTAL` no `episode.js`, `conta` no `episode.json`.
- Easter egg: relógio da TV «09:45» = nove coelhos, 45 de dano.
- Sem putômetro (não há Salt conferido para a jogada).

## Controlo de qualidade
Medido nos ficheiros finais (`qc.json` = versão A, `qc_fecho.json` = versão B).

| Critério | Alvo | Versão A (publicar) | Versão B (reserva) |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | sim | sim |
| Duração | A 28–35 s | 34,50 s | 39,43 s |
| Loudness / pico | −14 ± 0,5 LUFS / < −1 dBTP | −14,1 / −1,8 | −14,4 / −1,6 |
| Fecho do scanner | A sem, B com | ausente (P0 do QC, esperado: exceção registada) | presente aos 35,57 s |
| 45 no ecrã | ≥ 1 s | 1,17 s | igual |
| `bordas.py` / `check_quadro.py` | OK | OK / trocas do Conde só em cortes | igual |
| Maior intervalo sem mudança grande | ≤ 3 s | ~3,1 s na fala 4 (ficha por coelho); a carta mexe-se nesse tempo | igual |

- Quadros conferidos a olho: 0, 1, 2, 3, 5, 10, 20 s, último quadro e folha de contacto a 1 por segundo.
- Loop: três voltas montadas (103,5 s); o som acaba em silêncio total nos últimos ~0,4 s e recomeça sem salto medido. Conferido por medição, não por escuta.
- Voz: transcrição independente fala a fala (Whisper local). Três palavras por ouvir: «banido», «Impact Tremors», «Faltou».

## Ficheiros finais (não se versionam; pasta `/mnt/project-files/manaburn/ep41/`)
- A, a publicar: `ManaBurn_Ep41_Nove_Coelhos_916.mp4`
- B, reserva: `ManaBurn_Ep41_Nove_Coelhos_fecho_916.mp4`
- Capa: `MB_EP41_CAPA.png` (também nesta pasta, com o recorte 3:4)

## Pendências
- O fundador ouve «banido», «Impact Tremors» e «Faltou», aprova a versão exata e publica.
- Carrossel par: proposta em `pauta_carrossel.md`.

## Handoff
- 23/12/2026 · Claude. Feito: factos, vozes, montagem, duas versões, QC, capa e textos. Falta: aprovação e publicação pelo fundador; leitura a 48 h e 7 dias.
