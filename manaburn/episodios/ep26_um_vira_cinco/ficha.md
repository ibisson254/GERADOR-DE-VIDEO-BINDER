# MB-EP26 · «Um vira cinco» (Mana & Burn)

- **Pedido:** fundador, 04/12/2026 15:57 («Faça um vídeo inspirado nesse», Reel de deck tech do @mtg_paradise sobre Torbran) e 17:59 («era pra fazer um episódio do mana burn»). O LL-DECK01 (Lambe-lambe) foi um erro de frente; fica no registo como EM PRODUÇÃO até o fundador decidir se publica ou rejeita.
- **Frente:** Mana & Burn, episódio de combo e leitura de regras (território: caos de mesa; não é análise de torneio).
- **Tema dado → 2 ângulos do Torbran:** (A, escolhido) Torbran + Fiery Emancipation: quem leva o dano escolhe a ordem dos efeitos, por isso 1 vira 5 e não 9; dá 4 correções reais. (B, reserva) Torbran + pingers (End the Festivities, Guttersnipe): «1 vira 3», só 1 correção; seria cópia da referência.
- **Originalidade:** `memoria.py pauta` 04/12/2026: PAUTA LIVRE (Torbran; Fiery Emancipation). Sem episódio anterior sobre ordem de efeitos de substituição.
- **Tese:** o Torbran triplica o ping, mas com Fiery Emancipation quem escolhe a ordem é quem leva o dano, por isso o ping de 1 vira 5 e não 9.

## Fontes (Scryfall, Oracle e rulings, 04/12/2026)
- Torbran, Thane of Red Fell (ELD 147, Grzegorz Rutkowski, 2019): «If a red source you control would deal damage to an opponent or a permanent an opponent controls, it deals that much damage plus 2 instead.» Ruling 04/10/2019: com outro efeito que mude o dano, quem leva o dano (ou o controlador do permanente) escolhe a ordem.
- Fiery Emancipation (M21 143, Alexander Forssberg, 2020): triplica. Ruling 01/09/2023: o jogador ou o controlador do permanente escolhe a ordem.
- Heartless Hidetsugu (CMM 231, Carl Critchlow, 2023): dano igual a metade da vida de cada jogador, arredondado para baixo.
- End the Festivities (VOW 155, Chris Rallis, 2021): 1 de dano a cada oponente e a cada criatura e planeswalker deles.
- Regra 616.1 (Regras Completas): ordem de efeitos de substituição escolhida pelo jogador afetado ou pelo controlador do objeto afetado.
- Putômetro: **sai** (Salt Score do Torbran não verificado na sessão). Sem números do EDHREC no ecrã.

## Gancho (7 campos)
1 Quadro 0: Torbran inteiro em tela cheia, linha «plus 2» destacada, selo «1 → 3». 2 Objeto: a carta do Torbran. 3 Ação: entra com escala e tremor. 4 Som: pancada + pop; zap na saída. 5 Até 3 s: «um de dano vira TRÊS». 6 Promessa: ver o deck mais injusto ficar ainda pior. 7 Pagamento: ~26 s, Fiery Emancipation, «1 vira 5, não 9», conta na TV.

## Roteiro (14 falas, ~40 s estimados)
| # | Quem | Fala | Prova |
|---|---|---|---|
| 1 | Burn | Esse anão faz um pinguinho de UM virar TRÊS! Isso devia ser banido! | abertura: Torbran, linha «plus 2», selo 1 → 3 |
| 2 | Mana | Lê a carta. Só fonte *vermelha* sua. E só no oponente ou no que é dele. | Torbran, destaque «red source you control» + «opponent» |
| 3 | Burn | Então eu jogo End the Festivities. Um em cada criatura deles! | End the Festivities |
| 4 | Mana | Vira *três* em cada uma. E três em cada oponente. | painel 1 + 2 = 3 por alvo |
| 5 | Burn | Aí viro o Hidetsugu: metade da vida de todo mundo, MAIS DOIS! | Heartless Hidetsugu |
| 6 | Mana | Mais dois *só neles*. Você toma a metade seca. | painel EXEMPLO 40 de vida: eles 22, você 20 |
| 7 | Burn | Agora boto Fiery Emancipation. Triplica! Um vira… NOVE! | Fiery Emancipation, painel (1+2)×3 = 9 |
| 8 | Mana | Lê o ruling. Quem *leva* o dano escolhe a ordem. | ruling do Torbran destacado |
| 9 | Burn | Como assim, a VÍTIMA escolhe?! | grande plano do Burn |
| 10 | Mana | Ele triplica primeiro e soma depois. Um vira *cinco*. Não nove. | painel 1×3 + 2 = 5 |
| 11 | Burn | Cinco. De um ping. Ainda é crime! | grande plano do Burn |
| 12 | Mana | Na criatura, quem escolhe é o *dono* dela. Mesma conta. | ruling Fiery Emancipation |
| 13 | Burn | A: mata o anão na hora. B: deixa e aprende a contar até cinco. | TV SAL: A/B |
| 14 | Mana | Comenta aí. | TV desliga |

