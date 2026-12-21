# Ficha · Mana & Burn · Vitrine #04 · «A cor de Magic que você mais gosta» (MB-VIT04)

## Identificação
- ID: MB-VIT04 · formato Vitrine (`padroes/vitrine/`), sem exceções ao formato.
- Estado no registo: EM ANÁLISE (prévia sem voz v4 pronta; vozes por autorizar).
- v4 (21/12/2026 00:11 UTC): ordem de revisão do fundador «v3 → v4», **opção A** escolhida às 00:11 UTC: F10 ganha «Na Alpha, o texto nem dizia isso» (destaque em «dizia», não em «qualquer»); Birds com 2 punch-ins (arte, depois texto). Motivo: a carta Alpha não diz «of any color»; o que a voz afirma passa a bater com o texto visível.
- v3 (20/12/2026 21:13 UTC, fundador): «TODAS AS CARTAS DEVEM SER DA PRIMEIRA EDIÇÃO QUE ELAS FORAM LANÇADAS.» → Lightning Bolt LEA 161, Counterspell LEA 54, Dark Ritual LEA 98, Birds of Paradise LEA 186 (Alpha, 1993) e Akroma, Angel of Wrath LGN 1 (Legions, 2003). F4 perde «da primeira edição» (agora vale para todas).
- v2 (20/12/2026, pedido do fundador): «COLOQUE AS CARTAS QUE EU TINHA RECOMENDADO: AKROMA BRANCA, RAIO VERMELHO, VERDE BIRD OF PARADISE, O CONTRAMÁGICA USE CARTA DA PRIMEIRA EDIÇÃO QUE FOI LANÇADA E O PRETO RITUAL SOMBRIO. REFAÇA O VÍDEO COM OS REFINOS NECESSÁRIOS.» → Lightning Bolt FDC 163 (mantida), Counterspell **Limited Edition Alpha 54 (1993)**, Dark Ritual A25 82, Akroma, Angel of Wrath DVD 1, Birds of Paradise FDC 191 (as impressões do MB-EP38). A v1 (Counterspell DMR, Demonic Tutor, Swords, Llanowar Elves) fica substituída.
- Pedido do fundador (20/12/2026 20:38 UTC): «Quero um episódio vitrine… comece assim: as cores de Magic que você mais gosta diz muito sobre sua personalidade, 1 vermelho explosivo, 2 azul controlador… explique o porquê e um feedback visual com a carta mais famosa de cada cor ou comandante, o que for melhor para que o episódio gere compartilhamento e views. Refine essa ideia.» Às 20:39: o roteiro Sofá do MB-EP38 «foi negado; quero que seja igual ao que te mandei com seus refinos» → MB-EP38 REJEITADO, esta Vitrine fica no lugar dele.

## Refinamento (o que o Claude decidiu e porquê)
- v1: cartas mais famosas de cada cor. v2: as cartas do fundador; o Counterspell da Alpha vira argumento («desde 1993, a resposta dele é não»), o branco passa de «certinho» a «justiceiro» (Akroma, proteção contra preto e vermelho).
- Contagem 1 → 5 na ordem do pedido (vermelho, azul) e depois preto, branco, verde; o Burn diz a cor e o arquétipo, o Mana explica o porquê pela carta.
- Nomes ditos em inglês, iguais às cartas mostradas (os nomes PT ficam no comentário fixado).
- Fim A/B sem exceção ao formato: «A · me achei aqui» / «B · lembrei de um amigo» = chamada à partilha.
- Diferença face ao MB-EP37 (Sofá, cartas caras, desfile corrigido pelo Oracle): formato Vitrine, cartas de 1–2 manas, foco em autoidentificação. Publicar pelo menos 7 dias depois do MB-EP37.

## Originalidade
- `memoria.py pauta --objeto "Lightning Bolt; Counterspell; Demonic Tutor; Swords to Plowshares; Llanowar Elves"` (20/12/2026) → BLOQUEADA: MB-EP16 e MB-EP18 (Swords como exemplo), MB-EP38 (Counterspell; rejeitado), LL-R03 (Counterspell, Demonic Tutor, Swords), LL-ECO01 (Lightning Bolt, outra impressão). Tema já no MB-EP37. Liberada pelo fundador (DECISOES 20/12/2026 20:39).

## Factos
`ficha_factos.md`.

## Gancho (7 campos)
1. Quadro 0 sem áudio: Lightning Bolt inteira com aura vermelha + «A COR DE MAGIC QUE / VOCÊ MAIS GOSTA / DIZ MUITO SOBRE VOCÊ» (igual à fala).
2. Objeto: Lightning Bolt (a carta vermelha mais conhecida).
3. Ação no 1.º segundo: a carta assenta (escala 1,06 → 1) com a aura a subir.
4. Som: boom no quadro 0.
5. Descoberta até 3 s: a frase promete dizer quem você é pela cor.
6. Promessa: cinco cores, cinco tipos de jogador, cada um com a carta que prova.
7. Pagamento: cada carta com punch-in no texto que explica o «porquê»; o A/B no fim.

