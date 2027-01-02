# Ficha · Mana & Burn · Vitrine #15 · «O custo também dispara habilidades?» (MB-VIT15)

## Identificação
- ID editorial: MB-VIT15 (dado pelo fundador; livre no registo a 02/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (voz autorizada = publicado); **não saiu no Instagram**.
- Pedido do fundador: 02/01/2027 09:50 UTC, «PROMPT MASTER» da MB-VIT15. Print do comentário às 10:02 («Tem que colocar esse comentário»).
- Voz autorizada: 02/01/2027 10:37 UTC, para os dois vídeos («pode botar a voz nessa e faça um novo para postar no Reels», «pode colocar a voz também nesse que você fez. Vou postar nos stories»).
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo com voz.**

## Originalidade
- `memoria.py pauta --objeto "Lembas, Fanatical Offering" --tema "sacrifício como custo dispara habilidade, pilha"` → **LIVRE** (02/01/2027).
- Continua a MB-VIT07 (pilha), a MB-VIT13 (ativada) e a MB-VIT14 (desencadeada). Nova aqui: o gatilho que nasce durante o pagamento e espera.

## Editorial
- Tese: pagar um custo pode disparar uma habilidade, que espera o fim da conjuração e resolve primeiro.
- Classe: regra / tutorial, com participação da comunidade. Complexidade: média.

## Gancho visual (7 campos, Reels)
1. Quadro 0: a pilha inclinada, Lembas por cima da Fanatical Offering, «O CUSTO TAMBÉM DISPARA?» e «QUEM RESOLVE PRIMEIRO?».
2. Objeto: as duas cartas empilhadas.
3. Ação no primeiro segundo: a carta de cima salta e brilha aos 0,35 s.
4. Som: pancada grave e tom.
5. Até 3 s: o comentário real, aos 1,3 s.
6. Promessa: saber qual resolve primeiro.
7. Pagamento: o gatilho deita-se no topo (F4c) e resolve primeiro (F5).

## Os dois vídeos
| | Reels | Stories |
|---|---|---|
| Duração | 31,8 s (máximo pedido: 35 s) | 49,7 s |
| Roteiro | novo, cortado, a pedido do fundador | o do fundador, sem mudar uma palavra |
| Pilha | inclinada, uma carta por baixo da outra, como na MB-VIT07 e na MB-VIT10 (pedido de 10:37 UTC) | de frente, a da prévia A |

Falas e tempos: `roteiro_temporizado.md`. As falas do Reels mudaram: falta o fundador confirmá-las ao ouvir.

## Rubrica do gancho (SHOWRUNNER §4.1, prevista, 1 a 5)
Relevância visual 5 · impacto 4 · clareza 4 · curiosidade 4 · pagamento 5 · identidade 5. Medida nos quadros do Reels: igual.
Rubrica de seleção: não se aplica, o tema e o roteiro vieram do fundador.

## Comentário da comunidade
Recorte do print real, sem edição (foto, @, texto). Só os cantos foram arredondados e entrou uma moldura amarela. `comentarios/minhascartinhasmtg.png`.

## Cartas e auras
`cards/FONTES.md`. Uma carta dominante por cena; na compra, a ficha de Mapa domina e os dois versos ficam pequenos.

## Produção
- Pipeline `render/plano.py <trabalho> [integral|reel]` → `render.py` → `audio.py` → `capa.py`. `render/cenas_reel.py` tem as cenas da pilha inclinada, com as poses da MB-VIT10 para duas cartas.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, 02/01/2027, uma tomada por vídeo (não gerar de novo): Reels 28,56 s, **445 créditos**, flow `53EOxpt93PmsDbauzLs7`; Stories 47,12 s, **772 créditos**, flow `Y6paDR4Csd0Wk4XE51A9`. Total: 1.217. Sem efeitos nem mudança de velocidade. Marcas de palavra do ElevenLabs.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, 22,5 dB abaixo da voz na fala. Easter egg: nenhum.

## Controlo de qualidade (ficheiros finais, `qc.json`)
| Critério | Alvo | Reels | Stories |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | sim | sim |
| Duração | ≤ 35 s no Reels | 31,8 s | 49,7 s |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,3 | −14,0 / −2,3 |
| Voz menos música | ≥ 20 dB | 22,5 dB | 22,5 dB |
| Maior intervalo entre planos | ≤ 6 s | 4,0 s | 4,8 s |
| Cortes laterais | carta inteira | sim | sim |
| Loop | volta ao quadro 0 | mesma composição | mesma carta |
| Fecho do scanner | não se usa | ausente | ausente |

Retenção: quadro 0 com Magic, som em cada revelação. Visto em quadros do ficheiro final, um por segundo; a voz foi medida, não ouvida por uma pessoa nem transcrita.

## Por ouvir antes de publicar
«Lembas», «Fanatical Offering», «desencadeada» e «grimório».

## Ficheiros finais (não versionados)
- Vídeos: `ManaBurn_Vitrine15_REELS.mp4` (31,8 s) e `ManaBurn_Vitrine15_STORIES.mp4` (49,7 s) · entregues na conversa de 02/01/2027 (projeto «Binder Marketing»; `/mnt/project-files` não existia nessa sessão)
- Capa do Reels: `capa.jpg`, nesta pasta

## Pacote de publicação
- [x] `legenda.txt` (texto do fundador; acrescentados só créditos e hashtags) · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg` · [x] vídeos com voz

## Depois de publicar
- Convite de collab a @minhascartinhasmtg, se o fundador quiser. Data, hora e métricas: por preencher.

## Versão Korvold (final, substitui o vídeo longo)
- Pedido do fundador, 02/01/2027 16:37 UTC: citar e agradecer o seguidor, cartas mais coloridas e conhecidas, dúvida real da comunidade, ganchos visuais, explicação mais simples; pode ser um pouco mais longo.
- Cartas: Korvold, Harrow, Mayhem Devil e os terrenos de John Avon. Fontes 7 a 11 em `fontes.md`.
- Ganchos: terreno sacrificado e «DISPAROU!» nos primeiros 3 s; enquete A/B «QUEM RESOLVE PRIMEIRO?», respondida só na F7; contador 4/4 que passa a 5/5; pergunta no fim.
- Agradecimento falado e print real do comentário.
- Voz autorizada: 02/01/2027 16:49 UTC, «Coloque a voz», com o roteiro mostrado. ElevenLabs, `oS20b1i76568OLHHI5St`, `eleven_v4`, uma tomada de 45,2 s, **694 créditos**, flow `A2F0oQupFEJzXk7BsDmz`. Não gerar de novo.
- Final: 50,5 s, −14,0 LUFS, pico −2,2 dBTP, voz 22,5 dB acima da música, maior plano 5,7 s. Visto em quadros do ficheiro final; a voz não foi ouvida nem transcrita. `render/cenas_korvold.py`, `audio/plano_korvold.json`.
- Ficheiros: `ManaBurn_Vitrine15_Korvold.mp4`, entregue na conversa (não versionado) · capa `capa_korvold.jpg` · `legenda_korvold.txt` · `comentario_fixado_korvold.txt`.
- **Aprovação do fundador: por escrever, depois de ouvir.** Pronúncia a confirmar: «Korvold», «Harrow», «Mayhem Devil», «MTG».
