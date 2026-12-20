# Ficha · Mana & Burn · Vitrine #04 · «A cor de Magic que você mais gosta» (MB-VIT04)

## Identificação
- ID: MB-VIT04 · formato Vitrine (`padroes/vitrine/`), sem exceções ao formato.
- Estado no registo: EM ANÁLISE (prévia sem voz pronta; vozes por autorizar).
- Pedido do fundador (20/12/2026 20:38 UTC): «Quero um episódio vitrine… comece assim: as cores de Magic que você mais gosta diz muito sobre sua personalidade, 1 vermelho explosivo, 2 azul controlador… explique o porquê e um feedback visual com a carta mais famosa de cada cor ou comandante, o que for melhor para que o episódio gere compartilhamento e views. Refine essa ideia.» Às 20:39: o roteiro Sofá do MB-EP38 «foi negado; quero que seja igual ao que te mandei com seus refinos» → MB-EP38 REJEITADO, esta Vitrine fica no lugar dele.

## Refinamento (o que o Claude decidiu e porquê)
- Cartas mais famosas de cada cor, não comandantes: reconhecimento imediato também fora do Commander (mais views e marcações).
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

## Roteiro (11 falas; `render/plano.py`)
| # | Voz | Fala | Carta |
|---|---|---|---|
| F1 | Burn | A cor de Magic que você mais gosta diz muito sobre você. Um: vermelho, o explosivo. | Lightning Bolt + gancho |
| F2 | Mana | Lightning Bolt. Uma mana, três de dano, agora. Ele não espera nem o combate. | punch-in no texto |
| F3 | Burn | Dois: azul, o controlador. | Counterspell |
| F4 | Mana | Counterspell. Anule a mágica alvo. A resposta dele pra tudo é não. | punch-in |
| F5 | Burn | Três: preto, o ambicioso. | Demonic Tutor |
| F6 | Mana | Demonic Tutor. Paga duas, pega qualquer carta do deck. Ele sempre tem um plano. | punch-in |
| F7 | Burn | Quatro: branco, o certinho. | Swords to Plowshares |
| F8 | Mana | Swords to Plowshares. Exila a sua criatura… e te dá vida de consolo. | punch-in |
| F9 | Burn | Cinco: verde, o apressado. | Llanowar Elves |
| F10 | Mana | Llanowar Elves. Uma mana no turno um, e ele joga um turno à frente. | punch-in |
| F11 | Burn | A: me achei aqui. B: lembrei de um amigo e vou mandar pra ele. | Lightning Bolt a 0,66 + A/B + logo (loop para o quadro 0) |

## Produção
- Pipeline: `render/plano.py` → `render/render.py` (4 processos; base MB-VIT02, só planos normais, punch-in e fim) → `render/audio.py` (trilha `manaburn/musica.mp3` a partir de 8 s) → `render/capa.py`. Kit: `manaburn/kit/vitrine/aura_carta.py` sem mudanças (os cinco tipos já existem).
- Prévia sem voz (tempos estimados a 16 caracteres/s): 50,07 s, −14,1 LUFS, −2,0 dBTP; `qc_video.py --frente manaburn --sem-fecho`: sem problemas (`qc_previa.json`).
- Trocas visuais (cortes, fim do gancho, punch-ins, A/B, logo): 0 · 3,88 · 7,50 · 12,19 · 15,80 · 19,80 · 23,41 · 28,25 · 32,43 · 36,04 · 39,78 · 43,66 · 43,83 · 45,36 · 48,57 s; maior intervalo 4,84 s (≤ 6 s).
- Determinismo: blocos renderizados com `PYTHONHASHSEED` 0–3 e sementes fixas por carta.
- Vozes: por autorizar, uma geração, ~650 créditos (Burn 249 + Mana 356 caracteres). Pronúncias a anotar quando houver voz: Lightning Bolt, Counterspell, Demonic Tutor, Swords to Plowshares, Llanowar Elves.

## Histórico
- 20/12/2026 20:55 UTC: pauta liberada, factos, prévia sem voz, capa e textos. Falta: o fundador ver a prévia e autorizar as vozes.
