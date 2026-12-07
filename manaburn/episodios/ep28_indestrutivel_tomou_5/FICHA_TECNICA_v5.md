# MB-EP28 v5 — Montagem final 10/10 (pedido de 07/12/2026, 19:28 UTC)

**Estado:** pronto para aprovação. Não publicado, não agendado, não impulsionado.

## Vídeo
- Ficheiro: `MB_EP28_v5_FINAL_916.mp4`
- Duração: 18,77 s · 1080×1920 · 30 fps · H.264 + AAC
- Áudio: −14,1 LUFS, pico −2,1 dBTP, voz 23 dB acima da trilha
- Formato: carta em close (sem TV nem chassi), sem cortes laterais
- Um texto principal por vez (sem legenda de palavras por baixo)

## Linha do tempo real
| Bloco | Tempo | Texto principal | Voz |
|---|---|---|---|
| Pergunta | 0–1,83 | BLOQUEOU COM INDESTRUTÍVEL. QUANTOS ENTRAM? + 40 −? | Ele bloqueou com um indestrutível. Quantos entram? (pancada aos 0,40 s, quando o Toski bloqueia) |
| Toski | 1,83–3,83 | TOSKI 1/1 (destaque 1/1 e Indestructible) | Toski é um por um e indestrutível. |
| Bocarra | 3,83–5,83 | BOCARRA 6/6 (destaque 6/6 e Atropelar), mesma escala | Mas a Bocarra é seis por seis e atropela. |
| Payoff | 5,83–7,47 | 6 → 6 − 1 → **= 5** aos 6,52 s (5 grande até 7,47 s = 0,95 s); vida 40→35 entre 6,95 e 7,30 s | Seis menos um: entram cinco. |
| Regra | 7,47–10,76 | TOSKI VIVE. → INDESTRUTÍVEL SOBREVIVE. / NÃO SEGURA O EXCESSO. · vida 35 | Toski vive. Indestrutível sobrevive, mas não segura o excesso. |
| Pergunta A/B | 10,76–13,58 | INDESTRUTÍVEL DEVIA SEGURAR TUDO? · Toski de um lado, 35 do outro · SIM/NÃO iguais (280 px, mesma cor) | Na sua mesa, indestrutível devia segurar tudo: sim ou não? |
| Scanner | 13,58–17,18 | ESCANEIA AS SUAS CARTAS | Escaneia as suas cartas no Binder e organiza a coleção. (nova, 66 créditos) |
| Loop | 17,18–18,77 | BLOQUEOU. ENTRARAM 5. + 40 −5 | — |

Último quadro = quadro 0 (nos últimos 0,3 s o Toski sai e o texto volta à pergunta).

## Scanner
- Base: a gravação real do fecho (`comum/outro/scan`, quadros 3–24, fase de câmara; 0,6× com mistura de quadros).
- **A Iron Man Armor foi trocada pela Bocarra Sinistra Colossal (1.º tempo, 1,7 s) e depois pelo Toski, Bearer of Secrets (2.º tempo, 1,9 s)**, com perspetiva medida, translação por correlação de fase em cada quadro, cor e luz da câmara transferidas, polegar por cima da carta e moldura verde da interface reaplicada por cima.
- Removidos: rótulo «Iron Man Armor», ecrã de resultado (nome, preço R$ 15,00 e Confirmar), frase do app por baixo do telemóvel e o card final da logo. Fica só «BINDER Vision» por baixo.
- A voz não diz que estas cartas foram escaneadas: é um convite («Escaneia as suas cartas…»).

## Desvios do roteiro (e porquê)
- Os blocos não caem nos segundos exatos do roteiro: as falas pedidas não cabem em 1,2 s/1,6 s sem soar a acelerado. Prioridade dada ao que é obrigatório: = 5 aos 6,52 s, total 18,77 s.
- Atempo: Burn 1,50, Mana 1,45 até à conta, 1,30 na conta e na regra, 1,35 na pergunta; só se cortaram silêncios reais.
- «tuas» → «suas» (PT-BR com «você»), na voz e no ecrã.
- Toski em inglês (SPG 60): não existe impressão em português.

## Ativos
- Cartas: Bocarra Sinistra Colossal (XLN 180, PT, Scryfall, resolução baixa) e Toski, Bearer of Secrets (SPG 60, EN).
- Vozes: faixas de 18:01 (Burn = Talis, Mana = Erik) + fala nova do scanner de 19:41 (Erik, eleven_v4, 66 créditos).
- Música: manaburn/musica.mp3. Efeitos só na pancada do bloqueio, nas batidas da conta e na queda da vida.

## Ativo em falta
- Toski em português (não existe). Nada mais.

## QC
- `QC_v5_quadros.png`: quadros 0; 1,2; 2,8; 4,4; 7; 9,2; 12; 16,5; último.
- qc_video.py: resolução, fps, loudness e pico OK. Assinala «fecho ausente» (esperado: o pedido tira o card final e o vídeo acaba em loop).

---
# v6 (fundador 07/12/2026 20:27): scanner mais rápido, logo no fim, sem o loop das cartas
- Ficheiro: `MB_EP28_v6_FINAL_916.mp4` · 18,53 s · 1080×1920 · 30 fps · −14,1 LUFS · pico −2,1 dBTP. Payoff igual (= 5 aos 6,52 s).
- Scanner 13,58–16,18 s (2,6 s em vez de 3,6 s): gravação a 0,9× (antes 0,6×), Bocarra 1,1 s, Toski 1,5 s. Fala do scanner começa aos 13,70 s.
- Fim: parte da logo do fecho padrão (ponto verde → logo BINDER Vision, «Escaneie suas cartas e organize seus decks.», «Disponível no Google Play · Link na bio», fade), 16,18–18,53 s. Sem o loop das duas cartas, por isso o último quadro já não é igual ao primeiro (pedido do fundador).
- QC: `QC_v6_quadros.png`. qc_video.py assinala «quadros pretos 16,23–16,7 s» = fase do ponto verde do fecho padrão (igual a antes) e «fecho ausente» porque o fecho começa na logo e não no scanner da Iron Man. Ambos esperados.
- Comandos: `LOGO=1 SCAN_DUR=2.6 python3 build_audio_v5.py`; `SCAN_VEL=0.9 SCAN_HOLD1=0.3 python3 render_v5.py MB_EP28_v6_FINAL_916.mp4`.
