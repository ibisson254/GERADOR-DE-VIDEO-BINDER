# Cojac & Bizonho · identidade visual (PROPOSTA)

**Estado:** PROPOSTA (06/12/2026). As primeiras folhas do Gemini (06/12) e o que corrigir estão em `REVISAO_FOLHAS_2026-12-06.md`.
- Ainda não há folhas-mestras aprovadas. Este documento é a especificação que o fundador gera no Gemini (`PROMPTS_GEMINI.md`, A–D) e aprova.
- **Depois de aprovadas, as mestras mandam.** Qualquer geração nova parte delas, e a imagem não é licença para variar os personagens.
- Versão anterior: `historico/DESIGN_V2_v1_contra_ficha.md` e `CONTEXTO` v1 §5.


> **REFERÊNCIA FIXA DOS DOIS PERSONAGENS (fundador, 06/12/2026 02:44).** O Bizonho e o Cojac são, **exatamente como estão desenhados**, os dois personagens da folha sépia que o fundador enviou e diz ter criado com outra ferramenta de IA: `folhas/sepia_2026-12-06/REFERENCIA_FIXA_dupla_sepia.jpg` (em `/mnt/project-files/quadrinhos/`, fora do Git).
> - **Bizonho** = o menino: capuz branco com orelhas de coelho caídas para trás, camisola cor de tijolo, jardineiras cinzento-azuladas, bochechas rosadas, cabelo escuro, traço sépia a lápis com cor.
> - **Cojac** = a criatura redonda: pelo castanho-claro, rosto preto chapado com olhos brancos redondos, orelhas pontiagudas cinzentas, tufos cor de ferrugem no alto, cauda listrada de gato.
> - O Cojac **deixa de ser uma esfinge**: decisão do fundador, acima de qualquer regra anterior deste documento (nemes, gema, asas, corpo de leão). Onde o texto abaixo contradiz a folha, vale a folha. A folha de expressões da esfinge (02:30) fica arquivada.

## 0. De onde parte cada personagem

**Cojac.** Parte da **folha da esfinge gerada pelo fundador a 04/12/2026**. É o Anexo A para a esfinge, versão nanquim em `/mnt/project-files/quadrinhos/folhas/esfinge_*`. Avaliação crítica:

| Manter | Corrigir |
|---|---|
| Rosto humano com pálpebras pesadas e olhar desconfiado | Em 6 das 12 expressões aparece **tronco humano com braços**: passa a corpo de leão sempre, gestos com as patas |
| Toucado nemes de faixas largas alternadas azul e creme | As **asas somem** em metade das figuras: passam a ser obrigatórias e maiores |
| Barbicha azul sob o queixo | A cauda com tufo aparece pouco: obrigatória em todas as vistas |
| Pose deitada em «pão» (a pose da Grande Esfinge) | Sem marca própria: ganha a **gema em gota** azul na testa |

**Porque não é «um gato azul com asas»:** a esfinge lê-se por cinco marcas juntas. São (1) **rosto humano**, nunca focinho; (2) **toucado nemes**; (3) **barbicha**; (4) **corpo de leão deitado com patas grandes**; (5) **asas de penas**. Se faltar uma das três primeiras, o desenho falha.

**Bizonho.** Parte da **folha de personagem de capuz enviada pelo fundador a 06/12/2026** (o fundador indicou: é um menino e é o Bizonho). Essa folha é arte de terceiros, de autoria não identificada; registo em `referencias/REFERENCIAS.md`. Usa-se como **direção**, não como modelo a copiar.
- **Aproveita-se:** a ideia do capuz com orelhas de coelho que emoldura um rosto simples, a escala de criança e o espírito de folha de estudo anotada.
- **Fica de fora:** o macacão de ganga, a camisola cor de ferrugem, a lanterna, a criatura peluda, o papel sépia e o traço de lápis. O design abaixo é original.
- A folha do coelho branco de 04/12 deixa de ser o Bizonho. O código de orelhas e o entalhe em V passam para o capuz.

## 1. Folhas-mestras (o que cada uma tem de mostrar)

