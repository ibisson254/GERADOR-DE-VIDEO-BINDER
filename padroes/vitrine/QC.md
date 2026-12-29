# QC · Mana & Burn · Vitrine

Medir, não adjetivar. P0/P1/P2 como em `nucleo/CHECKLIST_QUALIDADE.md`. Guardar o resultado do `qc_video.py` em `qc.json` na pasta do episódio.

## Automático
- [ ] `python3 -I comum/qc/qc_video.py <final>.mp4 --frente manaburn`: 1080×1920, 30 fps, H.264 + AAC 48 kHz, −14 LUFS (±0,5), pico < −1 dBTP, sem pretos nem silêncios. O fecho **não** é exigido (exceção do formato).
- [ ] Música ≥ 20 dB abaixo da voz durante a fala (medir, como em `audio/mix_medidas.json` do MB-VIT01).
- [ ] `python3 -I comum/qc/test_vitrine_voz.py`: narrador, trilha e mistura da Vitrine, e vozes do Sofá e do Paradoxo intactas.
- [ ] Render determinista: dois renders do mesmo quadro com `PYTHONHASHSEED` diferente dão o mesmo resultado.

## Identidade do formato (P0 se falhar)
- [ ] Nenhuma personagem visível, nem sala, quadro do Conde, calendário ou TV SAL.
- [ ] Uma só voz, a VOZ IBISSON, sem efeitos; única trilha, `manaburn/musica.mp3` (`nucleo/DECISOES.md` 29/12/2026). Conferir o `voice_id` da geração na ficha.
- [ ] Cada carta é a impressão tratada no episódio, com crédito da arte legível (≥ 24 px de altura de letra; 28 px na v2) logo abaixo dela.
- [ ] Aura na cor da carta, **atrás** da carta, nunca por cima da arte nem do texto.
- [ ] Nada de `outro_binder_916.mp4` nem fecho do scanner; logótipo BINDER por baixo da última carta (≤ 18 % da largura) até ao fim; marca d'água no canto (≤ 6 %, 50 %).
- [ ] Factos conferidos (Oracle, Scryfall, fonte oficial com data) em `ficha_factos.md`; sem preços.

## Leitura e ritmo (P1)
- [ ] Quadro 0: carta inteira + gancho legível sem som, igual à fala.
- [ ] Carta citada no gancho aparece enquanto é dita (insert).
- [ ] Nenhum intervalo > 6 s sem troca de plano (listar os tempos das trocas).
- [ ] Punch-ins ≤ 2 por carta; o texto citado fica fora da legenda.
- [ ] A/B: caixas por baixo da carta, sem sobreposição em nenhum quadro, acabam acima de y 1600; letras A e B com contraste.
- [ ] Último quadro corta seco para o quadro 0 (loop).

## Olho humano
- [ ] Folha de quadros (0, 3 s, cada corte, punch-ins, sheen, A/B, logo, último) vista em tamanho de telemóvel.
- [ ] Pronúncias dos nomes de cartas em inglês anotadas na ficha para o fundador ouvir.
