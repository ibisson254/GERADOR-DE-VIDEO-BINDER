# MC-EP12 · «188 jogadores. Três Golgari no top 8.» · Pioneer Showcase Challenge (MTGO, 29/11/2026)

Missão do fundador (01/12/2026 14:00, «Missão de produção autónoma — TUBO / episódio: o deck que venceu duas vezes o mesmo adversário»): episódio do TUBO sobre o Pioneer Showcase de 29/11/2026 (188 jogadores, Izzet Lessons campeão), com os banimentos de 30/11 só como contexto. Autonomia total nos detalhes; voz oficial incluída na missão («Preparação da voz oficial», «resultado obrigatório: vídeo finalizado»).

## Auditoria e decisões (fase 2 da missão)
- Pauta: `memoria.py pauta` → PAUTA LIVRE. Os banimentos já foram objeto do MB-EP24 (Mana & Burn); aqui entram só como consequência, com outro ângulo (o torneio e a lista campeã).
- Resultado oficial: MTGTOP8 (evento 94735, liga a página oficial do MTGO): 188 jogadores; top 8 completo; listas do 1.º, 2.º e 3.º-4.º lidas (`fontes.md`).
- **Tese do pedido não confirmada:** «duas vitórias consecutivas contra Golgari no top 8» exige a chave do top 8 (quartos e meia-final), que nenhuma fonte acessível publica. Pela regra da própria missão («retirar a afirmação»), saiu do vídeo e do título. Fica só o confirmado: **a final foi contra um Golgari** (1.º contra 2.º) e havia **três Golgari no top 8**. O título passou a «188 jogadores. Três Golgari no top 8.» Se o fundador tiver a chave do MTGO, a tese pode voltar numa v2 (uma frase nova).
- Banimentos: anunciados a 30/11/2026 (Wildgrowth Walker, Badgermole Cub, Academic Dispute, Monstrous Rage; Amalia Benavides Aguirre liberada). **Data de entrada em vigor não encontrada**: o vídeo não a diz.
- «Izzet Lessons intacto»: não se afirma para o arquétipo. Verificado só para **estas 75 cartas** (0 banidas; Academic Dispute não está na lista). No ecrã: «vale para estas listas. Outras podem mudar.»
- Interpretações marcadas: «Leitura do TUBO» na voz e no ecrã. «Uma final não prova superioridade sobre um arquétipo» na ficha de campeão.
- Nada inventado: sem jogadas, falas, reações da comunidade, partidas simuladas nem funções do BINDER Vision. Sem foto do campeão: silhueta (CONTEXTO §6.4).
- Identidade: TUBO, voz Antonio de Jesus (eleven_v4), tema original do TUBO, CRT verde. Sem voz, mascote ou música novas.

## Gancho visual (§4.1)
1. Quadro 0: Thor, God of Thunder grande e aceso (sem flash), etiqueta «IZZET LESSONS · CAMPEÃO», pergunta «3 GOLGARI NO TOP 8. QUEM GANHOU?», crédito das cartas no rodapé.
2. Objeto: a carta que faz o dano do deck campeão (Thor) e as duas peças à volta (Sheoldred do lado Golgari, Gran-Gran do lado Izzet).
3. Ação: entrada com escala no quadro 0; «188 JOGADORES» aos 0,45 s; cartas de apoio aos 0,9 s.
4. Som: impacto + carta no quadro 0, pop no número, cartas nas de apoio.
5. Descoberta até 3 s: 188 jogadores, três Golgari no top 8, e um campeão Izzet.
6. Promessa: como uma lista de 7 criaturas ganhou a um campo cheio de Golgari, e o que os banimentos mudam.
7. Pagamento: as duas listas completas, a peça Gran-Gran + Thor no Oracle, as remoções que não chegam ao Thor, o Badgermole Cub banido nas duas listas Golgari do top 4 e 0 banidas na lista campeã.

| Rubrica | Prevista | Medida (final) |
|---|---|---|
| Relevância visual | 4 | 4 |
| Impacto inicial | 4 | 4 |
| Clareza | 4 | 4 |
| Curiosidade | 4 | 4 |
| Pagamento | 5 | 4 |
| Identidade | 5 | 5 |

