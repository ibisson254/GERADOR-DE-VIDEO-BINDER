# Ficha · Mana & Burn · Especial de Natal · «O melhor presente de Natal de Magic» (MB-ESP08 · Sofá)

## Identificação
- ID editorial: MB-ESP08
- Formato: especial de Natal associado a Mana & Burn · Sofá (14 falas, Burn abre, A/B, «Comenta aí.», fecho do scanner).
- Estado no registo: EM PRODUÇÃO. Vídeo final com voz pronto; ainda não foi publicado.
- Pedido: prompt de produção do fundador (24/12/2026 00:10 UTC).
- Aprovação do roteiro e das vozes: fundador, 24/12/2026 01:00 (Lisboa), cartão «Aprovar e gerar as vozes».
- Aprovação da versão exata: pendente.

## Classificação
- Frente: Mana & Burn. Classe: carta curiosa / sazonal. Complexidade: média. Estratégia: verificação rápida.

## Originalidade
- Objeto: Stocking Tiger. `memoria.py pauta` (24/12/2026), objeto e tema do pedido: LIVRE. Coal Golem (carta de apoio): LIVRE.
- Comparação manual: CM-EP008 (Goblin Snowman) é crítica de arte, outra carta e outra frente; MB-EP09 (Dack Fayden) já brinca com «presente», mas é dar criaturas aos adversários; MB-EP44 (Feldon's Candy Cane) também é promo de Natal, com outra carta, outra mecânica e outra piada. Nenhum conta a história de atacar alguém para abrir um presente.
- Relações: MB-EP44. O episódio do Conde sobre o Goblin Snowman (CM-EP008) ainda não tem linha no registo da main; comparado pelo tema, sem ligação formal.

## Editorial
- Tese: em Magic, até o presente de Natal pode exigir dano de combate.
- Proposta de valor: rir de um jogador capaz de atacar a própria avó por um booster, e lembrar-se de um amigo assim.
- Objetivo: partilhas e respostas à pergunta A/B.
- Ângulos comparados: (a) «a carta que dá booster» (curiosidade; fraca em história); (b) **escolhido**: Burn ganhou meia, e o tigre do booster também é uma meia. Supera o outro porque liga a frustração, a carta e a piada final numa só história, com a prova na própria arte.
- Duração (v3): 33,74 s + fecho de 3,87 s = 37,61 s (v2: 44,78 s); a história não precisa de mais.

## Gancho visual (7 campos, definido antes do roteiro)
1. Quadro 0: a carta inteira em cima de um booster lacrado, «UM TIGRE COM UM BOOSTER!».
2. Objeto: Stocking Tiger (PNG oficial); booster real (Play Booster de Reality Fracture, imagem do fundador), porque a arte da carta não mostra um.
3. Ação: a carta cai com tremor; aos ~1 s o booster sai mais de baixo dela.
4. Som: pancada e pop da biblioteca (`sfx.py`).
5. Até 3 s: há um booster debaixo do tigre e o Burn ganhou meia.
6. Promessa: por que esse presente só abre depois de atacar alguém.
7. Pagamento: ~18–20 s (desembrulha) e ~20–23 s (Burn procura quem está sem bloqueador).

| Rubrica (1–5, opinião interna) | Prevista | Medida na prévia |
|---|---|---|
| Relevância visual | 5 | 5 |
| Impacto inicial | 4 | 4 |
| Clareza | 5 | 5 |
| Curiosidade | 4 | 4 |
| Pagamento | 5 | 5 |
| Identidade | 5 | 4 (abre na carta; a sala entra aos ~2,5 s) |

Abertura: carta a 560 px, para o booster caber por baixo; sai em «E eu ganhei», ~2,5 s.

## Roteiro da v3 (`episode.json`)
Pedido do fundador (24/12/2026, 10:15 Lisboa): sem botões no fim; depois do «Comenta aí», o Burn pede com a voz para compartilhar, salvar e baixar o BINDER; tirar o que não for importante.

| N.º | Quem | Fala | Ecrã |
|---|---|---|---|
| 1 | Burn | Um tigre com um booster de Natal embaixo?! E eu ganhei meia! Baixa logo e abre! | carta sobre o booster → sofá, «GANHEI: MEIA» → «BAIXA LOGO E ABRE!» |
| 2 | Mana | E ele entra lacrado. | 1.ª linha do Oracle → «LACRADO» |
| 3 | Burn | Então eu ataco e abro! | TV SAL |
| 4 | Mana | Só atacar não abre. Tem que causar dano de combate. | «combat damage» |
| 5 | Burn | Causei! No golem que bloqueou! Cadê meu booster?! | Coal Golem bloqueia |
| 6 | Mana | Golem não vale. Tem que ser num jogador. | «to a player» |
| 7 | Burn | Peraí. Pra abrir o meu presente… eu preciso bater num amigo? | rosto |
| 8 | Mana | Acertou o amigo, desembrulha e põe na mão. | o booster rasga |
| 9 | Burn | Quem tá sem bloqueador? Beto, não… A minha VÓ! | BETO 2, VÓ 0 bloqueadores |
| 10 | Mana | Burn. A sua vó nem tá jogando. | os dois no sofá |
| 11 | Burn | Seu amigo faz o quê? A: ataca todo mundo por um booster. B: bloqueia só de maldade. | TV SAL, A e B |
| 12 | Mana | Comenta aí. | controlo |
| 13 | Burn | Segue, salva, compartilha e baixa o BINDER! | rosto; um cartaz por pedido, música parada |
| 14 | Burn | Senão eu ataco a SUA vó! | voz e legenda sobre o fecho do scanner |

Saiu: a parte «o tigre também é uma meia» (falas 2 e 3 da v1), «Embaixo», «Tá bom!» e o Lu. A tese e as três correções do Oracle ficam.

## Roteiro da v1 e da v2 (histórico)
| N.º | Quem | Fala | Ecrã | Conde |
|---|---|---|---|---|
| 1 | Burn | Um tigre com um booster de Natal embaixo?! E eu ganhei meia! | carta sobre o booster → sofá, «GANHEI: MEIA» | neutro |
| 2 | Mana | Lê a carta. Esse tigre também é uma meia. | carta grande → nome → arte de perto | neutro |
| 3 | Burn | Meia com booster dentro?! Baixa logo e abre! | rosto | admirado |
| 4 | Mana | Embaixo. E ele entra lacrado. | 1.ª linha destacada, booster por baixo → «LACRADO» | neutro |
| 5 | Burn | Tá bom! Então eu ataco e abro! | TV SAL com a carta | neutro |
| 6 | Mana | Só atacar não abre. Tem que causar dano de combate. | 2.ª linha → «combat damage» de perto | neutro |
| 7 | Burn | Causei! No golem que bloqueou! Cadê meu booster?! | tigre bate no Coal Golem → rosto | indignado |
| 8 | Mana | Golem não vale. Tem que ser num jogador. | «to a player» de perto | neutro |
| 9 | Burn | Peraí. Pra abrir o meu presente… eu preciso bater num amigo? | rosto, vira-se para o Mana | desconfiado |
| 10 | Mana | Acertou o amigo, desembrulha e põe na mão. | o booster rasga, as cartas vão para a mão | neutro |
| 11 | Burn | Quem tá sem bloqueador? Beto, não… Lu, não… A minha VÓ! | rosto; BETO 2, LU 3, VÓ 0 bloqueadores | indignado |
| 12 | Mana | Burn. A sua vó nem tá jogando. | os dois no sofá, silêncio antes | indignado |
| 13 | Burn | Seu amigo faz o quê? A: ataca todo mundo por um booster. B: bloqueia só de maldade. | TV SAL: «PLANTÃO: VÓ PASSA BEM», depois A e B | neutro |
| 14 | Mana | Comenta aí. | controlo, TV desliga | neutro |

Correções do Mana pelo Oracle: (1) o booster está embaixo e lacrado, não abre ao entrar; (2) atacar não basta, é preciso causar dano de combate; (3) dano numa criatura não conta, tem de ser num jogador.

Escalada: desejo (1–4) → descoberta da condição (5–10) → consequência (11–12).

## Fontes e evidências
`fontes.md` e `creditos_cartas.json`. Bíblia da série no Drive e skill da série lidas a 24/12/2026.

## Escolhas de produção (dentro do pedido)
- Capa: modelo fixo + Burn e booster, como o pedido manda (o modelo fixo não tem personagens; precedente MB-EP40).
- Calendário da sala em 25 DEZ (`EP.calendario`, chave já existente). Nenhuma mudança no motor.
- Sem putômetro (não há Salt verificado para a carta).
- Easter egg: relógio da TV SAL «20:13» = 2013, ano da promo.

## Produção
- `cartas_tigre.py` → `aura_quadros.py cards/aura 90 15 incolor=cards/tiger.png:13` → `previa_sem_voz.py` → `sons_tigre.py` → `render.py` → `juntar_fecho.py`. Fontes em `cards/src/`: `tiger` (HHO 13), `golem` (DRK 99), PNG do Scryfall.
- Final: `processar_vozes.py` → `sons_tigre.py` → `render.py` → `juntar_fecho.py`. Cortes em `cortes_falas.json`, tempos por palavra em `palavras.json` → `DATA.m`.
- v2 (pedidos do fundador, 24/12/2026 09:23 Lisboa): «Coloque imagem real de booster» e «Seguir, compartilhar e baixar o Binder» no fim. Das quatro imagens enviadas usou-se a de Reality Fracture (a mais nítida, com fundo transparente e do universo de Magic); Star Trek (duas) e Sexta Edição ficam de reserva. A v2 tinha três botões no fim; a v3 tirou-os.
- v3: vozes montadas por `compor_vozes.py` (partes da v1 + `burn2.mp3`), última fala com `"fala_fecho"` (chave já existente) e legenda por cima do fecho em `fecho_legenda.py`.
- Vozes: 516,5 créditos (v1: Burn 272, Mana 197; v3: fala final do Burn 47,5), uma geração cada, eleven_v4. `faixas_elevenlabs.txt`.
- Conferência da voz: Whisper small local (grátis), 14 falas com o texto certo. Três palavras lidas de outra forma, a ouvir: «Lê a carta» (leu «Leia a carta»), «Lu» (leu «Lou») e «vó» (leu «avó», falas 11 e 12). O tom não se confere por transcrição.

## Controlo de qualidade (v3; `qc.json`)
- `qc_video.py`: sem problemas mensuráveis. 1080×1920, 30 fps, 37,61 s, −14,2 LUFS, pico −2,3 dBTP, fecho presente a partir de 33,77 s.
- Voz na mistura final (Whisper small local): «Comenta aí», «Segue, salva, compartilha e baixa o binder» e «senão eu ataco a sua avó» (é «vó») lidos por cima da música. As emendas das falas 1, 2, 3 e 9 também saíram com o texto certo.
- `bordas.py`: OK. `check_quadro.py`: todas as trocas do Conde caem num corte.
- Maiores intervalos entre cortes: falas 1 (4,2 s), 11 (4,6 s) e 13 (3,3 s). Dentro deles trocam os cartazes (2,5 e 3,5 s; 25,8 e 27,7 s; 30,6, 31,1 e 32,0 s); nenhum trecho passa de 3 s sem mudança.
- A olho (folha de contacto e 18 quadros): cartazes, legendas e destaques no instante da palavra, carta sem nada por cima do texto.
- Avisos de ficheiro em falta no preview: `lote.js` (opcional) e `cards/google_play.png` (fecho antigo do kit). Sem efeito no vídeo.

## Ficheiros (não se versionam; pasta `/mnt/project-files/manaburn/esp08/`)
- Vídeo final: `MB_ESP08_FINAL_v3.mp4` (a v1, a v2 e a prévia `MB_ESP08_PREVIA_SEM_VOZ.mp4` ficam como histórico)
- Capa: `MB_ESP08_CAPA.png` (também nesta pasta, com o recorte 3:4)

## Pendências
- Fundador: ouvir e aprovar a versão exata; publicar até 25/12.
- Depois do post: passar o registo a PUBLICADO (`eventos.py vozes`) e ler métricas a 48 h e 7 dias.

## Handoff
```
HANDOFF · 24/12/2026 · Claude
Repositório: ibisson254/GERADOR-DE-VIDEO-BINDER · branch main · último commit: ver `git log`

Objetivo atual: publicar o MB-ESP08 até 25/12, depois de aprovada a versão exata.

Conteúdos tocados (comum/REGISTRO_EDITORIAL.md):
- MB-ESP08 · (novo) → EM ANÁLISE → EM PRODUÇÃO

Encerramento: ainda não (falta a aprovação da versão exata e o post).
- Vídeo final e capa: /mnt/project-files/manaburn/esp08/ (vídeo não versionado)

Decisões tomadas nesta sessão:
- Burn fecha com pedido falado, exceção só deste episódio (registada em nucleo/DECISOES.md: sim)

Documentos consultados:
- AGENTS.md, STATUS.md, nucleo/SHOWRUNNER.md, nucleo/DECISOES.md, manaburn/PERFIL.md, manaburn/LEIA-ME.md, padroes/sofa/, comum/REGISTRO_EDITORIAL.md, comum/easter_eggs.md, fichas MB-EP43 e MB-EP44

Alterações realizadas:
- manaburn/episodios/esp08_stocking_tiger/ · pasta nova
- STATUS.md, comum/REGISTRO_EDITORIAL.md, comum/easter_eggs.md, comum/historico.md · entrada do MB-ESP08

Insights (domingo): não se aplica

Tarefas pendentes:
- ouvir, aprovar a versão exata e publicar até 25/12 · depende do fundador
- registo → PUBLICADO e métricas · depende do agente, depois do post

Próximo passo concreto: o fundador ouve «vó», «Segue» e «BINDER» em `MB_ESP08_FINAL_v3.mp4` e aprova.
```
