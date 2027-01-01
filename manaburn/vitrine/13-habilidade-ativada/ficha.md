# Ficha · Mana & Burn · Vitrine #13 · «Magic sem mistério: habilidade ativada» (MB-VIT13)

## Identificação
- ID editorial: MB-VIT13 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11 (voz autorizada); **ainda não saiu no Instagram**.
- Pedido do fundador: 01/01/2027 19:53 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB-VIT13». Voz autorizada às 20:07 UTC: «Coloque a voz».
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo final.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre regra. Complexidade: baixa. Molde: pergunta, exemplo, dica visual, pergunta para o capítulo seguinte.

## Originalidade
- `memoria.py pauta` (01/01/2027): «Viscera Seer» → **LIVRE**; «habilidade ativada» → **LIVRE**; «Walking Corpse» → **LIVRE**.
- Comparação manual: a Viscera Seer só aparece na lista de deck do MB-EP18, sem destaque; os MB-EP16 e MB-EP20 usam habilidades ativadas dentro de um combo, sem explicar o conceito; a MB-VIT07 explica prioridade e pilha; a MB-VIT10, a ordem das desencadeadas. Nenhum ensina a reconhecer custo e efeito.
- Relações: primeiro de dois capítulos; segue-se o MB-VIT14 (habilidade desencadeada).

## Editorial
- Objetivo: reconhecer uma habilidade ativada numa carta qualquer.
- Tese: uma habilidade ativada acontece porque um jogador decide ativá-la e paga o seu custo.
- Ângulos para a imagem: (a) lista de várias cartas com dois pontos; (b) uma carta só, com a ação mostrada e depois a linha desmontada. **Vencedor: b**, porque o espectador vê o custo a ser pago antes de aprender a palavra.

## Gancho visual (7 campos)
1. Quadro 0: Viscera Seer inteira, com «VOCÊ ATIVA. VOCÊ PAGA.»
2. Objeto: carta real, CMR 658.
3. Ação no primeiro segundo: seta amarela e dois anéis nos dois pontos da habilidade (0,35 s).
4. Som: pancada grave no quadro 0 e estalo na seta (sons da Vitrine, `render/audio.py`).
5. Até 3 s: a habilidade depende de uma ativação.
6. Promessa: aprender a reconhecer o custo e o efeito.
7. Pagamento: aos 17,4 s, corte para a linha; «CUSTO» aos 19,5 s e «EFEITO» aos 20,9 s.

## Roteiro definitivo (narrador único: Ibisson) e plano visual (tempos do vídeo final)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 2,8 s | Você sabe quando uma habilidade é ativada? | carta inteira, seta nos dois pontos |
| F2 | 2,9 a 5,3 s | Olha essa carta: Viscera Seer. | aproximação à arte, nome |
| F3 | 5,5 a 10,5 s | Você pode sacrificar uma criatura para usar sua habilidade e fazer vidência 1. | Walking Corpse perde a cor e cai; linha marcada; verso levanta: «FICA NO TOPO OU VAI PARA O FUNDO» |
| F4 | 10,8 a 15,6 s | Percebeu? Você escolhe quando ativar, anuncia a habilidade e paga o custo. | «SEMPRE QUE TIVER PRIORIDADE»; «1 ANUNCIA»; «2 PAGA O CUSTO» |
| F5 | 15,9 a 21,3 s | Dica visual: procure os dois pontos! Antes deles está o custo; depois, o efeito. | corte para a linha; CUSTO a vermelho, EFEITO a verde |
| F6 | 21,6 a 24,1 s | Mas e quando você não escolhe ativar nada? | verso de Magic |
| F7 | 24,2 a 26,7 s | Quando a própria partida dispara uma habilidade? | o verso treme e começa a virar sozinho |
| F8 | 26,9 a 29,7 s | É isso que vamos explicar no próximo episódio! | Viscera Seer a 0,66; «ATIVADA: VOCÊ ESCOLHE E PAGA»; «E A OUTRA? PRÓXIMO EPISÓDIO»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma na fala (na voz, «1» escreve-se «um»; `audio/texto_voz.txt`). Só o ecrã acrescenta «sempre que tiver prioridade» e o que é a vidência.

## Rubrica de seleção (SHOWRUNNER §4.2)
| Critério | Resposta |
|---|---|
| Tese central | sim: você decide e paga |
| Originalidade | sim: pauta livre a 01/01/2027 |
| Clareza | sim: a tese está escrita no quadro 0 |
| Progressão | sim: exemplo, passos, dica, pergunta seguinte |
| Evidência | sim: a linha real da carta é marcada quando a fala a cita |
| Ritmo | sim: maior intervalo entre cortes 4,1 s |
| Recompensa | sim: custo e efeito identificados entre os 17 e os 21 s |
| Relevância | sim: dúvida de quem começa; os MB-VIT07 e MB-VIT10 tratam do que vem depois |
| CTA natural | sim: próximo episódio; BINDER Vision só na legenda |

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT11. Nada partilhado mudou.
- Carta a 860 px (80 % da largura, e não 85 %), igual à MB-VIT11, MB-VIT12 e MB-VIT14, para a etiqueta não a tapar; aproximação até 1075 px.
- Cores com função fixa: amarelo = dois pontos; vermelho = custo; verde = efeito; violeta = «ativada» (o mesmo na MB-VIT14).
- Uma carta por vez. As marcas ficam na zona vazia da caixa de texto.
- **Voz:** VOZ IBISSON `oS20b1i76568OLHHI5St` `eleven_v4`, uma tomada, **456 créditos** (flow `3vJmXVCo9mv4nvWoKqZ5`; não gerar de novo). Sem efeitos nem mudança de velocidade. Marcas de palavra do próprio ElevenLabs (`audio/words.json`), conferidas com a transcrição local. O `plano.py` só encurta pausas entre frases.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, 22,5 dB abaixo da voz na fala.
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (vídeo final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 30,87 s | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,0 | sim |
| Maior intervalo entre cortes | ≤ 6 s | 4,1 s (17,4 a 21,5 s) | sim |
| Corte lateral | nenhum | carta no máximo a 1075 de 1080 px | sim |
| Render determinista | igual com sementes diferentes | igual num quadro (medido na prévia) | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | 22,5 dB | sim |
| Legenda sincronizada com a voz | marcas de palavra | desvio máximo de 0,2 s face à transcrição local, nas 74 palavras | sim |
| Texto falado | igual ao roteiro | transcrição local da mistura final: todas as palavras. Na voz isolada, leu «evidência» em vez de «vidência» | sim; falta o ouvido do fundador |

## Por fazer
- Fundador: ouvir «Viscera Seer» e «vidência», escrever a aprovação final, publicar e fixar o comentário.
- Publicar antes do MB-VIT14.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- `/mnt/project-files/manaburn/vitrine/13-habilidade-ativada/`: `ManaBurn_Vitrine13_Habilidade_Ativada.mp4`, `capa.jpg`, textos e `dados_de_render/` (voz, marcas e prévia).

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg` · [x] vídeo final
