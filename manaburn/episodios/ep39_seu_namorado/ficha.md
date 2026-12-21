# Ficha · Mana & Burn · EP39 · «Seu namorado pelo deck dele» (MB-EP39 · Sofá)

## Identificação
- ID editorial: MB-EP39
- Formato: Mana & Burn · Sofá, com as exceções de `nucleo/DECISOES.md` 21/12/2026
- Estado no registo: PUBLICADO (regra de 28/11: vozes autorizadas pelo fundador a 21/12/2026 20:03 Lisboa, «escolha a melhor opção para os objetivos das vozes e pode colocá-las»)
- Pedido: roteiro do fundador (21/12/2026 17:06 Lisboa): «quero que tenha a imagem oficial da cor da carta toda vez que é citado no episódio, refine essa ideia e execute».

## Classificação
- Classe: humor de identidade. Estratégia: partilha e marcação («marca ele»).
- Público: quem namora ou convive com um jogador de Magic, além do próprio jogador (público mais frio do que o habitual da série).
- Tese: a cor do deck descreve o namorado.

## Originalidade
- `memoria.py pauta` → BLOQUEADA por tema (MB-VIT04, cor e tipo de pessoa). Comparação manual: MB-EP37 (cinco chatos na mesa) tem o mesmo eixo. Liberada pelo pedido direto do fundador (DECISOES 21/12/2026).
- Ângulo novo: o casal, fora da mesa. Sem regras de carta, sem cartas de mágica ou criatura; só os terrenos básicos.
- Ângulos comparados: (A) uma carta famosa por cor: repete o MB-EP37 e o MB-VIT04; (B) terreno básico + símbolo de mana: é a imagem oficial da cor, percebe-se sem jogar, carta livre. **Escolhido: B.**

## Gancho visual (7 campos)
1. Quadro 0: o Mana olha para a câmera sob «Seu namorado pelo deck dele» e os cinco símbolos de mana.
2. Objeto: os cinco símbolos (o fundador pediu «sem carta»; os símbolos mantêm a regra «Magic no quadro 0»).
3. Ação: os símbolos crescem um a um enquanto o Mana fala.
4. Som: música de abertura; zap de canal em cada cor.
5. Até 3 s: «Então eu já sei como ele é.»
6. Promessa: a cor do seu namorado vai aparecer.
7. Pagamento: cinco cores, a primeira aos ~5 s.

## Roteiro (15 falas; o Mana abre; `episode.json`)
| N.º | Quem | Fala | Ecrã |
|---|---|---|---|
| 1 | Mana | Seu namorado joga Magic? Então eu já sei como ele é. | título + cinco símbolos |
| 2 | Burn | Lá vem o horóscopo. | rosto |
| 3 | Mana | Azul: nunca decide. Espera você decidir e fala: «em resposta…» | Island com aura azul |
| 4 | Burn | Ele anulou até o filme que você escolheu! | TV: símbolo azul |
| 5 | Mana | Vermelho: apaixonado hoje. Amanhã, esqueceu o seu aniversário. | Mountain com aura vermelha |
| 6 | Burn | Comprou carta antes de pagar a luz. Mas tava em promoção! | rosto + TV vermelha |
| 7 | Mana | Verde: calmo, paciente. Planta hoje, colhe ano que vem. | Forest com aura verde |
| 8 | Burn | Tá com a mesma camiseta desde 2019! | calendário «2019» da parede |
| 9 | Mana | Preto: quer tudo, agora, e negocia até o último centavo. | Swamp com aura violeta |
| 10 | Burn | Vendeu a carta do amigo. Com lucro! | TV: símbolo preto |
| 11 | Mana | Branco: certinho. Tem regra pra tudo e julga quem fura fila. | Plains com aura branca |
| 12 | Burn | Ele separa o lixo. E depois confere o seu! | aponta para a câmera + TV branca |
| 13 | Mana | Acertei o seu? A, acertei. B, errei feio. | caixas A / B |
| 14 | Burn | Marca ele. Quero ver a defesa! | TV: as cinco → TV desliga |
| 15 | Mana | Escaneia as cartas dele no BINDER Vision. Link na bio. | fecho do scanner real |

### Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| Comprou a carta antes de pagar a conta. | …antes de pagar a luz. Mas tava em promoção! | o Burn (vermelho) defende-se: entrega que é ele |
| E te julga se você não separar. | E depois confere o seu! | «julga» já está na fala do Mana; mais curto |
| Acertou o seu? A, acertou. | Acertei o seu? A, acertei. | quem adivinhou foi o Mana |
| Escaneia o deck dele | Escaneia as cartas dele | o scanner lê carta a carta; decks por confirmar em PRODUTO.md |
| 28 s | ~40 s + fecho | as falas não cabem em 28 s ao ritmo da série |

## TV SAL
- Sem putômetro (não há dado real); no lugar, a coluna dos cinco símbolos acende à medida que cada cor passa.
- Easter egg: relógio «12:06» = 12/06, Dia dos Namorados no Brasil.

## Produção
- **v2 (fundador, 21/12/2026 17:36 e resposta seguinte):** «cada terreno tem que ter uma aura respectiva à cor dela e a animação que usamos também na Vitrine, que parece que ela está flutuando; escolha terrenos mais bonitos, conhecidos na comunidade». Terrenos de Unhinged (John Avon) no lugar dos de Foundations; aura e flutuação da Vitrine no plano de prova; símbolos de Foundations na caixa e na TV (os de Unhinged não os têm impressos). Preteridos: Zendikar, Unstable, Unglued. Falas e tempos iguais à v1.
- Refazer as auras: `python3 kit/vitrine/aura_quadros.py cards/aura 72 15 azul=cards/azul.png:11 vermelho=cards/vermelho.png:7 verde=cards/verde.png:19 preto=cards/preto.png:13 branco=cards/branco.png:17`. **72 quadros = 4,8 s: se uma fala do Mana com voz passar disso, aumentar o n.**
- Motor (retrocompatível): `comeca: "M"`, `fala_fecho`, `EP.cartazes`, `EP.tv.lado`, `prova.semFlip`, `segs[].cor`. Regressão do MB-EP37: `data.js` e `trilha_final.wav` iguais byte a byte.
- Prévia: 43,57 s (39,7 s + fecho), −16,0 LUFS sem voz. `bordas.py` e `check_quadro.py` OK. Avisos do QC (loudness e silêncio aos 37–39 s) vêm da falta de voz.
- Capa: `MB_EP39_CAPA.png` (Island).
- Vozes: por autorizar, uma geração por personagem, 1.053 caracteres (Burn 437, Mana 616): até ~1.050 créditos; pela taxa real do MB-VIT04, ~670.

## Rubrica de seleção (SHOWRUNNER §4.2)
- Pauta do fundador; ângulo B (terreno + símbolo) contra A (carta famosa por cor): gancho 5/4, originalidade 4/2, compreensão 5/4, visual 5/4, partilha 5/4, recompensa 4/4, adequação 4/3. B vence: entende-se sem jogar e não repete o MB-EP37 nem o MB-VIT04.

## Controlo de qualidade
- `qc_video.py`: sem problemas (`qc.json`); `bordas.py` OK; `check_quadro.py` OK; folha de contacto conferida a olho (`folha_contacto.png`).

## Localização do vídeo e da capa
- Vídeo final: entregue na conversa do projeto «Binder Marketing» a 21/12/2026 (`ManaBurn_Ep39_Seu_Namorado_916.mp4`, não se versiona). Capa: `manaburn/episodios/ep39_seu_namorado/MB_EP39_CAPA.png`.

## Vozes e final
- Talis (Burn) e Erik (Mana), as vozes já reconhecidas da série; uma geração cada, 526 créditos (`faixas_elevenlabs.txt`). Transcrição do Mana igual ao texto pedido.
- Final `ManaBurn_Ep39_Seu_Namorado_916.mp4`: 43,80 s (39,93 + fecho), 1080×1920, 30 fps, −14,6 LUFS, pico −2,7 dBTP; QC sem problemas (`qc.json`, `folha_contacto.png`). Última fala do Mana sobre o scanner, 40,03–42,44 s.
- Correção do kit: as imagens dos cartazes passam a ser esperadas pelo `READY` (no quadro 0 os símbolos podiam sair vazios).

## Pendências (antigas)
- O fundador vê a prévia e autoriza as vozes. Pronúncias a conferir: Magic, BINDER Vision.
- Ordem face ao MB-EP37 e ao MB-VIT04 (mesmo tema): espaçar ≥ 7 dias.

## Handoff
- 21/12/2026 · Claude. Feito: pauta, roteiro, motor, prévia v1 e v2, vozes, final, QC. Falta: o fundador publicar (≥ 7 dias de distância do MB-EP37 e do MB-VIT04) e as métricas.
