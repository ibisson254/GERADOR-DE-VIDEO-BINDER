# MC-PAU03 «Acertei. A Snacker ficou.» · Meta em Curto (TUBO) · Pauper #4

- **Pedido:** fundador, 09/12/2026 16:54 («Faça um episódio do tubo»). Pauta tirada do ciclo (`ciclo.py continuacao`): a PR-PAU02-01, pública e com prazo vencido a 30/11, era a prestação de contas em atraso (STATUS: «conferência de PR-PAU02-01 → MC-PAU03»).
- **Formato (refino de 10/12/2026 01:38, o que vale):** 15–20 s (18,6 s), loop sem fecho, chuva só nas bordas, brilho na cor da carta. Ver a secção «Refino do montador».
- **Formato (histórico):** estrutura «aposta» (`oraculo/PROMPT_MESTRE_MONTAGEM.md`, 08/12/2026: veredito → prova → consequência → placar/nova aposta → A/B) com o **estilo visual de antes** (fundador, 09/12/2026 23:44: «Tem como nós mudarmos esse estilo para o que tínhamos antes?»). Tem chuva de código ao fundo, a legenda da fala no topo e o fecho do scanner no fim. Não tem glitch nem loop. Chave: `aposta.estilo = "classico"`.
- **Versão anterior (arquivo):** fundo liso, sem legenda, glitch e loop sem fecho, entregue às 17h50 e substituída.
- **Estado:** vozes autorizadas pelo fundador a 10/12/2026 01:46 («Pode colocar a voz»), o que pela regra de 28/11 conta como publicado (`eventos.py vozes`). Render final com voz: `MC_PAU03_FINAL.mp4` (15,40 s, fora do Git).
- **Pauta:** `memoria.py pauta --objeto "Sneaky Snacker"` dá BLOQUEIO contra o MC-PAU02 (mesmo objeto). Avancei mesmo assim porque é a conferência que o próprio PAU02 prometeu («prepara o PAU03 do backlog») e o ciclo obriga a ela (`CICLO_SEMANAL.md` §3). Não há tema novo. Nota: o MC-PAU02 foi publicado a 23/11 e apagado três horas e meia depois, mas a previsão foi dita em público.

## Ficha técnica (prompt §10.5)
| | |
|---|---|
| Duração | 20,48 s de corpo + 3,87 s de fecho = 24,33 s (tempos estimados a 11,8 car/s com pausas; confere-se com a voz) |
| Previsão conferida | PR-PAU02-01 «Sneaky Snacker NÃO será banida no Pauper no anúncio de B&R de 30/11/2026» → **CONFIRMADA** (anúncio oficial: Pauper «No changes») |
| Nova aposta | PR-PAU03-01 «Sneaky Snacker continua legal no Pauper a 31/03/2027», grau 3/5. Critério: confirma se for legal a 31/03/2027; refuta se for banida em qualquer anúncio até lá |
| Data de conferência | 31/03/2027 |
| Placar antes (todas) | 2 acertos · 1 erro · 5 pendentes |
| Placar depois (todas) | 3 acertos · 1 erro · 5 pendentes (só as públicas: 2 · 0 · 2) |
| A/B | A CAI · B FICA (até 31/03) |

## Estrutura (tempos estimados)
| Tempo | Cena | Fala |
|---|---|---|
| 0–2,4 | `veredito`: TUBO em plano próximo, ecrã «ACERTEI / PR-PAU02-01»; «ACERTEI. / A SNACKER FICOU.» a verde; selo «PREVISÃO DE 23/11 · CONFIRMADA» | Acertei. A Snacker ficou. |
| 2,4–6,9 | `confronto`: carta + «EU DISSE 23/11: FICA» (âmbar → verde) = «WIZARDS 30/11: FICOU · Pauper: sem mudanças» (4,4 s); fonte curta no topo | Wizards, trinta de novembro: Pauper sem mudanças. |
| 6,9–10,0 | `consequencia`: carta grande + «QUEM JOGA COM ELA, SEGUE. / Próximo anúncio: começo de 2027» | Quem joga com ela, segue jogando. |
| 10,0–16,9 | `placar`: 2·1·5 → 3·1·4 (10,4 s) → nova aposta âmbar 3·1·5 (12,6 s) | Placar: três acertos, um erro. Nova aposta: ela fica até trinta e um de março. |
| 16,9–22,8 | `ab`: TUBO «A OU B?», A CAI · B FICA; «VOLTO DIA 31/03 / PARA PRESTAR CONTAS» (19,3 s); funde-se com o quadro 0 nos últimos 0,35 s | Cai ou fica? Comenta A ou B. Volto dia trinta e um de março. |

