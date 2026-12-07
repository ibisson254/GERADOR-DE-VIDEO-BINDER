# C01 · «Aggro é só bater?» · Contra & Ficha (PROPOSTA)

**Estado: protótipo de carrossel, não aprovado e sem ID editorial.** Pedido do fundador a 04/12/2026, 23:58 UTC: as tirinhas têm de ser mais interessantes, seguir a linha de raciocínio do comentário dele num Reel e ser **carrossel**. Antes de publicar é preciso: aprovar a série e os nomes, dar um ID, correr `memoria.py pauta`, criar a linha no registo editorial e ter a aprovação do fundador.

## Origem

Comentário do @binder_vision num Reel de outro criador (print enviado pelo fundador; o autor do Reel não é citado nem mostrado). O Reel dizia que quem não joga combo é porque não sabe combar, e que quem joga aggro só sabe virar carta e bater. Resposta do BINDER: «Engraçado é confundir velocidade com simplicidade. Aggro não é necessariamente mais fácil, assim como combo não é sinônimo de maior habilidade. [...] No fim, Magic não premia quem escolhe o caminho mais complicado, mas quem toma as melhores decisões.»

**Tese da peça:** velocidade não é simplicidade, e complicado não é habilidade. Ganha quem decide melhor.

## Encaixe na dupla

O Contra joga azul de combo e controlo, e acha que só ele pensa. O Ficha joga branco de fichas, o arquétipo «go-wide» dos coelhos (`referencias/FONTES.md` §4), e é aggro. O preconceito de cada estilo cai no personagem certo, e cada um tem o seu momento de pose desmontada:

- **Jogo 1:** o Contra despreza o aggro e perde para um aggro que **calcula** (vida, ataque, bloqueio, janela).
- **Jogo 2:** o Ficha, inchado, despreza o combo e perde para um combo que **executa**.
- **Fecho:** os dois dizem metade da tese cada um. A última piada é do Ficha, que inventa a sua «regra da casa», e do Contra, que se recusa a admitir a derrota.
- **Placar:** 1 a 1. Ninguém ganha a discussão (regra de equilíbrio da bíblia §7).

## Roteiro (9 slides, um quadro por slide, 4:5)

| Slide | Desenho (folha · expressão) | Fala |
|---|---|---|
| 1 | Contra entediado (esfinge 1). Ficha ofendido, mãos na cintura (coelho 11) | **Contra:** Aggro é só virar carta e bater. |
| 2 | Contra superior (esfinge 6). Ficha determinado (coelho 5) | **Ficha:** Então joga comigo. · **Contra:** Eu jogo combo. Exige cérebro. |
| 3 | Contra concentrado nas peças (esfinge 3), três cartas na mesa. Ficha a contar, mão no queixo (coelho 2) | **Contra:** Peça um. Peça dois… · **Ficha:** Você está com sete de vida. |
| 4 | Contra desconfiado (esfinge 2). Ficha calmo (coelho 1), cinco fichas na mesa | **Ficha:** Ataco com três. Seguro duas. Seu bloqueio não fecha a conta. · **Contra:** Hm. |
| 5 | Contra em silêncio constrangido (esfinge 10). Ficha sereno (coelho 12) | **Ficha:** Era a minha janela. |
| 6 | Contra com a pata levantada (esfinge 4). Ficha a rir, inchado (coelho 9) | **Ficha:** Combo é só jogar paciência sozinho. · **Contra:** Revanche. |
| 7 | Contra satisfeito (esfinge 12), três cartas na mesa. Ficha de orelhas caídas (coelho 4) | **Contra:** Peça três. Terceiro turno. Ganhei. |
| 8 | Contra com o sorriso de quem previu (esfinge 11). Ficha calmo (coelho 12) | **Contra:** Velocidade não é simplicidade. · **Ficha:** E complicado não é habilidade. |
| 9 | Contra entediado (esfinge 1). Ficha impaciente (coelho 8). Rodapé de créditos | **Ficha:** Regra da casa: quem perdeu embaralha. · **Contra:** Eu não perdi. A informação estava incompleta. |

**Gancho:** o slide 1 é a frase preconceituosa que qualquer jogador já ouviu. Funciona como capa porque a pessoa quer ver a resposta. **Pagamento:** a tese fica no slide 8 e a piada final no 9.

Verificação factual: não há cartas, números reais nem regras citadas. «Sete de vida», «ataco com três» e «terceiro turno» são situações genéricas.

## Como foi feita (zero créditos)

`montar.py` recorta as poses das folhas de expressões tratadas em nanquim, com uma escala fixa por personagem. Depois desenha a mesa, as cartas e as fichas, os balões (Patrick Hand, licença OFL), o cabeçalho «Contra & Ficha», o contador 1/9, o «deslize» no slide 1 e os créditos no slide 9. Sai em P&B e em cor plana. Limitações herdadas das folhas: nos slides 2, 5 e 8 a esfinge tem tronco humano, e as asas aparecem e somem de slide para slide. A versão desenhada de raiz é o prompt C01 do Gemini (`../../PROMPTS_GEMINI.md` §4).

Imagens (não versionadas antes da aprovação): `/mnt/project-files/quadrinhos/carrosseis/c01_aggro_combo/`.

## Pacote de publicação (rascunho)

**Legenda**

```
Aggro é só virar carta e bater? E combo é só pra quem sabe pensar?

Velocidade não é simplicidade, e complicado não é habilidade. Magic premia quem toma as melhores decisões.

Contra & Ficha é uma tirinha original do BINDER sobre o que acontece em volta da mesa de Magic. Magic: The Gathering © Wizards of the Coast. Conteúdo de fã não oficial.

Marque aquele amigo que acha que o deck dele é o único que exige cérebro.

#magicthegathering #mtg #mtgbrasil #tirinha #quadrinhos

Para montar e organizar seus decks, aggro ou combo, baixe o BINDER Vision
```

**Comentário fixado**

```
Qual exige mais decisão? Responda com A (aggro) ou C (combo).
```

**Texto alternativo**

```
Carrossel de 9 quadrinhos desenhados a nanquim, "Contra & Ficha": uma esfinge azul deitada, de olhos semicerrados, e um coelho branco de pé, com lenço dourado. 1: a esfinge diz "Aggro é só virar carta e bater." 2: o coelho: "Então joga comigo." A esfinge: "Eu jogo combo. Exige cérebro." 3: a esfinge mexe nas cartas: "Peça um. Peça dois…" O coelho: "Você está com sete de vida." 4: o coelho, com fichas na mesa: "Ataco com três. Seguro duas. Seu bloqueio não fecha a conta." A esfinge: "Hm." 5: o coelho: "Era a minha janela." A esfinge fica em silêncio. 6: o coelho ri: "Combo é só jogar paciência sozinho." A esfinge: "Revanche." 7: a esfinge: "Peça três. Terceiro turno. Ganhei." O coelho baixa as orelhas. 8: a esfinge: "Velocidade não é simplicidade." O coelho: "E complicado não é habilidade." 9: o coelho: "Regra da casa: quem perdeu embaralha." A esfinge: "Eu não perdi. A informação estava incompleta."
```
