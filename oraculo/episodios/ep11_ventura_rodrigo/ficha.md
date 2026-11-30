# MC-EP11 · «Ganhou dois seguidos, com decks diferentes» · Ventura Games, Barreiro

Pedido do fundador (29/11/2026 09:41): episódio do TUBO numa loja portuguesa nova, depois de a Mercadia não aceitar a collab; escolheu a Ventura Games (cartão de decisão, 09:58). Formato de referência: «campeão primeiro» (MC-EP08B). Sem parceria declarada: a loja é o local do torneio.

## Gancho visual (§4.1) · acrescentado na v3 (29/11/2026, auditoria)
A v1 e a v2 saíram sem estes campos nem rubrica (falta de processo registada em `nucleo/auditorias/2026-11-29_auditoria_mc_ep11.md`). Preenchidos agora com o que a v3 mostra; não há rubrica «prevista» porque não foi feita antes da voz.
1. Quadro 0: Kinnan, Bonder Prodigy grande e acesa (sem flash branco desde a v3), «DOIS TÍTULOS. DOIS DECKS.», nome «RODRIGO COSTA E SILVA», crédito da carta no rodapé.
2. Objeto: as cartas dos dois decks campeões (Kinnan; Kraum + Tymna).
3. Ação: entrada com escala; «2 SEGUIDOS · DECKS DIFERENTES» aos 0,45 s; Kraum e Tymna aos 0,9 s, quase acesas (v3).
4. Som: «tum» + carta no quadro 0, pop no número, cliques nas cartas de apoio.
5. Descoberta até 3 s: o mesmo jogador ganhou dois torneios seguidos com dois decks.
6. Promessa: mostrar os dois torneios e as duas listas.
7. Pagamento: as duas listas em páginas, o comparador (38 de 100 cartas iguais) e os quatro títulos de 2026.

| Rubrica | Prevista | Medida (v3) |
|---|---|---|
| Relevância visual | não registada | 4 |
| Impacto inicial | não registada | 4 |
| Clareza | não registada | 4 |
| Curiosidade | não registada | 4 |
| Pagamento | não registada | 4 |
| Identidade | não registada | 5 |

## Roteiro definitivo (frases = legendas; 430 caracteres)
1. O RODRIGO GANHOU DOIS SEGUIDOS. COM DECKS DIFERENTES.
2. NO cEDH PORTUGUÊS, DADOS DO TOPDECK:
3. SANTARÉM, 19 DE SETEMBRO: 43 JOGADORES. GANHOU DE KINNAN.
4. TRÊS DOS QUATRO PRIMEIROS JOGAVAM KINNAN.
5. DUAS SEMANAS DEPOIS, VENTURA GAMES, NO BARREIRO:
6. VOLTOU AO KRAUM E TYMNA, O PAR QUE MAIS JOGA. E GANHOU.
7. EM 2026, JÁ SÃO QUATRO TÍTULOS.
8. VOCÊ TROCARIA O DECK QUE ESTÁ GANHANDO?
9. PROBABILIDADE CALCULADA. HUMANOS, IMPREVISÍVEIS.

Ecrã: loja, cidade, evento e data sempre escritos (feedback de 27/11); fontes em `fontes.md`.

## Produção (29/11/2026)
- Voz autorizada pelo fundador no cartão (10:04): «Autorizo a voz». Uma geração, Antonio de Jesus, eleven_v4: **464 créditos** (estimado ~430), geração ZC5tHznHbOyz4zb92A9j, flow sLi8Y2I8OslknQmngXT6, 29,65 s em bruto; `mc_voz.py` a atempo 1,0 → 28,70 s (`voz.mp3`/`voz_montada.wav` não versionados).
- Texto enviado: «O Rodrigo ganhou dois seguidos. Com déques diferentes. No cê é dê agá português, dados do Tóp Déqui: Santarém, dezenove de setembro: quarenta e três jogadores. Ganhou de Kínan. Três dos quatro primeiros jogavam Kínan. Duas semanas depois, Ventura Guêims, no Barreiro: voltou ao Cráum e Tímna, o par que mais joga. E ganhou. Em dois mil e vinte e seis, já são quatro títulos. Você trocaria o déque que está ganhando? Probabilidade calculada. Humanos, imprevisíveis.»
- Planos (`dados/episodio.json`): `gancho_grade` (Kinnan aceso, «2 SEGUIDOS · DECKS DIFERENTES», nome do campeão) → `tubo_abertura` → `evento_v3` Santarém (chave `evento_santarem`, sem logótipo) → `lista` Top 4 de Santarém (três Kinnan a verde) → `evento_v3` Ventura Games com logótipo (`terceiros/ventura_logo.png`, print do fundador 10:09) e alfinete no Barreiro → `combo` Kraum + Tymna → `linha_tempo` 4 títulos → `pergunta1` (A · TROCO / B · NUNCA) → `tubo_fecho`. Ducking 20 dB.
- Motor: `evento_v3` aceita `p[8]` = chave de outro evento e `logo` por evento; `lista.destaque` aceita lista (regressão a conferir antes do merge).
- QC (`qc_final.json`): 1080×1920, 30 fps, 32,72 s (28,85 s sem fecho), −14,0 LUFS, pico −3,4 dBTP, fecho presente, sem problemas mensuráveis; folha de contacto conferida. Capa do motor (`CAPA.png`: «GANHOU DOIS SEGUIDOS · 2 DECKS»).
- Entregas: `/mnt/project-files/tubo/mc-ep11/`.

