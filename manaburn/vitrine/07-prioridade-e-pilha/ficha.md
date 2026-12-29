# Ficha · Mana & Burn · Vitrine #07 · «Magic sem mistério: prioridade e pilha» (MB-VIT07)

## Identificação
- ID editorial: MB-VIT07 · formato Mana & Burn · Vitrine (`padroes/vitrine/`), com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (voz autorizada = publicado). **Ainda não saiu no Instagram.**
- Pedido do fundador: 29/12/2026 09:33 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB-VIT07», execução completa com uma geração de voz.
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Frente: Mana & Burn · Vitrine. Classe de conteúdo: leitura de carta / tutorial para iniciante. Complexidade: média.

## Originalidade
- Objeto: prioridade e pilha.
- `python3 comum/ferramentas/memoria.py pauta --objeto "prioridade e pilha (Opt, Consider, Impulse, Think Twice)" --tema "como funcionam a prioridade e a pilha, tutorial para iniciante"` → **LIVRE** (29/12/2026).
- Relações: segue a **MB-VIT06** (o turno; lá aparece «passar a vez», aqui a prioridade dentro do turno). O **MB-EP43** fala da pilha só para contar que o dano de combate deixou de a usar em 2009; aqui ensina-se a pilha de hoje.

## Pesquisa de pauta
- Conceito, cartas e roteiro vieram fechados do fundador. Ângulos para a imagem: (a) lista de texto que se risca; (b) as cartas deitadas e empilhadas como pratos, que entram e saem pelo topo. **Vencedor: b**, porque a comparação da fala 10 passa a ser o próprio movimento.
- Limitações das fontes: ver `fontes.md`.

## Editorial
- Objetivo: ensinar o que é prioridade e em que ordem a pilha resolve. Proposta de valor: quatro respostas seguidas, resolvidas à sua frente.
- Público: iniciantes, e quem joga mas ainda erra a ordem.
- Tese: a última mágica a entrar na pilha é a primeira a resolver.
- Hipótese: uma pergunta com resposta dentro do vídeo leva mais gente a rever do que a MB-VIT06. Sem teste A/B.

## Gancho visual (7 campos)
1. Quadro 0: pilha das quatro cartas com aura azul e «QUEM RESOLVE PRIMEIRO?».
2. Objeto: a pilha.
3. Ação no primeiro segundo: a pilha sai e Opt cai sozinha na base.
4. Som: pancada grave em cada carta que cai.
5. Até 3 s: a segunda carta cai por cima da primeira (2,4 s).
6. Promessa: saber qual das quatro resolve primeiro.
7. Pagamento: 43,8 s, Think Twice recebe o selo RESOLVE; 54,1 s, a ordem completa e DE CIMA PARA BAIXO!

## Roteiro definitivo (narrador único: Ibisson)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 6,8 s | Você joga uma mágica, seu oponente responde, você responde de novo... e agora? Quem resolve primeiro? | a pilha de quatro cartas desmonta-se e volta a montar-se; título QUEM RESOLVE PRIMEIRO? |
| F2 | 7,2 a 16,7 s | Prioridade é simplesmente o direito de agir. Quem tem prioridade pode jogar uma mágica instantânea, ativar uma habilidade ou passar a prioridade. | Opt; a ficha «P» passa entre VOCÊ e OPONENTE; linha «Instant» realçada; as três opções |
| F3 | 17,1 a 21,4 s | Vamos imaginar uma partida. Eu jogo Opt. Ela entra na pilha. | «Seu turno · pilha vazia»; Opt cai na base; «Terreno não usa a pilha» |
| F4 | 22,1 a 26,9 s | Meu oponente tem prioridade e responde com Consider. Ela entra por cima! | você passa; Consider cai por cima de Opt |
| F5 | 27,5 a 31,9 s | Eu recebo prioridade e respondo com Impulse. Mais uma por cima! | o oponente passa; Impulse cai por cima de Consider |
| F6 | 32,5 a 37,6 s | E meu oponente responde com Think Twice! Agora temos quatro mágicas na pilha! | você passa; Think Twice cai no topo; números 1 a 4 |
| F7 | 38,2 a 44,7 s | Agora os jogadores passam a prioridade. Os dois passaram em sequência? Então a mágica do topo resolve primeiro! | os dois passam; Think Twice sobe, leva o selo RESOLVE e sai |
| F8 | 45,5 a 48,1 s | Depois de Think Twice, resolve Impulse. | a prioridade volta, os dois passam, Impulse resolve |
| F8b | 48,9 a 50,3 s | Depois Consider. | igual, Consider resolve |
| F8c | 51,1 a 53,4 s | E por último, lá embaixo, Opt! | igual, Opt resolve; lista 1 a 4 e DE CIMA PARA BAIXO! |
| F9 | 55,1 a 62,7 s | E atenção: depois que uma mágica resolve, os jogadores recebem prioridade novamente. Ainda dá para responder antes da próxima! | repete a primeira resolução devagar; «Nova resposta?»; «Os dois passaram? Resolve a próxima» |
| F10 | 63,2 a 70,7 s | É como uma pilha de pratos: você coloca um em cima do outro e tira primeiro o que está no topo! Agora você entendeu a pilha! | as cartas empilham-se como pratos; a do topo levanta-se e pousa |
| F11 | 71,0 a 73,8 s | Qual dessas quatro você jogaria primeiro? Conta aí! | a pilha do quadro 0, QUAL VOCÊ JOGA PRIMEIRO?, logótipo |

