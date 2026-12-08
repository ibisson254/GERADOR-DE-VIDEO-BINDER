# MB-EP28 · «Um indestrutível bloqueou. Mesmo assim, entraram 5 de dano.» (Mana & Burn · formato Narração)

- **Pedido:** fundador, 07/12/2026 17:12 UTC, com roteiro completo pensado noutro agente (34 s, cartas, fato, capa, legenda, comentário fixado, stories, QC) e «Quero que você faça esse vídeo no mesmo estilo do último só as cartas com narração». Vozes autorizadas no mesmo pedido (Mana = Erik, Burn = Talis, eleven_v4), transmitido pelo coordenador do projeto.
- **Frente:** Mana & Burn, formato **Narração** (DECISOES 05/12/2026 10:24 e revisão 15:25; referência MB-EP27 v2). Roteiro externo: SHOWRUNNER §4.3 (não se refez ideação nem roteiro).
- **ID:** MB-EP28 = próximo livre (MB-EP27 é o último no registo).
- **Originalidade:** `memoria.py pauta --objeto "Toski, Bearer of Secrets"` e `--objeto "Colossal Dreadmaw"` (07/12/2026): PAUTA LIVRE; sem atropelar/indestrutível no registo.
- **Tese:** atropelar atribui só o dano letal ao bloqueador; indestrutível não muda a conta. Toski 1/1 recebe 1, passam 5.

## Fato verificado (07/12/2026; `fontes.md`)
Oracle no Scryfall (Colossal Dreadmaw 6/6 Trample; Toski 1/1 Indestructible) e Regras Completas 702.19b via MTG Wiki: excesso só depois de dano letal atribuído; o cálculo ignora efeitos que mudam o dano de fato. Resultado do roteiro confirmado: 1 no Toski, 5 no jogador, Toski sobrevive.

## Alterações ao roteiro do fundador (§4.3)
1. Falas distribuídas pelas vozes da série: Burn = gancho, «Pronto. O esquilo segura.» (voz do defensor) e pergunta; Mana = virada, conta, regra e scanner.
2. «Lê a carta.» antes de «Só tem um detalhe» (bordão do Mana; +0,9 s).
3. «Na tua mesa» → «Na sua mesa» (PT-BR, tratamento por você).
4. Cartas no ecrã em inglês (o Toski não tem impressão em português; a Bocarra fica igual ao Toski por coerência). O nome PT «Bocarra Sinistra Colossal» vai na legenda.
5. Duração: 30,9 s com fecho (27,0 s sem fecho) contra 34 s previstos; a cena do scanner real pode crescer quando chegar a gravação.
6. Capa: modelo de 14/11 adaptado a duas cartas (Toski à frente, Bocarra atrás, selo «VIDA −5», «BLOQUEOU. / TOMOU 5»).
Sentido do episódio não mudou.

## Gancho (7 campos)
1 Quadro 0: Bocarra + Toski, caixa cinza «BLOQUEOU. ENTRARAM 5.», contador «VIDA DELE 35 −5». 2 Objeto: as duas cartas. 3 Ação: pancada com brilho laranja. 4 Som: trilha midnight_throttle + Burn a gritar + pancada grave. 5 Até 3 s: «Ele bloqueou com um indestrutível… e tomou CINCO!» (~3,1 s). 6 Promessa: entender como passou. 7 Pagamento: 9–12 s (6 − 1 = 5) e 13–18 s (setas 1 e 5).

## Rubrica (1–5)
Seleção (roteiro do fundador, sem candidatos alternativos: §4.3): gancho 5 (paradoxo «indestrutível tomou 5» no quadro 0) · originalidade 4 (primeira regra de combate da série) · compreensão 5 (uma conta: 6 − 1 = 5) · visual 4 (duas cartas, setas e contador) · compartilhamento 4 (engano comum de mesa) · recompensa 4 · adequação 4 (1 correção real do Mana; pergunta A/B no fim).
Gancho medido no ficheiro v1 (folha sem som): relevância 5 · impacto 4 · clareza 5 · curiosidade 4 · pagamento 5 (9–18 s) · identidade 4.

## Roteiro final (7 falas)
| # | Quem | Fala | Ecrã |
|---|---|---|---|
| 1 | Burn | Ele bloqueou com um indestrutível… e tomou CINCO! | duo · «BLOQUEOU. ENTRARAM 5.» · vida 35 −5 |
| 2 | Burn (defensor) | Pronto. O esquilo segura. | Toski · «TOSKI É INDESTRUTÍVEL» · Indestructible e 1/1 a verde |
| 3 | Mana | Lê a carta. Só tem um detalhe: o dinossauro atropela. | Bocarra · «SÓ TEM UM DETALHE: ATROPELAR» · Trample e 6/6 a verde |
| 4 | Mana | Seis de poder. Um de resistência. Sobram cinco. | duo · «A CONTA» · caixa cinza 6 − 1 = 5 |
| 5 | Mana | Indestrutível impede a destruição, mas não muda o dano letal: um basta para o Toski, e o resto passa. | duo · «INDESTRUTÍVEL SOBREVIVE. NÃO SEGURA O EXCESSO.» · seta 1 → Toski (treme, «SOBREVIVE»), seta 5 → vida 40 → 35 |
| 6 | Burn | Na sua mesa, indestrutível devia segurar tudo: sim ou não? | duo · «INDESTRUTÍVEL DEVIA SEGURAR TUDO?» · SIM / NÃO |
| 7 | Mana | Escaneei os dois no BINDER. A mesa esquece; a coleção, não. | «OS DOIS, DIRETO PRA COLEÇÃO» · **scanner real (falta a gravação)** |

