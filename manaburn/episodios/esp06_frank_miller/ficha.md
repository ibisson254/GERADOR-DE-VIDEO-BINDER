# MB-ESP06 · Especial Frank Miller (1957–2026) · Mana & Burn com fundo em movimento

- **Pedido:** fundador, 09/12/2026 01:00 UTC (via coordenador): homenagem a Frank Miller, 45–60 s, vertical, como o react Star Wars (MB-EP30 v2): fundo em movimento atrás da dupla, um título de obra por vez, zoom lento, carta Fight to the Death gigante no fecho com zoom no crédito, scanner limpo. Roteiro, capa, legenda e comentário fixado dados pelo fundador (não alterados). Tom respeitoso, sem GENIAL/EXAGERO. Não publicar.
- **Frente:** Especial (constituição §14) de Mana & Burn. Roteiro externo: SHOWRUNNER §4.3 (só verificação e encaixe).
- **ID:** MB-ESP06. **Originalidade:** `memoria.py pauta --objeto "Fight to the Death (Marvel Universe #90…)" --tema "homenagem Frank Miller (1957–2026)"` (09/12/2026): PAUTA LIVRE.

## Factos verificados (`fontes.md`)
Morte a 06/12/2026 (domingo), 69 anos (CBS, ABC, Rolling Stone, 08/12). Fight to the Death MAR #90, arte «Frank Miller & Klaus Janson» (Scryfall).

## Encaixe (sem mudança de sentido)
1. «Em 300» dito «Em trezentos» na voz (o ecrã mostra «300»).
2. Ronin e Elektra: Assassin (obra 6 da lista) entram sem fala entre 31,6 e 35 s, um título por vez.
3. Combate (43–50 s): duas criaturas genéricas «BLOQUEADA» e «BLOQUEADORA» (sem nome de carta) chocam no «ninguém» e caem; carta pequena acima com brilho.
4. Fecho: scanner real com a Fight to the Death composta (`scan_comp.py`, cor só de luz) + `limpa_scan.py` do EP30 (sem «BUSCANDO…»), depois a logo do fecho padrão.
5. **Sem capas das obras** (bloqueio de rede, `fontes.md`): fundos tipográficos próprios por obra (cores; Sin City em preto e branco com um círculo vermelho). Sem risco de direitos de capas.
6. Mantido como o fundador escreveu: «A tua arte» e «Escaneia as tuas cartas» (PT-PT; a regra PT-BR pediria «sua»). Decisão dele.

## Gancho (SHOWRUNNER §4.1)
- **Quadro 0:** fundo escuro (cartão Dark Knight Returns), «FRANK MILLER / 1957 – 2026» ao centro, Burn: «Frank Miller morreu.»
- Promessa: o que ele deixou no Magic. Payoff: a carta gigante e o crédito (35–43 s). Pergunta aberta: qual obra marcou você (comentário fixado).

## Rubrica (SHOWRUNNER §4.2)
Roteiro do fundador (§4.3): sem reescrita; revisão só de factos (todos confirmados) e encaixe. Tom de respeito, sem piada, sem A/B.

## Roteiro definitivo (vozes reais, tempos em `plano.json`)
B «Frank Miller morreu.» (0,4 s) · M «E deixou uma carta no Magic.» (2,0) · M «Ele quebrou o Demolidor para reconstruir o homem.» (4,0) · B «Fez o Batman velho, brutal e humano.» (11,0) · M «Em Sin City, preto e branco bastavam.» (19,2) · B «Em 300, transformou espartanos em mito.» (27,8) · M «No Magic, assinou Fight to the Death com Klaus Janson.» (36,0) · B «Bloqueou ou foi bloqueado: ninguém sai vivo.» (43,8) · M «Obrigado, Frank. A tua arte fica na coleção.» (51,2).

## Ficheiros finais
Vídeo `/mnt/project-files/manaburn/esp06_frank_miller/MB_ESP06_FRANK_MILLER_FINAL.mp4` (não versionado); capa `MB_ESP06_CAPA.png` e `MB_ESP06_CAPA_grelha.png` nesta pasta e na pasta de entregas.

## Produção
- Prévia sem voz 58,97 s (01:35). Vozes autorizadas 02:04 («OK PODE PROSSEGUIR»): 447 créditos (`faixas_elevenlabs.txt`). `vozes_fm.py` → `plano.json`; `audio_fm.py`: pad sintetizado em ré menor, sem bateria, pancadas graves na carta e no choque, fundo 24,2 dB abaixo da voz, som do fecho padrão na logo.
- Render: `render_fm.py` (técnica do EP30: recorte 9:16 + reflexo desfocado, sprites do kit por `sprites.py`), `par.sh` (4 partes em paralelo). Capa `capa_fm.py`.
- Comandos: `python3 sprites.py <repo>/manaburn spr`; `REPO=<repo> python3 scan_comp.py cards/fight_mar90.png scan && python3 limpa_scan.py scan`; `python3 vozes_fm.py`; `python3 audio_fm.py audio.wav`; `./par.sh v.mp4`; mux com ffmpeg.

## Controlo de qualidade
`qc_video.py --frente manaburn` (`qc.json`; folha em `/mnt/project-files/…`): 58,97 s, −14,4 LUFS, pico −1,1 dBTP, fecho presente a partir de 55,1 s, sem problemas mensuráveis. Folha de contacto conferida a olho.

