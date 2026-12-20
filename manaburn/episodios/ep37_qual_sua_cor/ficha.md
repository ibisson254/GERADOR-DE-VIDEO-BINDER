# Ficha · Mana & Burn · EP37 · «Qual é a sua cor? Isso explica muita coisa!» (MB-EP37 · Sofá)

## Identificação
- ID editorial: MB-EP37 (último Sofá numerado: MB-EP36)
- Formato: Mana & Burn · Sofá (padrão «mana burn», `padroes/sofa/`), com as exceções de `nucleo/DECISOES.md` 20/12/2026
- Estado no registo: EM ANÁLISE (prévia sem voz pronta; vozes por autorizar)
- Pedido: roteiro v1 do fundador (20/12/2026 19:15 UTC, «Mana & Burn · "Qual é a sua cor? Isso explica muita coisa!"», projeto claude.ai «Binder_original»), com validação das cartas, equilíbrio das piadas e 13 falas. SHOWRUNNER §4.3: não se refez ideação nem roteiro.
- Pauta liberada pelo fundador a 20/12/2026 19:17 UTC (cartão «Liberar como está»), incluindo as três exceções ao padrão.

## Classificação
- Classe: humor de identidade (estereótipo de cada cor) com regra real em cada correção.
- Objetivo: partilhas e marcações («marca o amigo que joga de azul»), comentários com a cor de cada um.
- Router: conversa de mesa com «Lê a carta» = território do Mana & Burn · Sofá.

## Originalidade
- `memoria.py pauta --objeto "Elesh Norn, Grand Cenobite; Jin-Gitaxias, Core Augur; Griselbrand; Ball Lightning; Ghalta, Primal Hunger"` (20/12/2026) → **BLOQUEADA**: Griselbrand (MB-EP36, ângulo dos brackets) e Elesh Norn (LL-ART12, LL-ART04 e LL-R02, Reels de arte com outra Elesh Norn ou sem ângulo de regra). Tema (estereótipo das cinco cores) sem antecedentes no registo.
- Liberada pelo fundador (`nucleo/DECISOES.md`, 20/12/2026). Jin-Gitaxias, Ball Lightning e Ghalta: livres. Reserva do vermelho (Krenko, Mob Boss) não entrou: já é objeto do MB-EP23.

## Factos verificados (fontes em `fontes.md`)
- As cinco cartas conferem no Oracle (Scryfall, 20/12/2026) e são legais no Commander.
- Fala 2: +2/+2 para as outras criaturas de quem a controla, −2/−2 para as dos oponentes.
- Fala 4: Jin-Gitaxias custa 10 e compra sete no início da etapa final; mão máxima dos oponentes 7 − 7 = 0 (CR 402.2), descarte na limpeza (CR 514.1).
- Fala 6: Griselbrand tem vínculo com a vida; com 7 de poder, um ataque que causa 7 de dano devolve os 7 de vida.
- Fala 8: Ball Lightning é sacrificado no início da etapa final.
- Fala 10: Ghalta custa {X} a menos (X = poder total das suas criaturas); o desconto é só de mana genérica.
- Putômetro: Salt do Jin-Gitaxias no EDHREC 2,50 → 63% (o mais alto dos cinco; Griselbrand sem Salt).

## Gancho visual (7 campos)
1. Quadro 0: as cinco cartas inteiras em tela cheia (três em cima, duas em baixo), selo «5 CORES · 5 CHATOS» no topo, fora das cartas.
2. Objeto: Elesh Norn, Jin-Gitaxias, Griselbrand, Ball Lightning, Ghalta (PNG do Scryfall).
3. Ação: pancada e voo para a TV aos 0,38 da 1.ª fala (≈ 2,1 s na prévia), logo depois de «cinco tipos de chato».
4. Texto: selo → canal «BRANCO» com a Elesh Norn.
5. Som: pancada + zap por canal (um canal por cor).
6. Promessa: cada cor leva a sua pancada.
7. Pagamento: as cinco correções do Mana e o «principalmente azul» final.

