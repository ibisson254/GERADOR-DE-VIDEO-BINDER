# LL-INT01 · Folha de sincronização da música (para o fundador, no Instagram)

Vídeo: `LL-INT01_COMUNIDADE_NAO_E_CAMAROTE_FINAL.mp4` · 28,47 s · 30 fps · **sem faixa de áudio** (conferido com ffprobe e `qc_video.py`).
Música: áudio original de *Baile da Vogue*, trecho com «ODEIO LUGAR DE PLAYBOY», escolhido e acrescentado **só pelo fundador** na biblioteca de áudio do Instagram. O estúdio não procurou, ouviu, descarregou nem gerou nenhum áudio.

## A regra que importa
**«ODEIO LUGAR DE PLAYBOY» tem de começar aos 12,60 s do vídeo (quadro 378).** É o quadro do impacto e do primeiro rasgo.

Como acertar no Instagram: ao escolher a música, arraste o trecho até a frase cair **12,6 s depois do início do trecho**. Truque: comece o trecho ~12–13 s antes da frase, toque em pré-visualizar e confira que o cartaz amarelo da CCXP rasga exatamente quando a frase entra. Se ficar adiantado ou atrasado, mova o trecho meio segundo e repita. O vídeo não muda; só o ponto de início da música.

## Mapa de tempos (fonte única: `TEMPOS` em `reel.py`)
| Tempo | Quadro | O que acontece |
|---|---|---|
| 0,00 | 0 | Entrada do trecho escolhido. Cartaz «A CULTURA GEEK É DE QUEM?» com a carta Gather the Townsfolk, em tela cheia; a câmara recua (0,08–0,63 s) |
| 1,35 | 40 | Autocolante «?» |
| 3,00 | 90 | Ato 2: cartaz kraft cola por cima; «A PORTA ABRE.» 3,25 s; carta Open the Gates 3,70 s |
| 4,85 | 146 | «MAS O BOLSO DECIDE QUEM CONSEGUE PARTICIPAR?» (lido até 7,0 s) |
| 7,00 | 210 | Ato 3 (acelera): «QUANTO CUSTA PERTENCER?» 7,2 s; Smothering Tithe 7,65 s |
| 8,25–9,40 | 248–282 | «CARTAS.» «DECKS.» «TORNEIOS.» «VIAGENS.» (0,3 s cada) e bilhete «R$» |
| 9,65 | 290 | «E QUEM NÃO CONSEGUE PAGAR?» (lido até 11,0 s) |
| 11,00 → 11,40 | 330 → 342 | Ato 4: o cartaz da CCXP cai e bate no muro (tremor) |
| 11,40–12,60 | 342–378 | Cartaz da CCXP parado, em quase tela cheia (antecipação: 1,2 s) |
| **12,60** | **378** | **Entrada de «ODEIO LUGAR DE PLAYBOY» = impacto** (aproximação com mola + tremor) e primeiro rasgo no topo do cartaz |
| 12,72 | 382 | Segundo puxão (tremor) |
| 12,60 → 13,45 | 378 → 403 | Rasgadura: a frente do rasgo desce de cima para baixo (0,85 s); as metades abrem para lados opostos; a câmara acompanha a frente |
| 13,45 → 13,90 | 403 → 417 | As duas metades soltam-se e caem para fora do quadro (0,45 s) |
| **13,90** | **417** | **Cartaz escondido totalmente visível**: «NÃO É CONTRA QUEM PODE IR.» (lido até 15,6 s) |
| 15,60 → 16,00 | 468 → 480 | Ato 5: impacto, cartaz novo «É CONTRA QUEM FICA DE FORA.» (até 18,0 s) |
| 18,00 → 19,40 | 540 → 582 | Cartaz preto: «COMUNIDADE» 18,55 s · «NÃO É» 18,9 s · «CAMAROTE.» 19,4 s |
| 19,40–21,40 | 582–642 | **Mensagem final legível**: «COMUNIDADE NÃO É CAMAROTE.» (2 s parada) |
| 21,40 → 22,80 | 642 → 684 | Último cartaz: «A CULTURA É NOSSA.» 21,95 s · «NÃO SÓ DE QUEM PODE PAGAR.» 22,5 s · nota de independência 22,6 s |
| 22,80–24,60 | 684–738 | Última mensagem parada e legível (1,8 s) |
| **24,60** | **738** | **Fecho oficial do scanner** (`comum/outro/outro_binder_916.mp4`, 3,87 s) |
| 28,47 | 854 | Fim do vídeo (o trecho da música deve durar pelo menos isto) |

## Se a frase da música estiver noutra distância do início do trecho que o Instagram deixa escolher
Diga ao estúdio quantos segundos a frase fica do início do trecho: muda-se só `TEMPOS['rasgo']` (e o resto desloca-se) num re-render de ~1 min, sem custo.
