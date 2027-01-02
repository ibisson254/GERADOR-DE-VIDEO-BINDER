# Cartas clássicas do Cojac & Bizonho

**Estado:** ideia guardada pelo fundador a 02/01/2027 (18:13 UTC) para próximas postagens. Primeiro carrossel: CB-T17 (`cb-t17_seis_classicas/`). Visão de produto: `PRODUTOS.md`.

## A ideia
Mágicas clássicas de Magic refeitas com o Cojac e o Bizonho. O jogador reconhece a carta e ri do que a dupla fez com ela.

Ponto de partida: o «Covil Secreto» do @o_capirotinho, que o fundador enviou como inspiração. Usa-se o princípio (a arte conta o efeito), nunca o traço, a moldura ou as cenas dele. Dar o crédito na legenda.

## O que faz uma carta funcionar
1. **A cena mostra o efeito no auge**, sem precisar do texto.
2. **Os dois têm papéis:** um causa, o outro sofre ou nem liga.
3. **Personagens e cenário no mesmo desenho.** Nada de recorte colado.
4. **Diagonal forte, quadro cheio e luz vinda da magia.**
5. **Nome da carta em destaque**, nome da piada menor, uma linha de regra e uma linha de graça.
6. **A caixa de texto entra na piada:** mordida, queimada, com marca de café.

## Identidade
- Papel `#F4EFE3`, símbolo do BINDER e nome da série no topo; mancha de tinta na cor da carta atrás.
- Gotas próprias no custo. Nunca os símbolos de mana, o logótipo ou a arte oficial.
- Letras: Gochi Hand (nomes) e Patrick Hand (texto), em `kit/`.
- Cojac: bola de quatro patas, rosto preto, sem braços. Na CB-T17 ele varia entre cartas; fixar a forma antes da próxima leva.

## Como fazer mais uma
1. Conferir o texto da carta no Oracle e correr a auditoria de originalidade.
2. Gerar a arte sem letras nem moldura, em 4:5 e 2K, com a folha oficial como única referência. Custo na CB-T17: 1.827 créditos por imagem (ElevenLabs, `gemini-3-pro-image`); com duas referências, 2.436. Mostrar o preço e pedir autorização antes.
3. Pôr a arte em `artes/` e uma linha nova na lista `C` de `kit/montar.py`.
4. `python3 cojac-bizonho/cartas-classicas/kit/montar.py <saída>` (zero créditos).

## Próximas cartas (sugestões do Claude, por aprovar)
| Carta | Nome da piada | Cena |
|---|---|---|
| Swords to Plowshares | Vai Plantar Batata | O Bizonho de armadura, humilhado, empurrando um arado puxado pelo Cojac |
| Brainstorm | Ideia Demais | A cabeça do Bizonho abre e chove papel; o Cojac segura um guarda-chuva |
| Sol Ring | Anel de Fome | O Cojac engoliu o anel e brilha por dentro |
| Demonic Tutor | Achei! | O Bizonho puxa uma carta de dentro da boca do Cojac |
| Fog | Cadê Todo Mundo? | Só os dois pares de olhos no meio da névoa |
| Unsummon | Volta pra Mão | O Cojac aspira um monstro para dentro da manga do Bizonho |

O leitor também escolhe: o comentário fixado da CB-T17 pergunta qual carta vem a seguir.
