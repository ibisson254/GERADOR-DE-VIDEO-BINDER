# Ficha · LAMBE-LAMBE · LL-R05 · «Y'shtola era a 7ª em janeiro»

**v1 pronta (01/01/2027, 0 créditos). Pauta liberada pelo fundador (01/01/2027 23:34 UTC). Falta aprovar a versão exata, pôr a música no Instagram e publicar.** Slug: `corrida-comandantes-2026`.

## Identificação
- ID: `LL-R05`. Estado: EM PRODUÇÃO. Frente: Lambe-lambe (contagem de decks do EDHREC, popularidade; não é torneio nem previsão, por isso não é TUBO).
- Origem: pedido do fundador (01/01/2027 23:01 UTC): «quero fazer um reels so que commander inspirado nesse», com o Reel https://www.instagram.com/reel/Dhq5rPBqgaV/ (@tiagofuguete, 73 s, corrida de barras dos decks mais jogados do Pauper em 2026, visto pelo vidIQ, 10 créditos vidIQ).
- Do modelo fica só o mecanismo (corrida de barras). Visual, dados e história são próprios.
- Tese: a comandante n.º 1 de 2026 começou em 7.º e subiu um lugar de cada vez.

## Originalidade
- `memoria.py pauta` pelo tema: LIVRE. Pelo objeto Y'shtola: **BLOQUEADA** (MB-EP40, LL-R04). Ângulo novo: a evolução ao longo do ano. **Liberada pelo fundador a 01/01/2027 23:34 UTC** (cartão, «Liberar a Y'shtola»; `nucleo/DECISOES.md`).

## Gancho visual (§4.1)
1. Quadro 0: carta da Maralen, barras de janeiro e «Y'SHTOLA ERA A 7ª EM JANEIRO. OLHA ONDE TERMINOU». 2. Objeto: barra rosa da Y'shtola. 3. Ação: o marcador circula a 7.ª barra. 4. Som: papel e autocolante. 5. Até 3 s: quem seguir. 6. Promessa: onde terminou. 7. Pagamento: 17,6 s (1.º lugar) e 28,0 s (cartaz final).
- Rubrica (opinião interna, folha de contacto): relevância 5 · impacto 4 · clareza 4 · curiosidade 4 · pagamento 5 · identidade 4.

## Roteiro (sem voz)
| Tempo | Ecrã |
|---|---|
| 0–3,2 s | gancho, classificação de 31/01 |
| 3,2–26,4 s | corrida de 31/01 a 31/12, top 8; cartão rosa com a posição da Y'shtola; abranda nas trocas de líder (4,6 s Ashling; 17,6 s Y'shtola) |
| 26,4–28,0 s | classificação final parada |
| 28,0–32,6 s | DO 7º AO 1º LUGAR · 43.167 DECKS · E O SEU COMANDANTE? |
| 32,6–36,5 s | fecho oficial do scanner |

## Fontes e método
- EDHREC, `json.edhrec.com/pages/commanders/<slug>.json`, campo `savedate_counts`, lido a 01/01/2027: 454 comandantes (top 400 de dois anos + top 400 do último mês). Série acumulada em `render/dados.json`.
- Cobertura: o top 15 de cada mês de 2026 (painel `rank_over_time`) está completo. O 400.º da lista de dois anos tem 7.715 decks.
- Conferência: a soma dos 12 meses do painel do EDHREC dá os mesmos totais (43.167, 31.176, 30.976).
- Líderes acumulados: Azula até 20/01, Maralen de 21/01, Ashling de 17/02, Y'shtola de 27/07. Y'shtola: 7.ª 31/01, 6.ª 12/02, 5.ª 14/04, 4.ª 07/05, 3.ª 02/06, 2.ª 24/06, 1.ª 27/07.
- Precon: cerca de um terço dos decks da Y'shtola é cópia ou quase cópia do precon (https://edhrec.com/articles/a-statistical-look-at-a-year-in-commander-2026-part-1, 23/12/2026).

## Limitações
- Cada deck conta no dia da **última** atualização. Um deck feito em março e mexido em dezembro conta só em dezembro: a curva favorece o fim do ano e não é o retrato que o EDHREC mostrava em cada data.
- O artigo do EDHREC (e o LL-R04) conta decks **criados**: 30.686 para a Y'shtola. Aqui são criados **ou atualizados**: 43.167. Os dois números são certos e medem coisas diferentes; não publicar as duas peças coladas sem esta nota.
- Popularidade no EDHREC, não vitórias, vendas nem Brasil/Portugal.
- A carta do líder tem 428 px (o padrão pede ≥ 560), para caberem as oito barras; no cartaz final tem 556 px.

## Produção e QC
- `render/dados.py <json> dados.json` e `render/render.py <cartas> <saida>` (~50 s). Cartas e artistas em `creditos.json`.
- QC no ficheiro final (`qc.json`): 1080×1920, 30 fps, 36,47 s, pico −7,0 dBTP, sem problemas. Retenção: quadro 0 com carta real, barras sempre a mexer, som em cada subida. Folha de contacto vista; áudio só medido, não ouvido.
- Só efeitos sonoros: a música escolhe-se no Instagram (regra da frente).

## Ficheiros finais
- Vídeo: `LL-R05_corrida-comandantes-2026_v1.mp4` · Capa: `LL-R05_capa.jpg`, em `/mnt/project-files/lambe-lambe/ll-r05/`.