## Gancho visual (7 campos)
1. **Quadro 0:** o TUBO em plano próximo, com «ACERTEI» no ecrã e o veredito verde «ACERTEI. / A SNACKER FICOU.».
2. **Objeto:** Sneaky Snacker (MH3 205).
3. **Ação:** glitch curto aos 0,06–0,36 s, com o quadro 0 limpo.
4. **Som:** carimbo e «ui» no 0 s; carimbo no resultado (4,4 s) e na nova aposta (12,6 s). Os sons são sintetizados e sempre os mesmos (`D['sfx']`).
5. **Descoberta até 3 s:** «acertei» + a data da previsão (23/11).
6. **Promessa:** a prova de que acertou e a próxima aposta.
7. **Pagamento:** «FICOU» = «FICA» aos 4,4 s.

## Motor (adaptação do formato novo, `CONTEXTO.md` §0)
- `oraculo/motor/mc_render.py` tem cenas novas: `veredito`, `confronto`, `consequencia`, `placar` e `ab`. Juntam-se as chaves `aposta` (textos e estados), `formato: "aposta"` (sem corte seco nem efeitos padrão) e `sem_fecho` (sem o fecho do scanner e com áudio preenchido até ao último quadro do loop).
- Nas cenas novas: fundo liso de terminal, sem a chuva de código constante, e sem a legenda da narração no topo, para não duplicar o texto principal.
- Na capa: `capa_tela` (o TUBO reage no ecrã) e `capa_tubo_x` (o TUBO não encosta à borda).
- `mc_render_regressao.py --passo 30`: os 9 episódios antigos saem iguais píxel a píxel, antes e depois das alterações.

## QC de 15 pontos (prompt §9), na prévia
- [x] O primeiro quadro mostra o TUBO + o veredito.
- [x] O payoff aparece aos 4,4 s («FICOU» = «FICA»); o veredito já está no 0 s.
- [x] 22,77 s (18–25).
- [x] Uma só afirmação: «a Snacker ficou».
- [x] Um texto principal por vez, sem legenda duplicada.
- [x] Gráfico: dois blocos em confronto; um só placar.
- [x] Cor = estado (verde acerto, vermelho erros, âmbar pendente e nova aposta, cinza neutro).
- [x] Placar acumulado tirado de `ciclo.py placar`.
- [x] A data de conferência está visível (31/03/2027 e «VOLTO DIA 31/03»).
- [x] A/B com caixas iguais.
- [x] O TUBO aparece em plano próximo no veredito (zoom 1,3: o monitor fica inteiro).
- [x] Laterais, TV e chassi sem corte.
- [x] A capa lê-se no corte 3:4 e em miniatura (`MC_PAU03_CAPA_grelha_mini.png`).
- [x] Nenhum número inventado: todos vêm do anúncio oficial e do registo.
- [x] Sem scanner: a carta não entra na coleção nesta história (prompt §7).
- `qc_video.py --frente tubo`: «Sem problemas mensuráveis» (22,77 s, −14,5 LUFS só com a trilha).

## Bloqueios e pendências
- Voz por autorizar (`faixa_elevenlabs.txt`).
- Ficam por confirmar pelo fundador (CONTEXTO §0):
  - a leitura de que o placar no ecrã conta todas as previsões, e não só as públicas;
  - o fundo liso nas cenas de dados.
- O som fixo de «previsão registrada» e de «erro de sistema» ainda não está gravado em `oraculo/assets/`. Por agora usam-se os efeitos sintetizados `carimbo` e `ui`, que saem sempre iguais.
- O ficheiro oficial do logo Magic ainda falta: a capa usa o recortado de 16/11.

