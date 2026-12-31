# Ficha · Meta em Curto · MC-ESP05 · «O TUBO já calculou 2027»

## Identificação
- **ID:** MC-ESP05 (MC-ESP04 está reservado para a Preconauta) · **Estado:** PUBLICADO pela regra de 28/11 (vozes autorizadas); não saiu no Instagram
- **Pedido:** fundador, 31/12/2026 13:49 UTC, «MISSÃO MASTER»: especial de Ano Novo em que o TUBO prevê o Magic competitivo de 2027.
- **Aprovação do fundador:** pauta e voz a 31/12/2026, 14:19 UTC (cartão «Liberar pauta e gerar a voz»; `nucleo/DECISOES.md`). **Falta a aprovação da versão exata.**

## Classificação
- Frente: Meta em Curto (TUBO) · classe: opinião/previsão sobre meta · complexidade média · Reel 9:16 · narração PT-BR.
- Especial único de Ano Novo. A aposta, o placar e o «VOLTO DIA» entram porque o fundador os pediu (DECISOES 23/12).

## Originalidade
- **`memoria.py pauta --objeto "Magic World Championship 33; Pro Tours de 2027"`: BLOQUEADA** por objeto parecido com o **MC-EP10** (PUBLICADO; «Magic World Championship 32»: championship, world). Com o tema «o deck mais jogado não ganha», a ferramenta acrescenta, por palavras comuns (deck, jogado, ganha, não): MB-EP13, MB-EP20, MB-EP26, MB-EP36, MB-VIT04, MC-EP01, MC-EP02, MC-EP07, MC-EP08, MC-EP09, MC-EP11, MC-PAU01, MC-PAU08.
- **Decisão que liberta:** fundador, 31/12/2026 14:19 UTC (`nucleo/DECISOES.md`). A ferramenta não foi contornada: a voz só foi gerada depois da decisão.
- Comparação feita à mão:
  - MC-EP10: a virada do Larsen em 2026. Aqui, uma aposta sobre 2027. Sem repetição.
  - **MC-EP08 / MC-EP08B e MC-PAU08: parentes próximos.** O EP08 já contou que o Mundial 32 foi ganho com um deck de 1,6 % e o PAU08 que o mais jogado não venceu um torneio de loja. O facto do Mundial 32 volta aqui como prova (cerca de 6 s). O novo é o padrão de dois anos e a aposta pública.
  - MC-ST02 (os quatro campeões de 2026): retrospectiva; aqui conta o deck que não ganhou.
- MB-ESP09 (Ano Novo da Mana & Burn) é outra ideia: contagem da carta Midnight Clock. Não foi alterado.

## Pesquisa de pauta
Reação-alvo: «quero que ele erre».

| Candidata | Facto | Interpretação | Risco | Gancho | Orig. | Compr. | Visual | Partilha | Recomp. | TUBO | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **A. O deck mais jogado ganha 0 dos 4 grandes de 2027** | 0 de 4 em 2026; 1 de 4 em 2025 | todos se preparam contra ele | alto: basta um título | 5 | 3 | 5 | 5 | 5 | 5 | 5 | **33** |
| B. Practiced Offense banida no Standard até ao Mundial 33 | na lista de vigilância da Wizards (30/11) | o deck pode crescer | médio | 4 | 2 | 3 | 4 | 3 | 4 | 4 | 24 |
| C. Boros Energy será o Modern mais jogado no Pro Tour de Detroit | 14,7 % nos últimos 30 dias (MTGGoldfish) | o rival perdeu cartas a 30/11 | baixo | 3 | 4 | 3 | 3 | 3 | 3 | 3 | 22 |

- **Vencedora: A.** Percebe-se sem conhecer os decks, dura o ano inteiro e mexe com quem copia listas. Só há duas respostas.
- Reserva: C. A B aproxima-se das apostas de banimento do MC-PAU02 e do MC-PAU03 e também dá bloqueio (MB-EP51).

## Editorial
- Tese: o deck mais popular é o alvo de todos, e por isso não ganha.
- Variável em teste: 0.
- Classes no ecrã: a previsão tem sempre âmbar e o selo **OPINIÃO DO TUBO**; os factos levam «FONTE: MAGIC.GG».

## Gancho visual (preenchido antes do roteiro)
1. **Quadro 0:** as quatro cartas dos decks mais jogados de 2026 acesas, o TUBO confiante, «0 DE 4» e o selo OPINIÃO DO TUBO.
2. **Objeto real:** Nature's Rhythm, Stormchaser's Talent, Guide of Souls e Nurturing Pixie.
3. **Ação no primeiro segundo:** impacto no quadro 0 e o número a pulsar; aos 0,9 s a primeira carta apaga.
4. **Som:** impacto e um tique por carta.
5. **Descoberta até 3 s:** «o deck mais jogado não ganha» (as quatro apagadas aos 2,8 s).
6. **Promessa:** o TUBO sabe como acaba 2027 e tem números.
7. **Pagamento:** «0» em cada torneio a partir dos 3,3 s; prova completa («0 DE 4» de 2026) aos 8,4 s.

Sem scanner: nenhuma gravação do app faz parte da história; o vídeo termina em loop.

| Rubrica (1–5) | Prevista | Medida no final |
|---|---|---|
| Relevância visual | 5 | 5 |
| Impacto inicial | 4 | 4 |
| Clareza | 5 | 5 |
| Curiosidade | 5 | 5 |
| Pagamento | 5 | 5 |
| Identidade | 5 | 5 |

