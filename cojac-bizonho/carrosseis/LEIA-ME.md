# Carrosséis Cojac & Bizonho · o que está aqui

- `montar.py`: montagem final segundo `../MODELO_CARROSSEL.md` (roteiro JSON + artes q1–q4 sem texto, cabeçalho com o símbolo BINDER). Zero créditos.
- `tNN_<nome>/roteiro.json`: texto final e balões de cada tira; `LEGENDA.md`: legenda, comentário fixado e texto alternativo (versão de 06/12, arte sépia).
- `arte_folha_sepia/`: scripts **provisórios** de 06/12 que recortaram os dois personagens da folha sépia (`../kit/personagens/REFERENCIA_FIXA_dupla_sepia.jpg`) e montaram as tiras entregues ao fundador. Usam caminhos de `/tmp` da sessão (folha em `/tmp/sep/sheet.png`, fundo `bg.npy` de 16 MB fora do Git, e `arte_folhas_v1/compor.py` em `/tmp/arte/`); servem de registo e ponto de partida, não correm sem preparar esses caminhos. `tiras/tNN/roteiro.json` = posições dos balões para essa arte.
- `arte_folhas_v1/`: scripts da versão anterior (folhas Gemini da esfinge, substituídas a 06/12 02:44); o `compor_sep.py` reaproveita funções daqui.
- `PRONTAS_PARA_POSTAR_06-12.md`: nota de entrega das tiras de 06/12 (limites da arte).

Imagens fora do Git (regra do repositório): carrosséis prontos em `/mnt/project-files/quadrinhos/prontas_para_postar/`, provas de layout em `/mnt/project-files/quadrinhos/carrosseis/provas_2026-12-06/`, folhas antigas em `/mnt/project-files/quadrinhos/folhas/`.
