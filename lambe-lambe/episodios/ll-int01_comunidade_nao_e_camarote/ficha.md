# Ficha · Lambe-lambe · LL-INT01 · «Comunidade não é camarote»

## Identificação
- ID editorial: **LL-INT01** (prefixo novo `INT` = intervenção cultural), atribuído depois da auditoria de originalidade.
- Estado no registo: **EM PRODUÇÃO** (render final validado; falta a aprovação final do fundador e a publicação, que é dele).
- Origem: missão de produção do fundador, 03/12/2026 (22:51), «Lambe-lambe · CCXP26 · Comunidade não é camarote» (primeiro briefing; substitui qualquer versão anterior da ideia). Decisão do logótipo: 03/12/2026 (22:56), cartão de decisão → «Envio o logo e assumo o risco»; print enviado a seguir.

## Classificação
- Frente: **Lambe-lambe**, publicação espontânea. Não é episódio de série nem especial.
- Classe: opinião / tendência cultural (intervenção de guerrilha). Complexidade média (cena de rasgadura nova).
- Formato: Reel 9:16, 1080×1920, 30 fps, 28,47 s (24,6 s + fecho), **sem faixa de áudio**. Motor oficial `lambe-lambe/kit_video/motor_video.py` (não alterado) + `reel.py` desta pasta (a rasgadura entra como camada `extras` do motor). Zero créditos externos.

## Originalidade
- `python3 comum/ferramentas/memoria.py pauta --objeto "CCXP26" --tema "elitização e barreiras económicas de acesso à cultura geek e à comunidade TCG"` (03/12/2026): **PAUTA LIVRE: sem conflito no registo.**
- Comparação manual (tema, objeto, tese, gancho, ângulo):
  - **LL-ECO01** («Sua coleção. Sua comunidade. Seu jogo.»): partilha a palavra «comunidade» e o cartaz no muro rosa, mas é posicionamento do produto (o app liga coleção, comunidade e jogo, e é gratuito). Objeto, tese e gancho diferentes; a CCXP aparece lá só como fonte do currículo de um ilustrador. Sem duplicidade.
  - **MB-EP12** («MONEY BURN: o custo do hobby»): partilha o custo do hobby, mas o ângulo é humor sobre o próprio jogador a gastar em upgrades; aqui é crítica cultural ao acesso (quem fica de fora). Ângulo diferente; sinalizado.
  - Nenhuma outra linha com CCXP, camarote, elitização ou acesso (procura no repositório inteiro).
- Easter egg: nenhum (sem a frase «Tem um detalhe escondido» no comentário).

## Pesquisa de pauta (SHOWRUNNER §2.4; tema dado pelo fundador → 2 ângulos)
- Radar: `comum/radar/2026-W49.md` (30/11) não tem linhas sobre a CCXP; nada acrescentado ao radar (a pauta não nasce da escuta, nasce do pedido).
- Contexto verificado: CCXP26 de 3 a 6/12/2026 no São Paulo Expo (página de imprensa da CCXP, lida a 03/12); preços do 1.º lote, ingresso social e «Camarote Omelete» (Omelete, 22/04/2026, atualizado 09/06/2026). Factos só na legenda/comentário, com fonte; o vídeo só faz perguntas.
- Ângulo A (escolhido): **pergunta sobre acesso**, sem números no vídeo, com a CCXP como referência visual da época de eventos. Rubrica: gancho 5, originalidade 4, compreensão 4, visual 5, partilha 4, recompensa 4, adequação 4.
- Ângulo B (reserva): **comparação de preços** (ingressos, cartas, torneios) no ecrã. Preterido: obrigaria a números de terceiros no vídeo, transformaria a provocação em acusação factual e envelheceria com os lotes.

## Editorial
- Proposta de valor: a cultura geek não pode ser privilégio de quem consegue pagar por ela.
- Frase que fica: **COMUNIDADE NÃO É CAMAROTE.**
- Público: colecionadores e jogadores no Brasil e em Portugal, sobretudo quem fica de fora por custo.
- Hipótese: uma peça de opinião com uma cena memorável gera mais partilhas e comentários do que as peças de produto. Métrica: partilhas e comentários do Reel (sem impulso).
- Limites: não é contra quem vai, compra ou coleciona; não afirma que a CCXP é elitista; o logótipo é referência visual numa intervenção crítica, com nota de independência no ecrã e na legenda.

## Gancho visual (SHOWRUNNER §4.1)
1. Quadro 0: cartaz creme em tela cheia «A CULTURA GEEK É DE QUEM?» com a carta Gather the Townsfolk colada.
2. Objeto: a carta (povo a reunir-se) e a pergunta.
3. Ação: a câmara recua e revela o muro rosa (0,08–0,63 s).
4. Som: a música do fundador (Instagram); o ficheiro é mudo.
5. Descoberta até 3 s: autocolante «?» e o muro com camadas de cartazes.
6. Promessa: alguém vai responder à pergunta.
7. Pagamento: 12,6 s, o cartaz da CCXP rasga-se ao som de «ODEIO LUGAR DE PLAYBOY» e revela a resposta.

