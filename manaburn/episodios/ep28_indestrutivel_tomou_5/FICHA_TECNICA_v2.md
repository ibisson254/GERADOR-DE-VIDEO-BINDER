# MB-EP28 v2 · ficha técnica (corte de retenção, pedido do fundador 07/12/2026 17:58)

**Estado: PRÉVIA, não publicar.** Falta a gravação real do scanner com as duas cartas (ver «Ativos em falta»).

## Ficheiro
`MB_EP28_v2_PREVIA_SEM_SCANNER.mp4` · 1080×1920 · 30 fps · H.264/AAC · **22,56 s** · −14,1 LUFS · pico −1,8 dBTP · voz 23 dB acima da trilha.
Capa separada: `MB_EP28_v2_CAPA.png` (1080×1920, «BLOQUEOU. QUANTOS ENTRAM?», sem a resposta; recorte 3:4 em `_grelha.png`).

## Classificação
Teste de formato «carta em close» com as vozes do Mana (Erik) e do Burn (Talis). **Não é episódio Mana & Burn completo**: sem sala, TV nem chassis (formato Narração, DECISOES 05/12/2026). Sem o fecho padrão `outro_binder_916.mp4`, porque ele mostra a Iron Man Armor (proibido neste pedido); o scanner real das duas cartas substitui o fecho quando existir.

## Linha do tempo real (tempos das vozes)
| s | Cena | Voz | Ecrã |
|---|---|---|---|
| 0,00–2,30 | Pergunta aberta | Burn: «Ele bloqueou com um indestrutível. Quantos entram?» | Bocarra atrás, Toski à frente sobre a arte da direita, «BLOQUEOU COM INDESTRUTÍVEL. / QUANTOS ENTRAM?», vida 40 −? |
| 2,30–4,70 | Bloqueador | Mana: «Toski é um por um e indestrutível.» | Toski a 76 % da largura, «TOSKI 1/1», 1/1 e Indestructible acendem na palavra |
| 4,70–7,31 | Ameaça | Mana: «Mas a Bocarra é seis por seis e atropela.» | match cut na mesma escala, «BOCARRA 6/6», 6/6 e Atropelar acendem na palavra |
| 7,31–9,05 | Payoff | Mana: «Seis menos um: entram cinco.» | cartas lado a lado; 6 → 6 − 1 → 5 gigante (8,65 s) |
| 9,05–11,13 | Consequência | Mana: «Toski vive. O jogador toma cinco.» | seta única até à vida, 40 → 35 em contagem rápida, «VIVO» |
| 11,13–13,98 | Regra | Mana: «Indestrutível sobrevive, mas não segura o excesso.» | Toski grande, caixas cinza sobre a arte |
| 13,98–17,24 | Pergunta | Burn: «Na sua mesa, indestrutível devia segurar tudo: sim ou não?» | Toski vivo, vida 35, SIM e NÃO iguais (250 px cada) |
| 17,24–21,06 | Scanner | Mana: «Escaneei os dois no BINDER. A mesa esquece; a coleção, não.» | **ATIVO EM FALTA** |
| 21,06–22,56 | Loop | — | enquadramento inicial, «BLOQUEOU. ENTRARAM 5.», vida 40 −5 |

## Desvios medidos face ao pedido
- Payoff: o 5 entra aos **8,65 s** (alvo 8,0). As falas em voz natural (atempo 1,15/1,18, silêncios internos cortados) não cabem nos tempos do roteiro (0–1,5 s para o gancho falado ocupa 2,3 s). Para chegar a 8,0 s seria preciso acelerar mais a voz ou cortar palavras.
- Cartas: Bocarra em **português** (XLN 180 PT do Scryfall; só existe em baixa resolução, um pouco mole a 76 % da largura). **Toski em inglês**: não há impressão em português.
- A frase do scanner vem da gravação de 17:19 (mesma voz do Mana), reaproveitada.

## Ativos usados
Colossal Dreadmaw / Bocarra Sinistra Colossal (XLN 180 PT, Jesper Ejsing) · Toski, Bearer of Secrets (SPG 60, Lucas Graciano) · vozes ElevenLabs eleven_v4: Burn Talis 143 + Mana Erik 288 = **431 créditos** (07/12 18:01, uma geração por voz), frase do scanner da geração de 17:19 · trilha `manaburn/musica.mp3` · fontes Bangers e Geist Bold.

## Ativos em falta
1. **Gravação de tela do BINDER Vision a reconhecer a Bocarra Sinistra Colossal e o Toski e a pô-los na coleção** (sem preço, sem Confirmar parado). Sem ela, a cena 17,24–21,06 e a frase «escaneei os dois» não podem ir para publicação. Alternativa sem scanner: cortar a cena e a frase (o vídeo fica com ~19 s, abaixo dos 22 pedidos).
2. Imagem do Toski em português (não existe).

## QC frame a frame (`QC_v2_quadros.png`)
0 s: pergunta aberta, sem 5, vida 40 −? ✓ · 1,5 s: igual (fala do gancho ainda a correr) ✓ · 3,2 s: Toski grande, 1/1 aceso ✓ · 5,0 s: Bocarra grande ✓ · 8,0 s: «6 − 1» (o 5 entra aos 8,65) ⚠ · 10,5 s: seta + vida 35, Toski VIVO ✓ · 13,5 s: regra em caixas cinza ✓ · 16,5 s: pergunta, SIM/NÃO iguais e fora da interface ✓ · 22,5 s: loop com 5 ✓.
Reprovação automática: 5 antes do payoff — não · Toski a tapar a ameaça — não (tapa só o custo e a ponta direita da arte) · vida volta a 40 sem sinal — o loop mostra «40 −5» · textos principais sobrepostos — não · equação ilegível — não · SIM/NÃO desiguais ou na interface — não · carta fora do episódio no scanner — não há scanner · voz sem prova na imagem — só a frase do scanner (ativo em falta) · > 24 s — não · placeholder — **sim (cena do scanner)** · laterais cortadas — não.
`qc_video.py`: sem problemas, exceto P0 «fecho ausente» (intencional, ver Classificação).
