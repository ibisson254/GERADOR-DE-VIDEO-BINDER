# LL-R04 · «Pause e descubra seu próximo comandante» (Lambe-lambe, Reel 9:16)

- **Pedido:** fundador, 17/12/2026 16:54: «Faça um reels com inspiração desse» (gravação de ecrã de um Reel de @sortbysalt, «Pause to find your next Commander»).
- **Correção do fundador (17:00):** «Não tem nada haver com oque eu pedi», sobre a 1.ª direção (muro rosa, regra de deck por pausa, roleta que trava). Descartada. A v2 segue o formato da referência.
- **O que se herdou:** o formato (fundo claro, título fixo, carta grande no mesmo sítio, troca rápida). Não se herdou: nenhuma das cartas vistas na gravação, nem o texto original.
- **Exceção visual:** sem muro rosa nem peças coladas (kit_video), para ficar como a referência pedida. Só nesta peça.
- **Originalidade:** `memoria.py pauta` 17/12/2026: BLOQUEADA por semelhança com o LL-R02 (mesmo formato «Pause e descubra»). Avançou-se pelo pedido direto do fundador para este formato; tema (comandantes) e cartas são novos (ver DECISOES 17/12/2026).
- **Proposta de valor:** um sorteio de comandante na ponta do dedo.
- **Gancho (7 campos):** quadro 0 = Edgar Markov grande + título · objeto = a carta · ação = troca a cada 0,1 s · som = música do Instagram · descoberta até 3 s = o convite a pausar · promessa = o seu próximo comandante · pagamento = a carta em que a pessoa pausa (qualquer segundo).
- **Factos:** 18 criaturas lendárias, todas «legal» em Commander no Scryfall a 17/12/2026 (`cartas/creditos.json`). Nenhum número nem ranking.
- **Render:** `python3 -I reel.py <saida.mp4>`; cartas por `baixar_cartas.py`. Zero créditos.

## Roteiro
Sem voz. 0–12,6 s: título fixo + 126 trocas de carta. 12,6–16,5 s: fecho oficial do scanner.

## Fontes
Scryfall, 17/12/2026: impressão, artista e URL de cada carta em `cartas/creditos.json`. Os PNG não vão para o Git (16 MB): `baixar_cartas.py` volta a baixá-los.

## Controlo de qualidade (ficheiro final v2, 17/12/2026)
- 1080×1920, 30 fps, 16,47 s (12,6 s + fecho oficial). `qc_video.py`: sem problemas mensuráveis. Conferidos a olho quadros seguidos: 3 quadros iguais por carta, sem quadro misturado; carta inteira, rodapé visível, sem corte lateral.
- 126 trocas, cada carta 7 vezes, sem repetir em 8 trocas.
- Sem som (faixa muda): a música entra pelo Instagram.
- **Limitação:** troca de imagem a 10 por segundo. A ordem reduz o salto de brilho (média 4,7/255 no quadro), mas não foi feito teste de fotossensibilidade; há aviso no texto alternativo.
- No telemóvel, a interface do Instagram pode cobrir o rodapé da carta (créditos repetidos na legenda).

## Ficheiros finais
Entregues no chat (sessão claude.ai de 17/12/2026): `LL_R04_v2.mp4` e `LL_R04_v2_capa.jpg`.

## Falta o fundador
Ver no telemóvel, escolher a música, publicar e escrever «Aprovação final: <nome> · <data>».

## Handoff
17/12/2026 17h10 · LL-R04 v2 entregue. EM PRODUÇÃO até a aprovação final; depois, `eventos.py concluir LL-R04`.
