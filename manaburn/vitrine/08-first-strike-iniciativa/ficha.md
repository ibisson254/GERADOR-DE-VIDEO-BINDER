# Ficha · Mana & Burn · Vitrine #08 · «First Strike: bate primeiro!» (MB-VIT08)

## Identificação
- ID editorial: MB-VIT08 · formato Mana & Burn · Vitrine (`padroes/vitrine/`), com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (voz autorizada = publicado). **Ainda não saiu no Instagram.**
- Pedido do fundador: 30/12/2026 09:55 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MANA & BURN · VITRINE — FIRST STRIKE / INICIATIVA».
- Voz autorizada: 30/12/2026 10:00 UTC, opção «Gerar a voz agora» (cerca de 215 créditos).
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Frente: Mana & Burn · Vitrine. Classe de conteúdo: leitura de carta / tutorial para iniciante. Complexidade: baixa.

## Originalidade
- Objeto: First Strike (iniciativa).
- `memoria.py pauta --objeto "First Strike" --tema "iniciativa"` e a mesma auditoria com nomes de cartas → **LIVRE** (30/12/2026).
- Relações: segue a **MB-VIT06** (o combate dentro do turno) e a **MB-VIT07** (a pilha). O **MB-EP43** fala do dano de combate de antes de 2009; aqui é a regra de hoje.

## Pesquisa de pauta
- Conceito e roteiro-base vieram do fundador. Ângulos para a imagem: (a) duas barras de vida; (b) duas cartas em duelo com as duas etapas sempre à vista. **Vencedor: b**, porque a etapa é a regra e fica no ecrã enquanto a ação acontece.

## Editorial
- Objetivo: ensinar uma regra em menos de 30 s, percebida também sem som.
- Público: iniciantes. Tese: a iniciativa causa dano numa etapa anterior, e quem morre aí não revida.

## Gancho visual (7 campos)
1. Quadro 0: Cavaleiro Sangüinário com aura vermelha e «BATE PRIMEIRO!».
2. Objeto: a carta com iniciativa.
3. Ação no primeiro segundo: a carta entra com impacto e a legenda começa.
4. Som: pancada grave no quadro 0 e lâmina no golpe.
5. Até 3 s: a segunda carta entra e é cortada (2,3 s).
6. Promessa: saber como se destrói uma criatura sem receber dano.
7. Pagamento: 16,3 s, «2 DE DANO»; 17,6 s, «DESTRUÍDA»; 23,6 s, «FORA DO COMBATE».

## Roteiro definitivo (narrador único: Ibisson)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 4,3 s | Como uma criatura destrói outra antes mesmo de receber dano? | cavaleiro com «BATE PRIMEIRO!»; o urso entra, é cortado e cai; selo «DANO SOFRIDO: 0» |
| F2 | 4,4 a 10,8 s | Isso é First Strike, ou iniciativa! A criatura causa dano primeiro, numa etapa especial. | carta grande, «Iniciativa» marcada no texto, «FIRST STRIKE = INICIATIVA»; depois as duas etapas, com a 1 acesa |
| F3 | 11,0 a 20,2 s | Olha só: uma 2/2 com iniciativa enfrenta outra 2/2. Ela causa 2 de dano primeiro e destrói a outra antes que ela revide! | duelo 2/2 com iniciativa contra 2/2 sem iniciativa; golpe, «2 DE DANO», «DESTRUÍDA», «NÃO REVIDA» |
| F4 | 20,4 a 25,0 s | Depois vem o dano normal, mas a criatura destruída já saiu do combate! | acende a etapa 2; o urso sai, «FORA DO COMBATE», «CAUSA 0 DE DANO»; o cavaleiro «SOBREVIVE» |
| F5 | 25,2 a 28,7 s | Quem tem iniciativa bate primeiro! Você usa no seu deck? | cavaleiro sozinho, «BATE PRIMEIRO!», depois «USA NO SEU DECK?» e o logótipo |

## Alterações ao roteiro de origem
O roteiro-base dava cerca de 32 s só de voz; o teto é 30 s. Só se encurtou, sem mudar a regra.

