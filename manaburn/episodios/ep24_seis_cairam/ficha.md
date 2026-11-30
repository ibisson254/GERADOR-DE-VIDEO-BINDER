# Ficha · Mana & Burn · EP24 · «Seis caíram. Dois escaparam.» (B&R de 30/11/2026)

## Identificação
- ID editorial: MB-EP24 (próximo livre no registo: o último é MB-EP23, 30/11/2026)
- Estado no registo: EM PRODUÇÃO (vozes à espera de autorização; a pauta está bloqueada pelo `memoria.py` e precisa da decisão do fundador, ver «Originalidade»)
- Pedido do fundador (30/11/2026, 19:07 UTC, thread «Produzir Mana & Burn Seis caíram»): missão audiovisual completa «MANA & BURN · SEIS CAÍRAM. DOIS ESCAPARAM.» sobre o anúncio de banidas e restritas de 30/11/2026 (Pioneer e Modern). Tese, título, gancho, estrutura em 5 atos, capa e pergunta do comentário fixado vêm da missão; a sessão fez a pesquisa, a verificação, o roteiro em 14 falas e a produção. Única pausa autorizada: créditos de voz.

## Classificação
- Frente: Mana & Burn · formato base 14 falas (bate-volta)
- Classe: notícia / anúncio da Wizards + reação da comunidade (`manaburn/PERFIL.md`: verificação rápida com data; Wizards + secundária atribuída)
- Fronteira com o Meta em Curto: o episódio conta o anúncio e a reação, não analisa listas nem decisões de jogo (território do TUBO). Números de metagame entram só como contexto, com fonte, período e amostra; nada de vencedores nem rankings pós-banimento (ainda não há torneios).
- Complexidade: média (6 cartas banidas, 1 liberada, 2 sob observação, 1 combo explicado)

## Originalidade
- `python3 comum/ferramentas/memoria.py pauta --objeto "Basking Broodscale; Malevolent Rumble; Kozilek's Command; Emrakul, the Promised End; Wildgrowth Walker; Badgermole Cub; Academic Dispute; Monstrous Rage; Amalia Benavides Aguirre" --tema "anúncio de banidos e restritos de 30/11/2026 (Pioneer e Modern): seis banidos, dois poupados, previsões da comunidade"` → **PAUTA BLOQUEADA** (30/11/2026): mesmo objeto que **MB-EP18** (Basking Broodscale, combo com Rosie Cotton no Commander) e **ESP-2026-01** (Emrakul, the Promised End no especial de Halloween).
- Comparação manual: o MB-EP18 ensinou um combo de Commander (Broodscale + Rosie Cotton + Corpse Knight); aqui o Broodscale aparece como **carta banida no Modern** com outro parceiro (Blade of the Bloodchief), numa notícia de 30/11. O ESP-2026-01 usou a Emrakul como peça do tribunal Innistrad × Duskmourn; aqui ela é **carta poupada** num anúncio. Tema, tese, gancho e ângulo diferentes; nenhum episódio anterior tratou um anúncio de banidas como notícia.
- Proposta: liberar pela missão do fundador (tema, cartas e tese dadas por ele). **Decisão a registar em `nucleo/DECISOES.md`** quando o fundador responder ao pedido de vozes (é a mesma mensagem).
- Continuidade: a fala 9 do Burn («pegaram o lagarto!») é um aceno ao MB-EP18; não conta como easter egg.

## Pesquisa (30/11/2026)

### Fonte oficial
- Anúncio: https://magic.wizards.com/en/news/announcements/banned-and-restricted-november-30-2026 (30/11/2026). **Limitação:** a página da Wizards não abriu nesta sessão (proxy da cloud recusou o host; o leitor web devolveu erro do site; o computador do fundador não estava ligado). O conteúdo foi conferido em **cinco leituras independentes do anúncio publicadas no mesmo dia**, que concordam em todas as mudanças: Star City Games (John Hall), MTG Insider (Brian McCormick), Gamertag Mythras, Draftsim (Eli Weinberg), MTG Rocks (Allie Atkin); a lista seca também no MTGGoldfish. Citações da Wizards só entram no vídeo em paráfrase em português.
- Mudanças confirmadas (todas as fontes):
  - **Pioneer:** Wildgrowth Walker banido; Badgermole Cub banido; Academic Dispute banido; Monstrous Rage banido; **Amalia Benavides Aguirre liberada**.
  - **Modern:** Basking Broodscale banido; Malevolent Rumble banido.
  - Outros formatos (não entram no vídeo): Timeless, Vampiric Tutor restrito; Competitive Brawl, Minsc & Boo banido como comandante; Alchemy, Summitfest Closing Ceremony reequilibrada; Standard, Legacy, Vintage e Pauper sem mudanças.