Correções reais do Mana: 2 (fonte vermelha sua; só oponente), 6 (o +2 não te acerta), 8/10 (ordem escolhida por quem leva o dano), 12 (na criatura, o controlador).

## Rubrica (1–5)
Seleção da pauta (prevista): gancho 4 · originalidade 5 · compreensão 4 · visual 4 · compartilhamento 4 · recompensa 5 · adequação 5 (4 correções reais + A/B).
Gancho medido no ficheiro final (folha sem som): relevância 5 · impacto 4 · clareza 4 · curiosidade 4 · pagamento 5 (28,0 s) · identidade 5.

## Revisão narrativa (§4.2)
Tese numa frase ✔ · originalidade com data ✔ · clareza aos 3 s (carta + «1 → 3») ✔ · progressão: cada bloco acrescenta uma carta e uma regra ✔ · evidência: cada fala com carta, ruling ou painel ✔ · CTA: A/B ✔.

## Produção (04/12/2026)
- Vozes autorizadas pelo fundador às 18:26 («Pode prosseguir»): 1.014 créditos (`faixas_elevenlabs.txt`); cortes pelos tempos das palavras (`processar_vozes_cortes.py`).
- Telas: `telas_um_vira_cinco.py` (cópia das telas em `telas/`). Medidor: sem Salt verificado, «Danômetro» com a conta real do episódio (1 → 5, não 9).
- Abertura: `ate` 0,60 da 1.ª fala (~2,45 s, depois de «TRÊS»). Trocas a meio nas falas 4 e 6 (`meio`) para não passar de 3 s parado.

## Controlo de qualidade (ficheiro final)
- `ManaBurn_Ep26_UmViraCinco_916.mp4`: 1080×1920, 30 fps, 47,77 s (43,9 s + fecho), −14,1 LUFS, pico −1,2 dBTP, fecho presente; `bordas.py` OK. P2: silêncio 41,4–43,2 s = parada seca da música depois do «Comenta aí» (intencional, como no MB-EP25). Folha: `folha_contacto_final.png`.
- Retenção: quadro 0 com o Torbran; mudança visual ≤ 3 s depois das trocas a meio; som em cada revelação. Pagamento do gancho: 28,0 s («Um vira cinco», painel 1×3+2 = 5).
- v1 interna → final: trocas a meio nas falas 4 e 6; ganho +1 dB (−15,1 → −14,1 LUFS).

## v2 (05/12/2026, pedido do fundador às 09:03)
Formato novo de informação escrita (DECISOES 05/12/2026): carta real grande + caixa cinza de informação; sem painéis de borda amarela, sem destaques amarelos, sem selo na abertura; na TV só a carta (arte a meio nas falas 4 e 6). Mesmas vozes (0 créditos). Controlo de qualidade da v2: 47,77 s, −14,1 LUFS, pico −1,2 dBTP, fecho presente, `bordas.py` OK; P2 só a parada seca intencional (41,4–43,2 s).

## Ficheiros finais
Vídeo e capa na sessão claude.ai de 04/12/2026 (`/home/claude/mb26/`), entregues no chat. Capa: `MB_EP26_CAPA.png` (grelha conferida).

## Falta o fundador
Ver, publicar, fixar o comentário e escrever «Aprovação final: <nome> · <data>». Decidir o LL-DECK01 (publicar ou rejeitar).

## Handoff
04/12/2026 ~19h20 · MB-EP26 produzido e entregue; vozes autorizadas = PUBLICADO pelo `eventos.py vozes`. Próximo: `eventos.py concluir MB-EP26 --qc qc.json` depois da aprovação final.
