# Mana & Burn · Paradoxo V3 (reconstrução) · prompt afinado

Pedido do fundador de 09/12/2026 (10:40 UTC), «MANABURN PARADOXO RECONSTRUÇÃO V3». Versão afinada nesta sessão: o texto do fundador mantém-se e entram números de controlo, os conflitos com regras anteriores ficam resolvidos e os portões de custo ficam explícitos. Decisão em `nucleo/DECISOES.md` (09/12/2026). Motor: `manaburn/paradoxo_v3/motor.py`.

## 0. Base (dados do fundador, 09/12/2026)

Análise de 28 Reels do Mana & Burn: mediana de 1.322 views, *skip rate* de 43,5 % e tempo médio de 17,5 s em 47,5 s, com 3 seguidores. Um só vídeo carrega a série: o MB-EP13 «97 terrenos», com *skip rate* de 27,7 %, tempo médio de 31 s e 205 seguidores. Reconstrói-se a partir dele; não se inventa um formato. Os números são do fundador. Não foram reconfirmados nesta sessão: o vidIQ ainda não está ligado à @binder_vision.

O que o EP13 tinha e o V3 obriga: um número absurdo verdadeiro no 1.º quadro («97 terrenos / turno 5»), carta de Commander reconhecível em tela cheia, uma história de mesa (a partida) e não uma aula, e a pergunta «e agora?» que obriga a escolher.

## 1. Fórmula (cada ponto tem um controlo)

| # | Regra | Controlo no QC |
|---|---|---|
| 1 | Número absurdo ou paradoxo de mesa **no quadro 0** | `prev 0`: o número lê-se sem som, em miniatura |
| 2 | **Carta gigante** (≥ 700 px de largura) e reconhecível (nome e arte à vista) **até 2 s** | quadro 0 e 1,5 s |
| 3 | Promessa clara até 2 s: a pergunta que o vídeo vai pagar | texto do quadro 0 = pergunta |
| 4 | **História de mesa**, não explicação: alguém faz, alguém reage, a regra é dita uma vez | máx. uma fala de regra |
| 5 | **Payoff visual até 7,0 s** (a resposta grande no ecrã ≥ 0,7 s) | `eventos.perdeu` ≤ 7,0 |
| 6 | **Pergunta para escolher lado** (A/B do mesmo tamanho), antes do scanner ou do fim | botões A e B com a mesma caixa e a mesma letra |
| 7 | **Motivo para seguir** no fim: o próximo paradoxo nomeado («Próximo: …») | último texto principal |
| 8 | Duração 18–25 s | `qc_video.py` |
| 9 | **Um texto principal por vez** (caixa cinza, branco, palavra-chave a amarelo) | folha de contacto |
| 10 | **Movimento com função a cada 0,7–1,2 s** (troca de fala, aproximação, impulso, contagem, voto) | `motor.py <ep> movimento` = OK |
| 11 | **Mana & Burn a reagir**: estados por fala, boca, respiração e impulso; nunca recorte parado | folha de contacto: o estado muda nas falas |
| 12 | TV e chassi inteiros, sem corte lateral (chassi a 70 px das bordas) | geometria fixa do motor |
| 13 | Proibido: caixas genéricas, cara de slide, notícia republicada, institucional | revisão da folha |

## 2. Scanner

Só entra um scanner **real e limpo** (gravação do app, sem estados internos, sem nome nem preço) **que resolva a pergunta do episódio**. A gravação disponível (`comum/outro/scan`, Iron Man Armor) não resolve nenhuma pergunta destes episódios. Por isso, **sem gravação real da carta do episódio, o vídeo termina na carta e na pergunta**, sem o fecho padrão (`outro_binder_916.mp4`), e o CTA do app fica na legenda. Fica proibido compor uma carta sobre a gravação a fingir um scan: deixa de valer o `scan_comp.py` do MB-EP28 em episódios novos. Para usar o scanner, o fundador grava o app a ler a carta do episódio e a gravação vai para `comum/outro/scan_<carta>/`.