- Data: todas as mudanças com data de 30/11/2026 (MTG Insider; Gamertag). Próximo anúncio: início de 2027 (SCG; MTG Insider).

### Razões da Wizards (paráfrase das leituras do anúncio)
| Carta | Formato | O que a Wizards disse | Fontes |
|---|---|---|---|
| Wildgrowth Walker ↔ Amalia | Pioneer | Inverte a peça banida do antigo combo: o Walker quase não tinha jogo no Pioneer desde a separação; a Amalia já tem ferramentas de ganho de vida para existir sozinha, de forma mais justa | SCG; MTG Insider; Gamertag |
| Badgermole Cub | Pioneer | Gera vantagem de mana grande no turno seguinte a entrar; a Wizards quer espaço para decks mais lentos; já estava banido no Standard (agosto) | MTG Insider; SCG; Gamertag |
| Academic Dispute | Pioneer | Valor e flexibilidade demais para as conchas Izzet (Learn/Lessons: respostas guardadas no sideboard); taxas de vitória a subir para o problemático | SCG; MTG Insider; Gamertag; MTG Rocks |
| Monstrous Rage | Pioneer | Banida pelo padrão de jogo; tirar velocidade ao formato; usada no Izzet Prowess e no Mono-Red | SCG; MTG Insider; Gamertag |
| (Pioneer em geral) | Pioneer | Foco competitivo renovado em 2027 (Regionais, eventos Spotlight); a Wizards admite agir com mais firmeza | MTG Insider; SCG; Gamertag |
| Basking Broodscale | Modern | Pressão consistente em todas as fases do jogo; o combo com a Blade of the Bloodchief monta-se com muito pouca mana | SCG; MTG Insider; Gamertag |
| Malevolent Rumble | Modern | «Taxa absoluta» acima do aceitável no Modern; deixá-la levaria a mais banimentos; a Wizards reconhece que ajuda decks de nível mais baixo (Hardened Scales, Song of Creation) | SCG; MTG Insider; Gamertag |
| Kozilek's Command, Emrakul | Modern | **Continuam legais, sob observação**; a Wizards espera que o Eldrazi volte ao midrange e ao big mana, o que reduz a flexibilidade do Command e a inevitabilidade da Emrakul | SCG; MTG Insider; Gamertag |
| Anthropological Mission | Modern | No radar depois do Mundial; a Wizards age depressa se a combinação com Mishra's Bauble, Mox Opal e Tormod's Crypt se mostrar regular e resiliente | SCG; MTG Insider; Gamertag |

Correções face à missão (assinaladas ao fundador):
1. **«Seis» só vale para Pioneer + Modern.** O anúncio tem sete banimentos ao todo (o sétimo é o Minsc & Boo no Competitive Brawl, no Arena) e uma restrição (Vampiric Tutor no Timeless). O vídeo diz «seis» com a TV a mostrar «Pioneer 4 · Modern 2»; a legenda diz «no Pioneer e no Modern».
2. **Malevolent Rumble e «consistência do Eldrazi»:** nenhuma leitura do anúncio diz isso. A razão dada é a taxa da carta (demais por duas manas) e o risco de mais banimentos; a Wizards cita decks como Hardened Scales. Uma previsão (MTG Rocks, 27/11) chama-lhe ferramenta importante do combo Broodscale. O roteiro diz só «foi junto».
3. **Monstrous Rage e «capacidade de bloquear»:** quem força bloqueios é a Academic Dispute («Target creature blocks this turn if able»), não a Rage (+2/+0 e Papel de Monstro com atropelar). O roteiro não atribui bloqueio à Rage.
4. **Thread do Reddit** (r/ModernMagic, «November 30th B&R Hype Thread»): o Reddit está bloqueado nesta sessão; a thread não foi lida. As previsões citadas vêm de fontes lidas e datadas antes do anúncio (abaixo).
5. Os números de metagame do próprio anúncio não apareceram em nenhuma leitura: o vídeo usa só o metagame de outubro publicado pela Quiet Speculation.

