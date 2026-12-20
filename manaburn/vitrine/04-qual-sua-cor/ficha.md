# Ficha · Mana & Burn · Vitrine #04 · «A cor de Magic que você mais gosta» (MB-VIT04)

## Identificação
- ID: MB-VIT04 · formato Vitrine (`padroes/vitrine/`), sem exceções ao formato.
- Estado no registo: EM ANÁLISE (prévia sem voz v2 pronta; vozes por autorizar).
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

## Roteiro v2 (11 falas; `render/plano.py`)
| # | Voz | Fala | Carta |
|---|---|---|---|
| F1 | Burn | A cor de Magic que você mais gosta diz muito sobre você. Um: vermelho, o explosivo. | Lightning Bolt + gancho |
| F2 | Mana | Lightning Bolt. Uma mana, três de dano, agora. Ele não espera nem o combate. | punch-in no texto |
| F3 | Burn | Dois: azul, o controlador. | Counterspell (Alpha) |
| F4 | Mana | Counterspell da primeira edição. Anula a mágica alvo. Desde 1993, a resposta dele é não. | punch-in |
| F5 | Burn | Três: preto, o ambicioso. | Dark Ritual |
| F6 | Mana | Dark Ritual. Paga uma, ganha três. E quer gastar tudo agora. | punch-in |
| F7 | Burn | Quatro: branco, o justiceiro. | Akroma, Angel of Wrath |
| F8 | Mana | Akroma. Proteção contra preto e vermelho: imune justamente a quem ele julga. | punch-in |
| F9 | Burn | Cinco: verde, o apressado. | Birds of Paradise |
| F10 | Mana | Birds of Paradise. Joga no turno um, e no dois já tem mana de qualquer cor. | punch-in |
| F11 | Burn | A: me achei aqui. B: lembrei de um amigo e vou mandar pra ele. | Lightning Bolt a 0,66 + A/B + logo (loop para o quadro 0) |

## Produção
- Pipeline: `render/plano.py` → `render/render.py` (4 processos; base MB-VIT02, só planos normais, punch-in e fim) → `render/audio.py` (trilha `manaburn/musica.mp3` a partir de 8 s) → `render/capa.py`. Kit: `manaburn/kit/vitrine/aura_carta.py` sem mudanças (os cinco tipos já existem).
- Prévia sem voz v2 (tempos estimados a 16 caracteres/s): 51,47 s, −14,1 LUFS, −2,8 dBTP; `qc_video.py --frente manaburn --sem-fecho`: sem problemas (`qc_previa.json`). (v1: 50,07 s.)
- Punch-in por carta no texto que prova (foco vertical: Bolt 0,72 · Alpha 0,71 · Ritual 0,72 · Akroma 0,75 · Birds 0,70; zoom 1,28).
- Trocas visuais v2: 0 · 3,88 · 7,50 · 12,19 · 16,99 · 21,27 · 24,76 · 28,54 · 31,96 · 36,96 · 40,88 · 45,08 · 45,25 · 46,77 · 49,98 s; maior intervalo 5,00 s (≤ 6 s).
- Determinismo: blocos renderizados com `PYTHONHASHSEED` 0–3 e sementes fixas por carta.
- Vozes: por autorizar, uma geração, ~650 créditos (Burn 251 + Mana 375 caracteres). Pronúncias a anotar quando houver voz: Lightning Bolt, Counterspell, Dark Ritual, Akroma, Birds of Paradise; «1993» por extenso no tts e acrescentar as palavras ao mapa `fon` do plano.py.

## Histórico
- 20/12/2026 20:55 UTC: pauta liberada, factos, prévia sem voz, capa e textos. Falta: o fundador ver a prévia e autorizar as vozes.
- 20/12/2026 (v2): cartas trocadas pelas do fundador, falas F4–F10 refeitas, nova prévia sem voz, capa e textos. Falta: ver a prévia v2 e autorizar as vozes.
