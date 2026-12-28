# Ficha · Lambe-lambe · 5 cores de Magic × 5 personagens de anime

## Identificação
- **ID editorial:** por atribuir (o fundador pediu para validar primeiro o registo). Proposta: `LL-ANI01`.
- **Estado proposto:** EM PRODUÇÃO, à espera de aprovação. Nada publicado nem agendado.
- **Pedido:** prompt mestre do fundador, 28/12/2026, 16:49 UTC.
- **Classe:** arte e cultura · **Complexidade:** média

## Originalidade
- `memoria.py pauta`: **BLOQUEADA** por MB-EP37 e MB-EP39, com aviso para MB-EP38 (tema das cinco cores).
- Libertada pela ordem expressa do fundador, só para o ângulo «personagens de anime × cores». Texto da exceção em `ALTERACOES_DOCUMENTAIS.md`.
- Diferença: MB-EP37, MB-EP39 e MB-VIT04 falam da cor da pessoa, com cartas; este fala de personagens de anime. Não usa personagens, vozes, música nem identidade do Mana & Burn.

## Briefing
- **Objetivo:** comentários e marcações. **Público:** quem joga Magic e vê anime.
- **Tese:** cada cor de Magic tem uma personalidade, e estes cinco personagens explicam-na mais depressa do que uma definição.
- **Porque o Lambe-lambe:** é a frente para peças fora de série, e o papel colado combina com recortes.
- **Ângulos comparados:** (A) definição da cor e depois o personagem, claro mas repetitivo; (B) o personagem age e a cor explica-o, com estrutura diferente em cada um. Ficou o B.

## Gancho visual
1. **Quadro 0:** Chandra japonesa em tela cheia, com arte de anime e o símbolo vermelho.
2. **Objeto real:** carta de War of the Spark em japonês.
3. **Primeiro segundo:** as cartas batem no muro, uma por cor.
4. **Som:** papel colado e pulso de percussão.
5. **Até 3 s:** aparecem Naruto e Senku.
6. **Promessa:** «o último ganha de todos eles», 6,3 a 8,2 s.
7. **Pagamento:** Goku aos 42,8 s; «Ganhou!» aos 49 s.

| Rubrica (1–5) | Prevista | Medida no final (autoavaliação) |
|---|---|---|
| Relevância visual | 5 | 5 |
| Impacto inicial | 4 | 4 |
| Clareza | 5 | 5 |
| Curiosidade | 5 | 4 |
| Pagamento | 5 | 5 |
| Identidade | 4 | 4 |

## Lacunas da bíblia do Lambe-lambe
- **Voz:** a frente não tem voz definida (`vozes: {}`). A locução é uma exceção pontual, porque o pedido traz uma primeira fala obrigatória.
- **Trilha:** a frente não tem trilha (`trilha: []`). Usou-se percussão sintetizada própria. Não cria padrão.
- **Personagens de terceiros:** não há regra. A v1 usava desenho próprio; a v2 usa arte oficial por pedido do fundador (28/12/2026, 18:27: «Use fotos oficiais dos personagens»), com créditos e aviso de conteúdo de fã. A decisão de publicar é do fundador.

## Produção
- **Roteiro e storyboard:** `roteiro.md` · **Fontes:** `fontes.md` · **QC:** `QC.md`
- **Créditos externos gastos:** zero.
- **Refazer:** `sh comum/ferramentas/preparar_ambiente.sh`; descarregar as cartas de `cartas.json` para `cartas/`; pôr as imagens de `fontes.md` e o modelo `m/isnet-anime.onnx` numa pasta, com os nomes usados em `figuras.py`, e correr lá `python3 figuras.py figuras`; `python3 voz.py <modelo kokoro> voz`; `python3 reel.py voz figuras cartas saida.mp4`; `python3 capa.py voz figuras cartas capa.jpg`. A conferência da voz (`ouvir.py`) pede `ASR_DIR`.

## Ficheiros finais
Fora do Git, na pasta do projeto `lambe-lambe/5-cores-anime/`: `Lambe_5_Cores_5_Personagens_de_Anime_v2.mp4`, `Lambe_5_Cores_5_Personagens_de_Anime_v2_capa.jpg` e `projeto_edicao_v2.zip` (código, voz, figuras e cartas).

## Limitações reais
1. **Direitos:** a v2 usa arte oficial sem licença. O risco é maior do que com os desenhos próprios da v1: o Instagram pode remover o Reel ou limitar o alcance por queixa dos titulares. Créditos e aviso de fã não evitam isso. A v1 fica disponível como alternativa.
2. **Voz sintética:** percebe-se bem na transcrição, mas tem menos emoção do que um narrador do ElevenLabs. Trocá-la exige autorização de créditos.
3. **Som não ouvido por uma pessoa:** ver as duas falas marcadas no `QC.md`.
4. **Duração:** 58,7 s é longo para a frente; é o custo de cinco personagens com fala própria.
5. **Cartas em japonês:** escolhidas pela arte; o nome em inglês está na etiqueta.

## Encerramento
Por fechar: ID, registo, histórico, STATUS e merge na `main` dependem da validação do fundador.