### Auditoria das previsões (só fontes anteriores ao anúncio)
| Carta | Previsão | Resultado | Fonte (data) |
|---|---|---|---|
| Basking Broodscale | alvo de ação (a peça do combo dominante) | **Banida** | MTG Rocks, Riley Hicks (09/10/2026: o Broodscale é o «outlier»; 27/11/2026: meses de domínio); MTG Rocks pós-anúncio diz que tinha apontado o Broodscale |
| Emrakul, the Promised End | **banimento mais provável** (para travar o combo sem matar o Eldrazi) | Não aconteceu: legal, sob observação | MTG Rocks, 09/10/2026 e 27/11/2026 |
| Kozilek's Command | «a carta que a maioria dos jogadores» quer fora do Modern | Não aconteceu: legal, sob observação | MTG Rocks, 27/11/2026 (atribui a opinião à maioria, sem amostra); Andrea Mengucci (Itália) no X, 01/10/2026: primeiro pensou no Command, depois duvidou por ser a promo do RC (texto do resultado de pesquisa; o post não abriu) |
| Malevolent Rumble | o que **devia** ser banido (opinião do autor) | **Banida** | MTG Rocks, 27/11/2026 |

- Não se generaliza: são poucas vozes (um site dos EUA, um profissional italiano). O vídeo diz «a galera apostou», com a fonte na tela.
- Leitura editorial (opinião do Mana): as previsões apontavam às cartas grandes e famosas (Emrakul, Command); a Wizards cortou as duas peças de **duas manas** ({1}{G}: Broodscale e Rumble) e poupou o arquétipo. Prever um banimento não é o mesmo que achar a peça que a Wizards considera responsável.

### Escuta em três regiões (SHOWRUNNER §2.4 2a)
Radar novo: `comum/radar/2026-W49.md` (criado por este episódio).
| Região | O que se discute | Fonte com data |
|---|---|---|
| EUA | Previsões: Emrakul como banimento provável, Command como pedido da maioria, Rumble como «devia» | MTG Rocks, 09/10 e 27/11/2026 |
| EUA | Broodscale Combo = deck n.º 1 do Modern em outubro: 17,74 % em papel (259 de 1.460) e 12,66 % no MTGO (226 de 1.785, ligas excluídas) | Quiet Speculation, David Ernenwein, 10/11/2026 |
| EUA | Reação ao anúncio: «choque» (MTG Rocks), «achávamos que seria tranquilo e erramos» (Draftsim) | 30/11/2026 |
| Europa | Andrea Mengucci (Itália): esperava o Command, depois duvidou | X, 01/10/2026 (só o texto do resultado de pesquisa) |
| Brasil | **Sem dado**: a LigaMagic (artigo «Jogadores analisam o possível banimento») bloqueia o acesso automático (Cloudflare) e a pesquisa em português não deu fontes datadas | limitação declarada |
Correlação: o mesmo dilema nos EUA e na Europa (o Command é forte demais, mas é a cara do Eldrazi); a Wizards resolveu o dilema como o MTG Rocks sugeria para a Rumble, não como previa para a Emrakul.

### O que ainda não se pode afirmar
- O impacto competitivo: o anúncio é de hoje; não há torneios depois dele. «Perderam ferramentas» é o máximo que o vídeo diz; nada de «morreu» nem de «vai dominar».
- Quem ocupa o espaço no Pioneer (Izzet Prowess, Mono-Red, verde) e no Modern (Eldrazi Tron, Colorless Eldrazi): só com listas e resultados das próximas semanas (tema para o TUBO, não para este episódio).

