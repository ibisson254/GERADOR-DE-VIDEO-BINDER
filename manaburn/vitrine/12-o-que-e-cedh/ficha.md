# Ficha · Mana & Burn · Vitrine #12 · «Magic sem mistério: afinal, o que é cEDH?» (MB-VIT12)

## Identificação
- ID editorial: MB-VIT12 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11/2026 (vozes autorizadas); **não saiu no Instagram**.
- Pedido do fundador: 01/01/2027 13:48 UTC, «MISSÃO MASTER» do MB-VIT12.
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre um conceito. Complexidade: baixa. Molde: pergunta, origem do nome, características, ressalva.

## Originalidade
- `memoria.py pauta` com «cEDH» → **BLOQUEADA** pelos MC-EP09 e MC-EP11 (TUBO: resultados de torneios cEDH em Portugal), pelo MB-EP09 (palavra em comum) e pelo MB-VIT11 (o capítulo anterior, pedido junto). Nenhum explica o conceito do zero. **Liberada pelo fundador** (`nucleo/DECISOES.md` 01/01/2027 14:09 UTC).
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
7. Pagamento: a sigla aos 7 s; o Bracket 5 aos 24 s; a ressalva no fim.

## Roteiro definitivo (narrador único: Ibisson) e plano visual (tempos do vídeo final)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 2,8 s | cEDH é Commander competitivo. | verso vira para a Najeela; «MESMAS REGRAS DO COMMANDER» |
| F2 | 3,2 a 7,6 s | O EDH vem de Elder Dragon Highlander; o C é de competitive. | Nicol Bolas, «Elder Dragon» marcado na linha de tipo; «C = COMPETITIVE» |
| F3 | 8,0 a 12,2 s | Quer entender onde ele se encaixa nos cinco Brackets? Assista ao episódio anterior! | cinco casas numeradas, carimbo «ONDE ELE ENTRA?»; «BRACKETS: EPISÓDIO ANTERIOR» |
| F4 | 12,6 a 22,6 s | Aqui, os decks são construídos para competir no mais alto nível: estratégias eficientes, combos, interação e decisões precisas. | «FEITO PARA COMPETIR»; «NÃO É QUANTO CUSTA. É COMO JOGA.»; Mox Diamond, Thassa’s Oracle, Swan Song e Vampiric Tutor, com o texto marcado |
| F5 | 23,1 a 25,8 s | Ele se encaixa no Bracket 5, Unlimited. | a casa 5 acende e abre: UNLIMITED |
| F6 | 26,1 a 29,8 s | Mas atenção: nem todo deck desse Bracket é cEDH! | Nicol Bolas, «cEDH? NEM SEMPRE»; a Najeela encolhe para 0,66; «UNLIMITED: CATEGORIA AMPLA · cEDH: FORMA COMPETITIVA DE JOGAR»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma na fala. Só o ecrã acrescenta as ressalvas pedidas (mesmas regras, não é o preço, combos não obrigatórios). Na voz, as siglas e o «5» vão por extenso (`audio/texto_voz.txt`).
- Chamada para o episódio anterior: 8,0 a 12,2 s de 31,5 s (25 a 39 %), na posição que ela tem no roteiro.
- A conclusão do pedido fica escrita no fim; dita, não fazia parte das falas do roteiro.

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT11, com as mesmas medidas (carta 860 px, 80 % da largura, para a etiqueta não a tapar). Novo só a escada dos cinco Brackets (`escada`). Nada partilhado mudou.
- **Voz:** ElevenLabs, clone «Ibisson» `oS20b1i76568OLHHI5St`, `eleven_v4`, 01/01/2027, uma tomada de 27,04 s, **419 créditos**, flow `roQHTVFGEc3cXJJ6u8fa` (não gerar de novo). Sem efeitos nem mudança de velocidade; só mudou a pausa entre falas. Marcas de palavra do ElevenLabs, com quatro acertos pelo silêncio real e pela transcrição («competitive», «Bracket», «combos», «interação»). O `plano.py` junta as siglas soletradas numa só palavra da legenda.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s, 22,5 dB abaixo da voz na fala.
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (ficheiro final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 31,50 s | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,5 | sim |
| Maior intervalo entre cortes | ≤ 6 s | 4,8 s (3,10 a 7,87) | sim |
| Relação Bracket 5 / cEDH | fonte oficial | igual | sim |
| Render determinista | igual com sementes diferentes | igual em 4 quadros | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | 22,5 dB | sim |
| Transcrição local da mistura | igual ao roteiro | todas as frases batem; «o C é de competitive» lido como «o CED competitive» | sim, falta ouvido humano |

## Por ouvir antes de publicar
- «cê é dê agá» (início e fim), «o cê é de competitive», «combos», «Elder Dragon Highlander», «Brackets» e «Unlimited». O áudio foi medido e transcrito, não ouvido por uma pessoa.
- Reler a página da Wizards no dia da publicação. Publicar depois do MB-VIT11.

## Fontes e evidências
`ficha_factos.md` e `fontes.md`.

## Ficheiros finais (não versionados)
- Vídeo: `ManaBurn_Vitrine12_O_Que_E_cEDH.mp4` · 31,50 s · `/mnt/project-files/manaburn/vitrine/12-o-que-e-cedh/` (voz e dados do render em `dados_de_render/`)
- Capa: `capa.jpg` · nesta pasta e na mesma pasta de entregas

## Pacote de publicação
- [x] `legenda.txt` · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg`

## Depois de publicar
- Data, hora e métricas: por preencher.