## v2 · listas no ecrã e logótipo do Vault 01 (fundador, 29/11/2026 10:26)
Pedido: «tem que ser padrão quando falar do deck mostrar a lista, mesmo que você aumente um pouco o vídeo» (regra em `nucleo/DECISOES.md`). 0 créditos, mesma voz: pausas de 4,0 s antes das frases 4 e 6 (`voz_cfg.pausas_longas`) para duas cenas `decklist` (Kinnan de Santarém; Kraum + Tymna do Barreiro, 100 cartas cada, edhtop16), com a trilha a correr. Cartão de Santarém com o logótipo do Vault 01 (print do fundador 10:27, `terceiros/vault01_logo.png`). Motor: `decklist` aceita `p[3]` = chave de outra lista.
QC v2 (`qc_final_v2.json`): 40,40 s (36,53 s sem fecho), −14,0 LUFS, pico −4,0 dBTP, fecho presente; único aviso P2 = duração acima de 35 s, pedida pelo fundador. Folha de contacto conferida. Ficheiros: `MC_EP11_FINAL_v2.mp4`, `MC_EP11_FOLHA_CONTACTO_v2.png`. **Versão a publicar: v2.**

## v3 · melhorias da auditoria (fundador, 29/11/2026 17:17: «Aplique as melhorias… refaça esse vídeo»)
- Mesma voz (geração ZC5tHznHbOyz4zb92A9j), **0 créditos**: só mudam as pausas (`pausas_longas` 4 → 5,6 s e 6 → 9,0 s; `alvo_s` 45).
- Listas em **páginas paradas** (2 por deck, ~2,7 s cada, corpo 28 px, «1» + nome, comandantes a verde, rodapé «+ N terrenos · lista completa nos comentários»).
- **Comparador** depois da lista do Barreiro: 38/100 cartas iguais (13 terrenos), as 11 instantâneas iguais e 4 exemplos do que só cada deck tem (62 cada).
- **Ficha de campeão** em «Ganhou de Kinnan» (@2+2,95 s): sem foto (o fundador não a conseguiu, 29/11 17:17) → silhueta + «sem foto autorizada».
- Foto do campeão: pedida ao fundador em 29/11/2026 → não há.
- Quadro 0 **sem flash branco** (luminância média 48 contra 113 na v2); Kraum e Tymna quase acesos no gancho.
- **Pergunta** com os dois decks («VS») e 3 chips (A · TROCO DE DECK / B · NUNCA TROCO / C · DEPENDE DO META); comentário fixado atualizado.
- **Crédito de carta no ecrã** (carta · coleção nº · artista + Wizards/Scryfall) no gancho, no par Kraum + Tymna e na pergunta.
- **Corte seco** na revelação: 33,15–33,75 s, logo antes de «Em 2026, já são quatro títulos» (era depois da pergunta).
- Também: o 5 V · 0 D · 2 E passou do cartão do evento para a ficha de campeão.