### Oracle (Scryfall, 30/11/2026)
- Basking Broodscale (MH3 145, {1}{G}, Eldrazi Lizard): «{1}{G}: Adapt 1» · «Whenever one or more +1/+1 counters are put on Basking Broodscale, you may create a 0/1 colorless Eldrazi Spawn creature token with "Sacrifice this creature: Add {C}."»
- Blade of the Bloodchief (LCC 300, {1}, Equip {1}): «Whenever a creature dies, put a +1/+1 counter on equipped creature. If equipped creature is a Vampire, put two +1/+1 counters on it instead.»
- O loop: com a Blade equipada no Broodscale, sacrificar um Spawn por {C} → o Spawn morre → marcador no Broodscale → novo Spawn → … («you may»: opcional, o jogador para quando quer). Resultado: mana incolor, mortes e marcadores à vontade.
- Malevolent Rumble (MH3 161, {1}{G}, feitiço): revela 4, uma permanente para a mão, resto no cemitério, cria um Spawn.
- Kozilek's Command (MH3 11, {X}{C}{C}, Kindred Instant — Eldrazi): escolhe dois de quatro modos (Spawns, vidência + compra, exilar criatura de valor ≤ X, exilar até X cartas de cemitérios).
- Emrakul, the Promised End (INR 5, {13}): custa {1} a menos por tipo de carta no cemitério; ao conjurar, controla o próximo turno de um oponente; voar, atropelar, proteção contra instantâneas.
- Wildgrowth Walker (XLN 216), Badgermole Cub (TLA 167), Academic Dispute (STX 91), Monstrous Rage (WOE 142), Amalia Benavides Aguirre (LCI 221): Oracle conferido; nota: o Scryfall ainda mostra as legalidades antigas a 30/11 (atualização do site pendente).

## Análise comparativa (método de 21/11)
- Referências: MB-EP13 «97 terrenos / turno 5» (25,2 mil plays, dado trazido pelo fundador a 28/11, não conferido nos Insights) e MB-EP11 Numot (7.138 visualizações, ≈57 % de anúncio; snapshot de 13/11). Nenhum episódio de notícia de banidas para comparar.
- Facto observado: os dois têm um número na 1.ª fala e uma surpresa demonstrável.
- **Hipótese (MB-EP24):** notícia no dia + número (6) + contraste «previsão × resultado» na 1.ª fala gera mais **comentários** do que os episódios de combo, porque a pergunta é de opinião sobre um assunto vivo. Medir respostas à pergunta fixada às 48 h e aos 7 dias contra MB-EP22 (também com pergunta de opinião sobre banimento), sem impulso.

## Ângulos comparados (§2.4, tema dado pelo fundador)
| Ângulo | Tese | Escolha |
|---|---|---|
| **A · «Seis caíram, dois escaparam»** (missão) | a comunidade apontou as cartas grandes; a Wizards cortou as peças de duas manas e poupou o arquétipo | **vencedor**: contraste claro, pergunta de opinião viva, cartas reais para cada fala |
| B · «O lagarto foi preso» | só o Modern: o combo Broodscale + Blade, do domínio de outubro ao banimento | reserva: perde o Pioneer e a Amalia, metade da notícia |

## Gancho visual (7 campos)
| # | Campo | MB-EP24 |
|---|---|---|
| 1 | Quadro 0 | Emrakul, the Promised End inteira em tela cheia, a linha «When you cast this spell, you gain control of target opponent…» destacada, selo «6 BANIDAS · ESTA ESCAPOU» no céu da arte |
| 2 | Objeto | a carta (PNG do Scryfall, INR 5) |
| 3 | Ação | escala 1,06 → 1 com tremor; voa para a TV SAL, que mostra o placar «6 CAÍRAM / 2 ESCAPARAM» com as 8 cartas |
| 4 | Som | pancada + pop; zap de canal na saída |
| 5 | Descoberta até 3 s | «SEIS cartas banidas! E as DUAS que a galera queria no cemitério… ESCAPARAM!» |
| 6 | Promessa | saber o que caiu, o que escapou e porquê |
| 7 | Pagamento | falas 11–12 (~37–45 s na prévia): as duas que escaparam, «sob observação», painel BANIDO × SOB OBSERVAÇÃO |