Cada mestra é gerada primeiro a preto e branco (nanquim) e depois em cor plana. Tem de mostrar:
1. vista **frontal**;
2. vista **três quartos**;
3. vista de **perfil**;
4. **costas**;
5. **silhueta** a preto;
6. **régua de alturas** com o outro personagem.

### 1.1 Cojac

| Elemento | Regra fixa |
|---|---|
| Pose-base | **deitado em pão** (patas da frente esticadas e paralelas). Também se senta como um gato. Nunca de pé nas patas de trás |
| Corpo | leão compacto, **pelo eriçado com crista de pontas nas costas**, exatamente como na folha de referência fixa |
| Rosto | humano simplificado, **preto chapado**, com olhos, pálpebras, sobrancelhas e boca desenhados a branco, como na folha de referência fixa |
| Olhos | pequenos, pupila em meia-lua sob pálpebra reta e grossa (P1 por defeito). Nunca olhos grandes e ovais |
| Sobrancelhas | traços grossos e curtos, **independentes** |
| Toucado | **nemes simplificado**: trapézio sobre a cabeça e duas abas largas até aos ombros; **5 faixas largas** alternadas azul-noite e creme em cada aba, em leque no topo |
| Gema | **uma gota azul** pequena no centro da testa, onde o nemes clássico teria a cobra; contorno fino dourado. Diz «azul» sem usar o símbolo oficial de mana |
| Barbicha | trapézio curto, às riscas, como na folha de referência fixa |
| Asas | de **penas**, fechadas sobre o dorso como uma capa; ponta a chegar a meio da cauda; 4 a 5 penas grandes desenhadas por contorno. **Visíveis em todas as vistas** (de frente, as pontas passam acima dos ombros) |
| Cauda | de leão, termina num **tufo** azul-noite em pincel; **sempre visível** |
| Patas | grandes e redondas, 3 traços de dedos, sem garras à vista |

### 1.2 Bizonho

| Elemento | Regra fixa |
|---|---|
| Idade e corpo | menino de 8–9 anos, cerca de **2,5 cabeças** de altura (cabeça grande, corpo curto); pés grandes |
| Capuz | **camisola de capuz branca e larga**, sempre com o capuz posto, a emoldurar o rosto. O capuz tem **duas orelhas de coelho compridas** (cada uma com cerca de metade da altura do corpo), parte de dentro rosa |
| Marca única | a **orelha esquerda dele tem um entalhe em V** perto da ponta. Nunca troca de orelha e aparece em todas as figuras |
| Bolso | bolso canguru à frente com uma **caixa de deck** vermelha a espreitar. Nunca sai |
| Mangas | um pouco compridas demais, a tapar meia mão |
| Rosto | redondo, olhos ovais escuros com um ponto de brilho, sobrancelhas grossas e curtas muito expressivas, nariz em ponto, boca grande quando fala; **3 sardas** em cada bochecha (no lugar de bochechas coradas) |
| Cabelo | só uma **franja castanho-escura desarrumada** a sair do capuz |
| Calças e ténis | calças verde-musgo dobradas no tornozelo; ténis **mostarda** com sola branca |
| Silhueta | **triângulo** (a camisola abre em A) com **duas antenas** |

**Fica proibido para o Bizonho:** macacão ou suspensórios, camisola às riscas, lanterna, cabelo espetado, e qualquer acessório novo sem decisão.

## 2. Proporções e escala

Unidade **B** = altura do Bizonho de pé, do chão ao topo do capuz, **sem** orelhas.

| Medida | Valor |
|---|---|
| Bizonho, cabeça com capuz | 0,42 B |
| Bizonho, orelhas em pé | +0,45 B acima do capuz (altura total 1,45 B) |
| Cojac deitado, do chão ao topo do nemes | **1,0 B**: os olhos dos dois ficam quase à mesma altura quando falam |
| Cojac deitado, comprimento sem cauda | 1,6 B |
| Cojac sentado | 1,5 B (fica acima do Bizonho: pose de quem vai dar um sermão) |
| Cauda do Cojac | 0,8 B |

- A escala entre os dois **nunca muda dentro da mesma tira** nem entre tiras.
- Num quadro a dois, o Cojac ocupa espaço na **horizontal** e o Bizonho na **vertical**.
- **Teste de silhueta:** a 2 cm de altura no telemóvel, um trapézio deitado com abas e asas ao lado de um triângulo com duas antenas. Se as duas silhuetas pretas não se distinguem, o quadro está errado.

