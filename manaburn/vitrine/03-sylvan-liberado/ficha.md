# MB-VIT03 · «Liberaram a Sylvan. O preço disparou.» (Mana & Burn · Vitrine, story de 22 s)

- **ID:** MB-VIT03 · **Estado:** PUBLICADO pela regra de 28/11 (vozes autorizadas pelo fundador a 19/12/2026 10:40 Lisboa: «Coloque o áudio»). Falta publicar e escrever a aprovação final.
- **Pedido:** fundador, 19/12/2026 09:50 UTC, «Roteiro corrigido (22s)» + «Abra uma produção nova». Roteiro do fundador (SHOWRUNNER §4.3): não se refaz; só ID, pauta, factos e encaixe no motor.
- **Frente:** Mana & Burn · Vitrine (só a carta + vozes off). Porquê: o roteiro só tem a carta e as falas do Mana e do Burn. **Exceções pedidas pelo roteiro** (só neste episódio): preço na tela com fonte (a Vitrine diz «sem preços»), selo LIBERADO só na capa (R2), e fecho com o scanner real (`comum/outro/outro_binder_916.mp4` inteiro, sem mexer na tela do app) com a fala 5 por cima e a legenda acima do telemóvel.
- **Originalidade:** `memoria.py pauta` 19/12/2026 → BLOQUEADA por objeto (MB-EP36, Sylvan Primordial GTC 136) → **liberada pelo fundador** (cartão de decisão, 19/12/2026 09:54 UTC: «Liberar, os dois seguem»; `nucleo/DECISOES.md` 19/12/2026). Ângulos diferentes: aqui o preço e o que a carta faz; no MB-EP36 a mudança de bracket. Sugestão: publicar o MB-EP36 primeiro.

## Gancho (7 campos)
1. Quadro 0: Sylvan inteira e limpa, aura verde a 100 % (o selo saiu do vídeo na R2; fica na capa). 2. Objeto: a carta. 3. Ação: carimbo + boom no quadro 0. 4. Som: boom + carimbo. 5. Até 3 s: «LIBERADO 14/12 · O PREÇO DISPAROU.». 6. Promessa: quanto subiu e porquê. 7. Pagamento: US$ 14,45 aos ~4,7 s.

## Roteiro (fundador; vozes das falas 4 e 5 escolhidas aqui: o roteiro não as dizia)
| # | Tempo (prévia) | Voz | Tela | Fala |
|---|---|---|---|---|
| 1 | 0,1–3,3 | Mana | carta + selo + gancho | Liberaram ele dia catorze. O preço disparou. |
| 2 | 3,6–6,6 | Burn | carta a 55 % + painel ~US$ 2 → US$ 14,45, «Fonte: Draftsim, 16/12/2026 (gráfico do MTGStocks)» | Dois dólares. Quatorze agora. Por quê? |
| 3 | 6,9–12,8 | Mana | carta grande; zoom no custo {5}{G}{G}, depois na caixa de texto com o 6/8 | Sete de mana. Entra, e para cada oponente destrói um permanente que não seja criatura. |
| 4 | 13,1–16,2 | Burn | carta a 66 % + A · ENTRA / B · BANIDO DE NOVO | Na sua mesa: A entra, ou B banido de novo? |
| 5 | 16,6–20,3 | Mana | scanner real (fecho BINDER inteiro, 3,87 s) | Todo dia um número absurdo de Magic. Segue o BINDER. |

## Fontes e evidências
| Afirmação | Tipo | Fonte | Data |
|---|---|---|---|
| Sylvan Primordial desbanida no Commander a 14/12/2026 | facto | Draftsim (abaixo); Wizards, anúncio de Commander de 14/12/2026 (já usado no MB-EP36) | 14/12/2026 |
| «valued around $2 four days ago» → média US$ 14,45 depois | dado de terceiros | https://draftsim.com/mtg-griselbrand-unban-price-spike/ (gráfico do MTGStocks) | 16/12/2026 |
| Rara; só uma impressão em papel (GTC 136, 2013); a PIO 197 é só digital (MTGO) | facto | Scryfall API `cards/search?q=!"Sylvan Primordial"&unique=prints` | 19/12/2026 |
| Texto: {5}{G}{G}, 6/8, alcance; ao entrar destrói, de cada oponente, uma permanente não criatura e busca florestas | facto | Scryfall API, GTC 136 | 19/12/2026 |

**Limitações dos preços:** o mesmo artigo do Draftsim diz +834 %, o que não bate com ~US$ 2 → 14,45 (seria ~620 %): não se usa a percentagem. MTGRocks (15/12, TCGplayer) dá US$ 2,96 → 14,99; Scryfall a 19/12 dá US$ 16,37 (GTC). «Quatorze agora» é a média do Draftsim de 16/12, não o preço do dia; na tela diz «MÉDIA DEPOIS» com a data da fonte.

