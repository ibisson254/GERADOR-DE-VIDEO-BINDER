# Ficha · Mana & Burn · EP25 · «Paga um?» (Rhystic Study antes do Commander Check-In de 14/12/2026)

## Identificação
- ID editorial: MB-EP25 (o último no registo é MB-EP24, 30/11/2026)
- Estado no registo: PUBLICADO pela regra «vozes autorizadas = publicado» (fundador, 04/12/2026 00:43 UTC); falta a aprovação final
- Pedido do fundador (04/12/2026, 00:32 UTC, thread «Produzir episódio para amanhã»): «Faça um episódio para amanhã, escolha o melhor tema». Tema, frente, roteiro e produção escolhidos nesta sessão.

## Classificação
- Frente: Mana & Burn · formato base 14 falas (bate-volta)
- Classe: carta polémica / Salt Score + notícia (anúncio próximo do Commander Format Panel) com reação da comunidade (`manaburn/PERFIL.md`).
- Router: banimento/reação da comunidade = território «cultura e caos» do Mana & Burn; não há torneio nem análise de jogo (não é TUBO).

## Pesquisa de pauta (04/12/2026)
- Radar usado: `comum/radar/2026-W49.md` (linhas 1–4, todas sobre o B&R de 30/11, já usadas no MB-EP24). Linha nova proposta abaixo.
- Fila do STATUS (não duplicar): MB-EP23, MB-EP24, MC-EP12, LL-MOOD01 e LL-INT01 à espera de publicação.

| Região | O que se discute | Fonte com data |
|---|---|---|
| EUA (global) | Commander Check-In a 14/12; Rhystic Study «no radar» do painel; rumores de volta de Dockside e Jeweled Lotus | MTG Salvation 20/11 e 01/12/2026; TheGamer 01/12/2026 |
| EUA (global) | Secret Lair «Doomsdrop» a 16/12 (sem cartas reveladas) | VICE 03/12/2026 |
| Brasil / Europa | sem fonte datada lida (LigaMagic e Reddit bloqueados na cloud) | limitação |

### Candidatos (rubrica 1–5: gancho · originalidade · compreensão · visual · partilha · recompensa · adequação)
1. **Rhystic Study: cai ou fica dia 14?** (vencedor) · 5 · 4 · 5 · 4 · 5 · 4 · 5 = 32. A carta é conhecida por toda a mesa de Commander, o «paga um?» é bordão, há data marcada (14/12) e putômetro real alto (Salt 2,82 → 70 %, o maior da série até hoje). Dá 3 correções do Mana (lê a carta, quem decide pagar, check-in ≠ banimento) e uma pergunta A/B que se confere a 14/12.
2. **Dockside e Jeweled Lotus voltam como Game Changers?** · 4 · 5 · 3 · 4 · 4 · 3 · 4 = 27. Só rumor; nada a demonstrar até 14/12. Entrou como fala de apoio no vencedor.
3. **Secret Lair Doomsdrop (16/12)** · 3 · 5 · 3 · 2 · 3 · 1 · 3 = 20. Nenhuma carta revelada: sem objeto. Reserva para depois do anúncio.
- Porque o vencedor supera os outros: tem objeto real, número verificável, data de conferência e a mesa inteira já tem opinião sobre a carta.

### Originalidade
- `python3 comum/ferramentas/memoria.py pauta --objeto "Rhystic Study" --tema "Rhystic Study pode ser banida no Commander a 14/12"` → **PAUTA BLOQUEADA** (04/12/2026): mesmo objeto que **LL-R03** (Reel «Pause e descubra», 13 cartas mais jogadas do Commander, `POR AUDITAR`).
- Comparação manual: no LL-R03 o Rhystic é uma das 13 cartas que passam no ecrã, sem tese nem texto sobre ela; aqui é o objeto único, com tese sobre o check-in de 14/12, regra da carta e brackets. Tema, tese, gancho e ângulo diferentes. Dockside Extortionist, Jeweled Lotus e Recurring Nightmare: pauta livre.
- Proposta: liberar. **Decisão a registar em `nucleo/DECISOES.md`** quando o fundador responder ao cartão das vozes (é o mesmo cartão).

### Factos verificados (fontes em `fontes.md`)
- Oracle: «Whenever an opponent casts a spell, you may draw a card unless that player pays {1}.» (Scryfall, 04/12/2026). Legal no Commander.
- EDHREC (04/12/2026): 1.155.169 decks; Salt 2,82 → putômetro 0,70.
- Game Changers: 53 cartas, Rhystic incluído (Scryfall `is:gamechanger`, 04/12/2026). Brackets 1–2 sem Game Changers; 3 até três; 4–5 sem limite.
- 14/12/2026: «Commander Check-In» do painel, segundo Gavin Verhey (MTG Salvation, 01/12). Não é anúncio de banimento confirmado.
- MagicCon Atlanta (MTG Salvation, 20/11): Rhystic no radar do painel; Verhey citou 1 em 4 decks com azul (EDHREC); banir uma carta tão presente teria consequências (paráfrase, sem citação literal).
- Dockside Extortionist e Jeweled Lotus: banidos no Commander (Scryfall, 04/12/2026); volta = rumor (TheGamer, 01/12).