## Produção (07/12/2026)
- Vozes: `faixas_elevenlabs.txt` (525 créditos, uma geração por faixa).
- Áudio: `build_audio.py` (janelas + atempo Burn 1,06 / Mana 1,08, trilha `manaburn/musica.mp3` com ducking) e `mix.py` (whoosh nas trocas, pancada no gancho e no dano que passa, clique na conta; −14 LUFS; voz 22,4 dB acima da trilha na fala).
- Vídeo: `render.py` (gramática do MB-EP27 v2; informação escrita só em caixa cinza com texto branco, sem painel amarelo; trecho da carta a verde; nada cortado nas laterais). Caminhos: pasta de trabalho da sessão (`/home/user/ep28`).
- Capa: `capa.py` → `MB_EP28_CAPA.png` (+ `_grelha.png`, recorte 3:4 conferido).

## Scanner real (pendente)
O roteiro pede o scanner do BINDER Vision a ler as duas cartas. Não existe gravação dessas cartas (o fecho padrão mostra a Iron Man Armor de 24/10) e a tela do app não se redesenha (`comum/outro/LEIA-ME.md`). A v1 tem um aviso «PRÉVIA · AQUI ENTRA A GRAVAÇÃO REAL» na cena 7: **não é para publicar**. Com a gravação do fundador: extrair quadros para `out/scan_frames/` e `SCAN=<mp4> python3 render.py` (o código já trata a cena).

## Controlo de qualidade (v1, sem a gravação do scanner)
Ver `qc.json`. Conferido a olho na folha de contacto: cartas inteiras, sem corte lateral, legendas fora da zona vermelha, maior trecho sem mudança visual ≤ 3 s depois de acender os trechos da carta durante a fala 5.

## Ficheiros finais
`/mnt/project-files/manaburn/ep28/`: `MB_EP28_TOSKI_v1_916.mp4` (v1, não versionado; cena do scanner com aviso de prévia), `MB_EP28_CAPA.png` (+ `_grelha.png`, também nesta pasta), `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `stories.txt`, `folha_contacto_v1.png`.

## v2 · corte de retenção (pedido do fundador 07/12/2026 17:58; vozes autorizadas no cartão às 18:00)
Diagnóstico do fundador: muita gente sai nos 3 primeiros segundos e os vídeos são longos para a promessa. Pedido: pergunta aberta no quadro 0 sem o 5, um foco por plano, informação nova a cada 1,2–1,8 s, payoff até 8 s, regra dita uma vez, 22–24 s, scanner real sem carta substituta, fecho em loop.
- Vozes novas: 431 créditos (`faixas_elevenlabs.txt`); a frase do scanner reaproveita a gravação das 17:19.
- `build_audio_v2.py` + `render_v2.py` + `capa_v2.py`. Bocarra em português (XLN 180 PT, só em baixa resolução); Toski em inglês (não há impressão PT).
- **Sem o fecho padrão** (mostra a Iron Man Armor, proibida neste pedido): o scanner real das duas cartas faz de fecho e o vídeo termina em loop com o quadro inicial. Exceção à regra do fecho só para este episódio, por pedido do fundador.
- Classificação: teste de formato «carta em close» (sem sala, TV nem chassis).
- Resultado: 22,56 s, −14,1 LUFS; o 5 entra aos 8,65 s (alvo 8,0). Ficha técnica e QC por quadro: `FICHA_TECNICA_v2.md`, `QC_v2_quadros.png`, `qc_v2.json`.
- A v2 substitui a v1 (arquivada em `/mnt/project-files/manaburn/ep28/v1/`). Continua **PRÉVIA**: a cena do scanner tem «ATIVO EM FALTA».

## v3 · versão final (fundador 07/12/2026 18:26: «No ativo que falta pode colocar o vídeo padrão final»)
- O fecho padrão (`comum/outro/outro_binder_916.mp4`) entra no lugar do scanner das duas cartas. Por isso saíram a frase do Mana «Escaneei os dois no BINDER…» e o texto «OS DOIS, DIRETO PRA COLEÇÃO» (a imagem não os prova). Termina no quadro inicial com o 5 (loop).
- `SEM_SCANNER=1 FECHO_PADRAO=1 python3 build_audio_v2.py` + `FECHO_PADRAO=1 python3 render_v2.py MB_EP28_v3_FINAL_916.mp4`. 0 créditos novos.
- 22,70 s · 1080×1920 · 30 fps · −14,1 LUFS até ao fim da voz (−14,8 no total, com o fecho sem voz) · pico −1,9 dBTP · payoff 8,65 s · fecho 17,33–21,20 s, loop 21,20–22,70 s. `qc_video.py` marca «fecho ausente no fim» e «pretos 18,87–19,33 s»: os dois vêm do fecho estar antes do loop e da sua própria passagem a preto (esperado). QC por quadro: `QC_v3_quadros.png`.
- Legenda: CTA trocado para «Escaneie no BINDER Vision e monte a sua coleção» (sem dizer que as duas cartas foram escaneadas); texto alternativo e story das 09:00 ajustados.
- Ficheiros finais: `/mnt/project-files/manaburn/ep28/MB_EP28_v3_FINAL_916.mp4`, `MB_EP28_v2_CAPA.png`, `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `stories.txt` (v1 e v2 em subpastas).

