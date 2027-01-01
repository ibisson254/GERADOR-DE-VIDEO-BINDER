# Ficha · Mana & Burn · Vitrine #14 · «Magic sem mistério: habilidade desencadeada» (MB-VIT14)

## Identificação
- ID editorial: MB-VIT14 (dado pelo fundador; livre no registo, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: EM PRODUÇÃO. **Prévia sem voz entregue; não publicável.**
- Pedido do fundador: 01/01/2027 19:53 UTC, «MISSÃO MASTER» do MB-VIT14.
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo com voz.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre uma regra. Complexidade: baixa. Molde: contraste com o capítulo anterior, demonstração, comparação.

## Originalidade
- `memoria.py pauta --objeto "Soul Warden" --tema "habilidade desencadeada"` → **LIVRE** (01/01/2027). Gigantosaurus: **LIVRE**. A primeira escolha para a criatura que entra, Runeclaw Bear, estava bloqueada pelo MB-VIT08 e foi trocada.
- Comparação manual: a MB-VIT10 usa habilidades desencadeadas, mas ensina a ordem entre jogadores (APNAP); a MB-VIT07 ensina prioridade e pilha. Nenhuma ensina o que é uma desencadeada nem como a reconhecer.
- Viscera Seer é a carta da MB-VIT13 e volta de propósito, na mesma impressão, como ligação pedida.

## Editorial
- Objetivo: reconhecer uma habilidade desencadeada e não a confundir com uma ativada.
- Tese: uma habilidade desencadeada dispara quando acontece o evento descrito na própria habilidade.
- Ângulos para a imagem: (a) lista de exemplos de «quando», «sempre que» e «no início»; (b) um só evento, visto do princípio ao fim. **Vencedor: b**, porque mostra a diferença entre disparar e resolver.

## Gancho visual (7 campos)
1. Quadro 0: Soul Warden inteira, «ACONTECEU. DISPAROU!».
2. Objeto: Soul Warden, Modern Masters 2017 (MM3 24).
3. Ação no primeiro segundo: a Soul Warden recua e o Gigantosaurus entra aos 0,55 s.
4. Som: pancada grave na entrada, tom no disparo.
5. Até 3 s: «O EVENTO» e «O DISPARO», escritos por baixo de cada carta (0,8 s).
6. Promessa: perceber a diferença entre os dois tipos.
7. Pagamento: entrada da criatura, disparo, pilha e vida de 40 para 41; comparação lado a lado a seguir.

O texto do quadro 0 não repete a fala 1 porque a missão pede as duas coisas: esta mensagem e a ligação ao episódio anterior no início.

## Roteiro definitivo (narrador único: Ibisson) e plano visual (tempos da prévia, estimados)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 3,6 s | No episódio anterior, você escolhia ativar a habilidade. | gancho; Viscera Seer, «ATIVADA: VOCÊ ESCOLHE», custo marcado a vermelho |
| F1b | 3,9 a 5,9 s | Mas essa aqui funciona diferente! | a Viscera Seer vira e fica a Soul Warden; «DESENCADEADA: DISPARA SOZINHA» |
| F2 | 6,2 a 7,6 s | Essa é a Soul Warden. | aproximação à arte; «OLHE O TEXTO DELA» |
| F3 | 8,0 a 11,2 s | Sempre que outra criatura entra no campo de batalha, | condição marcada a amarelo; «SEMPRE QUE… = A CONDIÇÃO»; o Gigantosaurus entra |
| F3b | 11,3 a 12,7 s | a habilidade dispara. | a Soul Warden pulsa; «DISPAROU!» |
| F4 | 13,1 a 15,3 s | Você não paga um custo para ativar. | «NINGUÉM ATIVOU»; carimbo «SEM CUSTO DE ATIVAÇÃO» |
| F4b a F4d | 15,6 a 19,9 s | O evento aconteceu, a habilidade disparou e vai para a pilha. | «1. EVENTO 2. DISPARO 3. PILHA»; a habilidade desce para a pilha; vida em 40 |
| F5 | 20,3 a 23,3 s | Quando ela resolve, você ganha 1 ponto de vida. | «SÓ QUANDO RESOLVE»; sai da pilha; +1 de vida, 41 |
| F6 | 24,0 a 25,4 s | A diferença é simples: | «QUAL É A DIFERENÇA?» |
| F6b | 25,6 a 26,7 s | uma você ativa; | as duas cartas; «ATIVADA: VOCÊ DECIDE E PAGA O CUSTO» |
| F6c | 26,9 a 29,6 s | a outra é desencadeada por um acontecimento. | «DESENCADEADA: ACONTECE O EVENTO E ELA DISPARA» |
| F7 | 30,0 a 32,6 s | Agora você já consegue reconhecer as duas! | «PROCURE NO TEXTO»: custo : efeito = ativada; quando, sempre que, no início = desencadeada; logótipo |

## Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| «sua habilidade dispara e você ganha 1 ponto de vida» | «a habilidade dispara.» e, depois da pilha, «Quando ela resolve, você ganha 1 ponto de vida.» | juntos, davam a entender que a vida chega no disparo; a própria missão pede para não o dizer (603.2, 608.1) |
| «Essa é a Soul Warden. Sempre que…, sua habilidade» | «a habilidade» | «sua» podia ler-se como «de você» |

O resto é igual ao do fundador.

## Cartas e auras
| Carta | Impressão | Artista | Aura |
|---|---|---|---|
| Soul Warden | MM3 24, 2017 | Randy Gallegos | branco |
| Gigantosaurus | M19 185, 2018 | Jonathan Kuo | verde |
| Viscera Seer | CMR 658, 2020 | John Stanko | preto |

**Duas cartas ao mesmo tempo** no gancho, na demonstração e na comparação, porque a missão pede «outra criatura entra em cena» e a comparação visual. Nas outras cenas, uma só, a 860 px como nas MB-VIT11 a 13.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT12, com as mesmas medidas. Novo: par de cartas, pulso do disparo, pilha com contador de vida. Nada partilhado mudou.
- **Voz:** por gerar, à espera de autorização. Estimativa do ElevenLabs a 01/01/2027: **467 créditos** (467 caracteres, `oS20b1i76568OLHHI5St`, `eleven_v4`, uma tomada; flow `ZeO3lK2SiEMqSjNZ3PDe`, vazio). Texto: `audio/texto_voz.txt`.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s. Easter egg: nenhum. Sem A/B: o roteiro não tem pergunta de escolha.
- **Depende da MB-VIT13:** a fala 1 e a comparação só fazem sentido se ela sair antes e mantiver a Viscera Seer.

## Controlo de qualidade (prévia sem voz, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 34,33 s (estimada; a voz real decide) | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,0, só trilha e efeitos | por repetir com voz |
| Maior intervalo entre cortes | ≤ 6 s | 4,7 s (15,5 a 20,2) | sim |
| Texto Oracle e regras | fonte oficial | iguais | sim |
| Render determinista | igual com sementes diferentes | igual em 3 quadros | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Cortes laterais | carta inteira | sim, também na aproximação (1.049 px) | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música, sincronia da voz | ≥ 20 dB | **não medido: não há voz** | por fazer |

## Por ouvir antes de publicar
- «Soul Warden», «desencadeada» e a pausa antes de «a habilidade dispara».

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Prévia: `PREVIA_sem_voz_MB-VIT14.mp4` · 34,33 s · `/mnt/project-files/manaburn/vitrine/14-habilidade-desencadeada/` (dados do render em `dados_de_render/`)
- Capa: `capa.jpg` · nesta pasta e na mesma pasta de entregas
- Vídeo final: por fazer, depois da voz.

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg`

## Depois de publicar
- Data, hora e métricas: por preencher.
