# Lote de janeiro de 2027 · scripts

Montaram os MB-EP52 a EP61, as capas, as caixas de perguntas e os registos, a 24/12/2026. Os caminhos são os da máquina em que correram (`/home/user/...`): adaptar antes de reutilizar.

- `J.py`: monta o kit de um episódio e as cenas comuns (sala, TV, carta grande com brilho, A/B). `e1.py` e `e2.py`: roteiro, cenas e sons de cada episódio.
- `prompts.py`: textos para as vozes. `vozes.py`: põe os takes escolhidos nos kits. `fila.py`: render, QC, fecho e versão do Drive.
- `capas.py`, `caixas.py`: capa e Story da caixa de perguntas do Mana & Burn. `caixa_tira.py`: a mesma caixa para o Cojac & Bizonho. `compor_jan.py`, com `lib.py` e `pecas.py`: quadros das tirinhas T11 e T12.
- `dados.py`, `regs.py`: dados e texto dos registos.
