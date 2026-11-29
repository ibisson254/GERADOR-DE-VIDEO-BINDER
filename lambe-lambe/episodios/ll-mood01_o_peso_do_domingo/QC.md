# QC · LL-MOOD01 «O peso do domingo» · 29/11/2026

| Critério | Resultado | Como foi medido |
|---|---|---|
| Duração | 15,000 s, 450 quadros | ffprobe (contagem real de quadros) |
| Formato | 1080×1920 (9:16), 30 fps, H.264 high, yuv420p, bt709 | ffprobe |
| Reproduzível | sim, decodificado do início ao fim sem erros | ffmpeg -f null, ffprobe -count_frames |
| Áudio | nenhuma faixa de áudio | ffprobe (só stream video) |
| QC do estúdio | «Sem problemas mensuráveis» | `qc_video.py --frente lambe --sem-fecho` |
| Cartas e ordem | Drown in Sorrow → Fading Hope → Bereaved Survivor → Farewell | nome conferido no JSON do Scryfall (`cartas.json`) + folha de contacto |
| Integridade das artes | composição antes da codificação = arte original reamostrada (dif. máx. 0,07–0,14 níveis em 255); no MP4, PSNR 39,9–40,9 dB e média de cor a ≤ 2 níveis da original | comparação píxel a píxel na área da ilustração, 1 quadro por cena |
| Texto, logótipo, publicidade, molduras | nenhum | folha de contacto, quadro a quadro nas passagens |
| Pretos involuntários | 0 | blackdetect (≥ 1 quadro, limiar 10 %) |
| Flashes / saltos | luminância média 78–117 em 0–255; maior salto entre quadros 1,3 níveis | signalstats YAVG por quadro |
| Cortes bruscos | nenhum (3 dissoluções de 1,2 s) | QC + folha de contacto |
| Zona segura | ilustração entre y≈515 e y≈1240, sem corte lateral (≈ 965–990 px de largura) | folha de contacto do QC |

Limitação: a arte oficial disponível tem ~626 px de largura; no ecrã fica a ~1,55× (com a aproximação, até ~1,6×). Não foi aplicado nitidez nem filtro; em ecrã de telemóvel lê-se limpa, mas não é resolução nativa.
