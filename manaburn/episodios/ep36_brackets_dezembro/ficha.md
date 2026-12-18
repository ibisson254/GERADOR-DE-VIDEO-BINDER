# Ficha · Mana & Burn · EP36 · «Seu deck mudou de bracket?» (MB-EP36 · Sofá)

## Identificação
- ID editorial: MB-EP36 (último Sofá numerado: MB-EP35)
- Formato: Mana & Burn · Sofá (padrão «mana burn», `padroes/sofa/`)
- Estado no registo: EM ANÁLISE (prévia sem voz pronta; vozes por autorizar)
- Pedido: pauta e roteiro propostos pelo ChatGPT (18/12/2026, «Episódio proposto — 18/12/2026»), colados pelo fundador no projeto claude.ai «Binder Marketing». Auditoria do Claude às 16:22 Lisboa; fundador às 16:27: «Prossiga» (libera a pauta e aprova o roteiro corrigido).

## Classificação
- Classe: notícia oficial (atualização dos Commander Brackets e B&R de 14/12/2026) com utilidade prática (checklist).
- Objetivo: guardados e partilhas (conteúdo de referência para o grupo de Commander).
- Router: atualização de regras e reação da mesa = território do Mana & Burn; não é torneio (não é TUBO).

## Pesquisa de pauta (18/12/2026)
| Região | O que se discute | Fonte |
|---|---|---|
| EUA (global) | Overhaul dos brackets, desbanimento de Griselbrand e Sylvan Primordial, Bracket 3 «com identidade» | Wizards, iCv2, EDHREC, Draftsim (14/12/2026) |
| Brasil | LigaMagic e lojas repercutiram (segundo a proposta do ChatGPT; não conferido nesta sessão) | limitação |
| Europa | versões oficiais em alemão e japonês da página da Wizards; sem discussão regional datada | limitação |

- Candidatos: a proposta trouxe um só tema; não houve rubrica de 3 candidatos. Reserva natural: seguimento do MB-EP25 (o Rhystic Study continuou na mesa a 14/12).
- Timing: a atualização tem 4 dias; publicar até ao fim de semana de 19–20/12.

### Originalidade
- `memoria.py pauta --objeto "Commander Brackets; Griselbrand; Sylvan Primordial; Sol Ring; Game Changers"` → **BLOQUEADA** (MB-EP23, MB-EP25, MB-EP30, MB-VIT01, LL-R03).
- `memoria.py pauta --objeto "Griselbrand; Sylvan Primordial; nova divisão dos cinco brackets (Exhibition, Battlecruiser, Clash, High-Power, Unlimited)"` → **LIVRE**.
- Decisão: Sol Ring sai do roteiro e da legenda; Game Changers ficam como contexto. Liberada pelo fundador (`nucleo/DECISOES.md`, 18/12/2026).

### Factos verificados (fontes em `fontes.md`)
- Brackets: 1 Exhibition, 2 Battlecruiser, 3 Clash, 4 High-Power, 5 Unlimited (Wizards, 14/12/2026).
- Clash: até 3 Game Changers, nenhum de fast mana, sem combos de duas cartas, sem encadear turnos extras, sem destruição em massa de terrenos.
- High-Power: até 6 Game Changers, no máximo 3 de Permanent Fast Mana; combos e turnos extras permitidos.
- Unlimited: junta os antigos 4 e 5; inclui cEDH sem se limitar a ele.
- Griselbrand e Sylvan Primordial: desbanidos e Game Changers (Wizards; Scryfall `game_changer: true`, legal no Commander, 18/12/2026).
- «Bracket 3.5» é expressão dos jogadores citada pela própria Wizards.
- Oracle: Griselbrand «Pay 7 life: Draw seven cards.»; Sylvan Primordial destrói uma não-criatura alvo de cada oponente e busca até X Florestas (X = permanentes destruídos).
- Não usado (não verificado): «Sol Ring permitido em todas as faixas» (a Wizards diz que «na prática» está em todos os decks; o objeto também estava bloqueado); «sem Game Changers» nos brackets 1 e 2 (não confirmado na página de 14/12).

## Gancho visual (7 campos)
1. Quadro 0: Griselbrand inteiro em tela cheia, «Pay 7 life: Draw seven cards.» destacado, selo «DECK MUDOU DE BRACKET?».
2. Objeto: Griselbrand (INR 115, arte Igor Kieryluk).
3. Ação: pancada com tremor e voo para a TV aos ~0,3 da 1.ª fala.
4. Texto: selo → «SEU DECK MUDOU DE BRACKET? sem trocar uma carta» na TV.
5. Som: pancada + pop; zap ao entrar na TV.
6. Promessa: mostrar o que precisa de ser revisto.
7. Pagamento: as 5 faixas (fala 4), Clash × High-Power (fala 6) e a checklist (fala 12).