## Entregas
`/mnt/project-files/manaburn/esp06_frank_miller/`: `MB_ESP06_FRANK_MILLER_FINAL.mp4`, `MB_ESP06_PREVIA_SEM_VOZ.mp4`, capa + grelha, folhas de contacto (prévia e final), legenda, comentário fixado, texto alternativo.

## Falta o fundador
Ver, aprovar, publicar e escrever «Aprovação final: <nome> · <data>» aqui; depois `python3 comum/ferramentas/eventos.py concluir MB-ESP06 --qc manaburn/episodios/esp06_frank_miller/qc.json`.

## Handoff
09/12/2026 ~02:20 UTC · MB-ESP06 com vozes entregue; vozes autorizadas = PUBLICADO (`eventos.py vozes`). Próximo: aprovação final → `eventos.py concluir MB-ESP06`. Se o fundador quiser as capas reais: liberar upload.wikimedia.org (uma linha por domínio) e trocar os ficheiros em `obras/<chave>.jpg` (o render já os usa), 0 créditos.

## v2 · capas das obras e foto (fundador 09/12/2026 02:21, 0 créditos)
- O fundador enviou as capas (baixadas da Wikipédia) e uma foto de Frank Miller (print de perfil): capas no fundo de DKR, Year One, Sin City (só o vermelho volta à cor), 300, Ronin e Elektra: Assassin, com crédito no ecrã (`creditos.json`: DKR Miller/Janson/Varley © DC; Year One Mazzucchelli © DC; Sin City Miller © Dark Horse; 300 Miller e Varley © Dark Horse; Ronin Miller © DC; Elektra: Assassin Bill Sienkiewicz © Marvel). Foto em círculo P&B na abertura (0–3,9 s). As imagens não são versionadas (direitos de terceiros).
- **Daredevil: Born Again** continua com fundo tipográfico: a imagem enviada era o logótipo da série de TV «Daredevil: Born Again» (Marvel Television), não a BD de 1986.
- Recorte do fundo passa a preencher o 9:16 (`min(largura, altura×9/16)`), menos reflexo. Mesmas vozes e áudio.
- Risco: capas e foto têm direitos de terceiros (DC, Marvel, Dark Horse; autor da foto desconhecido); aparecem escurecidas e desfocadas, com crédito, por decisão do fundador.
- QC: 58,97 s, −14,4 LUFS, sem problemas (`qc.json`). Entregas: `MB_ESP06_FRANK_MILLER_FINAL_v2.mp4`, `MB_ESP06_FOLHA_CONTACTO_FINAL_v2.png` (v1 em `v1/`).

## V2 · refeito do zero, 40 s (fundador 09/12/2026 02:33 UTC: «A versão de 58s foi rejeitada»)
- **Rejeitado (58 s, v1 e v2 com capas):** longo, personagens parados, fundos desfocados, caixas cinza, scanner composto. Scripts e capa antigos em `rejeitado_58s/` (não reabrir).
- **Montagem nova** (`render_v2.py`): capas inteiras e nítidas ~1 s, depois escurecidas (−60 %) com zoom lento e um «push» para um detalhe a ~2,4 s; Mana & Burn pequenos no canto inferior esquerdo (`sprites2.py`: piscar, olhar para a obra, sobrancelhas, pulo de reação em cada corte, respiração, boca); um título pequeno por vez no topo com crédito; legendas sem caixa; carta gigante 26 s, zoom no crédito 28,6 s; combate na própria arte da carta (texto de regras sublinhado, a arte perde a cor no «ninguém» 34,2 s); fecho 37 s na carta + «FRANK MILLER 1957–2026» + foto (enviada pelo fundador). **Sem scanner** (o que havia era composto) e **sem o fecho padrão**: termina na carta, por regra do pedido.
- Demolidor: sem capa da HQ Born Again (a imagem enviada era o logótipo da série de TV); usa-se o Demolidor desenhado por Frank Miller & Klaus Janson na própria carta, com esse crédito no ecrã. Ronin e Elektra: Assassin saem (não estão no roteiro fechado).
- Vozes: as mesmas gerações da v1 (0 créditos novos), recortadas por marcas de palavra (`vozes2.py`); «Obrigado, Frank.» é o início da fala M5. Áudio `audio_v2.py`: −14,2 LUFS, fundo 23,8 dB abaixo da voz.
- Capa `capa_v2.py`: tudo dentro do recorte 3:4 da grelha (`MB_ESP06_V2_CAPA_grelha_3x4.png`, teste de perfil em `/mnt/project-files/…/MB_ESP06_V2_CAPA_teste_grelha.png`).
- Legenda: créditos das obras e da carta acrescentados no fim (pedido «Creditar obras e carta na legenda»); o resto é o texto do fundador.
- QC (`qc.json`, `--sem-fecho`): 40,00 s, 1080×1920, −14,2 LUFS, sem problemas mensuráveis; folha com tempos `MB_ESP06_V2_FOLHA_CONTACTO.png` conferida a olho (enquadramento, fundos reconhecíveis, reação das personagens, crédito legível, texto sem corte).
- Entregas: `/mnt/project-files/manaburn/esp06_frank_miller/MB_ESP06_FRANK_MILLER_V2_40s.mp4` (+ capa, grelha, folha, legenda, comentário, alt); rejeitados em `rejeitado_58s/`.
