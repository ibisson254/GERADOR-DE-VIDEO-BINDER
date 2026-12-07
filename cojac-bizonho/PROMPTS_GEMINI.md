# Cojac & Bizonho · prompts de produção (PROPOSTA, 06/12/2026)

Prompts para gerar a arte com consistência (Gemini ou outra ferramenta de imagem que o fundador aprove) e para o Claude montar os carrosséis. **Gerar custa créditos ou quota do fundador**: só se gera quando ele decide. Versão anterior: `historico/PROMPTS_GEMINI_v1_contra_ficha.md`.

## 0. Como usar

| Prompt | Para quê | Anexar |
|---|---|---|
| **A** | Folha-mestra da dupla (primeira geração) | folha da esfinge de 04/12 (versão nanquim) + folha do menino de capuz de 06/12 **como direção** |
| **B** | Cojac: mestra individual e 12 expressões | a mestra A aprovada |
| **C** | Bizonho: mestra individual e 12 expressões | a mestra A aprovada |
| **D** | A dupla junta (régua de alturas, poses de conversa) | as mestras B e C aprovadas |
| **E** | Uma tirinha: 4 quadros, **um pedido por quadro**, sem texto | as mestras B e C aprovadas |
| **F** | Montagem do carrossel (Claude, sem gerador de imagem) | as 4 artes aprovadas + `roteiro.json` |

**Separação obrigatória em todos os prompts de imagem:**
1. **Referência visual dos personagens**: só as mestras aprovadas mandam.
2. **Referência narrativa**: a situação, nunca o texto.
3. **Texto final dos diálogos**: **não vai para o gerador**. Aplica-se depois, tal e qual, no passo F.
4. **Composição**: enquadramento, fundo e espaço livre para os balões.
5. **Originalidade**: o que não se pode copiar.

**Ordem:** A → (fundador aprova) → B e C → (aprova) → D → E por tira → F.
- Primeiro sempre a preto e branco; depois a frase de cor do bloco ESTILO.
- Gerar uma variação de cada vez e escolher antes de pedir outra.

## Bloco ESTILO (colar dentro de A, B, C, D e E onde diz [ESTILO])

```
STYLE: original hand-drawn 2D comic strip for a Magic: The Gathering fan series called "Cojac & Bizonho". Expressive black ink brush outlines (#1A1A1A): lines thicken on curves and taper at the ends, slightly wobbly, with small dry-brush breaks; outer contour twice as thick as inner lines. Both characters always share the SAME sepia coloured-pencil line of the reference sheet (never a thin pencil line for one of them). Simple geometric shapes. Flat colours under the ink, no gradients, no shine, no airbrush, no 3D. Light paper grain. Backgrounds simple: at most 3 to 5 lines of setting. No cross-hatching masses, no striped clothing, no spiky hair. Do NOT imitate any existing comic strip artist or classic newspaper strip characters.
First deliver the BLACK-AND-WHITE ink version. Colour follow-up: "Now the same image with flat colours from the palette, slightly off-register under the ink, nothing else changes."
NO text, letters, numbers, speech balloons, logos, signatures or real Magic card art anywhere in the image.
```

## Bloco PERSONAGENS (colar onde diz [COJAC] e [BIZONHO])

```
COJAC — draw him EXACTLY as the round furry creature in the attached reference sheet (REFERENCIA_FIXA_dupla_sepia.jpg), with no redesign: a small round body covered in light-brown fur, a SOLID BLACK face with two round white eyes, pointed grey ears, rust-coloured tufts on top of the head, a striped cat tail, tiny feet. He is NOT a sphinx (no nemes, no gem, no wings, no lion body). Always attach the sheet.

BIZONHO — draw him EXACTLY as the boy in the same attached reference sheet, with no redesign: white hood with long rabbit ears falling behind, brick-red long-sleeved jumper, grey-blue overalls with straps and buttons, rolled cuffs, dark hair, rosy cheeks, simple dot eyes. Same sepia coloured-pencil style, warm paper tones. Always attach the sheet.

SCALE (unit B = Bizonho standing, floor to top of the hood, ears excluded): Bizonho's hood ears add 0.45 B. Cojac lying down is 1.0 B tall (to the top of the nemes) and 1.6 B long without the tail, so their eyes are almost level when they talk. Cojac sitting is 1.5 B. This scale never changes.
```

---

## A · Folha-mestra da dupla (16:9)

Anexar: a folha da esfinge de 04/12 (nanquim) e a folha do menino de capuz de 06/12.