## Roteiro definitivo (texto no ecrã)
Ato 1: A CULTURA GEEK É DE QUEM? · Ato 2: A PORTA ABRE. / MAS O BOLSO DECIDE QUEM CONSEGUE PARTICIPAR? · Ato 3: QUANTO CUSTA PERTENCER? / CARTAS. DECKS. TORNEIOS. VIAGENS. / E QUEM NÃO CONSEGUE PAGAR? · Ato 4: cartaz da CCXP rasgado · Ato 5: NÃO É CONTRA QUEM PODE IR. / É CONTRA QUEM FICA DE FORA. / COMUNIDADE NÃO É CAMAROTE. / A CULTURA É NOSSA. NÃO SÓ DE QUEM PODE PAGAR. / «Intervenção do BINDER Originals. Sem afiliação com a CCXP nem com a Wizards of the Coast.» · Ato 6: fecho oficial do scanner.
Todos os textos do briefing entram sem alteração. Acrescentos: a nota de independência e o autocolante «?». Tempos: `sincronizacao.md`.

## Rasgadura (a cena principal)
- O cartaz da CCXP é papel creme do kit com o logótipo impresso (recorte do print do fundador, intacto, 820 px, só o grão do papel por cima).
- O rasgo é uma linha irregular ligeiramente fora do centro; a frente desce de cima para baixo em 0,85 s (rápida no início, como um puxão); cada metade de cima roda como corpo rígido à volta do ponto onde o papel ainda está inteiro (até 16°), por isso o logótipo divide-se sem ser esticado nem redesenhado. Depois as metades soltam-se e caem para fora (0,45 s).
- Realismo: franja branca da alma do papel com fibra, fiapos na borda, fios de cola entre as metades junto à frente, papel arqueado junto ao rasgo, sombra das metades descoladas, restos de cartazes antigos por baixo; impacto (aproximação com mola + 2 tremores) no quadro 378; a câmara acompanha a frente e volta.

## Materiais e fontes
`ASSETS_FONTES.md` (cartas do Scryfall, logótipo, imagens pesquisadas e não usadas, factos da legenda). Créditos das cartas: `cartas_creditos.json`.

## Produção
```
sh comum/ferramentas/preparar_ambiente.sh
python3 -I comum/ferramentas/cartas.py <cache> "Gather the Townsfolk|INR|23" "Open the Gates|RVR|151" "Smothering Tithe|CMM|57"
python3 -I lambe-lambe/episodios/ll-int01_comunidade_nao_e_camarote/reel.py <cache> LL-INT01_COMUNIDADE_NAO_E_CAMAROTE_FINAL.mp4   # ~1 min 15 s, 4 núcleos
python3 -I lambe-lambe/episodios/ll-int01_comunidade_nao_e_camarote/capa.py LL-INT01_COMUNIDADE_NAO_E_CAMAROTE_FINAL.mp4 <pasta>
```
Versões: v1 e v2 provas internas (texto do quadro 0 cortado, franja fraca, abertura estreita, «COMUNIDADE» cortado); **v3 = final**.

## v2 · 12 s no máximo (pedido do fundador, 03/12/2026 23:27: «Diminuem o vídeo para 12 segundo no máximo»)
- `reel_v2.py` (a v1 `reel.py` fica para reproduzir a peça longa). 11,97 s = 8,1 s + fecho. **É a versão a publicar.**
- Fica: quadro 0 «A CULTURA GEEK É DE QUEM?» + Gather the Townsfolk → cartaz da CCXP (1,45 s) → **rasgo aos 2,50 s** (0,70 s + queda 0,35 s) → «NÃO É CONTRA QUEM PODE IR.» → «É CONTRA QUEM FICA DE FORA.» → «COMUNIDADE NÃO É CAMAROTE.» (com a nota de independência) → fecho.
- Sai: atos 2 e 3 e o último cartaz «A CULTURA É NOSSA. NÃO SÓ DE QUEM PODE PAGAR.» (sem espaço em 12 s com o fecho de 3,87 s). Cartas: só Gather the Townsfolk (créditos da legenda atualizados).
- Sincronização: «ODEIO LUGAR DE PLAYBOY» aos **2,50 s** (`sincronizacao.md`, secção v2). Capa nova do quadro de 2,95 s (`capa.py <vídeo> <pasta> 2.95`). QC em `QC.md` / `qc_v2.json`.
- Entregas: `/mnt/project-files/lambe-lambe/ll-int01/LL-INT01_v2_12s_*`.

## Controlo de qualidade
Ver `QC.md` e `qc.json`: sem problemas mensuráveis, sem áudio, fecho presente; rasgadura, logótipo, legibilidade e fecho conferidos por quadros-chave.

