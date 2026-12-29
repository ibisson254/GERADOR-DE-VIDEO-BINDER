# Ficha · Mana & Burn · Vitrine #06 · «Magic sem mistério: como funciona um turno?» (MB-VIT06)

## Identificação
- ID editorial: MB-VIT06 · formato Mana & Burn · Vitrine (`padroes/vitrine/`). Primeiro episódio com a regra da VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (voz autorizada = publicado). **Ainda não saiu no Instagram.**
- Pedido do fundador: 29/12/2026 01:38 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB‑VIT · MAGIC SEM MISTÉRIO», execução completa com a voz autorizada.
- **Aprovação final do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Frente: Mana & Burn · Vitrine. Classe de conteúdo: leitura de carta / tutorial para iniciante. Complexidade: média.

## Originalidade
- Objeto: a estrutura do turno de Magic.
- `python3 comum/ferramentas/memoria.py pauta --objeto "estrutura do turno de Magic (fases e etapas)" --tema "como funciona um turno, tutorial para iniciante"` → **LIVRE** (29/12/2026).
- Relações: nenhuma peça anterior ensina o turno.

## Pesquisa de pauta
- Tema, título e roteiro de base vieram do fundador. Ângulos comparados: (a) explicar as fases com texto; (b) jogar um turno inteiro com cartas reais, cada fase com a sua ação. **Vencedor: b**, porque quem nunca jogou vê o que a mão faz em cada momento, e o fim volta à carta virada do começo.
- Limitações das fontes: ver `fontes.md`.

## Editorial
- Objetivo: ensinar a ordem do turno a quem nunca jogou. Proposta de valor: um turno completo, jogado à sua frente, em 47 segundos.
- Público: iniciantes, e o amigo que os ensina.
- Tese: o turno tem sempre a mesma ordem, e cada fase tem uma coisa para fazer.
- Hipótese: peça para salvar e mandar a um amigo tem mais salvamentos e partilhas do que uma peça de carta. Sem teste A/B.

## Gancho visual (7 campos)
1. Quadro 0: Fire Elemental virada, com aura vermelha, e «MAGIC SEM MISTÉRIO / COMO FUNCIONA UM TURNO?».
2. Objeto: a carta deitada, a posição que baralha quem começa.
3. Ação no primeiro segundo: a carta assenta (1,05 → 1) e a legenda entra palavra a palavra.
4. Som: boom grave no quadro 0; estalo em «atenção».
5. Até 3 s: a carta treme em «perdido» (2,3 s) e surgem «COMPRA? COMBATE? DESCARTE?».
6. Promessa: no fim, você sabe a ordem do turno.
7. Pagamento: 7,3 s, as cartas desviram; 40,3 s, a lista das cinco fases.

O título não repete a fala 1 à letra, porque o fundador fixou os dois. A fala aparece legendada por cima.

## Roteiro definitivo (narrador único: Ibisson)
| # | Fala | O que se vê |
|---|---|---|
| F1 | Começou a jogar Magic e ainda fica perdido na hora do seu turno? Então presta atenção! | carta virada a tremer, dúvidas |
| F2 | Primeiro, você desvira suas cartas, resolve os efeitos de manutenção e compra uma carta. | três cartas ficam em pé; o Ram dá +1 vida; a carta sai do grimório e vira Mountain |
| F3 | Agora é hora de jogar um terreno, baixar criaturas e preparar sua estratégia! | a Mountain assenta e dá mana; a mana paga o Swab Goblin |
| F4 | Chegou a pancadaria! Você declara seus atacantes, seu oponente escolhe os bloqueadores e depois vem o dano! | dois atacantes viram e avançam; o urso bloqueia e morre; 20 → 18 |
| F5 | Sobreviveu? Ainda pode jogar mágicas e preparar sua defesa! | Fire Elemental sobrevive; entra a Gleaming Barrier |
| F6 | Resolve os efeitos finais e, se estiver acima do limite de mão, descarta até chegar ao máximo permitido. Depois passa a vez! | o goblin cria uma ficha; 8 → 7 cartas; a mão do oponente entra |
| F7 | Pronto! Agora você já conhece a ordem do seu turno. Salva e manda para aquele amigo que está começando! | lista das cinco fases; carta virada, chamada e logótipo |

## Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| «jogar terrenos» | «jogar **um terreno**» | o normal é um por turno; o plural ensinava errado |
| «descarta até o máximo permitido» | «descarta até **chegar ao** máximo permitido» | podia entender-se «descarta o máximo que puder» |

## Cartas e auras
Impressões e artistas em `cards/FONTES.md`. Auras: vermelho (Fire Elemental, Mountain, goblins), branco (Ram), verde (Bear Cub), incolor (Barrier e verso). O kit `aura_carta.py` não mudou; a Mountain usa a aura da cor de mana que gera.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT04 (base MB-VIT01 v2). Novo: `carta()` com rotação, viragem e contorno no texto, e uma função de cena por ação. Nada partilhado mudou.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, 29/12/2026, uma tomada de 42,9 s, **328 créditos**, flow `Eljehl8YT7CZpBFAar7c`. Sem tags, sem efeitos e sem mudança de velocidade. Grafia só da voz: «Médjic».
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, −22 LUFS nas pausas, 20,9 dB abaixo da voz na fala. Efeitos sintetizados no `audio.py`.
- Exceção pedida: planos com 2 ou 3 cartas e verso oficial (`nucleo/DECISOES.md` 29/12/2026).
- Easter egg: nenhum.

## Controlo de qualidade (ficheiro final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | 1080×1920, 30 (1.424 quadros) | sim |
| Duração | 40 a 45 s, ajustável | 47,47 s | sim, ver nota |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −1,9 | sim |
| Voz menos música | ≥ 20 dB | 20,9 dB | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Quadro 0 | carta e título legíveis sem som | sim | sim |
| Descoberta | ≤ 3 s | 2,3 s | sim |
| Pagamento do gancho | campo 7 | 7,3 s e 40,3 s | sim |
| Maior intervalo sem mudança visual | ≤ 6 s | 2,9 s | sim |
| Retenção | quadro 0 com Magic, mudança ≤ 3 s, som em cada revelação | cumpre | sim |
| Render determinista | igual com `PYTHONHASHSEED` 0 e 77 | 4 de 4 quadros iguais | sim |
| Palavras da narração | iguais ao roteiro | transcrição local (Whisper small, grátis): todas, menos «Magic», lida «Médic» | por ouvir |
| P0 / P1 abertos | 0 / 0 | 0 / 0 | sim |

Nota sobre a duração: os 2,5 s acima do alvo são pausas para ler a compra e o resultado do combate.

Regressão: `comum/qc/test_vitrine_voz.py` (Sofá e Paradoxo com as vozes e a trilha de origem); em `series.yaml` só houve linhas acrescentadas; nenhum ficheiro dos motores do Sofá ou do Paradoxo mudou.

## Por ouvir antes de publicar
- «Magic» (0,9 s): grafia do estúdio («Médjic»), mas a transcrição local leu «Médic». Não ouvi o áudio; só o medi e transcrevi.
- Ritmo e entoação da VOZ IBISSON nas exclamações.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Vídeo: `ManaBurn_Vitrine06_Como_Funciona_Um_Turno.mp4` · 47,47 s · `/mnt/project-files/manaburn/vitrine/06-como-funciona-um-turno/`
- Capa: `ManaBurn_Vitrine06_Capa.png` · mesma pasta

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md`

## Depois de publicar
- Data, hora e métricas: por preencher.