## Roteiro v4 (11 falas; `render/plano.py`)
| # | Voz | Fala | Carta |
|---|---|---|---|
| F1 | Burn | A cor de Magic que você mais gosta diz muito sobre você. Um: vermelho, o explosivo. | Lightning Bolt + gancho |
| F2 | Mana | Lightning Bolt. Uma mana, três de dano, agora. Ele não espera nem o combate. | punch-in no texto |
| F3 | Burn | Dois: azul, o controlador. | Counterspell (Alpha) |
| F4 | Mana | Counterspell. Anula a mágica alvo. Desde 1993, a resposta dele é não. | punch-in |
| F5 | Burn | Três: preto, o ambicioso. | Dark Ritual |
| F6 | Mana | Dark Ritual. Paga uma, ganha três. E quer gastar tudo agora. | punch-in |
| F7 | Burn | Quatro: branco, o justiceiro. | Akroma, Angel of Wrath |
| F8 | Mana | Akroma. Proteção contra preto e vermelho: imune justamente a quem ele julga. | punch-in |
| F9 | Burn | Cinco: verde, o apressado. | Birds of Paradise |
| F10 | Mana | Birds of Paradise. Joga no turno um, e no dois já tem mana de qualquer cor. Na Alpha, o texto nem dizia isso. | punch-in na arte («Joga») e no texto («Na Alpha») |
| F11 | Burn | A: me achei aqui. B: lembrei de um amigo e vou mandar pra ele. | Lightning Bolt a 0,66 + A/B + logo (loop para o quadro 0) |

## Produção
- Pipeline: `render/plano.py` → `render/render.py` (4 processos; base MB-VIT02, só planos normais, punch-in e fim) → `render/audio.py` (trilha `manaburn/musica.mp3` a partir de 8 s) → `render/capa.py`. Kit: `manaburn/kit/vitrine/aura_carta.py` sem mudanças (os cinco tipos já existem).
- Prévia sem voz v2 (tempos estimados a 16 caracteres/s): 51,47 s, −14,1 LUFS, −2,8 dBTP; `qc_video.py --frente manaburn --sem-fecho`: sem problemas (`qc_previa.json`). (v1: 50,07 s.)
- Prévia sem voz v3: 50,30 s, −14,1 LUFS, −2,0 dBTP; QC `--sem-fecho` sem problemas. Trocas visuais v3: 0 · 3,88 · 7,50 · 12,19 · 15,80 · 20,08 · 23,57 · 27,35 · 30,78 · 35,77 · 39,70 · 43,89 · 44,06 · 45,58 · 48,80 s; maior intervalo 4,99 s.
- Punch-in v3 no texto que prova (foco vertical: Bolt 0,73 · Counterspell 0,71 · Ritual 0,73 · Akroma 0,69 · Birds 0,74; zoom 1,28).
- Trocas visuais v2: 0 · 3,88 · 7,50 · 12,19 · 16,99 · 21,27 · 24,76 · 28,54 · 31,96 · 36,96 · 40,88 · 45,08 · 45,25 · 46,77 · 49,98 s; maior intervalo 5,00 s (≤ 6 s).
- Determinismo: blocos renderizados com `PYTHONHASHSEED` 0–3 e sementes fixas por carta.
- Vozes: por autorizar, uma geração, ~650 créditos (v4: Burn 251 + Mana 390 caracteres = 641). Pronúncias a anotar quando houver voz: Lightning Bolt, Counterspell, Dark Ritual, Akroma, Birds of Paradise; «1993» por extenso no tts e acrescentar as palavras ao mapa `fon` do plano.py.

## Histórico
- 20/12/2026 20:55 UTC: pauta liberada, factos, prévia sem voz, capa e textos. Falta: o fundador ver a prévia e autorizar as vozes.
- 20/12/2026 (v2): cartas trocadas pelas do fundador, falas F4–F10 refeitas, nova prévia sem voz, capa e textos. Falta: ver a prévia v2 e autorizar as vozes.
- 20/12/2026 21:13 UTC (v3): todas as cartas na primeira impressão; nova prévia sem voz, capa e textos. Falta: ver a v3 e autorizar as vozes.
- 21/12/2026 00:15 UTC (v4, opção A): alterações por timecode (prévia sem voz, tempos estimados):
  - 38,31–45,93 s: F10 mais longa (+34 caracteres; «dizia» em amarelo; «qualquer» sem destaque).
  - 39,70 s: punch-in 1 das Aves na arte (foco 0,35, zoom 1,15, ponto alto a 640 px para não tapar o crédito; parâmetro opcional novo no PI do render.py deste episódio, o kit não muda).
  - 43,26 s: sai o punch-in 1; 43,56 s: punch-in 2 no texto da Alpha (foco 0,74, zoom 1,28, igual ao da v3).
  - 46,31 s em diante: tudo desloca +1,43 s (fim A/B 46,48 / 48,01 s, logo 51,22 s). Total 52,73 s (v3 50,30 s).
  - QC `--sem-fecho`: sem problemas, −14,1 LUFS, −2,0 dBTP; maior intervalo visual 4,99 s; nenhum plano parado > 5 s; crédito visível nos dois punch-ins (stills 36/40/42/44/46,25 s).
  - Regressões possíveis: com voz real, a F10 pode passar de 7,6 s e empurrar o fim; o mapa `fon` ganhou «álfa» para alinhar a palavra «Alpha».