## 3. Capa

Paradoxo ou número em **duas linhas grandes** (a 1.ª branca, a 2.ª na **única cor de destaque**, amarelo #FFD84A), a carta reconhecível na largura toda (nome e arte livres), **um selo curto** (≤ 2 palavras, sem tapar a criatura) e o rodapé «MANA & BURN · EP. NN | PARADOXO». Legível no recorte 3:4 da grelha (y 240–1680), conferida na miniatura de 270 × 360 px (`*_grelha_miniatura.png`).

## 4. Entrega por episódio (ficheiros separados)

Vídeo · capa (+ grelha e miniatura) · legenda · comentário fixado · texto alternativo · folha de contacto com timestamps · fontes · ficha.
**QC:** gancho ≤ 2 s · payoff ≤ 7 s · enquadramento (TV inteira, nada na coluna de botões x > 940 nem abaixo de y 1560) · texto sem corte · áudio a −14 LUFS e música ≥ 20 dB abaixo da voz · `qc_video.py --frente manaburn` sem P0/P1.
**Nunca:** publicar, agendar ou impulsionar.

## 5. Portões (custo e verdade)

1. Pauta: `memoria.py pauta`; `BLOQUEADA` = troca-se de pauta (não se pede exceção para um teste).
2. Regra conferida no Oracle, nos rulings e nas Regras Completas. Números de mesa marcados «EXEMPLO».
3. **Prévia sem voz primeiro** (tempos estimados, marca «PRÉVIA · SEM VOZ»). Vozes no ElevenLabs só com autorização do fundador, **uma geração por episódio** (~550 créditos por 8 falas, referência MB-EP30 = 574).
4. Depois das vozes, os tempos medidos entram no `plano.json` e o vídeo é renderizado outra vez. QC final.

## 6. Teste de 5 vídeos

Cinco mecânicas diferentes, pautas livres a 09/12/2026:

| ID | Paradoxo (quadro 0) | Carta | Payoff (≤ 7 s) | A/B |
|---|---|---|---|---|
| MB-EP31 | VIDA -10. VIVO? | Platinum Angel | o anjo sai → PERDEU NA HORA (704.5a) | JUSTO / CHATO |
| MB-EP32 | 40 DE VIDA. MORTO NUM ATAQUE. | Blightsteel Colossus | 11 marcadores de veneno ≥ 10 (704.5c) | JUSTO / ROUBADO |
| MB-EP33 | 4 JOGADORES. 0 VENCEDORES. | Earthquake | todos a 0 ao mesmo tempo → EMPATE (104.4a) | ATIRA / SEGURA |
| MB-EP34 | 30 TERRENOS. UMA COR. | Blood Moon | não básicos viram Montanha → só vermelho | JUSTO / CRIME |
| MB-EP35 | CUSTA 15. PAGOU 0. | Omniscience + Emrakul, the Aeons Torn | conjura de graça → turno extra | GENIAL / QUEBRADO |

Ficaram de fora porque a pauta estava bloqueada: Thassa's Oracle (MB-EP21), Approach of the Second Sun (MC-EP11), dano de comandante (MB-EP16) e Mindslaver (MB-EP13/16).

**Regras do teste:**
- Nada pago nas primeiras 24 h.
- Leitura aos 7 dias de cada post, por prints do Insights ou pelo vidIQ, registada em `comum/insights/`.
- **Sucesso do lote:**
  - *skip rate* mediano < 35 %;
  - tempo médio > metade da duração (mediana);
  - taxa de guardados mediana ≥ 1 % (guardados ÷ alcance);
  - ≥ 3 vídeos com seguidores > 0.
- **Por elemento:** o que passa vira série. Um elemento (gancho de número, A/B, «próximo paradoxo», dupla a reagir) que falha duas vezes sai da fórmula, com uma entrada em `nucleo/DECISOES.md`.