## v4 · trilha até ao fim e fala no comparador (fundador, 30/11/2026 10:34: «A música precisa ser editada melhor, música acaba antes do vídeo e se for necessário fazer mais alguma fala pra encaixar»)
- Problema medido na v3: `tubo_tema.mp3` tem 40,7 s e o vídeo 47 s; os últimos ~6 s (fala final e fecho) ficavam sem música.
- Trilha: tema original completo (62 s, composição do fundador) com corte de 3 compassos (34,41 → 44,70 s do original, antes da pausa natural do tema), andamento ×1,029 (sem mudar o tom); o final natural do tema acaba aos 47,8 s, com o fecho. Chave `trilha` no `episodio.json`.
- Nova fala no comparador: «Nas duas listas, 38 cartas são iguais.» (Antonio de Jesus, eleven_v4, geração hiD2gyka0ybfefIMUS6a, **49 créditos**, autorizada pelo fundador na mensagem de 30/11 10:34), inserida na pausa de 9 s da v3 (30,45–33,81 s); o resto da voz desce 0,86 s. Montagem feita sobre o `voz_montada.wav` da v3 (o `mc_voz.py` reagrupava mal as frases com três ficheiros); `voz_tempos` e âncoras `@6+` ajustados.
- Corte seco 34,01–34,61 s, logo antes de «Em 2026, já são quatro títulos».

## Controlo de qualidade
`qc_video.py --frente tubo` (29/11/2026): 1080×1920, 30 fps, 32,72 s (28,85 s sem fecho), h264/yuv420p, −14,0 LUFS, pico −3,4 dBTP, fecho presente desde 28,85 s, sem problemas mensuráveis (`qc_final.json`). Folha de contacto conferida a olho: quadro 6 s é o mergulho na carta (transição), 14 s o cartão da Ventura a montar; logótipo sem distorção. Regressão do motor: ESP03, PAU01, PAU02, PAU08, EP09, EP10 iguais.

**v3** (`qc_final_v3.json`, 29/11/2026): 1080×1920, 30 fps, 47,00 s (43,13 s sem fecho, dentro dos 45 s da regra das listas), −14,1 LUFS, pico −3,8 dBTP, LRA 3,5, fecho desde 43,13 s, sem problemas mensuráveis. Um só silêncio além do fecho: o corte seco de 0,6 s. Folha de contacto (`MC_EP11_FOLHA_CONTACTO_v3`) conferida a olho. Regressão do motor: ESP03, PAU01, PAU02, PAU08, EP09, EP10 iguais (0 quadros diferentes).

**v4** (30/11/2026): 1080×1920, 30 fps, 47,87 s (44,0 s sem fecho), −14,0 LUFS, pico −4,1 dBTP, fecho desde 44,0 s, sem problemas mensuráveis; um só silêncio (o corte seco de 0,6 s); a trilha soa até 47,6 s.

## Ficheiros finais
- **v4 (substitui a v3):** `/mnt/project-files/tubo/mc-ep11/MC_EP11_FINAL_v4.mp4` + `FOLHA_CONTACTO_v4.png` (não versionados).
- **v3 (a publicar no lugar da v2, se o fundador quiser):** `/mnt/project-files/tubo/mc-ep11/MC_EP11_FINAL_v3.mp4` + `FOLHA_CONTACTO_v3.png` (não versionados). A v2 continua a ser a que está publicada.
- Vídeo: `/mnt/project-files/tubo/mc-ep11/MC_EP11_FINAL.mp4` (não versionado)
- Capa: `/mnt/project-files/tubo/mc-ep11/MC_EP11_CAPA.png` (+ `_grelha`, `_grelha_mini`)
- Folha de contacto: `/mnt/project-files/tubo/mc-ep11/MC_EP11_FOLHA_CONTACTO.png`
- Legenda, comentário fixado, texto alternativo e fontes: nesta pasta e na de entregas.
- Regenerável: `mc_render.py` + `dados/episodio.json` + voz da geração ZC5tHznHbOyz4zb92A9j montada com `mc_voz.py` (atempo 1,0).

## Handoff
Objetivo atual: MC-EP11 v2 pronto para o fundador publicar (MC_EP11_FINAL_v2.mp4 + CAPA; listas nas respostas ao comentário fixado: `comentario_listas.txt`). Próximo passo concreto: fundador escreve «Aprovação final: <nome> · <data>» nesta ficha → `python3 comum/ferramentas/eventos.py concluir MC-EP11 --qc oraculo/episodios/ep11_ventura_rodrigo/qc_final.json`. Depois de publicar, o fundador pode enviar o vídeo e os números à Ventura Games e à cEDH PT (contactos são dele). Pendente opcional: PNG original do logótipo (re-render sem voz).