## Versão final com voz (21/12/2026)
- Vozes autorizadas pelo fundador a 21/12/2026 00:35 UTC (Lisboa), nesta conversa, sobre a prévia v4: «COLOQUE AS VOZES».
- ElevenLabs eleven_v4, flow «Mana & Burn — MB-VIT04 v4» (`gqkgKT1rbCEKWkuvpREQ`), uma tomada cada. Burn: Talis (`E9a8LlXPNWtyvvSoZzrb`), 166 créditos, 24,6 s. Mana: Erik (`nfiLpQ54jEQninp3nNqL`), 241,5 créditos, 32,3 s. **Total 407,5** (estimativa dada: ~660; o desconto de 50 % do conector ElevenLabs baixou o preço).
- Grafias só na voz: «Mégic», «Á», «Bê», «mil novecentos e noventa e três» (juntado num só «1993,» em `audio/words.json`); tags [excited]/[deadpan]/[long pause] retiradas das marcas. Nomes das cartas em inglês, sem grafia fonética.
- Final `ManaBurn_Vitrine04_Qual_Sua_Cor.mp4`: 1080×1920, 30 fps, **55,40 s**, −14,0 LUFS, −2,1 dBTP, trilha 20,2 dB abaixo da voz na fala. `qc_video.py --frente manaburn --sem-fecho`: sem problemas (`qc.json`).
- Trocas visuais com voz: 0 · 3,99 · 7,86 · 12,37 · 16,55 · 21,60 (saída do zoom) · 22,05 · 26,29 · 29,80 · 33,63 · 38,91 · 43,13 · 46,35 · 46,65 · 49,24 · 49,49 · 51,25 · 53,91 s; maior intervalo ~5,05 s (zoom do Counterspell, 16,55–21,60 s): cumpre o ≤ 6 s do formato, fica 0,05 s acima do «nenhum plano parado > 5 s» da ordem v4.
- Estado: PUBLICADO pela regra de 28/11 (vozes autorizadas = publicado); data exata do post por confirmar. Publicar ≥ 7 dias depois do MB-EP37.

## Correção de pronúncia (21/12/2026 01:32, fundador: «MAGIC ESTÁ COM A PRONÚNCIA ERRADA NO INÍCIO DO VÍDEO, VERIFIQUE TODAS AS PRONÚNCIAS»)
- Verificação: as duas faixas foram transcritas com o ElevenLabs Scribe (o Burn com 135 créditos, o Mana com 177; a estimativa da ferramenta dizia ~2 e não bateu). Resultado:

| Palavra | Grafia na voz | Transcrição | Veredito |
|---|---|---|---|
| Magic (F1, Burn) | «Mégic» | «Magik» | **errada** → regravada com «Médjic» (grafia do estúdio, `manaburn/giro/`) → transcrição «Magic» (35 créditos) |
| Lightning Bolt | inglês | «Lightning Bolt» | ok |
| Counterspell | inglês | «Counterspell» | ok |
| 1993 | «mil novecentos e noventa e três» | «1993» | ok |
| Dark Ritual | inglês | «Dark Ritual» | ok |
| Akroma | inglês | «Akroma» | ok |
| Birds of Paradise | inglês | «Birds of Paradise» | ok |
| Alpha | inglês | «Alpha» | ok |
| A / B (F11) | «Á» / «Bê» | «A» / «B» | ok |

- Só a F1 do Burn foi regravada (47 créditos, uma tomada) e colada na faixa original antes do «Dois» (6,9 s); o resto do Burn e o Mana não mudaram. A transcrição confirma a palavra, não o sotaque: o fundador ouve a versão final.
- Final v2 `ManaBurn_Vitrine04_Qual_Sua_Cor_v2.mp4`: 56,23 s, −14,0 LUFS, −2,1 dBTP, trilha 20,3 dB abaixo da voz; QC `--sem-fecho` sem problemas; maior intervalo visual 5,05 s (zoom do Counterspell).
- Créditos desta correção: 47 (voz) + 347 (três transcrições) = 394. Total do MB-VIT04: 801,5.
