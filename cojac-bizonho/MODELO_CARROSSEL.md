# Cojac & Bizonho · modelo de carrossel e marca (PROPOSTA, 06/12/2026)

Proposta operacional a validar pelo fundador; não é regra aprovada. Montagem automática em `carrosseis/montar.py` (zero créditos).

## 1. Formatos

Avaliei o ponto de partida da missão: uma tira de 4 quadros por página, com várias páginas possíveis. Proponho dois modelos com a mesma grelha.

| Modelo | Slides | Quando |
|---|---|---|
| **A · Tira ampliada (padrão proposto)** | 5 slides: os slides 1 a 4 têm **um quadro cada**, ampliado; o slide 5 tem a **tira inteira** (2 × 2) | Uma tira por semana. É o ritmo que o fundador aceitou a 05/12 («o ritmo encontramos»): cada deslize é um tempo da piada, e o slide 5 é o que se guarda e partilha |
| **B · Uma tira por página** | 1 slide por tira (2 × 2), até 5 tiras no mesmo carrossel | Compilações («as cinco do mês») e para testar o formato pedido na missão |

Não há capa separada: o quadro 1 já é a capa. Uma capa só entra se trouxer algo à piada (decisão por tira).

**Ordem de leitura:**
- No modelo A, a ordem é a dos próprios slides.
- No modelo B (e no slide 5), a grelha é 2 × 2 e lê-se da esquerda para a direita e de cima para baixo. A calha entre as linhas (28 px) é o dobro da calha entre colunas (14 px), para o olho ler a linha antes de descer.
- Os balões nunca atravessam a calha.

## 2. Grelha (1080 × 1350 px, 4:5)

| Zona | Coordenadas (px) | Regra |
|---|---|---|
| Papel | toda a página, `#F4EFE3` com grão leve | — |
| **Cabeçalho** | y 0–112 | só papel, o símbolo do BINDER e o nome da série |
| Símbolo do BINDER | x 64, y 36, 44 × 44 | ver §3 |
| Nome da série | x 126, centrado no símbolo, 26 px | ver §3 |
| Moldura do quadro | x 40–1040, y 112–1294, contorno 9 px `#1A1A1A` | um quadro por slide (A) ou grelha 2 × 2 (B e slide 5) |
| Margem de baixo | y 1294–1350 | vazia nos slides 1–4; no último slide, a linha de créditos centrada (20 px) |
| Zona morta do contador | x ≥ 920, y ≤ 100 | o Instagram põe o «1/5» aqui: nada importante |
| Zona morta da grelha do perfil | 34 px de cada lado | a grelha do perfil corta a 3:4 (a confirmar no telemóvel do fundador): nada importante a menos de 40 px das laterais |
| Zona segura dos balões | 40 px para dentro da moldura | — |

**Balões e letras:**
- Fonte provisória: Patrick Hand (OFL), em maiúsculas, com traço reforçado. A fonte final é decisão do fundador.
- Corpo **84–92 px** nos slides de um quadro. Ao reduzir para a grelha 2 × 2 fica com 41–45 px, que é o **mínimo absoluto em qualquer slide: 40 px**.
- Balão oval creme `#FAF6EA` com contorno de 5 px; o rabicho aponta à boca de quem fala.
- No máximo 2 balões por quadro e 18 palavras por balão.
- Quem fala primeiro fica mais acima e à esquerda; a composição do quadro põe esse personagem à esquerda.
- O texto aplicado é **exatamente** o da ficha aprovada. O gerador de imagem nunca escreve nem reescreve falas.

## 3. Marca BINDER no cabeçalho (direção do fundador, 06/12/2026 01:59)

O fundador decidiu (06/12, 01:59) que no lugar da marca do Magic entra **a marca BINDER, de forma elegante e discreta**. A proposta de 06/12 01:50, com o logótipo de Magic, fica substituída. A dependência do ficheiro oficial de Magic deixa de existir.

