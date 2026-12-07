# T2 · «Sete terrenos» · Contra & Ficha (PROPOSTA)

**Estado: protótipo de tirinha, não aprovado e sem ID editorial.** Pedido do fundador a 04/12/2026, 23:49 UTC: «Crie uma tirinha». Antes de publicar é preciso: aprovar a série e os nomes, dar um ID, correr `memoria.py pauta`, criar a linha no registo editorial e ter a aprovação do fundador.

## Escolha

Das cinco tirinhas de exemplo (`../../TIRINHAS_EXEMPLO.md`), a T2 é a que se monta melhor com as poses que já existem nas folhas de 04/12. Todas as expressões de que precisa existem nas folhas e não há objetos difíceis. A situação é reconhecível para qualquer jogador (culpar o azar), o Ficha é apanhado pela própria arma, que é a contradição, e o Contra ganha sem gritar. Nesta tira ganha o Contra; no lote de exemplos o equilíbrio mantém-se.

## Roteiro (PT-BR)

| Quadro | Desenho (folha · expressão) | Fala |
|---|---|---|
| 1 | Contra entediado (esfinge 1). Ficha desanimado, orelhas caídas (coelho 10). Sete cartas de terreno na mesa | **Ficha:** Sete terrenos. Seguidos. |
| 2 | Contra com a sobrancelha a subir (esfinge 3). Ficha firme, punhos fechados (coelho 5) | **Ficha:** Não é desculpa. É azar. Puro azar. · **Contra:** Hm. |
| 3 | Contra com a pata levantada, meio sorriso (esfinge 4). Ficha calmo, a ouvir (coelho 12) | **Contra:** Semana passada, quando eu perdi, você disse que azar não existe. |
| 4 | Contra satisfeito (esfinge 12). Ficha de orelhas caídas (coelho 4). Sem fala | — |

## Como foi feita (zero créditos)

`montar.py` recorta as figuras das folhas de expressões tratadas em nanquim, com uma escala fixa por personagem para que os tamanhos não mudem entre quadros. Depois desenha a linha da mesa, as cartas (retângulos com um traço de montanha, sem arte real), os balões e as letras em Patrick Hand (licença OFL). Sai em duas versões: P&B e cor plana discreta, em 1080×1350 (4:5).

Limitações herdadas das folhas: no quadro 4 a esfinge tem uma asa e nos outros não tem, e o tronco e o traço vêm do tratamento, não de um redesenho. A versão definitiva é o prompt T2 do Gemini (`../../PROMPTS_GEMINI.md` §4), com os balões postos depois por este script ou à mão.

Imagens (não versionadas antes da aprovação): `/mnt/project-files/quadrinhos/tirinhas/t2_sete_terrenos/`.

## Pacote de publicação (rascunho, se for aprovada)

**Legenda**

```
Sete terrenos seguidos é azar. A não ser que tenha sido com o adversário.

Contra & Ficha é uma tirinha original do BINDER sobre o que acontece em volta da mesa de Magic.

Personagens e desenho: BINDER. Magic: The Gathering © Wizards of the Coast. Conteúdo de fã não oficial.

Marque aquele amigo que só acredita em azar quando perde.

#magicthegathering #mtg #mtgbrasil #tirinha #quadrinhos

Para organizar sua coleção sem depender da sorte, baixe o BINDER Vision
```

**Comentário fixado**

```
Azar existe? Responda com S ou N.
```

**Texto alternativo**

```
Tirinha em quatro quadros, desenhada a nanquim sobre papel creme, com o título "Contra & Ficha". Personagens: uma esfinge azul pequena, deitada, com toucado de faixas e olhos semicerrados, e um coelho branco de pé, com lenço dourado no pescoço. Quadro 1: sete cartas de terreno na mesa; o coelho, de orelhas caídas, diz "Sete terrenos. Seguidos." Quadro 2: o coelho, de punhos fechados, diz "Não é desculpa. É azar. Puro azar." A esfinge responde "Hm." Quadro 3: a esfinge levanta uma pata e diz "Semana passada, quando eu perdi, você disse que azar não existe." Quadro 4: sem falas; o coelho baixa as orelhas, envergonhado, e a esfinge sorri satisfeita. Rodapé: "@binder_vision · Magic: The Gathering © Wizards of the Coast · conteúdo de fã não oficial".
```

Verificação factual: a tira não cita nenhuma carta real, preço nem regra, por isso não há factos a conferir.
