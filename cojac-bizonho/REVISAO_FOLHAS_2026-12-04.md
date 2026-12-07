# Contra & Ficha (proposta) · revisão das primeiras folhas do Gemini (04/12/2026)

> **Atualização 06/12/2026:** a esfinge destas folhas é agora o **Cojac** e o ponto de partida dele (`IDENTIDADE_VISUAL.md` §0). O coelho destas folhas **deixa de ser personagem**: o Bizonho é um menino com capuz de coelho (decisão do fundador de 06/12). As correções da esfinge abaixo continuam válidas; as do coelho ficam só como registo.

O fundador gerou no Gemini, a 04/12/2026, quatro folhas: mestra e 12 expressões da esfinge, e mestra e 12 expressões do coelho. Pediu-as **em estilo nanquim**. As folhas são **referência de forma, não master aprovada**. As imagens não entram no Git antes da aprovação (ficam em `/mnt/project-files/quadrinhos/folhas/`).

## 1. O que fica (funciona)

- **Esfinge:** o rosto humano simples, as pálpebras semicerradas e as sobrancelhas soltas fazem exatamente o tédio inteligente pedido. A pose deitada e a sentada leem-se bem. O toucado de faixas largas é a marca da silhueta. Proposta: aceitar o padrão gerado e trocar a regra das 3 riscas, que o Gemini não cumpriu e que não faz falta.
- **Coelho:** as orelhas compridas, o lenço, a cauda de algodão e a vista de costas funcionam. O entalhe está na orelha certa na mestra (do lado direito do leitor nas vistas de frente e de três quartos, do lado esquerdo na vista de costas). As 12 expressões leem-se.
- As duas silhuetas não se confundem: um trapézio com abas e uma pera com antenas.

## 2. O que corrigir

### Esfinge · mestra
1. As **asas** só aparecem no perfil. Somem nas vistas de frente, de três quartos e sentada.
2. A **cauda** só aparece no perfil.
3. A barbicha tem um padrão em ziguezague. Deve ser lisa.

### Esfinge · expressões
1. **O corpo muda de figura para figura.** As expressões 1–4, 8 e 12 estão sobre o corpo de leão deitado. As 5, 6, 7, 9, 10 e 11 têm tronco e braços humanos (braços cruzados, mãos nas bochechas). Regra: corpo de leão sempre, e os gestos fazem-se com as patas da frente.
2. **As asas aparecem e somem:** só estão nas 7, 8, 9 e 12. **A cauda também:** só nas 5, 7, 8 e 11.
3. Na 3, a sobrancelha levantada não se nota. Na 12, os olhos deviam estar fechados.

### Coelho · mestra
1. **Os olhos da neutra estão sonolentos**, semicerrados como os da esfinge. Isso apaga o contraste da dupla: os olhos semicerrados são do Contra. O Ficha tem olhar calmo e atento, com a pálpebra a cobrir 20 %.
2. **As pernas estão compridas e finas.** A bíblia pede uma pera compacta com pernas curtas.

### Coelho · expressões
1. **O entalhe da orelha não se mantém.** Aparece em parte das figuras e some noutras, sobretudo quando as orelhas estão caídas ou dobradas. Tem de estar sempre na orelha esquerda dele, em todas as figuras.
2. **O lenço muda de cor**, de dourado para caqui.
3. A 4 (desaprovação educada) tem as orelhas caídas e confunde-se com a 10 (deceção). Pede orelhas deitadas para trás.
4. A 9 (satisfação por ter razão) é uma gargalhada aberta. Pede um sorriso pequeno e fechado.

### As quatro folhas
O traço é **digital e limpo**, com a mesma grossura em todo o lado, e as cores são cheias. Não é nanquim. Os prompts novos (R1–R4 em `PROMPTS_GEMINI.md`) pedem pincel com engrossar e afinar, falhas de pincel seco, versão-base a preto e branco, e cor só como mancha plana desbotada.

## 3. Versão em nanquim feita sem créditos (tratamento local)

Fiz um tratamento local das quatro folhas com Python/OpenCV, sem nenhum serviço pago. O script aplica:
- contorno exterior com o dobro da grossura das linhas interiores;
- grossura das linhas a variar ao longo do traço;
- traço ligeiramente torto e pequenas falhas de pincel seco;
- papel creme com grão;
- duas versões: **P&B** (as faixas azul-escuras viram negro chapado) e **cor plana discreta** (paleta da bíblia, 25 % menos saturada, ligeiramente fora de registo).

O tratamento serve para ver o estilo, mas **só muda a superfície. Não corrige a anatomia**: as asas e a cauda que somem, o tronco humano, os olhos do coelho e o entalhe continuam como estavam. A versão definitiva tem de ser redesenhada pelo Gemini com R1–R4, ou à mão por um ilustrador.

Ficheiros, todos em `/mnt/project-files/quadrinhos/folhas/`: `esfinge_mestra_nanquim_pb.png`, `esfinge_mestra_nanquim_cor.png`, `esfinge_expressoes_nanquim_pb.png`, `esfinge_expressoes_nanquim_cor.png`, `coelho_mestra_nanquim_pb.png`, `coelho_mestra_nanquim_cor.png`, `coelho_expressoes_nanquim_pb.png` e `coelho_expressoes_nanquim_cor.png`. O script está em `nanquim.py`, na mesma pasta.

## 4. Pendente do fundador

1. Aceitar o toucado de faixas largas (no lugar da regra das 3 riscas).
2. Escolher a direção de cor: P&B puro ou nanquim com cor plana discreta.
3. Gerar R1 e R3 no Gemini e escolher as mestras. Depois R2 e R4.