**Ficheiro:**
- `comum/marcas/binder_simbolo.png` (769 × 769, fundo transparente, cores originais #3FEA8C e #22A160). É uma cópia byte a byte do PNG que o fundador enviou a 09/11/2026, já usado no Lambe-lambe. O .webp de 216 px enviado a 06/12 é o mesmo símbolo, em baixa resolução.
- Usa-se como está: sem redesenhar, recolorir, contornar, pôr sombra ou brilho, nem gerar por IA.

**Aplicação (proposta):** um **cabeçalho de revista**, igual em todos os slides.
- **Símbolo** do BINDER a 44 px de lado, em x 64 e y 36, sobre o papel e fora da moldura.
- À direita do símbolo, a 18 px, **«C O J A C   &   B I Z O N H O»** em letras finas espaçadas, a 26 px, cor de nanquim. Não é um logótipo novo, é o nome da série em texto.
- O verde do símbolo é a **única cor da marca** na página. Não se repete o verde nos quadros, nos balões nem nas molduras, para a marca não competir com a piada.
- Nada de «BINDER Vision», app, @ ou chamadas para ação nos slides 1–4. O @binder_vision aparece só na linha de créditos do último slide, a 20 px.
- **Porque é discreto:** ocupa menos de 3 % da página, fica na faixa de papel (nunca sobre a arte) e no canto que o Instagram não tapa. Lê-se como a assinatura de uma tira de jornal, não como publicidade.

## 4. Como o slide 1 diz «Magic» sem o logótipo de Magic

Sem a marca do Magic, o universo tem de se ler pelo próprio desenho e pela primeira fala. São obrigatórios os três sinais no quadro 1:
1. **Um objeto de Magic grande e legível:** cartas na mão ou espalhadas na mesa, com o **formato de carta de Magic** (retângulo vertical 63 × 88, moldura, janela de arte em cima e caixa de texto em baixo, tudo em traços simples, sem arte real nem símbolos oficiais); ou o fichário aberto com as folhas de 9 bolsos; ou fichas e um dado de vida.
2. **Vocabulário de jogo na primeira fala:** mão, deck, comandante, terreno, mulligan, atacar, topdeck… (as 5 tiras de validação cumprem isto).
3. **A esfinge azul:** a esfinge é a criatura-ícone do azul no Magic (`referencias/FONTES.md` §2). Para quem joga, o Cojac já é um sinal.

Na **legenda**, a primeira linha nomeia o jogo («Magic: The Gathering») e termina com a nota «Conteúdo de fã não oficial. Magic: The Gathering é marca da Wizards of the Coast.» Hashtags: #mtg #magicthegathering #mtgbrasil #tirinha.

**O que não se faz:** desenhar o verso oficial da carta, os símbolos de mana oficiais, o logótipo de Magic ou a arte de cartas reais dentro dos quadros.

## 5. Ficha de cada carrossel

Para cada tira há uma pasta `carrosseis/tNN_<nome>/` com:
- `roteiro.json`: o texto final, o fundo de cada quadro e as posições dos balões;
- a arte de cada quadro (`q1.png`–`q4.png`), gerada pelo prompt E e aprovada.

Na publicação entram ainda a legenda, o comentário fixado, o texto alternativo e as fontes, pelo modelo da constituição §10.

Comandos:

```
python3 -I cojac-bizonho/carrosseis/montar.py cojac-bizonho/carrosseis/t01_uma_carta_so <saída> prova
python3 -I cojac-bizonho/carrosseis/montar.py cojac-bizonho/carrosseis/t01_uma_carta_so <saída> final --fonte <fonte.ttf>
```

- **Modo `prova`:** aceita quadros sem arte (desenha a descrição do quadro no lugar).
- **Modo `final`:** exige as 4 artes e `comum/marcas/binder_simbolo.png` (usado por defeito).
- **`--modelo B`:** gera uma página só, com a tira 2 × 2.
