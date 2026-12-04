# Ficha · Lambe-lambe · LL-COL01 · «Cola com a gente»: chamada aberta a artistas de lambe-lambe

## Identificação
- ID editorial: LL-COL01 (prefixo novo `COL` = chamada de collab aberta à comunidade)
- Estado no registo: EM PRODUÇÃO (até o fundador publicar e escrever a aprovação final)
- Origem: pedido do fundador 04/12/2026 (10:14): «Colab com artistas lambe lambe carrocel e story»
- Leitura do pedido: chamada aberta para **artistas de lambe-lambe** (arte urbana em cartazes colados) criarem cartazes sobre a cultura de Magic, com collab para os escolhidos. Leitura alternativa não seguida: carrossel «Artistas de Magic» (ilustradores de cartas) para collab com um ilustrador escolhido (modelo LL-ART20).

## Classificação
- Frente: Lambe-lambe (formato espontâneo) · classe: conteúdo de comunidade / chamada de collab
- Formato: carrossel 4:5, 6 slides 1080×1350 + Story 9 s com fecho (kit_story), zero créditos
- Estratégia: produção por reutilização (motor-padrão do carrossel e motor do Story); verificação rápida (Scryfall)

## Originalidade
- `memoria.py pauta --objeto "artistas de lambe-lambe (arte urbana, cartazes colados)" --tema "chamada aberta de collab: artistas de lambe-lambe criam cartazes sobre a cultura Magic/TCG"`: LIVRE (04/12/2026)
- Comparação manual: nenhum conteúdo do registo pede obra à comunidade; LL-DIVCAR e LL-ECO01 usam o muro para falar do app (ângulo diferente); LL-INT01 é intervenção cultural sem chamada. Cartas novas no registo (Propaganda, Reality Shift, Thunderous Velocipede).
- Ângulos comparados (SHOWRUNNER §2.4, mínimo 2 no Lambe-lambe): (A) chamada aberta com hashtag, escolhido: não depende de nenhum «sim» para existir, não usa obra de terceiros e gera a lista de artistas interessados; (B) convite direto a um artista identificado, com peça pronta sobre ele: exige obra de terceiros para produzir (fere a regra 1 do método «episódio pronto primeiro» sem decisão do fundador) e um artista escolhido sem pesquisa.
- Escuta: radar 2026-W49 (sem linha sobre arte urbana; a pauta nasce do pedido do fundador, não do radar).

## Editorial
- Proposta de valor: «Artista de lambe-lambe, faça um cartaz sobre Magic e ganhe destaque com collab no @binder_vision.»
- Gancho visual (7 campos): quadro 0/slide 1 = carta Propaganda inteira, cuja ilustração já é um muro de cartazes colados · objeto: a carta · ação: o cartaz colado no muro rosa (Story: cai e bate) · som: escolhido no Instagram · descoberta até 3 s: «ARTISTA DE LAMBE-LAMBE? COLA COM A GENTE.» · promessa: como participar · pagamento: slides 4–5 (passos, prazo, o que o artista ganha).
- Revisão narrativa: um slide por ideia (convite → o muro já está nas cartas → desafio → como → e depois → marque alguém); uma ação por peça (participar / marcar um artista); nada promete prémio, dinheiro ou impressão.
- Métricas: participações com #MuroBINDER e menções até ao prazo; marcações nos comentários; guardados e partilhas por 1.000 views; visitas ao perfil. Story: toques no sticker.
- Hipótese (não regra): uma chamada aberta traz perfis de fora da bolha de Magic (arte urbana) e alguns colecionadores-artistas.

## Parcerias e autorizações (`nucleo/auditorias/2026-11-16_parcerias.md`, `comum/parcerias.md`)
- Nenhum artista é citado nem apresentado como parceiro; o carrossel não afirma parceria. Só cartas do Scryfall, creditadas.
- **Conflito com «uma parceria nova de cada vez»:** continuam em aberto MC-ESP03 (Farpas), MC-PAU02 (Tiago Fuguete + Tenda), a collab do MB-EP23 (@magic_dequinta) e a Monarchs (MC-EP12). A chamada é aberta (não um parceiro escolhido), mas cada artista selecionado é uma collab nova: o fundador decide se publica já ou depois de fechar uma das que estão em aberto. As collabs dos selecionados saem num só post (uma leitura, `utm_campaign=LL-COL01`).
- Autorização de cada cartaz: mensagem 3 de `mensagens_abordagem.md` → registo em `lambe-lambe/autorizacoes/` a partir de `MODELO_ll-col01_muro_binder.md`. Sem «Autorizo» por escrito, o cartaz não entra.
- Se ninguém participar até ao prazo: não há segunda peça; a chamada fica como conteúdo de comunidade (plano B sem custo).
- Peça seguinte (só com cartazes autorizados): LL-COL02, carrossel + Story com os cartazes escolhidos, crédito em cada página, collab com os artistas.

