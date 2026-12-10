# LL-CMD01 · «Commander: duas datas pra anotar.» (Lambe-lambe, Reel 9:16)

- **Pedido:** fundador, 10/12/2026 10:15 (sinal do radar: update do Commander a 14/12 e live a 15/12) e 10:27: «Faça o episódio assim mesmo depois vejo se aproveito».
- **Frente:** Lambe-lambe (espontâneo, zero créditos, música pelo Instagram). O Mana & Burn precisaria de vozes pagas, e um react só faz sentido depois do anúncio.
- **Tese:** a semana que vem tem duas datas para quem joga Commander. A peça não dá palpite: a posição «Palpite? Aqui não» é o ângulo.
- **Originalidade:** `memoria.py pauta` 10/12/2026: PAUTA LIVRE. Relação: MB-EP25 (Rhystic Study antes do check-in de 14/12) tem um objeto e um ângulo diferentes; não se repete carta nenhuma.
- **Factos:** radar `comum/radar/2026-W50.md` #1. 14/12 = informação sobre banidas e/ou liberadas do Commander; 15/12 = live com as datas das próximas atualizações do formato (Draftsim, 30/11, atualizado 01/12; MTG Rocks). Origem: vídeo de Gavin Verhey (não aberto). Sem horário nem canal confirmados. **Não confirmado:** «datas de 2027» e revelações de sets (o GameRant não abriu): ficaram fora do vídeo.
- **Carta:** Command Tower (CMD 269, Ryan Yee), símbolo neutro do formato; nenhuma carta citada como alvo (`cartas/creditos.json`, Scryfall 10/12/2026).
- **Gancho (7 campos):** quadro 0 = Command Tower inteira em tela cheia · objeto = a carta · ação = recuo de câmara + faixa colada · som = papel/cola do kit · descoberta até 3 s = «duas datas pra anotar» · promessa = quais datas · pagamento = 3,2 s (SEG 14/12) e 7,9 s (TER 15/12).
- **CTA:** uma ação no vídeo (comentar). Ponte para o app só na legenda, com funções anunciáveis (scanner/Binder).
- **Motor:** `reel.py` (kit_video). Render: `python3 -I reel.py <saida.mp4>`.

## QC (ficheiro final v3, 10/12/2026)
- 1080×1920, 24,87 s (21,0 s + fecho oficial). Quadro 0 com carta real; mudança visual ≤ 3 s; carta inteira, fita só nos cantos de cima, nada sobre arte nem rodapé.
- Áudio: efeitos do kit, −22,6 LUFS, true peak −7,7 dBFS (≤ −6; P1 de loudness aceite na frente, música pelo Instagram).
- v1 → v2: os cartazes 2–5 ficavam na metade de cima (desceram); «Update do Commander» e «E na sua mesa?» saíam do papel. v2 → v3: «Update do Commander» ainda cortado (faixa mais larga); «Qual carta você» encostado à borda (letra menor).

## Validade
Só vale publicar **antes de 14/12**. Antes de publicar, conferir num anúncio oficial da Wizards se as datas se mantêm. Depois de 14/12 o vídeo fica vencido (o react sai noutra peça).

## Ficheiros finais
`/home/claude/out/LL_CMD01_v3.mp4` e capa `LL_CMD01_capa.jpg` (quadro 0), sessão de 10/12/2026, entregues no chat.

## Falta o fundador
Decidir se aproveita; ver no telemóvel, escolher a música no Instagram, publicar até 13/12 e escrever «Aprovação final: <nome> · <data>».

## Handoff
10/12/2026 ~10h50 · LL-CMD01 produzido e entregue (v3). Estado EM PRODUÇÃO até à aprovação final ou à rejeição. Próximo: `eventos.py concluir LL-CMD01` se for aprovado; se não for publicado até 13/12, marcar como REJEITADO (vencido).
