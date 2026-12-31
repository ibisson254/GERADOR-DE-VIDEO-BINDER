# Ficha · Mana & Burn · Vitrine #09 · «Hexproof não é imortal!» (MB-VIT09)

## Identificação
- ID editorial: MB-VIT09 · formato Mana & Burn · Vitrine (`padroes/vitrine/`), com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (voz autorizada = publicado). **Ainda não saiu no Instagram.**
- Pedido do fundador: 31/12/2026 10:15 UTC, «MISSÃO MASTER — BINDER ORIGINALS · HEXPROOF NÃO É IMORTAL».
- Voz e repetição da Cólera de Deus autorizadas: 31/12/2026 10:24 UTC, opção «Liberar e gerar a voz».
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Frente: Mana & Burn · Vitrine. Classe de conteúdo: leitura de carta / tutorial para iniciante. Complexidade: baixa.

## Originalidade
- `memoria.py pauta --objeto "Hexproof; Cólera de Deus; efeitos globais sobre criaturas" --tema "Hexproof impede ser alvo, mas não impede todos os efeitos"` → **LIVRE** (31/12/2026).
- A mesma auditoria com os nomes das cartas → **BLOQUEADA** só pela Wrath of God (MB-VIT01 e MB-EP48). Exceção do fundador em `nucleo/DECISOES.md` 31/12/2026.
- Leitura manual de todas as frentes: nenhum conteúdo sobre Hexproof. O MB-EP23 só cita o manto (shroud) das Lightning Greaves.
- Relações: segue a **MB-VIT06**, a **MB-VIT07** e a **MB-VIT08** (regras para iniciantes).

## Pesquisa de pauta
- Conceito, estrutura e roteiro-base vieram do fundador. Ângulos para a imagem: (a) lista das quatro mágicas; (b) a mesma criatura morre quatro vezes, cada vez de um jeito. **Vencedor: b**, porque a prova é a criatura com Hexproof a morrer.

## Editorial
- Objetivo: distinguir «não pode ser alvo» de «não pode ser afetado». Público: iniciantes.
- Tese: Hexproof impede ser alvo dos oponentes, não impede todos os efeitos.

## Gancho visual (7 campos)
1. Quadro 0: Slippery Bogle inteiro com aura verde e azul e «HEXPROOF NÃO É IMORTAL!».
2. Objeto: a carta com a palavra «Hexproof».
3. Ação no primeiro segundo: a carta entra com impacto; aos 0,8 s, zoom na palavra «Hexproof».
4. Som: pancada grave no quadro 0.
5. Até 3 s: a palavra marcada na carta e o escudo hexagonal.
6. Promessa: saber como uma criatura com Hexproof morre.
7. Pagamento: 13,0 s, «DESTRUÍDA»; última forma aos 22,1 s; resumo aos 26,2 s, «FOI ALVO? NÃO · FOI AFETADA? SIM».

## Roteiro definitivo (narrador único: Ibisson)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 6,8 s | Hexproof significa que seus oponentes não podem escolher essa permanente como alvo de mágicas ou habilidades. | título; zoom em «Hexproof»; mira que bate no escudo; «NÃO PODE SER ALVO»; «DE NADA QUE O OPONENTE CONTROLA» |
| F2 | 7,1 a 10,0 s | Mas atenção: isso não a torna imortal! | o escudo parte-se; «MAS NÃO É IMORTAL!» |
| F3 | 10,3 a 13,8 s | Ela ainda pode morrer por dano global, se o dano for suficiente, | «4 FORMAS DE MORRER»; Pyroclasm; «2 DE DANO × RESISTÊNCIA 1», «DESTRUÍDA» |
| F3b | 14,1 a 16,9 s | por um efeito global de −X/−X, | Toxic Deluge; o Bogle encolhe, «X = 1: 0/0», «RESISTÊNCIA 0» |
| F3c | 17,2 a 18,8 s | por ter que ser sacrificada, | Innocent Blood; «VOCÊ SACRIFICA», «NÃO ESCOLHE ALVO» |
| F3d | 19,3 a 23,0 s | ou até pela Cólera de Deus, que destrói todas as criaturas! | Wrath of God com a linha marcada; o Bogle estilhaça, «DESTRÓI TODAS», «HEXPROOF NÃO SALVA» |
| F4 | 23,4 a 25,6 s | Nenhum deles escolhe a criatura como alvo. | «FOI ALVO? NÃO», «FOI AFETADA? SIM» |
| F5 | 26,6 a 31,7 s | Resumindo: Hexproof impede ser alvo. Não impede todos os efeitos! | a mira volta a bater no escudo; «HEXPROOF ≠ IMORTAL» e o logótipo |