## Gancho visual (7 campos, `nucleo/SHOWRUNNER.md` §4.1)
1. Quadro 0: Rhystic Study inteiro em tela cheia, a linha da habilidade destacada, selo «1 MILHÃO DE DECKS».
2. Objeto: Rhystic Study (J22 114, arte Tatiana Kirgetova).
3. Ação: pancada (escala 1,06→1 com tremor) e voo para dentro da TV aos ~1,2 s.
4. Texto: «1 MILHÃO DE DECKS» (selo) → «1,15 MILHÃO · PAGA UM?» na TV.
5. Som: pancada + pop; zap ao entrar na TV.
6. Promessa: vai cair dia 14?
7. Pagamento: pergunta A/B na TV (cai ou fica) e «Paga um. Depois comenta aí.» do Mana.

## Roteiro (14 falas; `episode.json`)
Burn abre com o número; Mana lê a carta; Burn «ninguém paga»; Mana: quem decide é quem lançou, na resolução; Burn: dia 14 bane; Mana: é um check-in, ninguém confirmou banimento; Burn: está na mira; Mana: de olho, com consequências; Burn: «a mesa feliz?!»; Mana: já é Game Changer, fora dos brackets 1 e 2; Burn: Dockside e Lotus voltam?; Mana: boato, continuam banidos; Burn: cai ou fica?; Mana: «Paga um. Depois comenta aí.»
- Correções do Mana (rigor da série): 1) a carta é «pode comprar, a não ser que pague 1»; 2) quem decide pagar é quem lançou, na resolução; 3) check-in ≠ banimento; 4) já é Game Changer.

## Direção
- Vozes: Burn = Talis (E9a8LlXPNWtyvvSoZzrb), Mana = Erik (nfiLpQ54jEQninp3nNqL), eleven_v4. Faixas em `faixas_elevenlabs.txt` (Burn 498 + Mana 662 = 1.160 caracteres ≈ 1.160 créditos).
- Música: `musica.mp3` (midnight_throttle), como o MB-EP24.
- Kit v3 + abertura de carta + plano de prova; quadro do Conde; TV acesa no quadro 0.
- Easter egg: relógio da TV SAL em «14:12» = data do Commander Check-In (14/12).
- Medidor: putômetro com Salt real (2,82 ÷ 4 = 70 %).

## Pacote
- `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md`, capa `MB_EP25_CAPA.png` (+ `_grelha`).
- Métrica principal: respostas A/B e guardados às 48 h; conferência a 14/12 (vídeo de seguimento possível com o resultado).

## Produção
- 04/12/2026 ~01h UTC: telas (`telas_paga_um.py`), prévia sem voz (`previa_sem_voz.py` do MB-EP24, sem alterações), `bordas.py` OK, `check_quadro.py` OK (todas as trocas caem num corte). Cópia de trabalho do kit fora do repositório.

- 04/12/2026 00:43 UTC: fundador autorizou vozes e pauta (cartão «Autorizar vozes e pauta»; `nucleo/DECISOES.md`). Vozes geradas: Burn 498 + Mana 662 = **1.160 créditos** (eleven_v4, uma tomada cada). `eventos.py vozes MB-EP25` → PUBLICADO.
- Corte das vozes pelos tempos das palavras do ElevenLabs (`processar_vozes_cortes.py`): pausas curtas na geração. Abertura `ate` 0,30 (o «um milhão» cai cedo).
- Render final: 50,57 s (46,7 s sem fecho). Áudio do `juntar_fecho.py` saiu com pico de +2,2 dBTP; refeito só o áudio (+1,5 dB e limitador a 0,7 com sobreamostragem 192 kHz, vídeo copiado): −13,7 LUFS, pico −2,5 dBTP. QC «sem problemas mensuráveis» (`qc.json`); folha de contacto conferida a olho.
- Entregas: `/mnt/project-files/manaburn/ep25/` (`ManaBurn_Ep25_PagaUm_916.mp4`, capa, legenda, comentário, texto alternativo, fontes, vozes).

## Controlo de qualidade
- `comum/qc/qc_video.py --frente manaburn` (04/12/2026): 1080×1920, 30 fps, 50,57 s (46,7 s sem fecho), −13,7 LUFS, pico −2,5 dBTP, fecho presente; «sem problemas mensuráveis» (`qc.json`).
- `bordas.py` OK; `kit/v3/check_quadro.py` OK (todas as trocas de expressão caem num corte); folha de contacto final conferida (`folha_contacto_final.png`): carta inteira na abertura, relógio 14:12, putômetro 70 %, legendas fora dos botões.
- Checklist: factos com fonte e data no ecrã; rumor marcado como rumor; «check-in» nunca chamado de banimento.

## Ficheiros finais
- Vídeo: `/mnt/project-files/manaburn/ep25/ManaBurn_Ep25_PagaUm_916.mp4` (não versionado).
- Capa: `manaburn/episodios/ep25_paga_um/MB_EP25_CAPA.png` (+ `_grelha`), cópia em `/mnt/project-files/manaburn/ep25/`.
- Pacote: `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md`, `faixas_elevenlabs.txt`.

## Handoff
- 04/12/2026 ~01h UTC. Feito: pesquisa, roteiro, telas, capa, vozes, render final, QC, registo, radar W49 (linha 5), DECISOES. Falta: o fundador publicar, fixar o comentário e escrever a aprovação final; depois `python3 comum/ferramentas/eventos.py concluir MB-EP25 --qc manaburn/episodios/ep25_paga_um/qc.json`. Seguimento possível a 14/12 com o resultado do check-in.

## Depende do fundador
- Publicar, fixar o comentário e escrever «Aprovação final: <nome> · <data>».
- Aprovação final: (por escrever)