## Roteiro (14 falas, Burn começa; `episode.json`)
| N.º | Quem | Fala | Prova no ecrã | Conde |
|---|---|---|---|---|
| 1 | Burn | Seu deck não mudou. Mas o bracket dele pode ter mudado! | abertura Griselbrand → TV `t00_mudou` | neutro |
| 2 | Mana | A Wizards atualizou os Commander Brackets no dia 14 de dezembro. | `t01_update` | desconfiado |
| 3 | Burn | Então agora meu deck é três e meio?! | rosto | indignado |
| 4 | Mana | Não. São cinco faixas: Exhibition, Battlecruiser, Clash, High-Power e Unlimited. | `t03_cinco` | admirado |
| 5 | Burn | Meu deck 3 tem um combo de duas cartas! | TV `t04_combo` | indignado |
| 6 | Mana | No Clash, combo de duas cartas não é esperado. Esse deck agora é High-Power. | `t05_clash` | desconfiado |
| 7 | Burn | E o Griselbrand voltou! Vou colocar em qualquer deck! | TV `t06_voltou` | admirado |
| 8 | Mana | Voltou, mas agora é Game Changer. A Sylvan Primordial também. | Griselbrand → Sylvan (faixa GAME CHANGER) | desconfiado |
| 9 | Burn | Peraí. O demônio paga sete de vida e compra sete cartas?! | rosto | indignado |
| 10 | Mana | Lê a carta: exato. E a Sylvan destrói um não-criatura de cada oponente e busca uma Floresta por cada um. | Griselbrand (destaque) → Sylvan (destaque) | admirado |
| 11 | Burn | Tá. O que eu tenho que conferir no meu deck? | rosto | desconfiado |
| 12 | Mana | Game Changers, fast mana da lista, combos de duas cartas e turnos extras. | `t11_checklist` | admirado |
| 13 | Burn | A: vou revisar meus decks. B: vou fingir que não vi essa atualização! | TV `t12_ab` | neutro |
| 14 | Mana | Comenta aí. | rosto Mana | neutro |

- Correções do Mana: 1) «3,5» não existe, são cinco faixas; 2) combo de duas cartas não é esperado no Clash → High-Power; 3) voltaram, mas como Game Changers; 4) texto das duas cartas.
- Pergunta A/B = 1.ª linha do comentário fixado (revisar o antigo 3 ou o antigo 4).
- Correções ao roteiro do ChatGPT: ver `nucleo/DECISOES.md` 18/12/2026.

## TV SAL
- Medidor: sem Salt (EDHREC bloqueado na cloud). Mostra o teto de Game Changers: «ATÉ 3» (Clash 3 · High-Power 6, Wizards 14/12).
- Manchetes: humor sem factos novos.
- Easter egg: relógio «07:07» = Griselbrand paga 7, compra 7 (`comum/easter_eggs.md`).

## Produção
- 18/12/2026: telas (`telas_brackets.py`, Chrome do sistema), `previa_sem_voz.py` do MB-EP25 sem alterações, `bordas.py` OK, `kit/v3/check_quadro.py` OK, render + `juntar_fecho.py` com `comum/outro/outro_binder_916.mp4`.
- Prévia sem voz: 52,35 s (48,5 s sem fecho). QC da prévia: −16,4 LUFS e silêncio de 45,2–47,8 s, normais sem voz. Folha de contacto: `folha_contacto_previa.png`.
- Capa: `MB_EP36_CAPA.png` (`capas/capa_mb.py`, Griselbrand, «Seu deck mudou de BRACKET?», selo «Atualização 14/12»).
- Vozes: por autorizar. `faixas_elevenlabs.txt`: Burn 517 + Mana 631 = 1.148 caracteres (~1.150 créditos), uma geração por personagem (Talis / Erik, eleven_v4).
- Vídeo da prévia (não versionado): `/home/claude/w36/MB_EP36_previa_sem_voz_com_fecho.mp4` na sessão de 18/12; entregue no chat.

## Pacote
- `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md`, capa (+ `_grelha`).
- Métrica principal: guardados e partilhas, lidos às 24 h e aos 7 dias, separados.
- Distribuição (proposta do ChatGPT): sem outro Reel no mesmo dia; Story com enquete «Seu deck mudou de bracket?»; carrossel dos cinco brackets como reaproveitamento.

## Depende do fundador
- Ver a prévia sem voz e autorizar as vozes (~1.150 créditos).
- Publicar, fixar o comentário e escrever «Aprovação final: <nome> · <data>».
- Aprovação final: (por escrever)

## Handoff
- 18/12/2026. Feito: auditoria, pauta liberada, roteiro corrigido, telas, prévia sem voz, capa, pacote de textos, registo, DECISOES, easter egg. Falta: vozes → `process.py` com as faixas → `preview.py`/`bordas.py`/`render.py`/`check_quadro.py`/`juntar_fecho.py` → QC → `eventos.py vozes MB-EP36`.
