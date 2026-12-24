# Ficha · Mana & Burn · EP44 · «A carta que manda comer a ficha» (MB-EP44 · Sofá)

## Identificação
- ID editorial: MB-EP44
- Formato: Mana & Burn · Sofá, sem exceções (14 falas, A/B, «Comenta aí.», fecho do scanner).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (vozes autorizadas); o post ainda não saiu.
- Pedido: pacote do fundador (23/12/2026 16:08 UTC), com roteiro, direção, capa e textos (SHOWRUNNER §4.3).
- Aprovação final: pendente.

## Classificação
- Classe: carta curiosa e leitura de regra. Estratégia: verificação rápida.
- Tese: existe uma carta de Magic que cria Comida e depois exige que você coma a própria ficha para jogar uma carta extra.
- Objetivo: partilhas, comentários e guardados.

## Originalidade
- `memoria.py pauta` (23/12/2026): LIVRE para Feldon's Candy Cane e para Feldon of the Third Path.

## Gancho visual (7 campos)
1. Quadro 0: Feldon's Candy Cane em tela cheia, «VINTE CARTAS. UMA COMIDA.»
2. Objeto: carta oficial, primeira habilidade destacada.
3. Ação: aos ~1,4 s vinte cartas saem juntas de um cemitério ilustrado; aparece uma ficha.
4. Som: pancada e pop da biblioteca (`sfx.py`).
5. Até 3 s: os dois números, escritos desde o quadro 0.
6. Promessa: por que a carta manda comer a ficha.
7. Pagamento: ~26,9–32,2 s, segunda habilidade, doce comido e carta exilada do topo.

Rubrica prevista: relevância 5, impacto 4, clareza 5, curiosidade 5, pagamento 5, identidade 4 (opinião interna).

## Roteiro (14 falas, sem alterações; `episode.json`)
| N.º | Quem | Ecrã | Conde |
|---|---|---|---|
| 1 | Burn | carta → vinte cartas → uma Comida → TV SAL | neutro |
| 2 | Mana | carta grande → texto de perto → ficha | neutro |
| 3 | Burn | rosto | indignado |
| 4 | Mana | carta → selo Acorn de perto → «FORMATO OFICIAL: NÃO», «COMMANDER: NÃO» | neutro |
| 5 | Burn | sofá | desconfiado |
| 6 | Mana | sofá; «JOGO OFICIAL: NÃO», «MESA CASUAL: SE TOPAREM» | desconfiado |
| 7 | Burn | TV: a ficha | neutro |
| 8 | Mana | 2.ª habilidade → ficha e doce, três dentadas → topo exilado → «PODE JOGAR NESTE TURNO» | neutro |
| 9 | Burn | rosto | admirado |
| 10 | Mana | a carta exilada (exemplo) grande | neutro |
| 11 | Burn | sofá | desconfiado |
| 12 | Mana | ficha, «NÃO DISPARA» → «by eating it» de perto | neutro |
| 13 | Burn | TV: A ou B | neutro |
| 14 | Mana | «Comenta aí.» | neutro |

### Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| 14 falas | iguais | factos confirmados |
| Capa «COMA A FICHA», foco COMA | «COMA» gigante por cima, «A FICHA» por baixo | o modelo põe a frase por cima do foco e lia-se «A FICHA COMA» (`capa_ep44.py`) |
| Legenda | + linha de crédito da carta | regra da série (`manaburn/PERFIL.md`, «Capa») |

## Fontes e evidências
`fontes.md` e `creditos_cartas.json`.

## Teste de desempenho
- Variável única: gancho com a contradição VINTE CARTAS → UMA COMIDA.
- Principal: respostas à pergunta do comentário fixado por alcance. Secundárias: partilhas, guardados e retenção.
- Leitura às 48 h e aos 7 dias, só contra publicações com duração, idade e impulso equivalentes.

| | 48 h orgânico | 48 h pago | 7 dias orgânico | 7 dias pago |
|---|---|---|---|---|
| Respostas / alcance | | | | |
| Partilhas / alcance | | | | |
| Guardados / alcance | | | | |
| Retenção | | | | |

## Produção
- Final: `processar_vozes.py` → `sons_bengala.py` → `render.py` → `juntar_fecho.py`. A prévia usou `previa_sem_voz.py` no primeiro passo.
- Imagens: `cartas_bengala.py`. Fontes em `cards/src/`: `cane`, `food`, `feldon` (PNG do Scryfall) e `doce.jpg` (= `foto_doce_cc-by.jpg`).
- Auras: `kit/vitrine/aura_quadros.py cards/aura 90 15 bengala@vermelho+branco=cards/cane.png:44 incolor=cards/food.png:11 vermelho=cards/feldon.png:35`.
- Instantes: `em(fala, 'palavra')` no `episode.js` e no `sons_bengala.py`. Os tempos reais estão em `DATA.m['fala:palavra']`; sem eles, usa a posição da palavra no texto.
- Música: `musica.mp3` da série. Easter egg: relógio «20:01» = vinte cartas, uma Comida.
- Sem putômetro (não há Salt para esta carta).

## Vozes (24/12/2026)
- Autorizadas pelo fundador a 24/12/2026, 00:10 (Lisboa), no cartão «Gerar as vozes», até 650 créditos. Gastos: 616 (Burn 266, Mana 350), uma geração cada, eleven_v4. Nova geração só com nova autorização.
- Corte: `processar_vozes.py` (silêncios medidos em `cortes_falas.json`, tempos por palavra em `palavras.json`), depois `sons_bengala.py`.
- Conferência: Whisper small local (grátis), 14 falas com o texto certo. A ouvir: «e só um docinho» (leu «de som docinho»), «comi a ficha» (leu «com minha ficha»), «comendo-a» (leu «comêndoa») e «Commander» (leu «comandor»). O tom não se confere por transcrição.

## Controlo de qualidade (versão final; `qc.json`)
- 1080×1920, 30 fps, 56,00 s (52,1 s + fecho), −14,1 LUFS, −2,1 dBTP, fecho presente. Sem problemas medidos.
- `bordas.py` OK (1142 quadros de TV); `check_quadro.py` OK. Folha de contacto a 1 quadro por segundo vista a olho.

## Ficheiros finais (não se versionam; pasta `/mnt/project-files/manaburn/ep44/`)
- Vídeo a publicar: `ManaBurn_Ep44_Coma_a_Ficha_916.mp4`
- Capa: `MB_EP44_CAPA.png` (também na pasta do episódio, com o recorte 3:4)
- Vozes de origem: `vozes/burn.mp3` e `vozes/mana.mp3`. A prévia sem voz fica só como histórico.

## Pendências
- Fundador: ouvir as quatro expressões acima, aprovar a versão exata e publicar.
- Leitura às 48 h e aos 7 dias.

## Handoff
- 24/12/2026 · Claude. Feito: vozes, imagem e sons nas palavras reais, vídeo final, QC. Falta: aprovação e publicação pelo fundador; leituras.
- 23/12/2026 · Claude. Feito: factos, montagem, prévia sem voz, capa e textos.
