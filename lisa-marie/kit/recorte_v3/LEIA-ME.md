# Recorte v3 · camadas da personagem v2 (19/12/2026)

`recortar_v2.py` recorta as camadas de `../personagem_v2/rosto/` (base_X, boca_C, boca_E, olhos_fechados, exp_*) todas pelo mesmo processo: rembg `isnet-anime` (local, sem custo), só a maior componente ligada (tira as «orelhas fantasma» do topo de várias camadas), erosão de 1 px, desfoque de 1,2 px na borda e descontaminação da cor da borda (sem halo). Mede o desvio de cada camada em relação à `base_X` na zona dos óculos e corrige-o se passar de 0,5 px (a 19/12 todas deram 0 px).

Uso: `python3 -I recortar_v2.py PASTA_SAIDA`. Os PNG recortados não se versionam (o repositório não versiona camadas geradas). Primeiro uso: LM-EP02 (`lisa-marie/motor/lm_ep02.py`), que aplica cada expressão só na zona do rosto sobre a `base_X`.