## 3. Expressões (12 de cada) e gestos

### 3.1 Cojac

Pálpebras: **P1** = 60 % fechada (neutra); **P2** = 85 % (suspeita); **P3** = aberta (só surpresa genuína; rara).

| # | Expressão | Cara | Corpo, asas, cauda |
|---|---|---|---|
| 1 | Neutro de sempre | P1, sobrancelhas retas, boca curta | deitado, asas fechadas, cauda pousada |
| 2 | Desconfiança | P2, pupilas de lado | cabeça recua, queixo baixo |
| 3 | Sobrancelha levantada | P1, **só uma** sobrancelha sobe | imóvel; o tufo da cauda dá um toque |
| 4 | Sarcasmo | P1, meio sorriso de um lado | uma pata da frente levanta-se um palmo |
| 5 | Impaciência | P2, sobrancelhas juntas | tufo da cauda a bater no chão (traços de movimento) |
| 6 | Raciocínio complexo | olhos fechados, sobrancelhas altas | pata no queixo, asas meio abertas como quem desenha no ar |
| 7 | Surpresa genuína | **P3**, boca em «o» pequeno | asas abrem-se, cauda reta para cima |
| 8 | Nervoso a fingir calma | P1 forçada, pupilas pequenas | asas eriçadas, cauda enrolada no corpo |
| 9 | Derrota | P2, olhar para a mesa | queixo pousado nas patas, asas descaídas no chão |
| 10 | Percebeu que errou | P1 fixa no vazio, gota de suor | congelado; o quadro fica sem fala |
| 11 | Vergonha | olhos fechados | esconde a cara atrás de uma asa |
| 12 | Satisfação discreta | olhos fechados (curva para baixo), canto da boca sobe 1 mm | asas arrumam-se como quem ajeita uma capa |

**Gestos recorrentes:** pata levantada a pedir a palavra; pata no queixo; as duas patas cruzadas; olhar por cima do ombro sem virar o corpo; a asa a tapar a cara.

### 3.2 Bizonho

Código das **orelhas do capuz** (convenção da tira; ninguém comenta):

| Código | Orelhas | Leitura |
|---|---|---|
| O1 | em pé, ligeiramente abertas em V | normal, atento |
| O2 | em pé e inclinadas para a frente | curiosidade |
| O3 | uma em pé, a outra dobrada a meio | dúvida |
| O4 | deitadas para trás, coladas ao capuz | aborrecimento, birra |
| O5 | **retas e rígidas, juntas, como antenas** | teoria nova, determinação |
| O6 | caídas para os lados | deceção |

| # | Expressão | Orelhas | Cara | Corpo |
|---|---|---|---|---|
| 1 | Entusiasmo | O1 | olhos abertos, sorriso grande | braços abertos |
| 2 | «Tenho uma teoria» | **O5** | um olho mais aberto, dedo no ar | em bicos de pés |
| 3 | Curiosidade | O2 | olhos grandes | inclinado para a frente |
| 4 | Dúvida | O3 | boca torta | coça o capuz |
| 5 | Teimosia | O4 | olhos fechados, bochechas cheias | braços cruzados, virado de lado |
| 6 | Percebeu a meio que está errado | O5 a ceder | olhos para o lado, sorriso fixo | continua a apontar, mas o dedo descai |
| 7 | Drama | O6 | olhos fechados, boca aberta | deitado no chão de costas, braços abertos |
| 8 | Surpresa | orelhas disparadas para cima | olhos enormes, boca em «o» | salta |
| 9 | Malícia | O1 | sobrancelhas baixas, sorriso de lado | mãos atrás das costas |
| 10 | Deceção | O6 | olhos para baixo | ombros caídos |
| 11 | Discurso | O5 | boca muito aberta | **em pé na cadeira**, um braço no ar |
| 12 | Silêncio de quem venceu a discussão | O1 perfeitamente retas | olhos calmos, boca reta | imóvel; o quadro fica sem fala |

**Gestos recorrentes:** dedo no ar («teoria»); abraçar o fichário; em pé na cadeira; deitado no chão em drama; esconder a caixa de deck no bolso.

