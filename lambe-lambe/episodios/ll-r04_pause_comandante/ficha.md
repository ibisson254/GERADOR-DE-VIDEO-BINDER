# LL-R04 · «Pause e descubra seu próximo comandante» (Lambe-lambe, Reel 9:16)

- **Pedido:** fundador, 17/12/2026 16:54: «Faça um reels com inspiração desse» (gravação de ecrã de um Reel de @sortbysalt, «Pause to find your next Commander»).
- **Correção do fundador (17:00):** «Não tem nada haver com oque eu pedi», sobre a 1.ª direção (muro rosa, regra de deck por pausa, roleta que trava). Descartada. A v2 segue o formato da referência.
- **Pedidos seguintes do fundador:** 17:04 «Tire o vídeo de propaganda do Binder no final e coloque mais cartas e passando mais rápido pós quero que pareça um loop infinito»; 17:05 «Deixa 18 mesmo e só que mais rápido». Aplicado na v3. 17:37 «Deixa com 6 segundos só corte a outra parte»: v4.
- **O que se herdou:** o formato (fundo claro, título fixo, carta grande no mesmo sítio, troca rápida). Não se herdou: nenhuma das cartas vistas na gravação, nem o texto original.
- **Exceção visual:** sem muro rosa nem peças coladas (kit_video), para ficar como a referência pedida. Só nesta peça.
- **Originalidade:** `memoria.py pauta` 17/12/2026: BLOQUEADA por semelhança com o LL-R02 (mesmo formato «Pause e descubra»). Avançou-se pelo pedido direto do fundador para este formato; tema (comandantes) e cartas são novos (ver DECISOES 17/12/2026).
- **Proposta de valor:** um sorteio de comandante na ponta do dedo.
- **Gancho (7 campos):** quadro 0 = Edgar Markov grande + título · objeto = a carta · ação = troca a cada 0,07 s · som = música do Instagram · descoberta até 3 s = o convite a pausar · promessa = o seu próximo comandante · pagamento = a carta em que a pessoa pausa (qualquer segundo).
- **Factos:** 18 criaturas lendárias, todas «legal» em Commander no Scryfall a 17/12/2026 (`cartas/creditos.json`). Nenhum número nem ranking.
- **Render:** `python3 -I reel.py <saida.mp4>`; cartas por `baixar_cartas.py`. Zero créditos.

## Roteiro
Sem voz. 0–6 s: título fixo + 90 trocas de carta; o fim emenda no começo. Sem fecho.

## Fontes
Scryfall, 17/12/2026: impressão, artista e URL de cada carta em `cartas/creditos.json`. Os PNG não vão para o Git (16 MB): `baixar_cartas.py` volta a baixá-los.

## Controlo de qualidade (ficheiro final v4, 17/12/2026)
- 1080×1920, 30 fps, 6,00 s exatos, sem faixa de áudio (a música entra pelo Instagram). `qc_video.py --sem-fecho`: sem problemas mensuráveis.
- 90 trocas (15 por segundo), cada carta 5 vezes, sem repetir em 8 trocas, também na emenda fim → começo. Conferidos a olho os 4 últimos e os 4 primeiros quadros.
- **Limitação:** 15 trocas de imagem por segundo. A ordem reduz o salto de brilho (média 3,8/255 no quadro), mas não foi feito teste de fotossensibilidade; há aviso no texto alternativo.
- No telemóvel, a interface do Instagram pode cobrir o rodapé da carta (créditos repetidos na legenda).

## Ficheiros finais
Entregues no chat (sessão claude.ai de 17/12/2026): `LL_R04_v4_loop_6s.mp4` e `LL_R04_v4_loop_6s_capa.jpg`. A v2 (com fecho) e a v3 (12 s) ficam substituídas.

## Falta o fundador
Ver no telemóvel, escolher a música, publicar e escrever «Aprovação final: <nome> · <data>».

## Handoff
17/12/2026 17h40 · LL-R04 v4 entregue. EM PRODUÇÃO até a aprovação final; depois, `eventos.py concluir LL-R04`.