## Decisões abertas do fundador
1. Prazo: está **20/12/2026** (domingo). Mudar = `--prazo "DD/MM"` no `carrossel.py` + legenda e comentário fixado (o Story herda a capa, que não mostra o prazo).
2. Hashtag `#MuroBINDER` (não conferida no Instagram a partir daqui).
3. Recompensa: só destaque, crédito e collab. Qualquer prémio (impressão, cartas, dinheiro) é decisão e custo do fundador; não foi prometido nada.
4. Idade mínima de 18 anos no comentário fixado (cautela para autorizações por DM).

## Produção
- Cartas (Scryfall, não versionadas): `who_219`, `drc_39`, `dft_317` (`png` e `art_crop`).
- Carrossel: `python3 -I carrossel.py <cartas> <saida> [--prazo "20/12"]` (~22 s).
- Story: `python3 -I lambe-lambe/kit_story/motor_story.py story/story.json <saida.mp4> --sem-foto` (~70 s; ajustar os caminhos do JSON).

## Controlo de qualidade (04/12/2026)
- Carrossel: 6 PNG 1080×1350; cartas inteiras sem deformação; fita só nos cantos de cima; nada sobre artes nem rodapés; crédito em cada slide; texto legível na folha de contacto. Limitação: o desgaste tipográfico do kit falha algumas letras, como nos carrosséis anteriores.
- Story: `qc_video.py --frente lambe`: 1080×1920, 30 fps, 12,87 s (9,0 s + fecho do scanner a partir de 9,0 s), sem áudio (esperado), «sem problemas mensuráveis»; 8 frames conferidos a olho: capa cai e bate, artes coladas, faixa final «CHAMADA ABERTA · Artistas de lambe-lambe · BINDER» com créditos, sem corte lateral.

## Ficheiros finais
- `/mnt/project-files/lambe-lambe/ll-col01/`: `carrossel/01_capa.png` … `06_participacao.png`, `LL-COL01_FOLHA_CONTACTO.png`, `LL-COL01_STORY.mp4`, `LL-COL01_STORY_FOLHA.png`, textos (legenda, comentário fixado, texto alternativo, sticker, mensagens). Recriáveis com os scripts; PNG e MP4 não versionados.
- Capa: `01_capa.png`.

## Pendências
- Fundador: decidir os 4 pontos acima; publicar o carrossel e logo depois o Story com o sticker de link; enviar as mensagens 1–2 a artistas/coletivos à escolha dele; escrever «Aprovação final: <nome> · <data>» nesta ficha.
- Até 20/12: recolher participações (#MuroBINDER, menções, DMs) → autorizações → LL-COL02.

## Handoff
HANDOFF · 04/12/2026 (10h55) · Claude
Repositório: ibisson254/GERADOR-DE-VIDEO-BINDER · branch main
Objetivo atual: chamada aberta LL-COL01 pronta para o fundador publicar.
Conteúdos tocados: LL-COL01 · (novo) → EM PRODUÇÃO.
Decisões tomadas nesta sessão: leitura do pedido (artistas de lambe-lambe, chamada aberta); prazo, hashtag e idade propostos, por confirmar (não registados em DECISOES: não mudam regras).
Documentos consultados: AGENTS.md, STATUS.md, constituição, catálogo, SHOWRUNNER §2–4, lambe-lambe/CONTEXTO.md, kits do carrossel e do Story, nucleo/auditorias/2026-11-16_parcerias.md, comum/parcerias.md, radar 2026-W49, LL-ART20.
Alterações realizadas: pasta deste episódio; lambe-lambe/autorizacoes/MODELO_ll-col01_muro_binder.md; registo, histórico e STATUS.
Tarefas pendentes: ver «Pendências».
