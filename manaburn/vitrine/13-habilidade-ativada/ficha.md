# Ficha · Mana & Burn · Vitrine #13 · «Magic sem mistério: habilidade ativada» (MB-VIT13)

## Identificação
- ID editorial: MB-VIT13 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: EM ANÁLISE. Prévia sem voz pronta; **voz à espera de autorização**.
- Pedido do fundador: 01/01/2027 19:53 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB-VIT13».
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
7. Pagamento: aos 18,1 s, corte para a linha; «CUSTO» aos 20,4 s e «EFEITO» aos 21,6 s.

## Roteiro (narrador único: Ibisson) e plano visual (tempos da prévia, estimados)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 3,0 s | Você sabe quando uma habilidade é ativada? | carta inteira, seta nos dois pontos |
| F2 | 3,1 a 5,4 s | Olha essa carta: Viscera Seer. | aproximação à arte, nome |
| F3 | 5,6 a 10,7 s | Você pode sacrificar uma criatura para usar sua habilidade e fazer vidência 1. | Walking Corpse perde a cor e cai; linha marcada; verso levanta: «FICA NO TOPO OU VAI PARA O FUNDO» |
| F4 | 11,0 a 16,2 s | Percebeu? Você escolhe quando ativar, anuncia a habilidade e paga o custo. | «SEMPRE QUE TIVER PRIORIDADE»; «1 ANUNCIA»; «2 PAGA O CUSTO» |
| F5 | 16,4 a 22,3 s | Dica visual: procure os dois pontos! Antes deles está o custo; depois, o efeito. | corte para a linha; CUSTO a vermelho, EFEITO a verde |
| F6 | 22,5 a 25,4 s | Mas e quando você não escolhe ativar nada? | verso de Magic |
| F7 | 25,5 a 28,7 s | Quando a própria partida dispara uma habilidade? | o verso treme e começa a virar sozinho |
| F8 | 28,9 a 32,0 s | É isso que vamos explicar no próximo episódio! | Viscera Seer a 0,66; «ATIVADA: VOCÊ ESCOLHE E PAGA»; «E A OUTRA? PRÓXIMO EPISÓDIO»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma na fala (na voz, «1» escreve-se «um»; `audio/texto_voz.txt`). Só o ecrã acrescenta «sempre que tiver prioridade» e o que é a vidência.

## Rubrica de seleção (SHOWRUNNER §4.2)
| Critério | Resposta |
|---|---|
| Tese central | sim: você decide e paga |
| Originalidade | sim: pauta livre a 01/01/2027 |
| Clareza | sim: a tese está escrita no quadro 0 |
| Progressão | sim: exemplo, passos, dica, pergunta seguinte |
| Evidência | sim: a linha real da carta é marcada quando a fala a cita |
| Ritmo | prévia: maior intervalo entre cortes 4,4 s; repetir a medida com a voz |
| Recompensa | sim: custo e efeito identificados entre os 18 e os 22 s |
| Relevância | sim: dúvida de quem começa; os MB-VIT07 e MB-VIT10 tratam do que vem depois |
| CTA natural | sim: próximo episódio; BINDER Vision só na legenda |

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT11. Nada partilhado mudou.
- Carta a 860 px (80 % da largura, e não 85 %), igual à MB-VIT11, MB-VIT12 e MB-VIT14, para a etiqueta não a tapar; aproximação até 1075 px.
- Cores com função fixa: amarelo = dois pontos; vermelho = custo; verde = efeito; violeta = «ativada» (o mesmo na MB-VIT14).
- Uma carta por vez. As marcas ficam na zona vazia da caixa de texto.
- **Voz:** VOZ IBISSON `oS20b1i76568OLHHI5St` (conferida na conta a 01/01/2027, disponível), `eleven_v4`. **Não gerada, 0 créditos.** Estimativa: 450 a 490 créditos (457 caracteres; as duas últimas Vitrines custaram cerca de 1 crédito por caractere).
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s.
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (PRÉVIA sem voz, `qc.json`; repetir no vídeo final)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 33,17 s, estimada | por confirmar com a voz |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,2 | sim |
| Maior intervalo entre cortes | ≤ 6 s | 4,4 s (28,77 s ao fim) | sim |
| Corte lateral | nenhum | carta no máximo a 1075 de 1080 px | sim |
| Render determinista | igual com sementes diferentes | igual num quadro (21,9 s) | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | sem voz | por medir |
| Legenda sincronizada com a voz | marcas de palavra | sem voz | por medir |

## Por fazer
- Fundador: autorizar a voz. Depois: gerar, montar, repetir o QC, e ele ouvir «Viscera Seer» e «vidência».
- Publicar antes do MB-VIT14.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros (não versionados)
- `/mnt/project-files/manaburn/vitrine/13-habilidade-ativada/`: `PREVIA_sem_voz_MB-VIT13.mp4` (não publicável), capa, textos e `dados_de_render/`.

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg` · [ ] vídeo final