## v4 · versão final (fundador 07/12/2026 18:49: tirar o ~1 s das duas cartas depois do fecho)
- Sem o loop final: o vídeo acaba no fim do fecho padrão. `SEM_SCANNER=1 FECHO_PADRAO=1 SEM_LOOP=1` em `build_audio_v2.py` e `render_v2.py`. 0 créditos.
- 21,17 s · 1080×1920 · 30 fps · −14,4 LUFS · pico −1,8 dBTP · fecho presente a partir de 17,33 s · `qc_video.py` sem problemas (`qc.json`). Abaixo dos 22–24 s pedidos às 17:58 por decisão do fundador às 18:49.
- Ficheiro final: `/mnt/project-files/manaburn/ep28/MB_EP28_v4_FINAL_916.mp4` (v1–v3 em subpastas).

## v5 · MONTAGEM FINAL 10/10 (fundador 07/12/2026 19:28; fala nova do scanner autorizada no cartão às 19:40)
- 18,77 s · 1080×1920 · 30 fps · −14,1 LUFS · pico −2,1 dBTP · «= 5» aos 6,52 s · um texto principal por bloco · loop (último quadro = quadro 0). Detalhe em `FICHA_TECNICA_v5.md`, quadros em `QC_v5_quadros.png`.
- Scanner: gravação real do fecho com a Iron Man Armor trocada pela Bocarra e depois pelo Toski (`scan_comp.py`), sem rótulo, preço, Confirmar nem card final (exceção pedida; ver DECISOES 07/12 19:28). `qc_video.py` assinala «fecho ausente»: esperado.
- Fala nova (Erik, eleven_v4, 66 créditos): «Escaneia as suas cartas no Binder e organiza a coleção.» («tuas» → «suas», PT-BR).
- Comandos: `python3 scan_comp.py cards/dreadmaw_pt.png scan5/dread`, idem Toski; `python3 build_audio_v5.py`; `python3 render_v5.py MB_EP28_v5_FINAL_916.mp4`; `python3 capa_v5.py`.
- Ficheiro final: `/mnt/project-files/manaburn/ep28/MB_EP28_v5_FINAL_916.mp4` (v1–v4 em subpastas).

## v6 · versão final (fundador 07/12/2026 20:27: «Acelere um pouco a imagem das cartas escaneadas e coloque a logo no final igual era antes e tire a imagem que está no final das duas cartas»)
- Scanner a 0,9× (2,6 s), parte da logo do fecho padrão no fim (16,18–18,53 s), sem o loop das cartas. 18,53 s, −14,1 LUFS, = 5 aos 6,52 s, 0 créditos. Detalhe em `FICHA_TECNICA_v5.md` (secção v6), `QC_v6_quadros.png`, `qc_v6.json`.
- Ficheiro final: `/mnt/project-files/manaburn/ep28/MB_EP28_v6_FINAL_916.mp4` (v1–v5 em subpastas).

## v7 · correção (08/12/2026 01:20)
- Defeito da v5/v6: a máscara do polegar (cor de pele) apanhava a armadura vermelha da Iron Man e deixava-a por cima da arte das cartas no scanner. `scan_comp.py` passa a limitar a máscara à zona do polegar. Resto igual à v6. Ficheiro: `/mnt/project-files/manaburn/ep28/MB_EP28_v7_FINAL_916.mp4` (v6 em v6/), `QC_v7_quadros.png`.

## Falta o fundador
1. (Resolvido na v3 com o fecho padrão.)
2. Ver a versão final, aprovar capa, legenda e comentário fixado e escrever «Aprovação final: <nome> · <data>» aqui; depois `python3 comum/ferramentas/eventos.py concluir MB-EP28 --qc manaburn/episodios/ep28_indestrutivel_tomou_5/qc.json`.

## Handoff
07/12/2026 ~17h40 UTC · MB-EP28 produzido (v1 sem scanner real) e entregue em `/mnt/project-files/manaburn/ep28/`; vozes autorizadas = PUBLICADO pelo `eventos.py vozes`. Próximo: gravação do scanner → v2 → aprovação final → `eventos.py concluir MB-EP28`.
