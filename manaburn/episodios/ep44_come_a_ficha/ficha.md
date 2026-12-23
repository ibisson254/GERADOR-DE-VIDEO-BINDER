# Ficha · Mana & Burn · EP44 · «A carta que manda comer a ficha» (MB-EP44 · Sofá)

## Identificação
- ID editorial: MB-EP44
- Formato: Mana & Burn · Sofá, sem exceções (14 falas, A/B, «Comenta aí.», fecho do scanner).
- Estado no registo: EM ANÁLISE. Prévia sem voz entregue; vozes por autorizar.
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
3. Ação: aos ~1,3 s vinte cartas saem juntas de um cemitério ilustrado; aparece uma ficha.
4. Som: pancada e pop da biblioteca (`sfx.py`).
5. Até 3 s: os dois números, escritos desde o quadro 0.
6. Promessa: por que a carta manda comer a ficha.
7. Pagamento: ~26,6–32,4 s, segunda habilidade, doce comido e carta exilada do topo.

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
- Prévia: `previa_sem_voz.py` → `sons_bengala.py` → `render.py` → `juntar_fecho.py`. Zero créditos.
- Imagens: `cartas_bengala.py`. Fontes em `cards/src/`: `cane`, `food`, `feldon` (PNG do Scryfall) e `doce.jpg` (= `foto_doce_cc-by.jpg`).
- Auras: `kit/vitrine/aura_quadros.py cards/aura 90 15 bengala@vermelho+branco=cards/cane.png:44 incolor=cards/food.png:11 vermelho=cards/feldon.png:35`.
- Instantes: `em(fala, 'palavra')` no `episode.js` e no `sons_bengala.py`. Com vozes, basta gravar os tempos reais em `DATA.m['fala:palavra']`; sem eles, usa a posição da palavra no texto.
- Música: `musica.mp3` da série. Easter egg: relógio «20:01» = vinte cartas, uma Comida.
- Sem putômetro (não há Salt para esta carta).

## Controlo de qualidade (prévia; `qc.json`)
- 1080×1920, 30 fps, 55,37 s (51,5 s + fecho), −14,3 LUFS, −1,9 dBTP, fecho presente. Sem problemas medidos.
- `bordas.py` OK (1104 quadros de TV); `check_quadro.py` OK. Folha de contacto a 1 quadro por segundo vista a olho.
- Maior intervalo sem corte, título novo ou animação: 2,8 s.
- Por confirmar com as vozes: duração (a prévia usa duração estimada, sem a aceleração de 1,12/1,15).

## Ficheiros (não se versionam; pasta `/mnt/project-files/manaburn/ep44/`)
- Vídeo (prévia sem voz): `MB_EP44_PREVIA_SEM_VOZ.mp4`
- Capa: `MB_EP44_CAPA.png` (também na pasta do episódio, com o recorte 3:4)

## Pendências
- Fundador: ver a prévia e autorizar as vozes (~616 créditos; `faixas_elevenlabs.txt`).
- Depois: vozes, tempos por palavra, render final, QC, aprovação da versão exata e publicação.

## Handoff
- 23/12/2026 · Claude. Feito: factos, montagem, prévia sem voz, capa e textos. Falta: autorização das vozes. O trabalho está na branch `manaburn/ep44-coma-a-ficha`, porque o encerramento só fecha com as vozes (AGENTS.md §3); entra na `main` com o vídeo final.