## Produção
- Prévia sem voz: 20,5 s (a voz real costuma alongar ~1–1,5 s → ~22 s), −14,1 LUFS, −1,5 dBTP. `qc_video.py --frente manaburn --sem-fecho`: um P1 «quadros pretos 18,07–18,37 s», que é o ponto do próprio fecho BINDER (1,55–1,85 s do `outro_binder_916.mp4`), não um defeito (`qc_previa.json`).
- Pipeline: `render/plano.py` → `render/render.py` (4 processos) → `render/audio.py` → `render/capa.py`. Kit: `manaburn/kit/vitrine/aura_carta.py` (tipo `verde`, sem mudanças).
- Vozes: Burn = Talis, Mana = Erik (`series.yaml`). Burn 80 caracteres, Mana 182; estimativa **~110–150 créditos** (uma geração por personagem). Só com autorização do fundador.
- Pronúncias a ouvir: «BINDER» (grafia fonética «Báinder» só na voz, se preciso).

## Revisão de direção
### R2 · 19/12/2026 10:35 UTC (ordem de revisão do fundador sobre a prévia d4295b8) → prévia v2
- **P1 resolvido:** sem selo sobre a carta em nenhum quadro (`manaburn/PERFIL.md`, 05/12: selos sobre a carta proibidos). Saíram as chamadas `selo(...)` dos modos `n` (0–3,46 s) e `preco` (3,46–6,73 s). O gancho escrito «LIBERADO 14/12 · O PREÇO DISPAROU.» fica; o selo fica só na capa. Conferido nos quadros 0; 1,5; 3,3; 4,0; 5,5.
- **P2 feito:** linha «Rara · só 1 impressão em papel (Gatecrash, 2013)» por baixo da fonte no painel de preço (Geist-Medium 28, entra a ~5,0 s e fica até ao corte das 6,73 s); painel 330 → 380 px, acaba em y 1580.
- **Invariantes:** falas, tempos, carta, aura, punch-ins, A/B, fecho e trilha iguais; 20,50 s; −14,1 LUFS, −1,5 dBTP; QC igual à v1 (o P1 de pretos 18,07–18,37 s é o fecho BINDER). `qc_previa_v2.json`.
- **Ficou como estava:** o som de carimbo no quadro 0 (`audio.py`), que agora não tem selo à vista; sai na versão com voz se o fundador quiser.
- **Pendente do fundador:** fala 3 «um permanente» → «uma permanente» (termo oficial) e a autorização das vozes.

## Versão final com voz (19/12/2026)
- Vozes: ElevenLabs eleven_v4, flow «Mana & Burn — MB-VIT03 (Liberaram a Sylvan)» (`NnUitSeF2KrbHtf5zs0b`), uma tomada cada. Burn: Talis (`E9a8LlXPNWtyvvSoZzrb`), 59 créditos, 8,6 s. Mana: Erik (`nfiLpQ54jEQninp3nNqL`), 110 créditos, 15,4 s. **Total 169** (estimativa dada: 110–150; o preço do ElevenLabs foi acima do que estimei).
- Texto das falas igual ao roteiro (fala 3 continua «um permanente»; a troca para «uma permanente» não foi aprovada). Grafia só na voz: «Á», «Bê», «Báinder». Marcas de palavra do ElevenLabs em `audio/words.json`.
- 1080×1920, 30 fps, **22,43 s**, −14,0 LUFS, −2,0 dBTP, trilha 20,9 dB abaixo da voz na fala. `qc_video.py --frente manaburn --sem-fecho`: só o P1 de pretos 19,87–20,17 s, que é o ponto do fecho BINDER (`qc.json`). O selo continua fora do vídeo (R2); o som de carimbo no quadro 0 ficou.
- Pronúncias a ouvir: «Báinder», «Magic», «Á / Bê». Não ouvidas nesta sessão.

## Ficheiros (não versionados)
`/mnt/project-files/manaburn/vitrine/03-sylvan-liberado/`: `ManaBurn_Vitrine03_Sylvan_Liberado.mp4` (final, 22,43 s), `folha_contacto_final.png`, `MB_VIT03_PREVIA_SEM_VOZ.mp4` (v1), `MB_VIT03_PREVIA_SEM_VOZ_v2.mp4` (R2), `folha_contacto_previa_v2.png`, `MB_VIT03_CAPA.png`, `MB_VIT03_CAPA_grelha.png`, `folha_contacto_previa.png`.

## Próximo passo
Fundador ouve as pronúncias, publica (de preferência depois do MB-EP36), fixa o comentário e escreve «Aprovação final: <nome> · <data>» nesta ficha.
