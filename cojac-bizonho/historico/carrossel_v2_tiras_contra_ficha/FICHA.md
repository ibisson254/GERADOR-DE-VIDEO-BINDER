# Carrosséis v2: tira de 4 quadros (PROPOSTA, 05/12/2026)

Formato revisto depois da referência que o fundador enviou (tiras de jornal em carrossel, 5 slides):

- 4 quadros. Slides 1 a 4 mostram um quadro cada, ampliado (4:5). O slide 5 é a tira inteira (2×2), para guardar e partilhar.
- Um fundo de cor plana diferente por quadro, moldura preta grossa e papel creme à volta.
- Uma fala curta por quadro (até 8 palavras), em maiúsculas de letreiro. Na abertura, fala solta com um risco em vez de balão.
- Uma personagem por quadro, de corpo inteiro e grande. A segunda personagem só entra no quadro 3, que é a virada.
- O quadro 4 é uma reflexão da própria personagem: a piada é ela perceber o próprio erro, sem vencedor a esfregar na cara.
- Sem cabeçalho nem contador (o Instagram já mostra 1/5). A assinatura «CONTRA & FICHA» vai no canto do quadro 4; os créditos vão no slide 5.

## C01 «Exige cérebro» (o combo pomposo)

| Quadro | Cor | Quem | Texto |
|---|---|---|---|
| 1 | amarelo | Contra, sereno | «Eu jogo combo. Exige cérebro.» |
| 2 | laranja | Contra, gesto de desdém | «Aggro é só virar carta e bater.» |
| 3 | verde | Ficha de braços cruzados + Contra espantado | F: «Você morreu no turno quatro.» C: «Oh.» |
| 4 | rosa | Contra, mãos no rosto | «Pensei tanto no meu combo que esqueci de pensar no jogo.» |

## C02 «É simples» (o aggro confiante)

| Quadro | Cor | Quem | Texto |
|---|---|---|---|
| 1 | azul | Ficha, sereno | «Eu jogo aggro. É simples.» |
| 2 | amarelo | Ficha, punho fechado | «Viro a carta. Ataco. Pronto.» |
| 3 | verde | Contra de braços cruzados + Ficha a pensar (calado) | C: «Três manas abertos. Vai atacar?» |
| 4 | laranja | Ficha, orelhas caídas | «O plano é simples. A hora de atacar, não.» |

As duas publicam-se em semanas seguidas: o placar fica 1 a 1 e a tese é a do comentário do fundador (velocidade não é simplicidade; ganha quem decide melhor).

## Legenda (rascunho)

C01: «Complicado não é o mesmo que difícil. 🧠 Qual foi a vez em que o teu combo te esqueceu? #mtg #magicthegathering #mtgbrasil #tirinha»
C02: «Simples de explicar, difícil de jogar bem. ⚔️ Atacas ou esperas? #mtg #magicthegathering #mtgbrasil #tirinha»

Texto alternativo C01: «Tira em 4 quadros. Uma esfinge azul diz que joga combo porque exige cérebro e que aggro é só bater. Um coelho branco avisa que ela morreu no turno quatro. A esfinge, com as mãos no rosto, conclui que pensou tanto no combo que esqueceu de pensar no jogo.»

## Ficheiros

`montar.py` gera os slides sem créditos: `python3 -I montar.py <folhas> <saída> <pb|cor> PatrickHand.ttf <c01|c02>` → `C01_1..5_{cor,pb}.png`.
Estes slides são um rascunho montado com recortes das folhas. A arte final deve ser desenhada quadro a quadro no Gemini, com os prompts da secção 5 de PROMPTS_GEMINI.md.