## Alterações ao roteiro de origem
| Pedido | Final | Porquê |
|---|---|---|
| «por dano global» | «por dano global, se o dano for suficiente» | o pedido proíbe dizer que o dano global mata sempre |
| «por um efeito de menos X, menos X» | «por um efeito global de menos X, menos X» | o exemplo é global |
| (sem fala) | «Nenhum deles escolhe a criatura como alvo.» | liga os quatro exemplos à diferença entre alvo e efeito, e leva a duração aos 30 a 35 s |

Na voz, «−X/−X» foi escrito «menos xis, menos xis».

## Cartas e auras
| Carta | Impressão | Artista | Aura | Momentos a 100 % |
|---|---|---|---|---|
| Slippery Bogle | UMA 223, 2018 | Jesper Ejsing | verde + azul | zoom em «Hexproof», mira no escudo |
| Pyroclasm | A25 146, 2018 | John Avon | vermelho | nenhum |
| Toxic Deluge | CMM 191, 2023 | Svetlin Velinov | preto | nenhum |
| Innocent Blood | EMA 94, 2016 | Carl Critchlow | preto | nenhum |
| Wrath of God | 2XM 39, 2020 | Kev Walker | branco | nenhum |

- Largura: 85 % com zoom em «Hexproof»; 77 % nas mágicas e 64 % nas cenas da criatura, para a etiqueta e o título não taparem a carta. Só uma carta de cada vez no vídeo inteiro.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT08. Novo: escudo hexagonal, mira, quatro mortes. Nada partilhado mudou.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, 31/12/2026, uma tomada de 30,96 s, **230,5 créditos**, flow `6B0H4EzNS4zvXpERDgeN`. Sem efeitos e sem mudança de velocidade; só mudou a pausa entre falas. Marcas de palavra do próprio ElevenLabs.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, −22 LUFS nas pausas, 22,5 dB abaixo da voz na fala. Efeitos sintetizados no `audio.py`, 8 dB mais baixos durante a fala.
- Easter egg: nenhum.

## Controlo de qualidade (ficheiro final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | 1080×1920, 30 (981 quadros) | sim |
| Codecs | H.264 + AAC 48 kHz | H.264 yuv420p + AAC 48 kHz | sim |
| Duração | 30 a 35 s | 32,70 s | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,5 | sim |
| Voz menos música | ≥ 20 dB | 22,5 dB | sim |
| Pretos / silêncios | 0 / 0 | 0 / 0 | sim |
| Fecho do scanner | não se usa na Vitrine | ausente (`--sem-fecho`) | sim |
| Quadro 0 | carta e título legíveis sem som | sim | sim |
| Loop | último quadro na composição do quadro 0 | mesma carta e lugar; mudam o título e o logótipo | sim |
| Transcrição local da mistura | igual ao roteiro | todas as frases batem; erros de leitura: «a torna», «Cólera» e o 2.º «Hexproof» | sim, falta ouvido humano |

- **Corrigido na revisão:** a trilha tapava a palavra «alvo»; os cantos do escudo estavam abertos; o logótipo encostava ao crédito; «O DONO SACRIFICA» passou a «VOCÊ SACRIFICA» (quem sacrifica é quem controla).

## Por ouvir antes de publicar
- «Hexproof» (duas vezes), «menos xis, menos xis» e «Cólera». O áudio foi medido e transcrito, não ouvido por uma pessoa.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Vídeo: `ManaBurn_Vitrine09_Hexproof_Nao_E_Imortal.mp4` · 32,70 s · `/mnt/project-files/manaburn/vitrine/09-hexproof-nao-e-imortal/`
- Capa: `capa.jpg` · nesta pasta e na mesma pasta de entregas

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg`

## Depois de publicar
- Data, hora e métricas: por preencher.
