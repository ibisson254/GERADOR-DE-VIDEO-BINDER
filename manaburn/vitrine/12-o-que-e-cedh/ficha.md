# Ficha · Mana & Burn · Vitrine #12 · «Magic sem mistério: afinal, o que é cEDH?» (MB-VIT12)

## Identificação
- ID editorial: MB-VIT12 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: EM ANÁLISE. Prévia sem voz pronta; **voz e pauta por autorizar**.
- Pedido do fundador: 01/01/2027 13:48 UTC, «MISSÃO MASTER» do MB-VIT12.
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre um conceito. Complexidade: baixa. Molde: pergunta, origem do nome, características, ressalva.

## Originalidade
- `memoria.py pauta` com «cEDH» → **BLOQUEADA** pelos MC-EP09 e MC-EP11 (TUBO: resultados de torneios cEDH em Portugal), pelo MB-EP09 (palavra em comum) e pelo MB-VIT11 (o capítulo anterior, pedido junto). Nenhum explica o conceito do zero. A decidir pelo fundador.
- `memoria.py pauta` com cada uma das seis cartas → **LIVRE**.
- Relações: segundo capítulo; o primeiro é o MB-VIT11 (Brackets).

## Editorial
- Objetivo: saber o que é cEDH, de onde vem o nome e como se liga ao Bracket 5.
- Tese: Unlimited é uma categoria ampla; cEDH é uma forma competitiva de jogar Commander.
- Ângulos para a imagem: (a) mesa de torneio com números; (b) uma carta real por ideia, com a pergunta na etiqueta. **Vencedor: b**, porque não inventa resultados e o tema é o conceito.

## Gancho visual (7 campos)
1. Quadro 0: verso oficial de uma carta de Magic, «O QUE É cEDH?».
2. Objeto: o verso com que a MB-VIT11 anuncia este episódio.
3. Ação no primeiro segundo: a carta vira aos 0,45 s e mostra a Najeela.
4. Som: sopro da viragem e pancada grave quando a carta assenta.
5. Até 3 s: a resposta, «cEDH é Commander competitivo».
6. Promessa: entender a sigla e onde o cEDH entra nos Brackets.
7. Pagamento: a sigla aos 7 s; o Bracket 5 aos 27 s; a ressalva no fim.

## Roteiro (narrador único: Ibisson) e plano visual (tempos da prévia)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 2,6 s | cEDH é Commander competitivo. | verso vira para a Najeela; «MESMAS REGRAS DO COMMANDER» |
| F2 | 2,9 a 7,6 s | O EDH vem de Elder Dragon Highlander; o C é de competitive. | Nicol Bolas, «Elder Dragon» marcado na linha de tipo; «C = COMPETITIVE» |
| F3 | 8,0 a 13,7 s | Quer entender onde ele se encaixa nos cinco Brackets? Assista ao episódio anterior! | cinco casas numeradas, carimbo «ONDE ELE ENTRA?»; «BRACKETS: EPISÓDIO ANTERIOR» |
| F4 | 14,0 a 24,9 s | Aqui, os decks são construídos para competir no mais alto nível: estratégias eficientes, combos, interação e decisões precisas. | «FEITO PARA COMPETIR»; «NÃO É QUANTO CUSTA. É COMO JOGA.»; Mox Diamond, Thassa’s Oracle, Swan Song e Vampiric Tutor, com o texto marcado |
| F5 | 25,3 a 28,3 s | Ele se encaixa no Bracket 5, Unlimited. | a casa 5 acende e abre: UNLIMITED |
| F6 | 28,7 a 32,6 s | Mas atenção: nem todo deck desse Bracket é cEDH! | Nicol Bolas, «cEDH? NEM SEMPRE»; a Najeela encolhe para 0,66; «UNLIMITED: CATEGORIA AMPLA · cEDH: FORMA COMPETITIVA DE JOGAR»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma na fala. Só o ecrã acrescenta as ressalvas pedidas (mesmas regras, não é o preço, combos não obrigatórios). Na voz, as siglas e o «5» vão por extenso (`audio/texto_voz.txt`).
- Chamada para o episódio anterior: 8,0 a 13,7 s de 34,3 s (23 a 40 %), na posição que ela tem no roteiro.
- A conclusão do pedido fica escrita no fim; dita, passaria dos 35 s.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT11, com as mesmas medidas (carta 860 px, 80 % da largura, para a etiqueta não a tapar). Novo só a escada dos cinco Brackets (`escada`). Nada partilhado mudou.
- **Plano de voz:** VOZ IBISSON `oS20b1i76568OLHHI5St`, `eleven_v4`, uma tomada. 419 caracteres; estimativa do ElevenLabs 419 créditos (os últimos vídeos gastaram cerca de metade dos caracteres). Sem efeitos nem mudança de velocidade. O `plano.py` corta pelas marcas de palavra e junta as siglas soletradas numa só palavra da legenda (testado com marcas simuladas).
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s.
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (prévia sem voz, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 34,27 s (estimada) | sim, a confirmar com a voz |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,0 | sim |
| Maior intervalo entre cortes | ≤ 6 s | 6,2 s (7,87 a 14,07), com escada, carimbo e troca de etiqueta pelo meio | a olho, sim |
| Relação Bracket 5 / cEDH | fonte oficial | igual | sim |
| Render determinista | igual com sementes diferentes | igual em 4 quadros | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | — | por medir com a voz |

## Por fazer
- Fundador: liberar a pauta e autorizar a voz. Depois: gerar, montar, repetir o QC, encerrar.
- Ouvir «cê é dê agá», «competitive», «Elder Dragon Highlander», «Brackets» e «Unlimited».
- Reler a página da Wizards no dia da publicação. Publicar depois do MB-VIT11.

## Ficheiros (não versionados)
- `/mnt/project-files/manaburn/vitrine/12-o-que-e-cedh/`: `PREVIA_sem_voz_MB-VIT12.mp4`, capa, textos e `dados_de_render/`.