## Roteiro (v1, 30/11/2026)
| # | Quem | Fala (legenda) | Tela |
|---|---|---|---|
| 1 | Burn | SEIS cartas banidas! E as DUAS que a galera queria no cemitério… ESCAPARAM! | abertura (Emrakul) → TV: placar 6 × 2 |
| 2 | Mana | Pioneer primeiro: o Wildgrowth Walker foi banido… e a Amalia saiu da lista. | prova: Walker BANIDO × Amalia LIBERADA |
| 3 | Burn | Soltaram a Amalia?! Fecha a porta que o combo volta! | rosto |
| 4 | Mana | Lê o anúncio: a peça presa agora é o Walker. A Amalia volta sem o parceiro. | prova: «A AMALIA VOLTA SOZINHA» |
| 5 | Burn | E o resto? Bateram no vermelho e no verde! | rosto |
| 6 | Mana | Monstrous Rage e Academic Dispute: Prowess e Mono-Red perdem peças. Badgermole Cub: mana demais. | prova: as três cartas, uma a uma (flip) |
| 7 | Burn | Três decks no caixão numa tacada só, mano! | TV: «NO CAIXÃO?» |
| 8 | Mana | Caixão nada: perderam ferramentas. A Wizards quer o Pioneer mais lento para 2027. | prova: «PERDERAM PEÇAS, NÃO O DECK» |
| 9 | Burn | E no Modern? Fala que pegaram o lagarto! | TV: Broodscale, 17,7 % do papel em outubro |
| 10 | Mana | Pegaram. Broodscale com a Blade: Spawn morre, vira marcador, vira Spawn. E o Rumble foi junto. | prova: Broodscale (linha destacada) → loop em 3 passos → Rumble |
| 11 | Burn | E o Kozilek's Command? E a Emrakul?! A galera apostou nas duas! | TV: «A GALERA APOSTOU · NÃO CAÍRAM» |
| 12 | Mana | Ficaram, sob observação. A Wizards cortou as peças de duas manas e poupou o Eldrazi. | prova: BANIDO × SOB OBSERVAÇÃO → «ELDRAZI VIVO» |
| 13 | Burn | Acertou nas seis… ou devia ter levado o Kozilek's Command junto? | TV: A/B |
| 14 | Mana | Lê o anúncio inteiro. Depois comenta aí. | — |

Pergunta final: de **opinião** (A acertou nas seis / B faltou o Command), igual à primeira linha do comentário fixado. O «Lê o anúncio» é a variação do bordão «Lê a carta» para um episódio de notícia.

## Alterações à missão de origem (SHOWRUNNER §4.3)
| Missão | Final | Porquê |
|---|---|---|
| «A comunidade queria ver duas cartas no cemitério. A Wizards decidiu poupar as duas!» | «SEIS cartas banidas! E as DUAS que a galera queria no cemitério… ESCAPARAM!» | o número tem de vir na 1.ª fala (abertura de carta); voz do Burn; mesmo sentido |
| Ato 2: Rage e «capacidade de bloquear» | sem bloqueio na fala | quem força bloqueio é a Academic Dispute (Oracle) |
| Ato 3: Rumble e «consistência do Eldrazi» | «E o Rumble foi junto» | a razão oficial é a taxa da carta; consistência do Eldrazi não aparece nas fontes |
| Ato 5: «A Wizards acertou nas seis ou devia ter levado também o Kozilek's Command?» | «Acertou nas seis… ou devia ter levado o Kozilek's Command junto?» | só forma (tempo) |
| «Comenta aí.» | «Lê o anúncio inteiro. Depois comenta aí.» | a missão pede o humor do Mana antes do bordão; o «Comenta aí» continua na parada seca da música (`music.stop_len`) |
| «Seis banimentos» | «seis» com «Pioneer 4 · Modern 2» na TV e na legenda | o anúncio tem 7 banimentos contando o Competitive Brawl |

## Revisão narrativa (§4.2)
| Critério | MB-EP24 |
|---|---|
| Tese | «A Wizards baniu seis cartas no Pioneer e no Modern, mas poupou as duas que a comunidade apontava: cortou as peças de duas manas e deixou o Eldrazi vivo.» |
| Originalidade | bloqueada por objeto (MB-EP18, ESP-2026-01); ângulo novo; à espera da decisão do fundador |
| Clareza | Emrakul + «6 BANIDAS · ESTA ESCAPOU» no quadro 0; placar 6 × 2 na 1.ª tela da TV |
| Progressão | surpresa → Pioneer (troca Walker/Amalia) → engano do Burn (combo volta) → resto do Pioneer → engano (caixão) → Modern (lagarto, loop, Rumble) → as que escaparam → razão → pergunta |
| Evidência | carta real ou painel com o anúncio em cada fala de prova; fonte no rodapé de cada tela |
| Ritmo | prova com troca ≤ 3 s nas falas longas (6, 10, 12) |
| Recompensa | falas 11–12 |
| CTA | escanear as cartas e ver a coleção no app (ex.: saber se tem alguma das seis), diferente do MB-EP23 |

## Produção
- Kit Mana & Burn v3 (abertura de carta, plano de prova, quadro do Conde, TV acesa no quadro 0); cópia de trabalho fora do repositório.
- Telas: `telas_seis.py` (11 telas, CSS do MB-EP22). Medidor da TV: dado real (Broodscale 17,7 % do papel em outubro, Quiet Speculation), não putômetro (não há Salt Score para um anúncio).
- Trilha: `musica.mp3` em modo `music` (corpo até ao «comenta aí», parada de 2,75 s) para caber a fala 14 com o humor do Mana.
- Easter egg: relógio da TV SAL em «06:02» (seis caíram, duas escaparam).
- Vozes: autorizadas pelo fundador a 30/11/2026, 20:25 UTC (cartão «Autorizar vozes e pauta»; DECISOES). ElevenLabs eleven_v4, uma geração por faixa, flow `G99b8dxKE9k5L1f5lKMi`: Burn (Talis) 533 créditos, 25,92 s; Mana (Erik) 714 créditos, 44,88 s. **Total 1.247 créditos.** Texto exato em `faixas_elevenlabs.txt`.
- Cortes: o split automático juntava «Pegaram.» à fala 8; a faixa do Mana é cortada nos tempos conferidos por transcrição local (whisper-tiny), em `processar_vozes_cortes.py`.
- Montagem: segmentos de prova extra (Walker → Amalia, t08_ferramentas → t08_2027) para não haver plano parado > 3 s; fecho do scanner com `juntar_fecho.py` (alimiter 0,7, para o pico ficar abaixo de −1 dBTP).
- Estado no registo: PUBLICADO por `eventos.py vozes` (regra de 28/11: vozes autorizadas = publicado).

## Controlo de qualidade
- `qc_video.py --frente manaburn` sobre `ManaBurn_Ep24_SeisCairam_916.mp4`: 1080x1920, 30 fps, 55,00 s (51,13 s sem o fecho), −14,8 LUFS, pico −1,9 dBTP, sem silêncios, «Sem problemas mensuráveis» (`qc.json`). O preto de 50,83–51,17 s é a TV a desligar para o fecho (normal).
- `bordas.py` OK; `kit/v3/check_quadro.py` OK (Emrakul com destaque no quadro 0, abertura sai a ~2,4 s).
- Folha de contacto conferida a olho (`folha_contacto_final.png`): telas sem texto sobreposto nem cartas cortadas.
- Retenção (rubrica): gancho no quadro 0 (Emrakul + selo «6 BANIDAS · ESTA ESCAPOU»); troca de imagem ≤ 3 s; pagamento da promessa «duas escaparam» nas falas 11–12 (~36,5–44 s); pergunta (fala 13) antes do CTA. Sem P0/P1.

## Ficheiros finais
- Vídeo: `/mnt/project-files/manaburn/ep24/ManaBurn_Ep24_SeisCairam_916.mp4` (não versionado). Prévia sem voz e faixas `burn.mp3`/`mana.mp3` na mesma pasta.
- Capa: `MB_EP24_CAPA.png` (+ `_grelha`) nesta pasta e na pasta do projeto.
- Pacote: `legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md`. UTM: `utm_campaign=MB-EP24`.

## Encerramento
- [x] decisão do fundador sobre a pauta (DECISOES 30/11 20:25) · [x] vozes · [x] vídeo · [x] capa · [x] pacote · [x] QC · [x] registo · [x] histórico · [x] STATUS · [x] handoff
- Aprovação final: (por escrever pelo fundador, «Aprovação final: <nome> · <data>»; depois `python3 comum/ferramentas/eventos.py concluir MB-EP24 --qc manaburn/episodios/ep24_seis_cairam/qc.json`)

## Handoff
MB-EP24 feito a 30/11/2026 (19h07–21h UTC), 1.247 créditos de voz, 55,0 s com fecho. Factos de leituras secundárias do mesmo dia (página da Wizards bloqueada na cloud; ver `fontes.md`). Pendente do fundador: rever o vídeo, publicar com a legenda e fixar o comentário, escrever a aprovação final, métricas às 48 h e aos 7 dias.
