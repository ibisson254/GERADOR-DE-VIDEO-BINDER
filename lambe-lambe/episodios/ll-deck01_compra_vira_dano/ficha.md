# LL-DECK01 · «Comprou? Vira dano.» (Lambe-lambe, Reel 9:16)

- **Pedido:** fundador, 04/12/2026 15:57: «Faça um vídeo inspirado nesse» (Reel de deck tech de @mtg_paradise, Torbran, «2 keywords: ping / amplify», 83 s, gravação de ecrã).
- **Frente:** Lambe-lambe (formato espontâneo, experiência; zero créditos, música pelo Instagram). Mana & Burn exigiria vozes pagas; o ângulo (curiosidade de interação, sem torneio) não é TUBO.
- **O que se herdou da referência:** só a estrutura (gancho com o comandante → «o deck em 2 palavras» → cartas uma a uma por palavra → volta ao comandante). Não se herdou: o deck (Torbran), a cor, o texto nem a promessa «ganha mais que qualquer deck» (sem fonte; constituição §4).
- **Tese:** Niv-Mizzet, Parun + qualquer «dano ao oponente → compra» forma um laço compra ↔ dano que o jogador controla.
- **Originalidade:** `memoria.py pauta` 04/12/2026 — PAUTA LIVRE (Niv-Mizzet, Parun; também Purphoros e Torbran, descartados). Candidatos: Niv-Mizzet (escolhido: interação demonstrável só com o Oracle, cores diferentes da referência) · Purphoros (vermelho, repetiria a referência).
- **Factos:** Oracle das 4 cartas no Scryfall (04/12/2026, `cartas/creditos.json`). Sem números, rankings nem contagens do EDHREC (não acessível na sessão). Tandem Lookout tem compra obrigatória: por isso a frase «é só não mirar no oponente» (Niv: «any target»).
- **Gancho (7 campos):** quadro 0 = Niv-Mizzet inteira em tela cheia · objeto = a carta · ação = recuo de câmara + faixa colada · som = papel/cola do kit · descoberta até 3 s = «transforma comprar em dano» · promessa = como · pagamento = 15,4–19,0 s (laço Compra→Dano) e 19,4 s («você decide quando parar»).
- **Ponte para o app:** scanner/Binder (anunciáveis). «Decks» está em CONFIRMAR: não citado.
- **Motor:** `reel.py` (kit_video). Render: `python3 -I reel.py <saida.mp4>`.

## QC (ficheiro final, 04/12/2026)
- 1080×1920, 32,47 s (28,6 s + fecho oficial). Quadro 0 com carta de Magic real; mudança visual ≤ 3 s (folha de contacto); cartas inteiras, fita só nos cantos de cima, nada sobre arte nem rodapé.
- Áudio: efeitos do kit, −21,6 LUFS, true peak −7,8 dBFS (≤ −6; P1 de loudness aceite na frente, música pelo Instagram).
- v1 → v2: etiqueta do nome do Niv cortada e por cima do rodapé (removida); «Tandem Lookout» cortado (etiqueta alargada); «qualquer alvo» a sair do papel (quebra de linha).

## Ficheiros finais
`/home/claude/out/LL_DECK01_v2.mp4` (sessão claude.ai de 04/12/2026; entregue no chat). Capa: quadro 0.

## Falta o fundador
Ver no telemóvel, escolher a música no Instagram, publicar e escrever «Aprovação final: <nome> · <data>».

## Handoff
04/12/2026 ~16h40 · LL-DECK01 produzido e entregue (v2). Estado EM PRODUÇÃO até a aprovação final. Próximo: `eventos.py concluir LL-DECK01` depois da aprovação.