## Voz e render final (10/12/2026, 02h50)
- **Voz:** Antonio de Jesus (`MK5tXPmT83J5SUlpUo4K`), eleven_v4, **uma geração, 212 créditos** (flow ElevenLabs `mioFlysKIrGoBvLRdVE5`, geração `YK56CyYyN098Qeg8n7lt`). MP3 de 16,04 s → `mc_voz.py` (atempo 1,10, pausas de 0,30 s) → 14,38 s, com as seis frases detetadas pelas pausas.
- **Tempos medidos** (`voz_tempos`):
  - A SNACKER NÃO FOI BANIDA. — 0,00–2,27 s
  - PAUPER: SEM MUDANÇAS. — 2,57–4,05 s
  - SE VOCÊ JOGA DE SNACKER… — 4,35–7,06 s
  - 3 ACERTOS, 1 ERRO. — 7,36–8,84 s
  - NOVA APOSTA… — 9,14–11,79 s
  - CAI OU FICA? — 12,09–14,38 s
- `END` 15,40 s: 1 s para ler o A/B e o «VOLTO DIA», com o loop nos últimos 0,4 s. O LED do TUBO segue o envelope da voz real.
- **QC final:**
  - `qc_video.py --frente tubo`: 15,40 s, −14,0 LUFS, pico −3,1 dBTP, sem problemas. Só o P2 do perfil antigo (18–25 s), que não se aplica: o fundador fixou 15–20 s a 10/12 01:38.
  - Voz acima da música: trecho com fala a −13,1 dB RMS, fim só com música a −18,4 dB, com ducking de 20 dB sob a voz.
  - Folha: `folha_contacto_final.png`.
- **Para recriar:** descarregar a geração → `mc_voz.py <pasta> voz.mp3` → pôr `beats.END = 15.4` → `mc_render.py <raiz> <pasta> final voz_montada.wav`.

## Refino do montador (10/12/2026, 02h30), prompt do fundador às 01:38
**Estrutura (18,6 s, loop para o quadro 0):**

| Tempo | Cena | Legenda (topo) | No ecrã |
|---|---|---|---|
| 0–1,95 | `heroi` | A SNACKER NÃO FOI BANIDA. | carta 780 px + brilho dourado + carimbo ACERTEI + selo «PREVISÃO DE 23/11» |
| 1,95–2,65 | `tubo_abertura` | (a mesma) | a carta encolhe, o TUBO v2 reage (LED a falar), voo para o ecrã e mergulho |
| 2,65–4,86 | `confronto` (linha) | PAUPER: SEM MUDANÇAS. | carta + «FICA» (âmbar → verde) «= FICOU» numa linha + selo «PREVISÃO 23/11 · WIZARDS 30/11» |
| 4,86–9,62 | `consequencia` | SE VOCÊ JOGA DE SNACKER, NÃO PRECISA TIRAR ELA DO DECK. | carta 670 px + «PRÓXIMO ANÚNCIO: COMEÇO DE 2027» |
| 9,62–11,59 | `placar` | 3 ACERTOS, 1 ERRO. | 3 · 1 · 5, com tique 2→3 nos acertos (leitura imediata) |
| 11,59–18,6 | `ab` com a carta | NOVA APOSTA: ELA FICA ATÉ 31/03. → CAI OU FICA? COMENTA A OU B. | carta + A CAI / B FICA + «VOLTO DIA 31/03/2027»; últimos 0,4 s fundem com o quadro 0 |