## Roteiro (13 falas, Burn começa e fecha; `episode.json`)
| N.º | Quem | Fala | Prova no ecrã | Conde |
|---|---|---|---|---|
| 1 | Burn | Cinco cores, cinco tipos de chato na mesa. Começa pelo branco: a Elesh Norn mata o seu time inteiro! | abertura (cinco cartas) → TV «BRANCO» | neutro |
| 2 | Mana | Lê a carta. As suas perdem dois, as dele ganham dois. Regra igual pra todo mundo… menos pra ele. | Elesh Norn + caixa cinza → aproximação | desconfiado |
| 3 | Burn | Azul! Dez manas no Jin-Gitaxias só pra comprar sete cartas. Que desperdício! | TV «AZUL» carta → arte | indignado |
| 4 | Mana | E a sua mão máxima vira zero. Ele compra sete, você descarta tudo. | Jin-Gitaxias + caixa cinza → aproximação | admirado |
| 5 | Burn | Preto! O Griselbrand paga sete de vida pra comprar sete. Ele vai se matar! | TV «PRETO» carta → arte | indignado |
| 6 | Mana | Tem vínculo com a vida. Bateu, recuperou. Ele não paga o preço. Ele parcela. | Griselbrand + caixa cinza → aproximação | admirado |
| 7 | Burn | Vermelho! Ball Lightning, seis de dano toda rodada. Esse é o meu povo! | TV «VERMELHO» carta → arte | indignado |
| 8 | Mana | Uma rodada. No fim do turno, sacrifica. Ele não tem plano pro turno seguinte. Nem a criatura. | Ball Lightning + caixa cinza → aproximação | admirado |
| 9 | Burn | Verde! Ghalta custa doze manas. Ninguém tem doze manas! | TV «VERDE» carta → arte | indignado |
| 10 | Mana | Custa X a menos, X é o poder das suas criaturas. Pro verde, a solução de bicho grande é… bicho maior. | Ghalta + caixa cinza → aproximação | admirado |
| 11 | Burn | Agora seja sincero: qual dessas cores é a sua? | TV «E VOCÊ?» (as cinco) | desconfiado |
| 12 | Mana | E qual dos seus amigos precisa assistir a isso? | rosto do Mana | neutro |
| 13 | Burn | Manda pra ele. Principalmente se ele jogar de azul! | TV «AZUL!» (as cinco, só o Jin a cores); o Mana pega o celular | neutro |

- Correções do Mana: 5 (uma por cor), todas pelo Oracle.
- Pergunta final de cinco respostas; 1.ª linha do comentário fixado: «Qual é a sua cor? Comenta e marca o amigo que joga de azul.»

### Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| Provas com «a linha citada em destaque» | carta real grande + caixa cinza com a informação, depois aproximação ao texto; sem retângulos amarelos | regra de 05/12/2026 (PERFIL «Informação escrita») |
| Abertura em leque com selo «5» sobre as artes | as cinco cartas inteiras sem sobreposição, selo «5 CORES · 5 CHATOS» no topo, fora das cartas | o leque tapava texto e nomes; selo sobre a carta é proibido desde 05/12 |
| Nomes em inglês na voz | `tts`: Élesh Nórn, Djin Guitáxias, Grízelbrand, Ból Láitinin, Gálta, «xis» | pronúncia (forma, sem mudança de sentido) |
| — | Motor aceita a fala a mais do Burn (`roteiro.py`, `process.py`) | 13 falas com o Burn a fechar (exceção aprovada); regressão do MB-EP36: `data.js` e `trilha_final.wav` iguais byte a byte |
| — | `stop_len` da música 3,3 s (era 2,75) | a última fala é do Burn (~2,8 s), mais longa que o «Comenta aí» |

Nenhuma fala mudou de sentido: não precisa de nova aprovação antes da voz (SHOWRUNNER §4.3 passo 6).

## TV SAL
- Putômetro: Jin-Gitaxias, Salt 2,50 ÷ 4 = 63% (EDHREC, 20/12/2026).
- Manchetes: 7, humor sem pessoas reais; chamada do anterior = MB-EP36.
- Easter egg: relógio «07:10» = o Jin-Gitaxias compra 7 e custa 10 (`comum/easter_eggs.md`).

## Produção
- 20/12/2026: cartas (`comum/ferramentas/cartas.py`, impressões fixas), `cartas_cor.py` (cópias, recortes da arte, composições das cinco), `previa_sem_voz.py` do MB-EP36 sem alterações, `bordas.py` OK, `kit/v3/check_quadro.py` OK, render + `juntar_fecho.py` com `comum/outro/outro_binder_916.mp4`.
- Prévia sem voz: 55,57 s (51,7 s sem fecho; a estimativa sem voz é conservadora, o MB-EP36 deu 48,5 s pela mesma conta). QC da prévia: −16,7 LUFS, pico −0,7 dBTP e silêncio de 48,1–51,0 s (a parada seca da música sob a última fala, que sem voz fica muda): normais sem voz. Folha de contacto: `folha_contacto_previa.png`.
- Capa: `MB_EP37_CAPA.png` (`capas/capa_mb.py`, Jin-Gitaxias, «Qual é a sua COR?», selo «PRINCIPALMENTE AZUL»).
- Vozes: por autorizar, uma geração, ~1.250 créditos (faixas de 632 e 615 caracteres).

## Pendências
- Ver a prévia sem voz e autorizar as vozes.
- Par de publicação (carrossel do app) por pautar.

## Histórico
- 20/12/2026. Feito: ID, pauta (liberada), factos, encaixe no motor, cartas, TV SAL, prévia sem voz, capa, textos, registo, DECISOES, easter egg. Falta: vozes → `process.py` com as faixas → `preview.py`/`bordas.py`/`render.py`/`check_quadro.py`/`juntar_fecho.py` → QC → `eventos.py vozes MB-EP37`.
