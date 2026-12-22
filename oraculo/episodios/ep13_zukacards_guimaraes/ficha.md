# MC-EP13 «Invicto em Guimarães» · Meta em Curto (TUBO)

- **ID:** MC-EP13 · **Estado:** EM ANÁLISE (prévia sem voz entregue; voz por autorizar)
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
7. **Pagamento:** «RICARDO BAPTISTA · 1.º LUGAR», aos 7,2 s, e a rota até Praga (10,7 s).

| Rubrica (1–5) | Prevista | Medida no final |
|---|---|---|
| Relevância visual | 4 | por medir (falta a voz) |
| Impacto inicial | 4 | por medir |
| Clareza | 5 | por medir |
| Curiosidade | 4 | por medir |
| Pagamento | 4 | por medir |
| Identidade | 5 | por medir |

## Aposta
- **PR-RCQ-01**, registada a 22/12/2026 antes de qualquer voz: o RCQ de 10/01/2027 terá mais de 15 jogadores. Grau 3 de 5. Conferência a 11/01/2027.
- Placar: 3 acertos · 1 erro · 5 pendentes → 3 · 1 · 6.

## Roteiro definitivo (tempos estimados, sem voz)
| Tempo | Cena | Fala |
|---|---|---|
| 0–2,4 | `heroi` → `tubo_abertura` | Sete partidas. Nenhuma derrota. |
| 2,7–8,9 | `evento_v3`: loja, mapa, Guimarães, data, 15 jogadores, 1.º lugar | Ricardo Baptista venceu o classificatório da Zuka Cards, em Guimarães, Portugal. |
| 9,2–12,0 | `rota` (nova): arco Guimarães → Praga | O prêmio: vaga no Regional de Praga. |
| 12,3–14,6 | `placar` | Placar: três acertos, um erro. |
| 14,9–17,7 | `ab` com barras (novo): 15 | Nova aposta: foram quinze jogadores. |
| 17,9–20,8 | barra âmbar 16+ | Dia dez de janeiro, passa de quinze. |
| 21,0–24,8 | A PASSA · B NÃO PASSA · VOLTO DIA 11/01/2027, loop | Passa ou não passa? Comenta A ou B. |

Sem lista de deck: as listas não foram publicadas. Sem scanner: não há gravação limpa do app com esta carta.

## Controlo de qualidade (prévia sem voz, 22/12/2026)
- `qc_video.py --frente tubo`: 1080×1920, 30 fps, 24,77 s (alvo 18–25), −14,4 LUFS, pico −4,8 dBTP, «Sem problemas mensuráveis».
- Folha de contacto vista a olho: textos inteiros, cor = estado, 2.ª barra marcada como aposta (âmbar tracejado), capa legível.
- `mc_render_regressao.py --passo 30`: os episódios antigos saem iguais.
- Por medir no final com voz.

## Ficheiros finais
- Prévia: `MC_EP13_PREVIA_SEM_VOZ.mp4` · 24,77 s · `/mnt/project-files/tubo/mc-ep13/`
- Capa: `MC_EP13_CAPA.png` e `MC_EP13_CAPA_grelha.png` · mesma pasta
- Vídeo final: por fazer (falta a voz).

## Handoff
1. O fundador autoriza a voz (`faixa_elevenlabs.txt`, cerca de 150 créditos).
2. Com a voz: `mc_voz.py` → tempos medidos → `beats.END` → `mc_render.py … final voz_montada.wav` → QC → `eventos.py vozes MC-EP13`.
3. O fundador envia `mensagem_collab.txt` à ZukaCards antes de publicar. Se a loja mandar o logótipo, entra na capa.
4. Publicar antes de 10/01/2027. Conferir a PR-RCQ-01 a 11/01/2027.