**Decisões deste refino:**
- **Scanner:** não existe gravação limpa do app a identificar a Sneaky Snacker. O fecho (Iron Man) sai e o vídeo fecha em loop (`sem_fecho`). Isto substitui o «fecho do scanner» do estilo clássico (23:44) só quando não há gravação limpa.
- **Brilho por cor da carta**, regra permanente: `aposta.cores` (identidade de cor) → W branco quente contido, U azul, B roxo escuro, R vermelho, G verde, multicolor dourado contido, incolor prateado contido (`COR_IDENTIDADE`). A Snacker é UB, por isso dourado contido. O impulso de entrada desceu para 1,1×.
- **Chuva** (`aposta.chuva` 0,32): só nas bordas laterais, com opacidade baixa; o centro (a carta) fica limpo.
- **Texto:** um recado por cena. A legenda do quadro 0 não repete o carimbo. Placar e nova aposta ficam em cenas separadas e o placar fica sem título.
- **Consequência** encurtada para caber no bloco: «Se você joga de Snacker, não precisa tirar ela do deck.» (antes: «…tirar a carta do deck por causa deste anúncio.»).
- **Placar:** 3·1·5, de leitura imediata, com o tique 2→3 nos acertos. O 3·1·4 intermédio sai (o brief pede leitura imediata). O placar e a previsão registada não mudam.
- O TUBO aparece no voo e no mergulho, com o LED a falar. As cenas de dados e a nova aposta ficam centradas na carta.

**QC (10/12/2026, 02h30):**
- `qc_video.py --frente tubo`: «Sem problemas mensuráveis» (18,60 s; −14,8 LUFS só com a trilha).
- Folha com tempos: `folha_contacto_previa.png`.
- Capa 3:4 legível em miniatura (`MC_PAU03_CAPA_grelha_mini.png`).
- Sem texto cortado nas laterais, brilho atrás da carta sem a cobrir, sem estado interno de scanner.
- Áudio com voz: por conferir quando a voz for autorizada.

## Brilho da referência e LED que fala (10/12/2026, 02h00), pedido do fundador às 01:14 (vídeo de referência)
- **Brilho** (`luz_estilo: "borda"`, `luz: "auto"`): halo justo à borda da carta, na cor da moldura, tirada da própria carta (`cor_carta`; dourado na Snacker), sem raios. Substitui a contraluz com raios. A nova aposta continua cor de âmbar, que é a cor de pendente.
- **Feedback visual na entrada** (como na referência): quando uma carta entra, o halo acende cerca de 2,4× e alarga, e a carta cresce 5–6 %, e tudo assenta em 0,3–0,45 s. Acontece no quadro 0, no confronto (3,3 s), na consequência e na nova aposta. O quadro 0 já lê bem com o impulso.
- **LED do TUBO:** no v2 acende e apaga com a fala. No render final usa o envelope da voz real (`ENV`, que já existia); na prévia usa um envelope de sílabas a cerca de 6,5 Hz nas falas (`led_previa: true`). Apagado vai a verde-escuro e no pico a verde-claro com halo.
- QC: 24,33 s; só o P1 do fecho padrão. Regressão dos 8 episódios antigos: igual.

## TUBO novo e contraluz discreta (10/12/2026, 01h40), pedido do fundador às 00:57
- **TUBO v2:** passa a ser o padrão. A geometria nova (ecrã 487–746 × 553–805, olhos e LED) ficou praticamente no mesmo sítio da v1, por isso as cenas, o voo para o ecrã, o mergulho e a capa encaixam sem mudar layouts. Conferi de perto: as pálpebras do «confiante» caem sobre os olhos novos e a chuva corre no vidro.
- **Contraluz:** `luz_int` 0,42, `luz_raios` 0,3, `luz_alcance` 0,6, verde mais suave, pulso lento. É um halo baixo, sem raios marcados.
- QC: 24,33 s; só o P1 do fecho padrão.

## Contraluz, menos texto e carta sempre grande (10/12/2026, 01h20), pedido do fundador às 00:39
- **Contraluz** (`luz_atras`, `aposta.luz`): halo e 14 raios suaves que saem de trás da carta e pulsam devagar. Aparece na carta-herói, no confronto e na consequência (verde) e na nova aposta (âmbar). Substitui o contorno verde.
- **Texto redundante retirado:**
  - selo «PREVISÃO DE 23/11» (o «confirmada» repetia o ACERTEI);
  - no confronto saem as linhas pequenas «não vai ser banida» e «Pauper: sem mudanças», porque a legenda diz o mesmo; os blocos ficam com data + FICA / FICOU;
  - na consequência sai a caixa «Continua legal / nada muda», que repetia a legenda; fica só «PRÓXIMO ANÚNCIO: COMEÇO DE 2027», que é informação nova;
  - sai o rodapé «META EM CURTO · PAUPER #4» de todas as cenas (`rodape: null`), que fica na capa;
  - o título do placar volta a «PLACAR DO TUBO».
