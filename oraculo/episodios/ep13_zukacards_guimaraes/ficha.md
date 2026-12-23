# MC-EP13 «Invicto em Guimarães» · Meta em Curto (TUBO)

- **ID:** MC-EP13 · **Estado:** PUBLICADO pela regra de 28/11 (vozes autorizadas pelo fundador a 23/12/2026 10:00 Lisboa: «Pode colocar a voz»). Falta publicar no Instagram.
- **Pedido:** fundador, 22/12/2026 16:06 UTC: «faça um episodio do tubo e so pare quando terminar escolha um campeonato ou loja de portugal para tentarmos uma colab».
- **Frente / classe:** Meta em Curto · meta (resultado de torneio + previsão). Complexidade média.
- **Originalidade:** `memoria.py pauta --objeto "ZukaCards Guimarães RCQ" --tema "RCQ Standard em Portugal"` → PAUTA LIVRE (22/12/2026). Relações: MC-EP09 (Mercadia, recusou collab), MC-EP11 (Ventura Games), MC-PAU09 (Monster Trainer).
- **Tese:** a ZukaCards teve um campeão invicto com vaga em Praga, e o próximo RCQ vai encher mais do que este.
- **Fontes e limites:** `fontes.md`.

## Pesquisa de pauta
- Reação-alvo: o jogador português reconhece a loja e vota; a loja tem uma razão concreta para partilhar (a aposta fala do próximo evento dela).

| Candidato | Gancho | Orig. | Compr. | Visual | Partilha | Recomp. | Adeq. | Total |
|---|---|---|---|---|---|---|---|---|
| **ZukaCards, Guimarães** (RCQ 19/12, invicto; próximo a 10/01) | 4 | 5 | 5 | 4 | 5 | 4 | 5 | **32** |
| Arena Porto (RCQ EMS 13/12) | 3 | 5 | 4 | 4 | 4 | 2 | 4 | 26 |
| Versus Gamecenter, Lisboa (RCQ 13/12) | 3 | 4 | 4 | 4 | 4 | 2 | 4 | 25 |

- **Porque ganha:** resultado de há três dias, público e completo, e um próximo evento com data que torna a aposta verificável e útil à loja. Os outros dois ficam em reserva: não li resultados deles.

## Gancho visual
1. **Quadro 0:** carta Archenemy's Charm gigante com o carimbo «INVICTO» e a campanha 5-0-2.
2. **Objeto:** a carta promo desta ronda de RCQs.
3. **Ação:** o carimbo assenta em 0,18 s com o brilho roxo a acender.
4. **Som:** carimbo no 0 s.
5. **Descoberta até 3 s:** sete partidas sem derrota.
6. **Promessa:** quem foi, onde, e o que ganhou.
7. **Pagamento:** «RICARDO BAPTISTA · 1.º LUGAR», aos 5,5 s, e a rota até Praga (8,0 s).

| Rubrica (1–5) | Prevista | Medida no final |
|---|---|---|
| Relevância visual | 4 | 4 |
| Impacto inicial | 4 | 4 |
| Clareza | 5 | 5 |
| Curiosidade | 4 | 4 |
| Pagamento | 4 | 4 |
| Identidade | 5 | 5 |

## Aposta
- **PR-RCQ-01**, registada a 22/12/2026 antes de qualquer voz: o RCQ de 10/01/2027 terá mais de 15 jogadores. Grau 3 de 5. Conferência a 11/01/2027.
- Placar: 3 acertos · 1 erro · 5 pendentes → 3 · 1 · 6.

## Roteiro definitivo (tempos medidos com a voz)
| Tempo | Cena | Fala |
|---|---|---|
| 0–2,2 | `heroi` → `tubo_abertura` | Sete partidas. Nenhuma derrota. |
| 2,5–6,5 | `evento_v3`: logótipo e nome da loja, mapa, Guimarães, data, 15 jogadores, 1.º lugar | Ricardo Baptista venceu o classificatório da Zuka Cards, em Guimarães, Portugal. |
| 6,8–9,0 | `rota` (nova): arco Guimarães → Praga | O prêmio: vaga no Regional de Praga. |
| 9,3–10,8 | `placar` | Placar: três acertos, um erro. |
| 11,0–13,9 | `ab` com barras (novo): 15 | Nova aposta: foram quinze jogadores. |
| 14,2–16,1 | barra âmbar 16+ | Dia dez de janeiro, passa de quinze. |
| 16,4–20,1 | A PASSA · B NÃO PASSA · VOLTO DIA 11/01/2027, loop | Passa ou não passa? Comenta A ou B. |

Sem lista de deck: as listas não foram publicadas. Sem scanner: não há gravação limpa do app com esta carta.

## Controlo de qualidade (final com voz, 23/12/2026)
| Critério | Alvo | Medido |
|---|---|---|
| Resolução / fps | 1080×1920 / 30 | igual |
| Duração | 18–25 s | 20,07 s |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −3,7 |
| Quadro 0 | carta + INVICTO, legível sem som | sim |
| Pagamento do gancho | 5,5 s | 5,5 s |
| Factos = ficha | sim | sim |
| P0 / P1 | 0 / 0 | 0 / 0 |

- `qc_video.py --frente tubo`: «Sem problemas mensuráveis». Folha de contacto vista a olho.
- Tempos das palavras devolvidos pelo ElevenLabs batem com o texto. A pronúncia fica para o fundador ouvir («Zuka Cards», «Guimarães»).
- `mc_render_regressao.py --passo 30`: os episódios antigos saem iguais.

## Voz
Antonio de Jesus, eleven_v4, uma geração, 145 créditos (`faixa_elevenlabs.txt`). Easter egg: 0.

## Ficheiros finais
- Vídeo final: `MC_EP13_FINAL.mp4` · 20,07 s · `/mnt/project-files/tubo/mc-ep13/`
- Capa: `MC_EP13_CAPA.png` e `MC_EP13_CAPA_grelha.png` · mesma pasta
- Voz original: `voz_original.mp3` · mesma pasta

## Handoff
1. O fundador ouve o vídeo e envia `mensagem_collab.txt` à ZukaCards antes de publicar.
2. Publicar antes de 10/01/2027 e escrever a aprovação final nesta ficha.
3. Conferir a PR-RCQ-01 a 11/01/2027.
