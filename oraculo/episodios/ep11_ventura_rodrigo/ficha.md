# MC-EP11 · «Ganhou dois seguidos, com decks diferentes» · Ventura Games, Barreiro

Pedido do fundador (29/11/2026 09:41): episódio do TUBO numa loja portuguesa nova, depois de a Mercadia não aceitar a collab; escolheu a Ventura Games (cartão de decisão, 09:58). Formato de referência: «campeão primeiro» (MC-EP08B). Sem parceria declarada: a loja é o local do torneio.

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

## Controlo de qualidade
`qc_video.py --frente tubo` (29/11/2026): 1080×1920, 30 fps, 32,72 s (28,85 s sem fecho), h264/yuv420p, −14,0 LUFS, pico −3,4 dBTP, fecho presente desde 28,85 s, sem problemas mensuráveis (`qc_final.json`). Folha de contacto conferida a olho: quadro 6 s é o mergulho na carta (transição), 14 s o cartão da Ventura a montar; logótipo sem distorção. Regressão do motor: ESP03, PAU01, PAU02, PAU08, EP09, EP10 iguais.

## Ficheiros finais
- Vídeo: `/mnt/project-files/tubo/mc-ep11/MC_EP11_FINAL.mp4` (não versionado)
- Capa: `/mnt/project-files/tubo/mc-ep11/MC_EP11_CAPA.png` (+ `_grelha`, `_grelha_mini`)
- Folha de contacto: `/mnt/project-files/tubo/mc-ep11/MC_EP11_FOLHA_CONTACTO.png`
- Legenda, comentário fixado, texto alternativo e fontes: nesta pasta e na de entregas.
- Regenerável: `mc_render.py` + `dados/episodio.json` + voz da geração ZC5tHznHbOyz4zb92A9j montada com `mc_voz.py` (atempo 1,0).

## Handoff
Objetivo atual: MC-EP11 v2 pronto para o fundador publicar (MC_EP11_FINAL_v2.mp4 + CAPA; listas nas respostas ao comentário fixado: `comentario_listas.txt`). Próximo passo concreto: fundador escreve «Aprovação final: <nome> · <data>» nesta ficha → `python3 comum/ferramentas/eventos.py concluir MC-EP11 --qc oraculo/episodios/ep11_ventura_rodrigo/qc_final.json`. Depois de publicar, o fundador pode enviar o vídeo e os números à Ventura Games e à cEDH PT (contactos são dele). Pendente opcional: PNG original do logótipo (re-render sem voz).