- **Carta maior:** 780 px na abertura, 560 px no confronto (blocos de 230 px mais abaixo), 670 px na consequência (abaixo da legenda de três linhas, sem tapar o nome) e 345 px na nova aposta, debaixo do placar, com «NOVA APOSTA · ATÉ 31/03/2027» (`nova_carta`).
- QC: 24,33 s; só o P1 do fecho padrão.

## Carta-herói e mergulho (10/12/2026, 01h00), pedido do fundador às 00:23
- **0–2,55 s · `heroi`:** a carta real ocupa o ecrã (780 px de largura). Leva o carimbo verde «ACERTEI» já no quadro 0, a assentar em 0,18 s, sobre a linha de tipo para não tapar a arte. Por baixo, o selo «PREVISÃO PÚBLICA DE 23/11 · CONFIRMADA». O TUBO só se ouve; a legenda da fala fica no topo.
- **2,55–3,30 s · `tubo_abertura` (a cena antiga):** a carta encolhe para o lado do TUBO, que reage com os olhos («confiante»). Aos 2,7 s voa para o ecrã dele, com rasto e flash verde, e aos 3,05 s a câmara mergulha no terminal. O motor só ganhou o ramo «vem da carta-herói».
- **Dentro do TUBO:** a carta cresce na prova (420 px, blocos mais abaixo) e na consequência (540 px), sempre em destaque.
- **A/B:** o ecrã do TUBO mostra só as expressões (`tela_ab: []`); A e B ficam fora dele.
- O veredito antigo (TUBO + caixa) sai. A carta-herói passa a ser o quadro 0.
- Duração igual: 24,33 s com o fecho. O payoff («FICOU») entra aos 3,85 s.
- QC: só o P1 do fecho padrão (preto aos 22,0–22,5 s). O resto foi conferido a olho na folha. O TUBO aparece inteiro em todos os planos, exceto nos 0,25 s do mergulho, que é a transição antiga da série.

## Revisão final de retenção (10/12/2026, 00h40), pedido do fundador às 00:02
**O que mudou:**
1. Saiu a tarja de prévia: `previa: null`.
2. A carta real Sneaky Snacker aparece no quadro 0, à direita do TUBO, que fica inteiro. O fundo do recorte do TUBO é transparente (`aposta.carta_q0`).
3. Compreensão para quem chega agora:
   - o veredito diz «A SNACKER NÃO FOI BANIDA» (antes «FICOU»);
   - selo «PREVISÃO PÚBLICA DE 23/11 · CONFIRMADA»;
   - o bloco «EU DISSE» explica «não vai ser banida»;
   - título «PLACAR DAS PREVISÕES DO TUBO»;
   - «VOLTO DIA 31/03/2027».
4. Consequência nova, falada e na legenda: «Se você joga de Snacker, não precisa tirar a carta do deck por causa deste anúncio.» A caixa não repete a frase. Mostra «CONTINUA LEGAL NO PAUPER / nada muda na sua lista» e, aos 2,6 s do bloco, «PRÓXIMO ANÚNCIO: COMEÇO DE 2027» (`consequencia_extra`), para o bloco não ficar parado.
5. O placar segue 2·1·5 → 3·1·4 → 3·1·5, sem mudanças. A votação A CAI / B FICA e a data 31/03/2027 ficam.
6. Duração: o corpo passa de 22,77 para 20,48 s (−2,3 s), cortando texto e não o ritmo da voz («Wizards, trinta de novembro» passa a «Pauper: sem mudanças», com a data no ecrã; sai «Volto dia trinta e um de março» da fala, que fica no ecrã). Total com o fecho: **24,33 s**. Payoff («FICOU») aos 3,6 s.
7. A legenda do topo corta em três linhas, por isso a consequência foi dividida em duas legendas.
8. Capa: «ACERTEI. / A SNACKER NÃO FOI BANIDA.», com o TUBO a 40 px da borda (`capa_tubo_x`) e o resto do modelo v3 igual.