## Roteiro definitivo (voz; legendas em `MC_EP12_LEGENDAS.srt`)
1. Cento e oitenta e oito jogadores. Três Golgari no top oito. E um Izzet Lessons campeão.
2. Showcase de Pioneer, MTGO. Dados do MTGTOP8:
3. Na final, derrotou um Golgari.
4. Só sete criaturas. Dezoito Lessons.
5. Com três Lessons no cemitério, a Gran-Gran barateia as mágicas.
6. E o Thor transforma o custo de cada uma em dano.
7. O Golgari responde com descarte e remoção. Mas Fatal Push e Abrupt Decay não matam o Thor.
8. No dia seguinte, a Wizards baniu o Badgermole Cub, dos dois Golgari do top quatro.
9. E a Academic Dispute, que não estava nas setenta e cinco cartas do campeão.
10. Leitura do TUBO: a lista campeã sai inteira da mudança. O Golgari, não.
11. Agora que o Pioneer mudou: você apostaria no Izzet Lessons, ou outro arquétipo vai dominar?
12. Probabilidade calculada. Humanos, imprevisíveis.

Precisão no ecrã (a voz simplifica): «barateia as mágicas» = mágicas **não-criatura** custam {1} a menos; «custo» do Thor = **valor de mana**, que o desconto não muda; Bitter Triumph e Extinction Event chegam ao Thor.

## Produção (03/12/2026)
- Voz: Antonio de Jesus, eleven_v4, flow OhrR8NJbGrZqmRGKIk21. Tomada principal khKq4nIFk59qLOEofRJf (**783 créditos**, 51,3 s). A frase 3 saiu ambígua («Na final, venceu o Golgari.» soa como se o Golgari tivesse ganho): regravada só ela, tw4bWSrtY6hO6hZykTxi (**30 créditos**), e trocada na montagem. **Total: 813 créditos.**
- Montagem da voz pelos tempos de palavra do ElevenLabs (`montar_voz.py` nesta pasta; `voz.mp3`, `voz_patch_final.mp3`, `voz_montada.wav` não versionados): pausas para a ficha de campeão (2,7 s) e as duas listas (1,4 s e 0,5 s). `voz_tempos` (âncoras) + `legendas` (frases longas divididas pelo tempo da palavra).
- Planos (`dados/episodio.json`): `gancho_grade` → `tubo_abertura` → `lista` top 8 (elBB e os três Golgari a verde) → `campeao` (silhueta) → `decklist` elBB (60 + 15, uma página) → `combo` Gran-Gran → `combo` Thor → `decklist` NAP_DARKMAGE_MJM (60 + 15) → `combo` Fatal Push + Abrupt Decay → `combo` Badgermole Cub → `combo` Academic Dispute → `previsao` («Leitura do TUBO») → `pergunta1` (Thor VS Sheoldred, 3 chips) → `tubo_fecho`. Ducking 20 dB.
- Trilha: tema original completo com 2 compassos repetidos (27,55 → 34,41 s do original), fim natural no fim do fecho (chave `trilha`).
- Motor (chaves novas, episódios antigos iguais): `legendas`; `lista.destaque_idx` e `lista.x_nome`; `decklist.contagem_grupo`; `previsao` com 3 linhas; `pergunta1.sem_C`; crédito de carta aceita o `creditos.json` do `cartas.py`.

## Controlo de qualidade (03/12/2026)
`qc_video.py --frente tubo` (`qc_final.json`): 1080×1920, 30 fps, h264/yuv420p, **65,32 s (61,45 s sem fecho)**, −14,0 LUFS, pico −2,1 dBTP, fecho presente desde 61,45 s. Único aviso: **P2 de duração** (perfil 25–45 s), aceite pela missão («a duração necessária, sem enchimento»): a voz sozinha tem 51 s e as pausas extra (6,3 s) servem só a ficha de campeão e as duas listas.
- Revisão integral, quadro a quadro a cada 0,5 s (130 quadros, duas passagens). 1.ª passagem: três linhas de ecrã entravam tarde demais para serem lidas («O desconto não muda o valor de mana», «Bitter Triumph e Extinction Event, sim», «Também: Wildgrowth Walker, Monstrous Rage»): antecipadas e novo render. 2.ª passagem: sem cortes de texto, sem sobreposições, legendas em 1–2 linhas, créditos de carta sempre que há carta, trilha audível até ao fim do fecho (−17 dB médio nos últimos 1,5 s).
- Na revisão dos stills antes do render: legendas de 3 linhas que tapavam o título dos cartões (divididas pelo tempo da palavra) e posições «3-4»/«5-8» coladas aos nomes no top 8 (nomes afastados).
- Trilha: tema original, 2 compassos repetidos, andamento ×1,017, fim natural aos 65,22 s (vídeo 65,32 s).
- Regressão do motor: as mudanças só atuam com chaves novas no `episodio.json`; os valores por omissão dão exatamente o desenho anterior.