```
VISUAL REFERENCE: Two images are attached. Image 1 is our earlier sphinx sheet: keep the human face with heavy half-closed eyelids, the suspicious attitude, the striped nemes, the small beard and the loaf pose, but fix it as described below (lion body always, feathered wings and tufted tail always visible). Image 2 is a style DIRECTION only for the boy (a child framed by a rabbit-ear hood, an annotated study sheet). Do NOT copy image 2: no overalls, no rust-coloured shirt, no lantern, no creature, no sepia paper, no pencil style. Design an original boy from the description.

CHARACTERS:
[COJAC]
[BIZONHO]

COMPOSITION: one character model sheet, landscape 16:9, cream paper. Top row: Cojac front view, three-quarter view, side view, back view, black silhouette. Bottom row: Bizonho front view, three-quarter view, side view, back view, black silhouette. Right edge: a height chart with both side by side at the scale described, Cojac lying down next to Bizonho standing. Same proportions in every view. Neutral expressions (Cojac bored and suspicious, Bizonho curious and cheerful).

[ESTILO]

ORIGINALITY: no existing comic characters, no tiger, no boy with spiky blond hair or striped shirt, no copy of the attached reference art.
```

## B · Cojac · mestra individual e 12 expressões (4:3)

```
VISUAL REFERENCE: the attached approved model sheet. Keep Cojac exactly as drawn there. Do not redesign.

CHARACTER:
[COJAC]
PERSONALITY (for acting only): extremely observant and intelligent, slightly grumpy but never aggressive, sarcastic and quick, notices contradictions first, hates admitting he is wrong, overthinks and sometimes misses the moment to act. His face moves little; the eyelids, eyebrows, WINGS and TAIL do the acting.

COMPOSITION: expression sheet, 4 columns × 3 rows, cream paper, Cojac lying in loaf pose in every cell unless stated, nemes, beard, gem, wings and tufted tail visible in all 12:
1 default bored (lids 60% closed) · 2 suspicious (lids 85% closed, pupils to the side, head pulled back) · 3 one eyebrow raised, the other still · 4 sarcastic half smile, one front paw raised a hand's width · 5 impatient, eyebrows together, tail tuft thumping with motion lines · 6 deep reasoning, eyes closed, paw on chin, wings half open · 7 genuine surprise, eyes fully open (the only time), small "o" mouth, wings flared, tail straight up · 8 nervous pretending to be calm, forced flat lids, wings bristling, tail wrapped around the body · 9 defeated, chin on paws, wings drooping on the floor · 10 realised he was wrong, frozen stare, one small sweat drop · 11 embarrassed, hiding his face behind one wing · 12 discreet satisfaction, eyes closed, corner of the mouth up a millimetre, wings settling like a cape.

[ESTILO]

ORIGINALITY: no existing sphinx art from Magic cards, no other comic characters.
```

## C · Bizonho · mestra individual e 12 expressões (4:3)

```
VISUAL REFERENCE: the attached approved model sheet. Keep Bizonho exactly as drawn there. Do not redesign.

CHARACTER:
[BIZONHO]
PERSONALITY (for acting only): creative, curious, irreverent, impulsive, invents absurd theories that sometimes hit the truth, stubborn even when he starts to see he is wrong, generous and never cynical. His hood ears act his mood: upright V = normal; leaning forward = curious; one bent = doubt; flat back = sulking; stiff and straight together like antennae = "I have a theory"; drooping to the sides = disappointed.

COMPOSITION: expression sheet, 4 columns × 3 rows, cream paper, full body in every cell, notched left ear, red deck box in pocket and mustard sneakers visible in all 12:
1 excited, arms open, big smile · 2 "I have a theory", finger up, on tiptoe, ears like antennae · 3 curious, leaning forward, big eyes · 4 doubt, one ear bent, scratching the hood, crooked mouth · 5 stubborn, arms crossed, eyes shut, cheeks puffed, ears flat back, turned sideways · 6 realising mid-sentence he is wrong: still pointing but the finger droops, fixed smile, eyes sliding sideways · 7 drama, lying on his back on the floor, arms spread · 8 surprise, ears shooting up, jumping · 9 mischievous, hands behind his back, sly side smile · 10 disappointed, shoulders down, ears drooping · 11 speech, standing on a chair, one arm up, mouth wide open · 12 calm silent win, ears perfectly straight, quiet eyes, still.

[ESTILO]

ORIGINALITY: no existing comic characters, no copy of the earlier hood reference.
```

## D · A dupla (16:9)

