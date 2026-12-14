# MB-VIT01 · ficha de factos (consultas a 14/12/2026, 18h40–19h00 UTC)

Regra de conflito: Wizards, depois Scryfall. Sem preços em nenhum texto (os preços existem na fonte; não se citam).

| # | Facto (como entra no vídeo) | Fonte | Consulta | Resultado / correção |
|---|---|---|---|---|
| 1 | Três drops e **17 cartas** (fala 1 e gancho) | Wizards, «Secret Lair Announces: Doomsdrop» https://magic.wizards.com/en/news/announcements/secret-lair-announces-doomsdrop | 14/12 | The Will of Doom 5 + Bound by Fate 6 + Squirrel Girl 6 = **17**. Confirmado; nada muda. Scryfall SLD 2583–2588 e 2600–2610 bate (17 números). |
| 2 | Necropotence no drop do Destino (fala 2) | Wizards (idem) | 14/12 | The Will of Doom: Praetor's Grasp («The Clutches of Doctor Doom»), Court of Ambition, Infernal Grasp, Necropotence, Command Tower. Confirmado. |
| 3 | «Uma de vida, guarda uma carta. Quantas quiser.» (fala 4) | Scryfall, Oracle de Necropotence | 14/12 | «Pay 1 life: Exile the top card of your library face down. Put that card into your hand at the beginning of your next end step.» Sem limite de ativações. «Guarda» descreve a carta exilada à parte que vai para a mão no fim do turno; não se diz «compra». Mantida. |
| 4 | Wrath of God com o **Thor** (fala 6) | Bleeding Cool 14/12 https://bleedingcool.com/games/doctor-doom-takes-over-magic-the-gatherings-latest-secret-lair/ + imagem oficial (Scryfall SLD 2600, arte Terry Dodson) | 14/12 | Thor visível na arte. Confirmado. Oracle: «Destroy all creatures. They can't be regenerated.» |
| 5 | Decree of Pain com o **Destino** (fala 7) | Bleeding Cool (idem) + imagem (Scryfall SLD 2603, arte Peter Scanlan) | 14/12 | Doutor Destino visível na arte. Confirmado. Oracle: destrói todas as criaturas e compra uma carta por cada uma (varre-mesa). |
| 6 | Sol Ring no drop **Squirrel Girl** (falas 1, 8, 9) | Wizards (idem); Scryfall SLD 2587 (arte Veronica Fish) | 14/12 | Confirmado. Bleeding Cool não nomeia personagem no Sol Ring; a arte mostra esquilos. |
| 7 | «A carta mais jogada do Commander» (fala 1) | EDHREC: página Sol Ring (json.edhrec.com/pages/cards/sol-ring.json) e Top Cards (últimos 2 anos); Scryfall edhrec_rank = 1 | 14/12 | **N.º 1** do EDHREC (rank 1; 1.º do Top Cards). Em 9.086.915 de 10.906.957 decks elegíveis (≈ 83 %). A lista «de todos os tempos» não abre pela shell (AccessDenied); o rank 1 do EDHREC sustenta a frase. Mantida. |
| 8 | Garota Esquilo já derrotou o Destino nos quadrinhos (fala 9) | Wikipedia «Squirrel Girl» (1.ª aparição em *Marvel Super-Heroes* vol. 2 n.º 8, Winter 1991, «defeats the villainous Doctor Doom»); CBR «Squirrel Girl: 15 Things» («Her first appearance and she defeated Doctor Doom!»); MTG Insider 03/12 («famously defeated Doctor Doom in the comics»); Marvel.com confirma a edição (n.º 8, publicada 01/01/1992) | 14/12 | Três fontes. Fala mantida. Nota: a capa diz «Winter 1991»; a Marvel lista a publicação a 01/01/1992 (o pedido dizia 1992). |
| 9 | Venda «Quarta, dia 16» (fala 10) e 14h de Brasília (legenda) | Wizards (chegada à loja 16/12/2026); Bleeding Cool (16/12, 9h PT); MTG Insider (quarta, fora do habitual de segunda) | 14/12 | 9h PST (UTC−8) = 17h UTC = **17h Lisboa** (WET) = **14h Brasília** (UTC−3, sem horário de verão). 16/12/2026 é quarta. Confirmado. |
| 10 | *Avengers: Doomsday* a 18/12 (contexto; não entra no vídeo) | Vice 03/12 | — | Não usado em fala nem legenda. |

## Alterações ao roteiro do pedido (e porquê)

- **Fala 8**: «Todo Secret Lair tem *Sol Ring*» → «Secret Lair já fez mais de trinta *Sol Ring*». A frase original é falsa à letra (o próprio drop do Destino não tem Sol Ring). Scryfall, `set:sld !"Sol Ring"` a 14/12: 33 impressões. A objeção do Burn mantém-se.
- Nenhuma outra fala mudou. Pronúncias escritas foneticamente só no texto enviado ao ElevenLabs (Nécro-pôtens, Réth óv Gód, Dicrí óv Pêin, Sól Ring, Sícret Lér, Comânder); a legenda usa os nomes reais.

## Auditoria de pauta

`memoria.py pauta --objeto "Secret Lair Doomsdrop Sol Ring Necropotence"` bloqueava por semelhança com «Sol Ring» (MB-EP23, MB-EP30 scanner, LL-R03). Com o objeto exato («Secret Lair Doomsdrop (Marvel, Doutor Destino)») → **PAUTA LIVRE**. O episódio foi pedido pelo fundador a 14/12 com o tema fechado.