## Relatório de validação
| Pedido da missão | Estado |
|---|---|
| 188 jogadores, Izzet Lessons campeão | confirmado (MTGTOP8 + página oficial do MTGO) |
| «Duas vitórias consecutivas contra Golgari» | **não confirmado** (chave do top 8 não pública): retirado; fica «na final, derrotou um Golgari» |
| Abertura «188 jogadores…» sem logótipo primeiro | sim (quadro 0 com Thor e 188; logótipo só no fecho) |
| Engenharia do deck (Gran-Gran, Lessons, Thor) conferida no Oracle | sim, com o texto exato no ecrã |
| Golgari sem «superioridade universal» | sim («uma final não prova superioridade» na ficha; só factos de Oracle sobre remoções) |
| Banimentos: Badgermole Cub e Academic Dispute; não dizer «Izzet Lessons intacto» sem verificar | sim; só «estas 75 cartas» (0 banidas), «outras listas podem mudar» |
| Data de entrada em vigor | não encontrada: não dita |
| Veredito do TUBO + pergunta + assinatura | sim («Leitura do TUBO», pergunta com 3 chips, «Probabilidade calculada. Humanos, imprevisíveis.») |
| Identidade (TUBO, voz, música, CRT) | sim; nada novo |
| BINDER Vision | só o fecho oficial do scanner (função real) |
| 9:16, 1080×1920, QC e revisão integral | sim |

## v2 · referência à Monarchs e-sports (missão do fundador, 03/12/2026 15:49)
Pedido: revisão cirúrgica para integrar a Monarchs e-sports (@monarchstcg) com a foto enviada, sem a apresentar como parceira, e preparar a collab. Tese, resultados, listas e conclusões **sem alterações**.
- Auditoria: o único ponto que não corta a análise é entre o veredito («O Golgari, não.») e a pergunta final: o vídeo passa da análise à comunidade, e a Monarchs joga Pioneer.
- Fonte da descrição: site oficial monarchsesports.com (páginas «Sobre» e inicial, lidas a 03/12): «organização de Magic: The Gathering focada em competição, conteúdo e comunidade», «Fundada em 2019», formatos «Pauper, Pioneer e Legacy». Nenhum resultado, título ou jogador é atribuído à equipa.
- **Perfil de Instagram (confirmado):** o fundador indicou @monarchstcg (usado no ecrã, na legenda e no comentário). O site oficial liga para instagram.com/monarchsmtg. O fundador confirmou a 03/12 16:06: é a mesma marca e o perfil ativo é @monarchstcg.
- Imagem: recorte circular da imagem de perfil enviada pelo fundador (`terceiros/monarchs_logo.png`, sem retoques; `terceiros/LEIA-ME.md`).
- Cena nova `referencia` (3,75 s, só trilha e efeitos, **0 créditos**): rótulo «Referência do cenário · Pioneer», logótipo em círculo com contorno dourado, «MONARCHS E-SPORTS», «@monarchstcg», «Organização de Magic: The Gathering desde 2019 · Competição, conteúdo e comunidade · Pauper, Pioneer, Legacy», frases no topo «Equipes mantêm o Pioneer em movimento.» / «A Monarchs e-sports é uma delas.», selo «Fonte: monarchsesports.com · imagem: perfil @monarchstcg». Sem «×», sem «parceiro», sem «patrocínio».
- Para dar lugar ao cartão sem esticar demais: ficha de campeão 0,4 s mais curta; o vídeo cresce 3,2 s.
- Sem frase nova na voz: a missão permitia o cartão com texto no ecrã, e uma frase do TUBO custaria créditos (~40) que a missão não autorizou. Fica como opção para uma v3.
- Capa mantida: a Monarchs é uma menção de 4 s, não o tema; a faixa de collab da capa leria como parceria.
- Legenda e comentário fixado revistos (menção e convite sem parceria); DM para a Monarchs em `dm_monarchs.txt`.
- QC v2 (`qc_final_v2.json`): 1080×1920, 30 fps, **68,52 s (64,65 s sem fecho)**, −14,1 LUFS, pico −3,7 dBTP, fecho desde 64,65 s; só o aviso P2 de duração. Trilha ×0,970, fim natural aos 68,42 s. Revisão integral do ficheiro exportado (137 quadros a cada 0,5 s): cartão legível, @ legível, imagem nítida e sem distorção, legendas em sincronia, trilha audível até ao fim.