## 4. Paletas

| Uso | Cor |
|---|---|
| Nanquim (todas as linhas) | `#1A1A1A` |
| Papel (margem dos slides) | `#F4EFE3` |
| **Cojac**, corpo e rosto | `#9DB4CF` · sombra chapada `#7F98B8` |
| Cojac, nemes | azul-noite `#2F4F8F` alternado com creme `#F2E6C8` |
| Cojac, barbicha e tufo da cauda | `#2F4F8F` |
| Cojac, asas | `#C9D6E6` com sombra `#9DB4CF` |
| Cojac, gema | `#3D7BD9`, aro `#D9A441` |
| **Bizonho**, capuz e camisola | `#F7F3EA` · sombra `#DCD6C8` · dentro das orelhas `#F2B8B5` |
| Bizonho, pele | `#F3C9A6` · sardas `#C98B66` |
| Bizonho, franja | `#4A3426` |
| Bizonho, calças | `#6B7A4A` |
| Bizonho, ténis | `#D9A441`, sola `#F7F3EA` |
| Bizonho, caixa de deck | `#B5473A` |
| Fundos de quadro (um por quadro) | amarelo `#F2D479` · laranja `#EFA94A` · verde `#C5CC86` · azul `#A8C6D6` · rosa `#E9B7A8` |

**Regra de contraste:** o fundo **azul** não se usa em quadros com o Cojac, porque ele se perde. O capuz branco lê-se em qualquer fundo pelo contorno a nanquim.

## 5. Traço e acabamento

- **Nanquim de tira de jornal, mas do BINDER:**
  - pincel a tinta-da-china, com linhas que engrossam nas curvas e afinam nas pontas, ligeiramente trémulas;
  - pequenas falhas de pincel seco nos traços grossos;
  - contorno exterior com o dobro da espessura das linhas interiores;
  - cores **chapadas** por baixo do traço, sem degradê nem brilho;
  - grão de papel leve.
- **Diferenças em relação à referência de jornal clássica:**
  - nada de hachura cruzada em massa;
  - nada de cabelos espetados;
  - nada de riscas na roupa;
  - formas mais geométricas (trapézio e triângulo);
  - cores de fundo por quadro.
- Cenários com **3 a 5 linhas no máximo:**
  - linha do tampo da mesa;
  - cadeira em silhueta simples;
  - um ou dois objetos.
  - Sombra de chão em 3–5 traços horizontais.
- **Cartas** desenhadas como retângulos com borda preta e uma mancha de cor; nunca arte real de carta.

## 6. Regras para situações

| Situação | Regra |
|---|---|
| Os dois à mesa | Cojac deitado **em cima** da mesa ou ao lado, à altura dos olhos do Bizonho sentado; as cartas na mesa entre os dois |
| Discussão a sério | Cojac sentado (1,5 B) e Bizonho de pé na cadeira: olho no olho |
| Bizonho sozinho | corpo inteiro, grande, centrado; as orelhas a contar a emoção |
| Cojac sozinho | grande, deitado, de frente ou a três quartos; as asas a contar a emoção |
| Loja | balcão como uma linha; terceiros só como mãos ou silhuetas |
| Quadro sem fala | expressão grande, um só personagem, fundo liso |
| Imaginação do Bizonho | pode desenhar-se o que ele imagina (o tribunal, o topo do deck com cara), mas **com o mesmo traço** e cores mais desbotadas, sem mudar de estilo |

## 7. O que nunca muda entre tiras

1. Os nomes e a grafia: **Cojac** e **Bizonho**.
2. As 5 marcas da esfinge: rosto humano, nemes de faixas, barbicha, corpo de leão, asas visíveis; mais a gema em gota e a cauda com tufo.
3. O capuz branco com orelhas, o **entalhe na orelha esquerda**, a caixa de deck vermelha no bolso, os ténis mostarda e as sardas.
4. A escala da §2.
5. O nanquim, as cores chapadas e as paletas da §4.
6. Nenhum texto dentro do desenho: os balões entram na montagem, com o texto aprovado.
7. Nenhuma marca, logótipo ou arte real de carta dentro dos quadros.