## Alterações ao roteiro de origem
| Pedido | Final | Porquê |
|---|---|---|
| F2 «passar a vez» | «passar **a prioridade**» | «passar a vez» é acabar o turno, e a MB-VIT06 usa-o assim; a missão pede para não confundir prioridade com turno |
| F8 «Depois Think Twice, resolve Impulse» | «Depois **de** Think Twice, resolve Impulse» | faltava a preposição |

As outras falas estão iguais ao pedido.

## Cartas e auras
Impressões e artistas em `cards/FONTES.md`. Aura azul em todas, por trás das cartas. O kit `aura_carta.py` não mudou.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT06. Novo: cartas deitadas em perspetiva, placas com a ficha de prioridade, selo RESOLVE. Nada partilhado mudou.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, velocidade 1.0, 29/12/2026, uma tomada de 67,1 s, **519 créditos**, flow `Bb2OWnCpbMEZ9SinMly7`. Sem efeitos. Só as pausas entre falas são da montagem.
- **Marcas de palavra:** desta vez o ElevenLabs não as devolveu. Vieram de transcrição local grátis (Parakeet TDT 0.6b v3, sherpa-onnx), acertadas pelos silêncios do áudio.
- **Orçamento e licença:** não há teto de créditos nos documentos do estúdio. O saldo e o plano da conta não abriram na ferramenta, por isso a licença comercial não foi conferida; é a mesma conta e a mesma voz da MB-VIT06.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, −22 LUFS nas pausas, 20,9 dB abaixo da voz na fala. Efeitos sintetizados no `audio.py`.
- Exceção pedida: quatro cartas ao mesmo tempo, só neste episódio (`nucleo/DECISOES.md` 29/12/2026).
- Easter egg: nenhum.

## Controlo de qualidade (ficheiro final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps | 1080×1920, 30 | 1080×1920, 30 (2.258 quadros) | sim |
| Codecs | H.264 + AAC 48 kHz | H.264 yuv420p + AAC 48 kHz | sim |
| Duração | 45 a 55 s, pode aumentar pela clareza | 75,27 s | sim, ver nota |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −1,5 | sim |
| Voz menos música | ≥ 20 dB | 20,9 dB | sim |
| Pretos / silêncios | 0 / 0 | 0 / 0 | sim |
| Fecho do scanner | não se usa na Vitrine | ausente | sim, ver nota |
| Quadro 0 | pilha e título legíveis sem som | sim | sim |
| Maior intervalo sem mudança visual | ≤ 3 s | 2,4 s, sem contar a legenda | sim |
| Loop | último quadro liga ao primeiro | mesma pilha no mesmo lugar; muda o título e entra o logótipo | sim |
| Render determinista | igual com `PYTHONHASHSEED` 0 e 77 | 4 de 4 quadros iguais | sim |
| Palavras da narração | iguais ao roteiro | transcrição local da voz: todas | sim |
| `test_vitrine_voz.py` | passa | 7 de 7 | sim |
| P0 / P1 abertos | 0 / 0 | 0 / 0 | sim |

- **Duração:** só a voz, à velocidade 1.0, ocupa 67 s. O resto são pausas para ler cada resolução. Para chegar a 55 s é preciso cortar falas.
- **Fecho:** o comando pedido, sem opções, acusa «fecho do scanner não encontrado». A Vitrine não usa esse fecho (`padroes/vitrine/QC.md`), e por isso o `qc.json` foi feito com `--sem-fecho`, como na MB-VIT06.
- **Corrigido na revisão do primeiro render:** depois de «Nova resposta?», a ficha voltava a você sem o oponente ter passado; agora os dois passam e resolve a próxima. Também se corrigiram o texto grande, que saía da tela ao entrar, e um instante vazio antes dos pratos.

## Por ouvir antes de publicar
- «Opt», «Consider», «Impulse», «Think Twice». Não ouvi o áudio; só o medi e transcrevi. Na mistura com música, a transcrição leu «Considere» uma vez (49,5 s).
- Ritmo e entoação da VOZ IBISSON nas perguntas.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Vídeo: `ManaBurn_Vitrine07_Prioridade_E_Pilha.mp4` · 75,27 s · `/mnt/project-files/manaburn/vitrine/07-prioridade-e-pilha/`
- Capa: `capa.jpg` · nesta pasta e na mesma pasta de entregas

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg` · [x] `manifesto_entrega.md`

## Depois de publicar
- Data, hora e métricas: por preencher.
