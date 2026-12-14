# MB-VIT01 · «Vitrine #01 · Doomsdrop» (Mana & Burn · Vitrine)

- **Pedido:** fundador, 14/12/2026 18:39 UTC (prompt «Mana & Burn · Vitrine #01 Doomsdrop», projeto claude.ai). Especial fora da numeração; formato novo **Vitrine** (só cartas + vozes off), exceções em `nucleo/DECISOES.md` 14/12/2026.
- **Estrutura:** Padrão v3 «Lacuna», molde Detetive: «porque é que a carta mais jogada foi parar num esquilo?».
- **Publicação alvo:** terça 15/12/2026, 21h Lisboa (18h Brasília); limite quarta 16/12 antes das 17h Lisboa (abre a venda).
- **Factos:** `ficha_factos.md`. **Fronteiras:** não é mercado (Multiverse Capital) nem crítica de arte (Conde); o Giro de 20/12 só pode ter uma linha.

## Gancho (7 campos)
1. Quadro 0: Necropotence (versão Doomsdrop) inteira, aura violeta.
2. Texto: «17 CARTAS PRO DESTINO. A MELHOR FOI PRUM ESQUILO?» (0–3 s).
3. Conflito: o vilão que exige tudo perde a carta mais jogada para um esquilo.
4. Número: 17.
5. Pergunta aberta: onde está o Sol Ring.
6. Pagamento: fala 9 (Garota Esquilo, que já derrotou o Destino).
7. Ação pedida: comentar A ou B.

## Roteiro definitivo (vozes: Burn = Talis, Mana = Erik, eleven_v4)

| # | Voz | Início (s) | Carta | Fala |
|---|---|---|---|---|
| 1 | Burn | 0,12 | Necropotence | Dezessete cartas pro Doutor Destino... e a mais jogada do Commander foi parar num *esquilo*? |
| 2 | Mana | 5,55 | Necropotence (punch-in no nome) | Calma. O Destino ficou com a *Necropotence*. |
| 3 | Burn | 8,80 | Necropotence (punch-in em «Pay 1 life») | Necro? Aquela que você paga *vida*? |
| 4 | Mana | 11,33 | Necropotence (aura a 100 %) | Uma de vida, guarda uma carta. *Quantas* quiser. |
| 5 | Burn | 15,00 | Wrath of God (corte 14,88) | E os *heróis*? |
| 6 | Mana | 16,17 | Wrath of God (punch-in no texto) | O *Thor* ganhou o Wrath of God. |
| 7 | Mana | 18,61 | Decree of Pain (corte 18,49; nome, depois texto) | E o Destino ganhou o Decree of Pain. Um varre-mesa pro herói, outro pro *vilão*. |
| 8 | Burn | 23,91 | Sol Ring (corte 23,79; sheen) | Tá, e o Sol Ring? Secret Lair já fez mais de trinta *Sol Ring*. |
| 9 | Mana | 28,25 | Sol Ring (aura sobe; punch-in na arte) | Esse tá no drop da *Garota Esquilo*. A heroína que já derrotou o Destino nos quadrinhos. |
| 10 | Mana | 33,38 | Sol Ring + A/B | Quarta, dia 16. A: a Necro do *Destino*. B: o Sol Ring do esquilo. |
| 11 | Burn | 39,89 | Sol Ring + logo BINDER | Perder pro esquilo... *de novo*. |

Loop: corte seco no fim da fala 11 (42,2 s); volta à fala 1.

## Produção
- Vozes: 14/12/2026 18:42 UTC, uma geração por personagem (autorização no pedido): Burn 167 créditos (17,12 s), Mana 237 créditos (27,92 s), **total 404**. Flow ElevenLabs BIMIzzBytiJj2FgODz7n. Marcas de palavra em `audio/words.json`; cortes e linha do tempo em `render/plano.py` → `audio/plano.json`.
- Visual: `render/render.py` + componente novo `manaburn/kit/vitrine/aura_carta.py` (não havia `tv_galeria.*` no kit; nada reaproveitável para aura por cor). Carta a 920 px (85 %), flutuação ±6 px/3 s, inclinação ±3°, flash de 2 quadros na cor seguinte, punch-ins 1,0→1,5 em 7 quadros (arte do Sol Ring a 1,35), sheen único no Sol Ring.
- Áudio: `render/audio.py`. Trilha da série (`manaburn/musica.mp3`, midnight_throttle, a partir de 8 s) a −22 LUFS nas pausas e ≥ 20 dB abaixo da voz durante a fala (regra da série para a tradução do Instagram; medido 20,5 dB); boom sintetizado em cada corte; tilintar sintetizado no sheen. **−14,0 LUFS, −1,8 dBTP.**
- Final: 1080×1920, 30 fps, H.264 + AAC 48 kHz, 42,2 s, 1.266 quadros. Não versionado: `/mnt/project-files/manaburn/vitrine/01-doomsdrop/`.

## Controlo de qualidade (14/12/2026)
- Quadros aos 0, 3, cada corte, sheen, A, B, logo e último: `QC_quadros.png` (entrega). Carta inteira e gancho no quadro 0; nenhuma personagem do Mana & Burn; sem logótipo Magic/Marvel fora das cartas; legenda na faixa de cima, nunca sobre o texto citado (nos punch-ins o texto citado fica a meio do ecrã).
- Sincronização: legenda gerada das marcas de palavra do ElevenLabs no mesmo plano que coloca o áudio (desvio 0 quadros por construção; aparece 0,04 s antes da palavra).
- 2 rondas: contraste da letra «A» no cartão A/B corrigido na 2.ª.
- Limitações: na fala 1 a legenda só aparece depois dos 3 s (até lá o gancho cobre o mesmo texto); no punch-in da arte do Sol Ring a legenda passa por cima do nome da carta (não citado nessa fala).

## Ficheiros finais
`/mnt/project-files/manaburn/vitrine/01-doomsdrop/`: `ManaBurn_Vitrine01_Doomsdrop.mp4` (1080×1920, 30 fps, H.264, AAC 48 kHz, 42,2 s), `capa.png` (quadro 0), `QC_quadros.png`, `legenda.txt`, `comentario_fixado.txt`, `alt_text.txt`, `ficha_factos.md`, `audio/burn.mp3` e `audio/mana.mp3` (gerações do ElevenLabs), `cards/` (PNG das 4 cartas). Vídeos não versionados.

## Rubrica de seleção
Tema escolhido pelo fundador no pedido (sem candidatos alternativos). Pontos fortes: atualidade (venda a 16/12, dois dias antes de *Avengers: Doomsday*), ironia clara numa frase, carta n.º 1 do Commander, pergunta A/B de uma letra. Risco: hype de Secret Lair puxa para preço (evitado: sem preços).

## Por ouvir antes de publicar
Pronúncias: «Necropotence» (fala 2), «Wrath of God» (fala 6), «Decree of Pain» (fala 7), «Sol Ring» e «Secret Lair» (fala 8), «Commander» (fala 1).

## Estado
Vozes autorizadas no pedido → PUBLICADO pela regra de 28/11 (`eventos.py vozes`). Falta o fundador ver, publicar e escrever a aprovação final.