## Entregas (não versionadas): `/mnt/project-files/lambe-lambe/ll-int01/`
`LL-INT01_COMUNIDADE_NAO_E_CAMAROTE_FINAL.mp4` · `LL-INT01_CAPA.png` (9:16, tudo no recorte 3:4) · `LL-INT01_CAPA_grelha.png` (prévia da grelha) · `LL-INT01_FOLHA_CONTACTO.png`; textos nesta pasta: `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `story.txt`, `sincronizacao.md`.

## Publicação e impulsionamento (recomendação)
- Publicar com o áudio original de *Baile da Vogue* pela biblioteca do Instagram, alinhado por `sincronizacao.md` (frase aos 12,6 s). Não substituir por outra música.
- Verificar antes: (1) se a faixa aparece na biblioteca da @binder_vision (contas comerciais podem ter biblioteca limitada); (2) no momento de publicar, se o botão «Impulsionar» fica disponível com essa música. Reels com música licenciada costumam ficar impedidos de impulsionar; **não se promete impulso**. Se estiver bloqueado: **publicação orgânica**, sem trocar o áudio.
- Momento: durante a CCXP26 (até domingo, 06/12) a conversa está no auge.
- Depois de publicar: fixar o comentário, Story com link para o Reel (`story.txt`), responder aos comentários sem atacar ninguém.

## Riscos registados
- **Marca CCXP sem licença**: decisão e risco assumidos pelo fundador (`nucleo/DECISOES.md`, 03/12/2026 22:56). Mitigação: nota de independência no vídeo e na legenda; nada sugere parceria; a crítica é ao acesso, não ao evento. Se a CCXP pedir a remoção, retira-se a publicação; a versão sem logótipo sai com `--sem-logo` + troca do texto (re-render ~1 min, sem custo).
- Tema sensível (opinião): sem números no vídeo, sem pessoas, sem visitantes; legenda e comentário com fonte e data.

## Pendentes
- Fundador: ver o vídeo no telemóvel; alinhar a música; confirmar se a faixa está disponível na conta; escrever «Aprovação final: <nome> · <data>» nesta ficha; publicar; dizer a data para o registo.

## Handoff
```
HANDOFF · 03/12/2026 23h15 · Claude
Repositório: ibisson254/GERADOR-DE-VIDEO-BINDER · branch main · último commit: ver STATUS.md / GitHub (conferido no remoto depois do push)

Objetivo atual: LL-INT01 «Comunidade não é camarote» (Reel mudo, rasgadura da CCXP sincronizada com a música do fundador).

Conteúdos tocados (comum/REGISTRO_EDITORIAL.md):
- LL-INT01 · (novo) → EM PRODUÇÃO

Encerramento: não aplicável ainda (falta aprovação final e publicação do fundador).
- Vídeo e capa finais: /mnt/project-files/lambe-lambe/ll-int01/ (não versionados)

Decisões tomadas nesta sessão:
- Logótipo da CCXP sem licença, usado por decisão do fundador, com o risco assumido por ele (registada em nucleo/DECISOES.md: sim)

Documentos consultados:
- AGENTS.md, STATUS.md, nucleo/CONSTITUICAO_EDITORIAL_BINDER_ORIGINALS.md, nucleo/CATALOGO_EDITORIAL.md, nucleo/SHOWRUNNER.md (§2.3, §2.4), lambe-lambe/CONTEXTO.md, lambe-lambe/kit_video/LEIA-ME.md, comum/REGISTRO_EDITORIAL.md, comum/easter_eggs.md, nucleo/DECISOES.md (Lambe-lambe e logótipos), nucleo/modelos/HANDOFF.md, nucleo/modelos/FICHA_EPISODIO.md, ficha do LL-ECO01, comum/radar/2026-W49.md

Alterações realizadas:
- lambe-lambe/episodios/ll-int01_comunidade_nao_e_camarote/ (pasta nova: reel.py, capa.py, ficha, sincronização, fontes, QC, textos de publicação, recorte do logótipo, créditos das cartas)
- comum/REGISTRO_EDITORIAL.md · linha LL-INT01
- nucleo/DECISOES.md · decisão do logótipo
- comum/historico.md · linha de 03/12
- STATUS.md · entrada LL-INT01

Tarefas pendentes:
- Ver no telemóvel, alinhar a música (frase aos 12,6 s), publicar, aprovação final na ficha · depende do fundador
- Se o início da frase no trecho do Instagram não permitir 12,6 s: mudar TEMPOS['rasgo'] e re-renderizar · agente

Próximo passo concreto: com a aprovação final escrita na ficha, `python3 comum/ferramentas/eventos.py concluir LL-INT01 --qc lambe-lambe/episodios/ll-int01_comunidade_nao_e_camarote/qc.json`.
```
