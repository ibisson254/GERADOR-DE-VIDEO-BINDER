# LL-INT01 · Controlo de qualidade

## v2 · 12 s (03/12/2026, 23h40) · a publicar
Ficheiro: `LL-INT01_v2_12s_FINAL.mp4` (`reel_v2.py`). Stream de vídeo sha256 `5a0b1c54290b1223dac4ee3e8799c2aa9c08460c69786588aa0853be07d06dfa` (igual na pasta do projeto).
- 1080×1920, 30 fps, H.264, **11,97 s** (8,1 s + fecho 3,87 s) ≤ 12 s pedidos; **sem faixa de áudio** (ffprobe: só vídeo); fecho detetado a 8,1 s; `qc_video.py --frente lambe`: sem problemas mensuráveis (`qc_v2.json`).
- A olho (folha `LL-INT01_v2_12s_FOLHA_CONTACTO.png`, 20 quadros): quadro 0 com a pergunta e a carta; logótipo inteiro e redondo antes do rasgo; rasgo de cima para baixo em 0,70 s com franja branca, fios de cola e metades que caem em 0,35 s; cartaz escondido limpo aos 3,55 s; «COMUNIDADE» saía encostado às bordas a 128 px → 116 px (corrigido num 2.º render). Tempos de leitura: pergunta ~1,45 s, «NÃO É CONTRA QUEM PODE IR.» 1,3 s, «É CONTRA QUEM FICA DE FORA.» 1,0 s, mensagem final 1,45 s: curtos mas legíveis; ver no telemóvel.
- Cortado para caber em 12 s: atos 2 e 3 (porta/bolso, custo de pertencer) e o último cartaz («A cultura é nossa…»); a nota de independência passou para o cartaz final.

## v1 · 28,47 s (03/12/2026, 23h05) · substituída pela v2

Ficheiro: `LL-INT01_COMUNIDADE_NAO_E_CAMAROTE_FINAL.mp4` (render v3; v1 e v2 foram provas internas não entregues).
Hash do stream de vídeo (sha256, `ffmpeg -map 0:v -c copy -f streamhash`): `95fa3e1d820265ab6b3d8c3a733914510714aeaacff9b93ae71aa48f424fb937` (igual no contentor e na cópia da pasta do projeto).

## Medido
| Requisito | Resultado |
|---|---|
| Formato | 1080×1920, 9:16, 30 fps, H.264, yuv420p, 28,47 s (24,6 s + fecho 3,87 s), 14,0 MB |
| Silêncio | **sem faixa de áudio** (ffprobe: só um stream, de vídeo; `qc_video.py`: «sem áudio»); render com `audio=False` |
| Fecho | fecho oficial do scanner detetado a 24,6 s (dif. 0,06) |
| Barras pretas / corte lateral | nenhuma: todas as peças compostas no canvas 1080×1920; câmara com zoom ≥ 1,025 e borda refletida |
| Marcas de água | nenhuma |
| `qc_video.py --frente lambe` | «Sem problemas mensuráveis» (`qc.json`) |

## Conferido a olho (folha de contacto `LL-INT01_FOLHA_CONTACTO.png` + quadros-chave a 1080×1920)
- **Quadro 0**: cartaz «A CULTURA GEEK É DE QUEM?» em tela cheia com a carta Gather the Townsfolk (sinal de Magic no quadro 0); na v1 o texto saía cortado nas bordas com o zoom de abertura → letra 104 px e zoom 0,30 (corrigido).
- **Cartaz da CCXP**: logótipo inteiro, redondo, sem deformação, cor original; só a textura do papel por cima. Parado 1,2 s antes do rasgo.
- **Rasgadura** (12,60–13,90 s, quadros a 12,60 / 12,75 / 12,90 / 13,10 / 13,30 / 13,60 s): começa no topo no quadro do impacto, desce até ao fundo em 0,85 s, as metades abrem em sentidos opostos e caem em 0,45 s; borda com franja branca e fibra, fios de cola junto à frente, sombra das metades descoladas, restos de cartazes antigos (amarelo, kraft, creme) à volta do cartaz preto. O logótipo fica dividido pela linha do rasgo; cada metade é a impressão original deslocada como corpo rígido (nada esticado). Na v1 a franja era fraca e a abertura estreita → franja mais larga, abertura até 16° e câmara que acompanha a frente (corrigido). Lê-se em velocidade normal: 1,3 s de ação, sem câmara lenta.
- **Legibilidade no telemóvel** (quadros reduzidos a 270 px de largura, o tamanho de um telemóvel na folha): todas as frases lêem-se; «COMUNIDADE» saía cortado na v1 (150 px) → 124 px; «NÃO SÓ DE QUEM PODE PAGAR.» partia em 3 linhas → 82 px, 2 linhas (corrigido).
- **Zona segura** (y 280–1500): textos principais dentro; a faixa «MAS O BOLSO DECIDE…» vai até ~1545 px de papel com o texto até ~1530 (folga pequena, aceite); a nota de independência fica a ~1260.
- **Cartas**: inteiras, recortadas à tesoura, fita só nos cantos de cima, nada sobre a arte nem sobre o rodapé.
- **Continuidade**: cada cena abre com cartaz novo colado por cima; sem saltos; o cartaz escondido só aparece no instante do rasgo (tapado até lá).
- **Marca BINDER**: só no fecho oficial, nas cores próprias; nada tingido de rosa.

## Não conferido (limitações reais)
- O vídeo não foi visto em reprodução em tempo real por uma pessoa: a avaliação da rasgadura é por quadros-chave (12 quadros entre 12,6 e 13,9 s). **Ver no telemóvel antes de publicar.**
- A sincronização com a música não pôde ser testada (o estúdio não tem o áudio, por regra da missão).
