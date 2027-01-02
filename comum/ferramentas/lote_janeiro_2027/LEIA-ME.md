# Lote de janeiro de 2027 · scripts

Montaram os MB-EP52 a EP61, as capas, as caixas de perguntas e os registos, a 24/12/2026. Os caminhos são os da máquina em que correram (`/home/user/...`): adaptar antes de reutilizar.

- `J.py`: monta o kit de um episódio e as cenas comuns (sala, TV, carta grande com brilho, A/B). `e1.py` e `e2.py`: roteiro, cenas e sons de cada episódio.
- `prompts.py`: textos para as vozes. `vozes.py`: põe os takes escolhidos nos kits. `fila.py`: render, QC, fecho e versão do Drive.
- `capas.py`, `caixas.py`: capa e Story da caixa de perguntas do Mana & Burn. `caixa_tira.py`: a mesma caixa para o Cojac & Bizonho. `compor_jan.py`, com `lib.py` e `pecas.py`: quadros das tirinhas T11 e T12.
- `dados.py`, `regs.py`: dados e texto dos registos.

## Terceiro lote (24/12/2026 22:44)

MB-EP62 a EP70, com os mesmos `J.py`, `vozes.py`, `fila.py`, `capas.py` e `caixas.py`.

- `e3.py`: roteiro, cenas e sons. `pega.py`: descarrega as vozes do ElevenLabs. `dados3.py`, `regs3.py`: dados e texto dos registos, já com evidência, hipótese e métrica.
- `compor_l3.py`: quadros das tirinhas T13 a T16. Os Stories estão em `conde/` e `oraculo/episodios/stories_2027-01/` (`conde_l3.py`, `tubo_l3.py`).

## Corrida diária (desde 26/12/2026)

Um episódio por briefing, com os mesmos motores. `e4.py`: roteiro, cenas e sons (MB-EP71 em diante). `dia71.py`, `dia72.py`, `dia73.py`, `dia74.py`, `dia75.py`, `dia76.py`, `dia78.py`, `dia79.py`: registo da entrega e ficha de cada dia. `ent_v2.py`: v2 dos Stories de 14 e 15/01 pedidas no manifesto.
- `sala=True` em `e4.py` (desde o MB-EP75 v2): dupla e TV inteiras em baixo, carta e conta na parede. `capa_sala.py` faz a capa com a carta inteira; `fecho_sala.py` faz a cópia do fecho sem «decks».