```
VISUAL REFERENCE: the attached approved sheets of Cojac and Bizonho. Keep both exactly as drawn. Do not redesign.

CHARACTERS:
[COJAC]
[BIZONHO]

COMPOSITION: one landscape sheet with 5 small scenes on cream paper, same scale in all:
1 height chart: Bizonho standing next to Cojac lying down (eyes almost level), and next to Cojac sitting (Cojac taller) · 2 at the kitchen table: Bizonho sitting on a chair holding cards, Cojac lying ON the table facing him, simple rectangles for cards between them · 3 serious argument: Bizonho standing on the chair, Cojac sitting, eye to eye · 4 walking: Bizonho walks with his binder under his arm, Cojac walks beside him on four legs, wings folded · 5 silhouettes of both in solid black, still instantly readable (trapezoid with lappets and wings; triangle with two long ears).

[ESTILO]
```

## E · Tirinha (um pedido por quadro, 4:5)

Abrir uma conversa nova, anexar as mestras B e C, colar a mensagem-base, esperar «READY» e depois enviar **um quadro por mensagem**. A linha de cada quadro tira-se da coluna «Composição» da ficha da tira (por exemplo `TIRINHAS_EXEMPLO.md`) e do fundo do `roteiro.json`.

**Mensagem-base:**
```
You will draw ONE 4-panel comic strip, one panel per message, with the two characters in the attached approved sheets. Do not redesign them.

CHARACTERS:
[COJAC]
[BIZONHO]

FORMAT OF EVERY PANEL: vertical 4:5 (1000 × 1182 px). One flat background colour filling the whole panel (the colour I give you). Characters full body, large, in the LOWER 62% of the panel. Leave the TOP 38% EMPTY (only the flat background) because speech balloons will be added later by another tool. Cojac on the left and Bizonho on the right unless I say otherwise. Setting: at most 3 to 5 lines (table edge, chair silhouette, one object). No panel border.

[ESTILO]

NARRATIVE NOTE: I will only describe the situation and the acting. I will NOT send dialogue and you must not invent any. Draw no text at all.

Reply only "READY".
```

**Pedido por quadro (modelo):**
```
Panel <n>. Background: flat <colour name and hex>. <Composition line from the strip sheet>. Cojac expression: <C code and description>. Bizonho expression: <B code, ear code and description>.
```

**Exemplo (T01, quadro 2):**
```
Panel 2. Background: flat orange #EFA94A. Closer shot. Cojac lying on the kitchen table on the left, looking at a huge shopping bag with suspicious eyes (lids 85% closed, pupils to the side). Bizonho on the right hugging the bag with one arm, the other hand with one finger up, ears stiff and straight like antennae, on tiptoe.
```

## F · Montagem do carrossel (Claude; sem gerador de imagem)

```
Objetivo: montar o carrossel da tira <ID> segundo cojac-bizonho/MODELO_CARROSSEL.md, sem créditos.
1. Confirmar que existem cojac-bizonho/carrosseis/<tira>/roteiro.json (texto aprovado pelo fundador) e q1.png–q4.png (artes aprovadas, sem texto).
2. Conferir o texto: é exatamente o da ficha aprovada; nada se reescreve. Regras citadas conferidas no Oracle e nas Regras Abrangentes, com fonte na ficha.
3. Marca: o script põe o símbolo do BINDER (comum/marcas/binder_simbolo.png, sem edição) e o nome da série no cabeçalho. Sem logótipo de Magic (decisão do fundador de 06/12, 01:59).
4. Correr: python3 -I cojac-bizonho/carrosseis/montar.py cojac-bizonho/carrosseis/<tira> <saída> final --fonte <fonte aprovada>
   (modelo A = 5 slides; --modelo B = uma página 2×2).
5. Verificar no tamanho de telemóvel: balões legíveis (≥ 40 px em qualquer slide), rabichos para a boca certa, ordem de leitura, nada importante nas zonas mortas (contador em cima à direita, 40 px laterais), o cabeçalho igual em todos os slides, a página 1 a dizer «Magic» pelos três sinais de MODELO_CARROSSEL.md §4.
6. Entregar slides + legenda (com «Conteúdo de fã não oficial. Magic: The Gathering é marca da Wizards of the Coast.»), comentário fixado, texto alternativo e fontes. Nada se publica sem o fundador.
```

## Erros que obrigam a refazer

- Cojac sem rosto humano, sem nemes, sem barbicha, sem asas ou sem cauda; com tronco ou braços humanos; de pé nas patas de trás.
- Bizonho sem capuz, sem entalhe na orelha esquerda, sem a caixa de deck, ou com macacão, camisola às riscas ou cabelo espetado.
- Escala diferente da do bloco PERSONAGENS.
- Qualquer texto, letra, balão, logótipo ou arte real de carta dentro da imagem.
- Traço que lembre um autor ou uma tira existente.