## Roteiro definitivo (texto da voz em `faixa_elevenlabs.txt`)
| Tempo (medido) | Cena | Fala |
|---|---|---|
| 0–3,1 | `ano_gancho` | Já calculei 2027. O deck mais jogado… |
| 3,1–5,4 | `ano_torneios` | …não ganha nenhum Pro Tour. Nem o Mundial. |
| 5,4–10,0 | `ano_quadro` | Em 2026: quatro grandes torneios. Títulos do mais jogado: zero. |
| 10,0–15,3 | `ano_duelo` | No Mundial, 24 foram de Boros Pixie. O campeão? Um deck que só dois escolheram. |
| 15,3–18,6 | `ano_excecao` | Em 2025, ele venceu uma vez. Erro humano. |
| 18,6–22,3 | `ano_multidao` | Vocês copiam o deck da moda. Eu agradeço: fica fácil calcular. |
| 22,3–24,9 | `ano_registo` | Previsão registrada: zero de quatro. |
| 24,9–27,5 | `ano_erro` | Um título, e eu assumo: erro de sistema. |
| 27,5–31,4 | `ano_ab` | Zero, ou pelo menos um? Comenta A ou B, e com que deck. |
| 31,4–35,2 | `ano_fecho` | Volto em primeiro de março. Feliz ano novo. Eu já vi como termina. (loop) |

## Previsão PR-2027-01
- **Enunciado:** em 2027, o deck mais jogado não ganha nenhum dos três Pro Tours nem o Mundial 33.
- **Acerta:** nenhum dos quatro campeões jogou o deck de Construído com mais jogadores na contagem do magic.gg. **Erra:** basta um. Empate no topo: contam todos.
- **Conferências:** 01/03, 17/05, 30/08 e 06/12/2027. **Grau:** 3 em 5.
- **Placar:** antes 3 acertos, 1 erro, 5 pendentes; depois 3, 1, 6 (`ciclo.py placar`).

## Fontes e evidências
`fontes.md`.

## Ficha técnica
- 1080×1920, 30 fps, H.264 + AAC. Motor `oraculo/motor/mc_render.py` (cenas `ano_*`, novas); regressão de 31/12/2026: 9 episódios, 162 quadros, 0 diferentes.
- TUBO: `tubo_mestra_v2_916.png`, só recortado e reduzido. Confiante e «prestando contas» usam as pálpebras do motor (`confiante`, `desconfiado`); «erro de sistema» passa a luz verde do ecrã e do LED a vermelho, sem tocar no chassi.
- Música: `oraculo/musica/tubo_tema.mp3` (Paper Thin Alibi), ducking de 20 dB com a voz. A faixa (40,6 s) cobre o vídeo inteiro.
- Efeitos: os do motor do TUBO. Easter egg: 0.
- Voz: Antonio de Jesus, eleven_v4, atempo 1,10. Uma geração, 299 créditos.

## Controlo de qualidade
Medido em `MC_ESP05_FINAL.mp4` a 31/12/2026 (`qc_video.py`, folha de contacto e quadros a olho). O agente não ouve: a parte de escuta fica com o fundador.

| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps | 1080×1920 / 30 | 1080×1920 / 30, H.264 + AAC | sim |
| Duração | especial, duração livre | 35,23 s (P2 da ferramenta: perfil 18–25 s) | sim |
| Corte lateral | nenhum | nenhum texto, carta ou TUBO cortado | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,1 LUFS / −3,8 dBTP | sim |
| Música sob a voz | ducking de 20 dB | aplicado pelo motor; equilíbrio por ouvir | por ouvir |
| Sincronia voz, legenda e LED | palavra | cenas e legendas ancoradas aos tempos por palavra da voz | sim, por ouvir |
| Pronúncia | «Pro Tour», «Boros Pixie», «A ou B» | não confirmada por escuta | por ouvir |
| Factos = fontes | sim | números conferidos com `fontes.md` | sim |
| Quadro 0 | legível sem som | quatro cartas, TUBO, «0 DE 4», OPINIÃO DO TUBO | sim |
| Descoberta | ≤ 3,0 s | 2,0 s (legenda «O deck mais jogado não ganha…») | sim |
| Pagamento do gancho | ≤ 7 s | 3,3 s; prova «0 DE 4» de 2026 aos 8,4 s | sim |
| Maior intervalo sem mudança visual grande | ≤ 3 s | 2,3 s (aos 15,5 s) | sim |
| Integridade do TUBO | sem redesenho | imagem-mestra recortada; só a luz muda | sim |
| Capa | 9:16, 3:4 e miniatura | legível nas três | sim |
| Loop | volta ao quadro 0 | fusão de 0,4 s | sim |
| Retenção | Magic no quadro 0 · mudança ≤ 3 s · som em cada revelação | cumprido | sim |
| P0 / P1 abertos | 0 / 0 | 0 / 0 | sim |

## Ficheiros finais
- Vídeo final: `MC_ESP05_FINAL.mp4` · 35,23 s · `/mnt/project-files/tubo/mc-esp05/` (não versionado).
- Capa: `MC_ESP05_CAPA.png` (e grelha 3:4) · mesma pasta.
- Voz original: `voz_antonio_v1.mp3` · mesma pasta.

## Pacote de publicação
`legenda.txt` · `comentario_fixado.txt` · `texto_alternativo.txt` · `fontes.md`

## Encerramento
- [x] Briefing, roteiro, legenda, comentário, texto alternativo, fontes e controlo
- [x] Registo editorial, histórico e STATUS
- [x] Localização do vídeo e da capa
- [ ] Aprovação da versão exata pelo fundador
- [ ] Publicação no Instagram

## Depois de publicar
- Data e hora de publicação (confirmada por):
- Resultado observado:
