# MB-VIT02 · «Vitrine #02 · Baniram o elfo» (Mana & Burn · Vitrine)

- **ID:** MB-VIT02 · **Estado:** PUBLICADO pela regra de 28/11 (vozes autorizadas pelo fundador a 17/12/2026 09:36: «Coloque a voz»). Falta publicar e escrever a aprovação final.
- **Pedido:** fundador, 17/12/2026 09:19 (Lisboa): «Faça um episódio inspirado nesse vídeo», com gravação de ecrã de um Reel de @mtg_paradise (40 s, só cartas + voz, texto «ESSE COMBO VAI TE GANHAR O JOGO DA VIRADA 3»: Hawkeye's Bow + Silver Myr + Freed from the Real).
- **Frente:** Mana & Burn · Vitrine. Porquê: combo curioso (território da série) e referência feita só de cartas com voz off, que é este formato.
- **Classe / estratégia:** combo (padrão recorrente de 26/11) · verificação rápida com fonte primária.
- **Originalidade:** `memoria.py pauta` 17/12/2026, Hawkeye's Bow, Silver Myr e Freed from the Real: LIVRE. Relações: MB-EP18 (Broodscale), MB-EP20 (Monólito), MB-EP22 (Twin). Da referência aproveita-se o tema; imagens, texto, estrutura e áudio são nossos.

## Ângulos comparados
| Ângulo | Gancho | Originalidade | Compreensão | Visual | Adequação |
|---|---|---|---|---|---|
| A. Explicar o combo de três cartas (como a referência) | 4 | 2 | 5 | 4 | 3 |
| **B. Baniram o elfo, o arco ficou e o infinito continua, um turno mais tarde** | 5 | 5 | 4 | 5 | 5 |

Vence B: tem conflito (banimento), prova (loop à vista), correção do Mana (turno 4) e uma pergunta que a própria Wizards deixou em aberto.

## Tese
O Pauper tirou o elfo três dias depois de o arco sair; com três cartas legais o dano infinito continua, mas sem aceleração só no turno 4.

## Gancho (7 campos)
1. Quadro 0: Hawkeye's Bow inteira, aura vermelha. 2. Objeto: o arco; o elfo entra quando é dito. 3. Ação: impacto de escala e corte para o elfo aos ~0,8 s. 4. Som: boom. 5. Até 3 s: «BANIRAM O ELFO. O ARCO AINDA É INFINITO?!». 6. Promessa: ver o infinito sem o elfo. 7. Pagamento: vida 20 → 0 (~24–30 s).

## Roteiro definitivo (Burn = Talis, Mana = Erik) · fonte: `render/plano.py`
| # | Voz | Carta | Fala |
|---|---|---|---|
| 1 | Burn | Arco (insert: Seeker) | Baniram o *elfo*. E esse arco ainda faz dano *infinito*?! |
| 2 | Mana | Arco (zoom no texto) | Lê a carta. A criatura virou, um de dano em *cada* oponente. |
| 3 | Burn | Seeker (zoom) | E o elfo desvirava *sozinho*! |
| 4 | Mana | Seeker + carimbo | Por isso o Pauper baniu ele *três dias* depois do arco sair. |
| 5 | Burn | Silver Myr | Aí entra esse *robô*? |
| 6 | Mana | Silver Myr (zoom) | Silver Myr. Vira e dá uma mana *azul*. |
| 7 | Mana | Freed (zoom) | Freed from the Real. Uma azul, e ele *desvira*. |
| 8 | Burn | Myr a virar, vida 20 → 0 | Vira, dano. Desvira. Vira, dano. Desvira. Isso não *acaba*! |
| 9 | Mana | Myr sem cor | Acaba se matarem o Myr em *resposta*. |
| 10 | Burn | Freed + conta | E fecha no turno *três*? |
| 11 | Mana | Freed + conta | No três são quatro manas. O combo pede *cinco*. Sem acelerar, é turno *quatro*. |
| 12 | Mana | Arco → Seeker | Em junho a Wizards avisou: se o arco aprontar, pode *trocar* o banimento. |
| 13 | Mana | Arco + A/B | A: fica o *arco*. B: volta o *elfo*. |
| 14 | Burn | Arco + logo | Coitado do *elfo*... |

Loop: «Coitado do elfo...» → «Baniram o elfo.»

## Fontes e evidências*
| Afirmação | Tipo | Fonte | Data |
|---|---|---|---|
| Texto das quatro cartas; Arco, Myr e Freed legais no Pauper; Seeker banido | facto | Scryfall (API) | 17/12/2026 |
| Seeker banido no Pauper a 29/06/2026 por causa do combo com o Arco | facto | https://magic.wizards.com/en/news/announcements/explanation-of-pauper-seeker-of-skybreak-ban-for-june-29-2026 | 29/06/2026 |
| O Arco saiu a 26/06/2026 (três dias antes) | facto | Scryfall, MSH 132 | 26/06/2026 |
| Se o Arco continuar problemático, a Wizards pode trocar os dois banimentos | facto (declaração de junho) | mesma página da Wizards | 29/06/2026 |
| Sem aceleração o loop arranca no turno 4; com uma mana extra, no 3 | cálculo | `render/prova_turno.py` (busca exaustiva; um terreno por turno, as três peças na mão, terrenos que dão a cor certa) | 17/12/2026 |

**Limitações:** o áudio da referência não foi transcrito (sem ferramenta gratuita na sessão); o «turno 3» vem do texto no ecrã, e a fala original pode mencionar aceleração. Por isso o episódio não cita nem corrige o criador. Commander Spellbook não abriu na sessão. Escuta por regiões não refeita (tema dado pelo fundador).

## Cartas e auras
Arco = vermelho, Seeker = verde, Freed = azul (tipos novos em `kit/vitrine/aura_carta.py`; os três antigos não mudaram), Myr = incolor. Impressões em `cards/FONTES.md`.

## Desvios ao formato (para o fundador confirmar)
- No loop a carta desce a 65 % e vira 90°, para nunca sair do quadro; a conta das manas e o contador «EXEMPLO» ficam por baixo da carta.
- Zoom a 1,28 (não 1,5), para o texto citado caber inteiro na largura.

## Produção e controlo de qualidade (versão final com voz)
- 1080×1920, 30 fps, 50,27 s, −14,0 LUFS, −1,4 dBTP; trilha 20,5 dB abaixo da voz na fala; `qc_video.py --frente manaburn --sem-fecho`: sem problemas (`qc.json`; a prévia está em `qc_previa.json`).
- Vozes: ElevenLabs eleven_v4, flow «Mana & Burn — MB-VIT02 (Baniram o elfo)» (`YI0rWPWoo1I6Ci8YfNoJ`), uma tomada cada. Burn: Talis (`E9a8LlXPNWtyvvSoZzrb`), 168,5 créditos, 18,7 s. Mana: Erik (`nfiLpQ54jEQninp3nNqL`), 293,5 créditos, 34,1 s. **Total 462** (estimativa dada: 400–450).
- Grafia fonética só na voz: Páuper, Sílver Mír, Frid from dê Ríal, Uízards, Á, Bê.
- Corte: as marcas do ElevenLabs vinham até 0,18 s atrasadas no ataque da fala; `plano.py` recua até ao silêncio e nivela cada fala (a última estava ~15 dB abaixo).
- Legenda sincronizada pelas marcas de palavra. Pronúncia **não ouvida** nesta sessão (sem audição nem transcrição).
- Pronúncias a ouvir: Silver Myr («mír»), Freed from the Real, Pauper, Wizards.
- Easter egg: nenhum.

## Ficheiros finais
`ManaBurn_Vitrine02_Baniram_o_Elfo.mp4` (50,27 s) e `ManaBurn_Vitrine02_capa.png`: entregues ao fundador na conversa de 17/12/2026. Não versionados.

## Próximo passo
Fundador ouve as pronúncias, publica, fixa o comentário e escreve a aprovação final nesta ficha.