## v3 · Monarchs mais cedo, ficha de campeão no fim (fundador, 03/12/2026 16:19)
Pedido: trocar as posições do cartão da Monarchs e da ficha de campeão, para a marca deles aparecer mais cedo (facilitar a collab), já que não há foto do campeão.
- Cartão da Monarchs logo depois do top 8 («Na final, derrotou um Golgari.»), antes da lista do campeão: 3,8 s, com as mesmas frases («Equipes mantêm o Pioneer em movimento. A Monarchs e-sports é uma delas.») e o mesmo selo. A frase liga o resultado do torneio a quem move o formato, e só depois começa a análise do deck: lê-se como contexto do cenário, não como intervalo comercial.
- Ficha de campeão desce para depois do veredito, como **resumo** («Resumo · ficha de campeão»), 2,4 s antes da pergunta. Os dados e a nota («uma final não prova superioridade») não mudam.
- Voz, tese, resultados e listas iguais; 0 créditos. Duração quase igual à v2 (+0,3 s).
- QC v3 (`qc_final_v3.json`): 1080×1920, 30 fps, **68,80 s (64,93 s sem fecho)**, −14,0 LUFS, pico −3,8 dBTP, fecho presente; só o aviso P2 de duração. Trilha ×0,965 (limite ±6 %). Revisão integral do ficheiro exportado (138 quadros a cada 0,5 s): logótipo nítido, @ legível, legendas em sincronia, trilha audível até ao fim.

## v4 · o TUBO diz o nome da Monarchs (fundador, 03/12/2026 16:34)
Pedido: onde aparece a marca, o TUBO tem de dizer o nome.
- Frase nova na voz, no mesmo cartão e com o mesmo texto que já estava no ecrã: «Equipes mantêm o Pioneer em movimento. A Monarchs e-sports é uma delas.» Tom seco do TUBO, sem «parceiro», «apoio» nem convite na voz: é uma menção ao cenário, não um anúncio.
- Voz Antonio de Jesus, eleven_v4, flow OhrR8NJbGrZqmRGKIk21, geração sTRU9i2IbTqK217fBYTI (**70 créditos**; total do episódio 883). Pronúncia escrita «Mônarks i-spórts». Nível igualado à tomada principal (RMS); a fala entra 0,3 s depois do cartão e o nome fica 0,7 s no ecrã depois da fala.
- O cartão passa de 3,8 s para 6,1 s (13,6–19,7 s). Legendas do cartão sincronizadas com a voz. Âncoras «@N» a partir da frase 4 deslocadas +1 (frase nova é a 4).
- Trilha: mais um compasso repetido (segmentos [0–34,41] e [24,12–62,38]), andamento ×0,976.
- QC v4 (`qc_final_v4.json`): 1080×1920, 30 fps, **71,60 s (67,73 s sem fecho)**, −14,0 LUFS, pico −3,4 dBTP, fecho presente; só o aviso P2 de duração. Revisão integral (144 quadros a cada 0,5 s + cartão em detalhe): nome e @ legíveis durante toda a fala, voz da frase nova ao nível das vizinhas (média −16,4 dB vs −16,7 dB).
- Legenda, comentário fixado e DM sem mudanças.

## Ficheiros finais
`/mnt/project-files/tubo/TUBO_EP12_PIONEER_SHOWCASE/`: `MC_EP12_FINAL_v4.mp4` (versão a publicar: o TUBO diz o nome da Monarchs), `MC_EP12_FINAL_v3.mp4` (Monarchs depois do top 8, sem voz), `MC_EP12_FINAL_v2.mp4` (Monarchs antes da pergunta), `MC_EP12_FINAL.mp4` (v1), `dm_monarchs.txt`, `RELATORIO_v2_MONARCHS.md`, `MC_EP12_CAPA.png` (+ grelha), `MC_EP12_LEGENDAS.srt`, `ROTEIRO_FINAL.md`, `fontes.md`, `RELATORIO_VALIDACAO.md`, `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `MC_EP12_FOLHA_CONTACTO.png`. Vídeo e capa não versionados.