**BINDER no fim:** não existe gravação real do app a ler a Sneaky Snacker (procurei em `comum/outro/` e `comum/outro/scan/`). Ficou o fecho aprovado (Iron Man Armor), sem montar nenhuma ligação falsa entre as cartas. A narração não fala do scanner. Para trocar, é preciso gravar o app a ler a Snacker e passar por `comum/outro/gerar_fecho.py`.

**QC (10/12/2026):**
- `qc_video.py --frente tubo`: 24,33 s; P1 «quadros pretos 22,0–22,5 s», que é a transição do próprio fecho padrão. Nada mais.
- Conferido a olho na folha `folha_contacto_previa.png`:
  - o quadro 0 percebe-se sem áudio;
  - a Snacker é identificável;
  - o TUBO está inteiro;
  - não há tarja;
  - carta e narração batem certo;
  - o placar está certo e a votação lê-se;
  - o fecho clássico está lá.
- Regressão dos episódios antigos: igual.

## Estilo clássico (09/12/2026, 23h55)
- No motor, `CLASSICO` (com `aposta.estilo = "classico"`) põe nas cenas novas a chuva de código (`fundo(t)`) e a legenda da fala (`topo_fala`). Tira o glitch e o loop; o loop só existe com `sem_fecho`. O placar desce 110 px para dar lugar à legenda, e a consequência usa `consequencia_classico` («PRÓXIMO ANÚNCIO: / começo de 2027»), para a caixa não repetir a legenda.
- A capa volta ao modelo v3 anterior: o TUBO aparece desconfiado e sem texto no ecrã (sem `capa_tela` nem `capa_tubo_x`).
- QC (`--frente tubo`): o fecho está presente a olho. O preto aos 24,3–24,8 s é a transição do próprio fecho padrão. O P2 (26,6 s > 25 s) aparece porque o perfil novo do TUBO não conta com o fecho. Regressão: os 8 episódios antigos saem iguais.

## Handoff (10/12/2026, 02h50)
1. O fundador publica (vídeo, capa, legenda, comentário fixado e texto alternativo nesta pasta). UTM: `utm_campaign=MC-PAU03`.
2. Conferir a PR-PAU03-01 a 31/03/2027 (`ciclo.py continuacao`).
3. Se surgir uma gravação limpa do app a ler a Snacker, pode entrar numa versão para os Stories.

## Handoff (10/12/2026, 02h30) · substituído
1. O fundador autoriza (ou não) a voz (`faixa_elevenlabs.txt`, cerca de 220–250 créditos).
2. Com a voz: `mc_voz.py` → `voz_tempos` medidos; `mc_render.py … final`; QC (voz clara acima da música, −14 LUFS, 15–20 s).
3. Se houver gravação limpa do app a ler a Snacker (carta identificada + valor, sem «BUSCANDO»), entra no fim, 2 s no máximo, antes do loop.

## Handoff (10/12/2026, 00h40) · substituído
1. O fundador vê a prévia revista e autoriza (ou não) a voz (`faixa_elevenlabs.txt`).
2. Com a voz: `mc_voz.py` → `voz_tempos` medidos (6 legendas, a 3.ª e a 4.ª da mesma frase); `mc_render.py … final`; QC ≤ 25 s.
3. Confirmar se o estilo clássico vale para a série toda.

## Handoff (09/12/2026, 23h55) · substituído
1. O fundador vê a prévia no estilo clássico e autoriza (ou não) a voz.
2. Com a voz: `mc_voz.py`, `mc_render.py … final`, QC; retirar `previa`.
3. Confirmar se o estilo clássico vale para a série toda (aí `PROMPT_MESTRE_MONTAGEM.md` e `qc/perfis` mudam) ou só para o MC-PAU03.

## Handoff (09/12/2026, 17h50) · versão substituída
1. O fundador vê a prévia e a capa e autoriza (ou não) a voz.
2. Com a voz: `mc_voz.py <pasta> voz.mp3` → `voz_tempos` medidos; stills; `mc_render.py … final voz_montada.wav`; QC; `previa` sai do JSON.
3. `eventos.py vozes MC-PAU03`; aprovação final do fundador; `eventos.py concluir`.