| Pedido | Final |
|---|---|
| F1 «Você sabe como uma criatura pode destruir outra antes mesmo de receber dano?» | «Como uma criatura destrói outra antes mesmo de receber dano?» |
| F2 «Ela faz a criatura causar dano primeiro, numa etapa especial do combate.» | «A criatura causa dano primeiro, numa etapa especial.» |
| F3 «uma criatura 2/2 … destrói a adversária antes que ela consiga revidar!» | «uma 2/2 … destrói a outra antes que ela revide!» |
| F4 «Depois vem o dano normal. Mas a criatura…» | «Depois vem o dano normal, mas a criatura…» |
| F5 «Resumindo: quem tem… Você usa essa habilidade no seu deck?» | «Quem tem… Você usa no seu deck?» |

Na voz, «2/2» foi escrito «dois-dois».

## Cartas e auras
| Carta | Impressão | Artista | Aura | Momentos a 100 % |
|---|---|---|---|---|
| Blood Knight | PLC 115, 2007, português | Matt Cavotta | vermelho | golpes, «iniciativa», sobrevivência |
| Runeclaw Bear | M12 193, 2011, português | Jesper Ejsing | verde | nenhum |

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT07. Novo: investida com corte da lâmina, barras das duas etapas, contorno do lugar vazio. Nada partilhado mudou.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, 30/12/2026, uma tomada de 28,72 s, **208,5 créditos**, flow `q1KjiIW1n8PZNSAys7Ge`. Sem efeitos e sem mudança de velocidade; só se encurtaram os silêncios entre falas. Marcas de palavra do próprio ElevenLabs.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, −22 LUFS nas pausas, 21,2 dB abaixo da voz na fala. Efeitos sintetizados no `audio.py`.
- Duas cartas ao mesmo tempo no gancho e no duelo (secção 6 do pedido).
- Easter egg: nenhum.

## Controlo de qualidade (ficheiro final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | 1080×1920, 30 (884 quadros) | sim |
| Codecs | H.264 + AAC 48 kHz | H.264 yuv420p + AAC 48 kHz | sim |
| Duração | ≤ 30 s | 29,47 s | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,4 | sim |
| Voz menos música | ≥ 20 dB | 21,2 dB | sim |
| Pretos / silêncios | 0 / 0 | 0 / 0 | sim |
| Fecho do scanner | não se usa na Vitrine | ausente | sim, ver nota |
| Quadro 0 | carta e título legíveis sem som | sim | sim |
| Loop | último quadro liga ao primeiro | mesma carta no mesmo lugar; muda o título e sai o logótipo | sim |
| Render determinista | igual com `PYTHONHASHSEED` 0 e 77 | 3 de 3 quadros iguais | sim |
| Palavras da narração | iguais ao roteiro | transcrição local da mistura final: todas | sim |
| `test_vitrine_voz.py` | passa | 7 de 7 | sim |
| P0 / P1 abertos | 0 / 0 | 0 / 0 | sim |

- **Fecho:** o comando do pedido, sem opções, acusa «fecho do scanner não encontrado». A Vitrine não usa esse fecho (`padroes/vitrine/QC.md`), por isso o `qc.json` foi feito com `--sem-fecho`, como na MB-VIT06 e na MB-VIT07.
- **Corrigido na revisão:** a caixa «FIRST STRIKE» tapava o nome da carta; o urso caído tapava o texto; um quadro quase vazio antes do duelo; páginas de legenda com uma palavra só.

## Por ouvir antes de publicar
- «First Strike» e «dois-dois». O áudio foi medido e transcrito, não ouvido por uma pessoa.
- Nomes das cartas, só no ecrã: Blood Knight («blãd náit»), Runeclaw Bear («rúnkló bér»).

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Vídeo: `ManaBurn_Vitrine08_First_Strike_Iniciativa.mp4` · 29,47 s · `/mnt/project-files/manaburn/vitrine/08-first-strike-iniciativa/`
- Capa: `capa.jpg` · nesta pasta e na mesma pasta de entregas

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg`

## Depois de publicar
- Data, hora e métricas: por preencher.
