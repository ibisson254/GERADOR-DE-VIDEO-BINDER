# Contra & Ficha (proposta) · prompts para o app Gemini

**Estado: PROPOSTA.** O estúdio não gastou créditos. O fundador gerou a 04/12/2026 as primeiras folhas no Gemini (mestra e expressões de cada personagem) e pediu-as **em estilo nanquim**. Revisão de 04/12/2026: todos os prompts passam a exigir nanquim de tira de jornal, e há quatro prompts novos (R1 a R4) para refazer as folhas que já existem, usando-as como referência de forma. Nenhuma imagem é master aprovada enquanto o fundador não escrever a aprovação.

Os prompts estão em inglês porque o modelo os segue melhor. **Cada prompt é autónomo**: traz a descrição completa da personagem, o estilo e o contrato de saída. Os nomes dos personagens ficam fora dos prompts de propósito, para o modelo não os escrever na imagem.

## 0. Primeiro: refazer em nanquim as folhas que já existem (R1–R4)

| Prompt | Folha | Anexar | Ficheiro a guardar |
|---|---|---|---|
| **R1** | Esfinge · mestra | a folha de 4 vistas da esfinge gerada a 04/12 | `R1_esfinge_mestra_nanquim.png` |
| **R2** | Esfinge · expressões | a folha de 12 expressões da esfinge | `R2_esfinge_expressoes_nanquim.png` |
| **R3** | Coelho · mestra | a folha de 4 vistas do coelho | `R3_coelho_mestra_nanquim.png` |
| **R4** | Coelho · expressões | a folha de 12 expressões do coelho | `R4_coelho_expressoes_nanquim.png` |

Uma conversa nova para cada folha. Anexar a imagem, colar o prompt inteiro e gerar. O prompt pede primeiro a **versão a preto e branco** (só nanquim sobre papel). Quando o traço estiver bom, na mesma conversa pedir a versão a cor com esta frase:

```
Now make the color version of this exact drawing: keep every ink line identical and add only the flat, slightly faded spot colors from the character description under the ink, slightly off-register like an old newspaper print. No shading, no gradients.
```

Aprovar primeiro R1 e R3, que são as mestras. R2 e R4 podem correr em paralelo, em conversas novas, com a R1 ou a R3 aprovada anexada também.

## 1. Folhas novas de raiz (A–F), já em nanquim

| Passo | Prompt | Conversa | Anexos | Ficheiro a guardar |
|---|---|---|---|---|
| 1 | **A** Esfinge · imagem-mestra | nova | nenhum (ou a R1 aprovada) | `A_esfinge_mestra.png` |
| 2 | **C** Coelho · imagem-mestra | nova | nenhum (ou a R3 aprovada) | `C_coelho_mestra.png` |
| 3 | **B** Esfinge · expressões | nova | mestra da esfinge aprovada | `B_esfinge_expressoes.png` |
| 4 | **D** Coelho · expressões | nova | mestra do coelho aprovada | `D_coelho_expressoes.png` |
| 5 | **E** Dupla | nova | as duas mestras aprovadas | `E_dupla.png` |
| 6 | **F** Guia de consistência | nova | mestras e expressões aprovadas | `F_guia_consistencia.png` |

Com as R1–R4 aprovadas, A–D já não são precisos. Os próximos são E e F.

**Preparação:** usar o modelo de imagem mais alto do app Gemini no dia, na resolução máxima. Gerar até 3 variações de cada mestra e escolher uma. Se nenhuma servir, corrigir uma vez por texto («Keep everything identical, only fix …»). Se o rosto ou a silhueta mudarem, abrir conversa nova.

## 2. Usar a imagem-mestra como referência (todas as gerações seguintes)

1. **Abrir sempre uma conversa nova** para cada folha, anexar as mestras aprovadas e colar o prompt inteiro. Não confiar na memória do Gemini.
2. Logo a seguir ao prompt, na mesma mensagem, acrescentar esta frase:

```
The attached image(s) are the APPROVED MASTER of this character. Treat them as the single source of truth: copy the exact head shape, eye size and spacing, headdress or ears, body proportions, ink line quality and colors. Do not redesign, restyle, beautify or simplify. If the text above and the attached master disagree, the attached master wins.
```

3. Conferir cada resultado contra a mestra antes de aceitar: (a) asas e cauda da esfinge visíveis em todas as figuras; (b) corpo de leão, nunca tronco nem braços humanos; (c) olhos semicerrados só na esfinge; (d) entalhe sempre na orelha esquerda do coelho e visível em todas as figuras; (e) lenço dourado; (f) pernas curtas do coelho; (g) traço de pincel com variação de grossura, sem aspeto digital; (h) nenhum texto. Uma falha: pedir correção («Only fix X, keep everything else identical»). Duas falhas: conversa nova.
4. Para uma **tirinha** futura: anexar a folha E (dupla) e a folha de expressões da personagem que mais atua no quadro, descrever **um quadro por pedido** com a pose e o código de expressão da bíblia (`CONTEXTO.md` §3.4 e §4.4), e pedir fundo de papel liso. Os balões e as letras **nunca** são feitos pelo Gemini: entram na montagem.
5. Guardar os ficheiros com os nomes das tabelas e enviá-los ao Claude. Destino no repositório só depois de aprovados: `quadrinhos/kit/personagens/` (proposta; não versionar antes da aprovação).

---

## R1 · Esfinge · mestra em nanquim (16:9) · anexar a folha de 4 vistas de 04/12

```
Redraw a character MASTER SHEET in hand-inked newspaper comic style.

The attached image is an earlier draft of this character made by me. Use it ONLY as the reference for the design (shapes, proportions, poses, layout of the sheet and expressions). REDRAW the whole sheet from scratch in the ink style below; do not trace its clean digital lines and do not keep its flat digital look. Keep the same number of figures, the same order and the same poses, and fix the mistakes listed under CORRECTIONS.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

CORRECTIONS (apply all):
1. Show the small folded wings in ALL four views (in the two front views and the three-quarter view, the wing tips show above both shoulders), not only in the side profile.
2. Show the tail with its tuft in ALL four views (in front views it curls around the side of the body, tuft resting on the ground).
3. The false beard is plain (remove the zigzag pattern).
4. Keep the face, the half-lidded eyes and the headdress shape exactly as in the reference.
5. Remove the color swatches. No text.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## R2 · Esfinge · expressões em nanquim (4:3) · anexar a folha de 12 expressões de 04/12

```
Redraw a character EXPRESSION SHEET in hand-inked newspaper comic style.

The attached image is an earlier draft of this character made by me. Use it ONLY as the reference for the design (shapes, proportions, poses, layout of the sheet and expressions). REDRAW the whole sheet from scratch in the ink style below; do not trace its clean digital lines and do not keep its flat digital look. Keep the same number of figures, the same order and the same poses, and fix the mistakes listed under CORRECTIONS.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

CORRECTIONS (apply all):
1. The SAME body in all 12 portraits: the lion body lying in the sphinx pose, seen from the front-three-quarter, head and front paws visible. Never a human torso, never human arms or hands. In the reference, portraits 5, 6, 7, 9, 10 and 11 (counting left to right, top to bottom) wrongly show a human chest and arms: redraw them on the lion body, with the gesture done by the front paws (5: paws pressed together on the ground; 6 and 11: one front paw crossed over the other on the ground; 9: chin resting on both front paws).
2. Small folded wings visible in EVERY portrait (tips above the shoulders); they only open in 7 (surprise) and puff up in 8 (disguised fear).
3. Tail tuft visible in EVERY portrait beside the body.
4. Portrait 3: only ONE eyebrow clearly raised high, the other flat.
5. Portrait 12: eyes closed in a downward curve, tiny smile on one corner.
6. Keep all other faces as in the reference. No numbers, no text.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 4:3.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## R3 · Coelho · mestra em nanquim (16:9) · anexar a folha de 4 vistas de 04/12

```
Redraw a character MASTER SHEET in hand-inked newspaper comic style.

The attached image is an earlier draft of this character made by me. Use it ONLY as the reference for the design (shapes, proportions, poses, layout of the sheet and expressions). REDRAW the whole sheet from scratch in the ink style below; do not trace its clean digital lines and do not keep its flat digital look. Keep the same number of figures, the same order and the same poses, and fix the mistakes listed under CORRECTIONS.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

CORRECTIONS (apply all):
1. Neutral eyes: calm and attentive, upper eyelid covering only 20% of the eye; NOT sleepy, NOT half-lidded (in the reference the eyes are too sleepy).
2. Compact pear body: the belly is the widest part, legs SHORT and stubby (the reference legs are too long and thin). Keep the long ears.
3. The V notch stays on HIS LEFT ear: on the viewer's right in the front and three-quarter views, on the viewer's left in the back view, visible in the side view if that ear shows.
4. Keep the gold neckerchief and the cotton tail exactly as in the reference.
5. Keep the three small heads with ear positions. Remove the color swatches. No text.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## R4 · Coelho · expressões em nanquim (4:3) · anexar a folha de 12 expressões de 04/12

```
Redraw a character EXPRESSION SHEET in hand-inked newspaper comic style.

The attached image is an earlier draft of this character made by me. Use it ONLY as the reference for the design (shapes, proportions, poses, layout of the sheet and expressions). REDRAW the whole sheet from scratch in the ink style below; do not trace its clean digital lines and do not keep its flat digital look. Keep the same number of figures, the same order and the same poses, and fix the mistakes listed under CORRECTIONS.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

CORRECTIONS (apply all):
1. The V notch on HIS LEFT ear must be visible in ALL 12 figures, always on the same ear (in the reference it disappears in several figures).
2. Compact pear body with short legs in all 12 figures, same size and proportions in all of them.
3. Neckerchief always the same gold shape (in color versions always #D9A441, never khaki).
4. Figure 4 (polite disapproval): ears flat back against the head, not drooping; it must not look like figure 10 (disappointment, ears drooping).
5. Figure 9 (satisfaction at being right): eyes closed and a SMALL CLOSED smile, not an open laugh.
6. Figure 1 neutral: calm eyes, 20% eyelid, not sleepy.
7. Keep all other poses as in the reference. No numbers, no text.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 4:3.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## A · Esfinge · imagem-mestra (16:9)

```
Create the MASTER REFERENCE SHEET (turnaround) of an original comic-strip character.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT: four full-body views of the SAME character, side by side, same scale, all standing on one invisible ground line, generous spacing, neutral bored expression (eyelids 60% closed, eyebrows flat, mouth a short straight line):
1. Front view, lying in the sphinx pose.
2. Three-quarter view, lying in the sphinx pose.
3. Side profile (facing right), lying in the sphinx pose, showing the full body length (1.7 H), the folded small wings and the tail with the tuft.
4. Front view, sitting upright like a cat (1.4 H tall), front paws together.

ELEMENTS THAT MUST NEVER CHANGE: simplified nemes headdress with broad alternating bands; small folded wings (0.4 H) visible in all four views; tail with tuft visible in all four views; half-lidded neutral eyes with independent eyebrows; short trapezoid false beard; tail tuft; grey-blue body color; ink style.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## B · Esfinge · folha de expressões (4:3) · anexar a mestra aprovada

```
Create an EXPRESSION SHEET of an original comic-strip character. I attached the approved master sheet of this character: copy its exact anatomy, proportions, colors and line weight. Do not redesign anything.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT: a 4 x 3 grid of 12 head-and-shoulders portraits (head, headdress, front paws visible), same size, same camera distance, three-quarter view facing right, each portrait clearly separated by empty space (no panel borders, no numbers). Only the eyelids, eyebrows, mouth, paws, wings and tail tip change. Eyelid scale: P1 = 60% closed (neutral), P2 = 85% closed (suspicious), P3 = fully open (only for real surprise).
Row 1:
1. Habitual boredom: eyelids P1, eyebrows flat and low, mouth short straight line, front paws resting forward.
2. Distrust: eyelids P2 with pupils glancing sideways, both eyebrows angled down toward the center, mouth pressed to one side, head pulled back slightly.
3. One raised eyebrow: eyelids P1, ONLY the eyebrow nearer to the viewer raised high, the other eyebrow completely unchanged, mouth straight.
4. Sarcasm: eyelids P1, one eyebrow slightly raised, half smile on one side, one front paw lifted a little as if asking to speak.
Row 2:
5. Contained irritation: eyelids P2, eyebrows knotted together, mouth a thicker closed line, tail tip bristling, paws pressed together.
6. Intellectual superiority: eyelids P1 looking down his nose, head tilted back, tiny closed smile, front paws crossed one over the other.
7. Genuine surprise: eyelids P3 fully open, both eyebrows very high, small "o" mouth, wings opening slightly.
8. Disguised fear: face pretends to be calm (eyelids P1 forced, small pupils, flat eyebrows, straight mouth) BUT the wings are puffed up and the tail is wrapped around his body.
Row 3:
9. Frustration after losing: eyelids P2 looking down, eyebrow ends drooping, crooked downturned mouth, chin resting on his front paws, wings drooping.
10. Awkward silence after realizing he was wrong: eyelids P1, pupils fixed on nothing, one eyebrow trembling halfway, minimal mouth line, one small sweat drop, frozen.
11. Smile of someone who predicted everything: eyelids P1, eyebrows relaxed and slightly high, wide closed smile, chest out, paws crossed, tail curled like a hook.
12. Discreet satisfaction after a perfect answer: eyes closed in a downward curve, relaxed eyebrows, one corner of the mouth up by a hair, wings adjusting like someone fixing a cape.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 4:3.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## C · Coelho · imagem-mestra (16:9)

```
Create the MASTER REFERENCE SHEET (turnaround) of an original comic-strip character.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT: four full-body views of the SAME character, side by side, same scale, standing on one invisible ground line, generous spacing, neutral expression (serene and attentive: ears both up straight in a slight V, small closed smile, hands together in front of the belly):
1. Front view.
2. Three-quarter view.
3. Side profile facing left, showing the cotton tail, the long flat feet and the ear notch.
4. Back view, showing the knot of the neckerchief is in front (only the triangle edge visible from behind) and the cotton tail.
To the right of the four figures, three small identical heads of him in front view showing ONLY the ear positions: (a) both ears straight up in a slight V, (b) one ear up and one ear folded in the middle, (c) both ears drooping down to the sides.

ELEMENTS THAT MUST NEVER CHANGE: upright pear silhouette; long ears 0.6 H with the V notch on HIS LEFT ear; gold neckerchief; calm eyes with 20% lid; white body with black ink outline; ink style.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## D · Coelho · folha de expressões (4:3) · anexar a mestra aprovada

```
Create an EXPRESSION SHEET of an original comic-strip character. I attached the approved master sheet of this character: copy its exact anatomy, proportions, colors and line weight. Do not redesign anything.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT: a 4 x 3 grid of 12 full-body poses (he is small, so show him whole), same size, same camera distance, three-quarter view facing left, each pose clearly separated by empty space (no panel borders, no numbers). Only the ears, eyes, eyebrows, mouth, arms and posture change. Ear code: O1 both up in a slight V; O2 both up leaning forward; O3 one up, one folded in the middle; O4 both flat back against the head; O5 both rigid, straight and close together like antennas; O6 both drooping down to the sides.
Row 1:
1. Natural friendliness: O1, round calm eyes, small closed smile, hands together in front of the belly.
2. Curiosity: O2, eyes wide with big pupils, nose twitching, leaning forward, one hand under the chin.
3. Doubt: O3, one eye narrower than the other, crooked mouth, head tilted 15 degrees.
4. Polite disapproval: O4, half-lidded eyes looking straight at us, flat mouth, hands behind the back.
Row 2:
5. Determination: O5, short eyebrows lowered, firm mouth, feet apart, chest forward.
6. Stubbornness: O5 tilted slightly back, eyes closed, cheeks puffed, arms crossed, body turned half away.
7. Surprise: both ears shooting straight up and stretched, eyes very wide, small "o" mouth showing the two front teeth, feet a little off the ground.
8. Controlled impatience: O4, half-lidded eyes, stiff polite smile, tapping one foot (small motion lines), arms folded.
Row 3:
9. Satisfaction at being right: O1 with tiny vibration lines at the ear tips, eyes closed, small smile, hands together, chest slightly puffed.
10. Disappointment: O6, eyes looking down, mouth turned down, shoulders dropped.
11. Distrust: one ear O4 and the other O1, narrow eyes glancing sideways, mouth to one side, half a step back.
12. Silence of someone who just dismantled an argument: O1 perfectly straight, calm open eyes looking at the viewer, flat mouth, completely still, hands together.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 4:3.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## E · Dupla (16:9) · anexar as duas mestras aprovadas

```
Create a DUO REFERENCE SHEET of two original comic-strip characters together. I attached the approved master sheets of both: copy their exact anatomy, proportions, colors and line weight. Do not redesign anything. Keep the scale between the two identical in every pose.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT: one wide sheet with 4 pairs, left to right, separated by empty space, all on the same ground line:
1. SCALE LINE-UP: both in neutral expression, sphinx lying in the sphinx pose on the left facing right (height H), rabbit standing on the right facing left with ears up (1.35 H, slightly taller than the lying sphinx). Add a faint thin horizontal pencil guide line at height H behind both (no numbers).
2. EYE TO EYE: sphinx sitting upright like a cat (1.4 H), rabbit with ears rigid (determination). They stare at each other at the same eye level, a few centimetres apart.
3. ANTICIPATION VS RULE: the sphinx lying with half-lidded eyes, one front paw raised as if saying "in response", smug half smile; the rabbit politely raising one finger as if quoting a rule, ears straight up, calm.
4. BOTH FROZEN: sphinx frozen with a small sweat drop and wings puffed (disguised fear); rabbit frozen with one ear folded (doubt). Both looking at the same empty spot outside the sheet on the right.
SILHOUETTE TEST: the sphinx must read as a horizontal trapezoid with flaps, the rabbit as a vertical pear with two antennas, even if filled black.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

## F · Guia de consistência (16:9) · anexar mestras e expressões aprovadas

```
Create a CONSISTENCY GUIDE sheet for two original comic-strip characters. I attached the approved master sheets and expression sheets of both: copy their exact anatomy, proportions, colors and line weight. Do not redesign anything.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

LAYOUT (one large sheet, clean, organized in clearly separated zones, no text, no numbers, no letters; only simple pictograms are allowed: a small green check mark and a small red cross):
ZONE 1 (top left) — PROPORTIONS: both characters in neutral pose side by side on the ground line, with thin light-blue construction guides: horizontal lines at the sphinx height H, at 0.75 H (rabbit body top) and at 1.35 H (rabbit ear tips); simple construction shapes drawn lightly over them (trapezoid + loaf for the sphinx, circle + pear + two long ovals for the rabbit).
ZONE 2 (top right) — SILHOUETTES: the same two neutral poses filled solid black, then the same two again very small (as on a phone screen), showing they are still distinct.
ZONE 3 (middle left) — BODY RULES: the sphinx in front view with wing tips above both shoulders and the tail tuft beside the body (correct) next to the same view without wings and tail (wrong, red cross); the rabbit with calm eyes (correct) next to the rabbit with sleepy half-lidded eyes (wrong, red cross).
ZONE 4 (middle right) — LINE WEIGHT: one short sample of the thick outer contour line and one of the thin inner line (2:1 ratio), plus a sample of the only allowed hatching (3 to 5 short parallel strokes).
ZONE 5 (bottom) — CORRECT VS WRONG: a row of seven small pairs. In each pair, the left figure is correct (green check under it) and the right figure shows the mistake (red cross under it):
 a) sphinx headdress with plain broad bands (correct) vs headdress with a cobra, jewels and a crown (wrong);
 b) sphinx small folded wings (correct) vs huge open epic wings (wrong);
 c) sphinx half-lidded small eyes (correct) vs big round oval eyes (wrong);
 d) rabbit ear notch on HIS LEFT ear (correct) vs notch on the other ear (wrong);
 e) rabbit with only the gold neckerchief (correct) vs rabbit with clothes, waistcoat and pocket watch (wrong);
 f) rabbit upright pear body on short legs (correct) vs lanky rabbit with long thin legs (wrong);
 g) sphinx gesturing with a lifted front paw (correct) vs sphinx with a human torso and crossed human arms (wrong).

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 16:9.
- Background: perfectly flat, uniform cream paper color #F4EFE3, no texture, no gradient, no scenery, no props unless requested.
- Absolutely NO text, letters, numbers, labels, captions, speech balloons, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Every figure on the sheet has exactly the same anatomy, proportions, line weight and colors. Do not mix expressions on one figure. Do not change anatomy between figures.
```

---

## 4. Tirinhas desenhadas de raiz

Um pedido por tirinha, numa conversa nova, com a folha E (dupla) ou as duas mestras aprovadas anexadas. O Gemini desenha só os quadros, sem balões; os balões e as letras entram na montagem (`quadrinhos/tirinhas/<id>/`).

### V2 · tiras de 4 quadros (C01 «Exige cérebro», C02 «É simples») · anexar as mestras aprovadas

Formato v2 (05/12/2026). Uma conversa nova por tira: colar a mensagem-base, esperar «READY» e depois mandar **um quadro por mensagem**. O Gemini desenha sem texto; os balões e as letras entram na montagem (`quadrinhos/carrosseis/v2_tiras/montar.py`).

```
You will draw ONE newspaper comic strip, panel by panel, with the two characters in the attached master sheets. Do not redesign them.
- CONTRA: a small blue sphinx, lion body lying down in a loaf pose, blue-and-cream nemes headdress with broad bands, small wings and a tail with a tuft always visible, half-closed calm eyelids. Never a human torso.
- FICHA: a small white rabbit standing upright, pear-shaped body, short legs, V notch on his left ear, gold scarf, calm eyes.
STYLE of every panel: classic hand-inked newspaper Sunday strip. Confident brush outline (outer contour thicker than inner lines), flat colours with no gradients, one flat background colour filling the whole panel, a thick black panel border, a cream paper margin around it, light paper grain. Full-body character, large, centred, standing on the bottom of the panel with a few short horizontal ink strokes as a shadow and one small tuft of grass. Simple, clean, expressive faces. Leave the top third of the panel empty for a speech balloon that will be added later.
Format: vertical 4:5, 1080 × 1350. Draw NO text, letters, balloons, logos or signatures.
Reply only «READY».
```

C01 «Exige cérebro»:

```
Panel 1: flat warm yellow background. CONTRA alone, lying in loaf pose, eyes half closed, a smug little smile, chin up.
Panel 2: flat orange background. CONTRA alone, same pose, one front paw raised palm-up in a dismissive gesture, smug grin.
Panel 3: flat sage green background. FICHA on the left, standing with arms crossed and a calm half smile; CONTRA on the right, smaller, eyes wide open in shock, mouth a small «o», wings popped up.
Panel 4: flat dusty pink background. CONTRA alone, sitting up, both front paws on his cheeks, sad worried eyebrows, looking down.
```

C02 «É simples»:

```
Panel 1: flat light blue background. FICHA alone, standing straight, paws together in front of the belly, calm confident smile.
Panel 2: flat warm yellow background. FICHA alone, three-quarter view, one fist raised at chest height, determined grin.
Panel 3: flat sage green background. CONTRA on the left in loaf pose with front paws crossed, calm knowing smile; FICHA on the right, a paw on his chin, eyes to the side, thinking, mouth closed.
Panel 4: flat orange background. FICHA alone, ears drooping down to the sides, sad eyebrows, small frown, arms hanging.
```

### C01 v1 (recusado a 05/12, só registo) · carrossel «Aggro é só bater?» (9 slides 4:5) · anexar as mestras aprovadas

Formato carrossel, um quadro por slide (pedido do fundador, 04/12/2026). Uma conversa nova: colar a mensagem-base, esperar «READY», depois enviar **um slide por mensagem**, copiando cada linha da segunda caixa. As falas entram depois na montagem (`quadrinhos/carrosseis/c01_aggro_combo/`).

```
You will draw a comic-strip CAROUSEL: 9 separate single-panel images, one per request, all in the same style, same characters, same camera and same scale. This first message sets the rules; after you reply "READY", I will send one request per image ("Slide N: ..."). Draw ONLY the requested slide each time. If master sheets of the characters are attached, copy their exact design, proportions and ink line quality.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

STAGING (identical in all 9 slides): vertical 4:5 single panel. A game-store table seen from the front, drawn as one simple wobbly horizontal ink line about 12% above the bottom edge. The sphinx lies on the LEFT, facing right. The rabbit stands on the RIGHT, facing left. Same camera distance and same scale in every slide: the lying sphinx is about 37% of the image height, the rabbit with ears up about 53%. Leave the TOP 40% of every slide as EMPTY paper for speech balloons added later (do not draw balloons). Props are simple: playing cards are plain rounded rectangles with an empty inner frame (no card art, no text); creature tokens are small flat white ovals.

OUTPUT CONTRACT (every slide):
- ONE image per request, highest resolution available, aspect ratio 4:5.
- Background: cream paper #F4EFE3, nothing but the table line and the requested props.
- Absolutely NO text, letters, numbers, speech balloons, captions, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.

Reply only "READY".
```

Pedidos, um por mensagem:

```
Slide 1: the sphinx bored and dismissive, eyelids 60% closed, looking at the rabbit from the corner of his eye. The rabbit offended: hands on hips, one ear flat back, the other up, frowning.

Slide 2: the rabbit determined, fists at his sides, ears rigid and straight up. The sphinx superior: head tilted back, looking down his nose, front paws crossed on the table.

Slide 3: three cards lie in a row on the table in front of the sphinx; he looks at them concentrated, one eyebrow raised, one front paw touching a card. The rabbit curious, hand under his chin, calmly looking at the sphinx (he is counting).

Slide 4: five small white token ovals in front of the rabbit, three of them pushed forward. The rabbit calm and polite, hands together. The sphinx suspicious: eyelids 85% closed, eyebrows angled down.

Slide 5: the same tokens. The rabbit calm, a tiny polite smile. The sphinx frozen in awkward silence: pupils fixed on nothing, one small sweat drop, wings slightly puffed.

Slide 6: no props. The rabbit laughing smugly, eyes closed, hands on his chest, tiny vibration lines at the ear tips. The sphinx lifts one front paw a little, sly half smile: a challenge.

Slide 7: three cards in a neat row in front of the sphinx. The sphinx with eyes closed in a downward curve, tiny satisfied smile, wings settling like a cape. The rabbit with both ears drooping down to the sides, disappointed, looking at the floor.

Slide 8: no props. Both calmer, looking at each other: the sphinx with relaxed half-lidded eyes and a small knowing smile, paws crossed; the rabbit calm, ears up, hands together.

Slide 9: a small deck of cards between them. The rabbit with arms crossed, one ear bent sideways, polite stiff smile (house rule). The sphinx bored again, eyelids 60% closed, looking away.
```

### T2 · «Sete terrenos» (4:5, 2 × 2) · anexar as mestras aprovadas

```
Draw ONE four-panel newspaper comic strip in hand-inked style, laid out as a 2 x 2 grid of equal panels with hand-drawn black ink panel borders, on a vertical 4:5 page. Two recurring original characters. If master sheets of the characters are attached, copy their exact design, proportions and ink line quality.

CHARACTER 1 — "the blue sphinx" (original character, adult male, small and compact):
- Body: compact lion body with no visible muscles, slightly hunched back, round paws with 3 toe lines and no claws. Default pose: lying in the classic sphinx pose ("loaf"): belly on the ground, both front legs stretched forward in parallel, head up.
- Unit H = his height in that lying pose (ground to top of headdress). Body length 1.7 H without tail. Head with headdress 0.55 H tall. When sitting upright like a cat he is 1.4 H tall. He never stands on his hind legs.
- Face: a SIMPLIFIED HUMAN face (not a lion face): wide forehead, small eyes, nose drawn as one simple angle, mouth as one short line, no lips, no teeth. A short straight trapezoid false beard under the chin, plain, with no pattern.
- Eyes: small, the pupil is a black half-moon under a thick straight upper eyelid. NEUTRAL STATE = eyelids 60% closed (bored, half-lidded). Never big oval eyes.
- Eyebrows: two thick short separate dashes that move independently.
- Headdress: a simplified Egyptian nemes cloth: trapezoid shape over the head with two wide flaps falling beside the face down to the shoulders. Broad alternating horizontal bands on the two flaps and radiating bands on the top, in the SAME stripe pattern as the attached reference whenever a reference is attached. No cobra, no jewels, no crown, no gold ornaments.
- Wings: SMALL, folded on the back like a short cape, length 0.4 H, drawn as 3 large feathers by outline only, no fluff. Not an epic winged lion.
- Tail: lion tail 0.8 H long ending in a dark brush-shaped tuft.
- WINGS AND TAIL ARE VISIBLE IN EVERY FIGURE, in every view and every expression: in front and three-quarter views the folded wing tips show above the shoulders on both sides and the tail curls around the side of the body so the tuft is visible on the ground.
- He is always a four-legged lion body: NEVER a human torso, NEVER human arms or hands. Gestures are made with the front paws only (one paw lifted, paws crossed on the ground, chin resting on the paws).
- Colors: body and face dusty grey-blue #9DB4CF with flat shadow #7F98B8; headdress stripes alternate deep blue #2F4F8F and cream #F2E6C8; tail tuft and false beard #2F4F8F; eye whites = paper, pupils black. In black-and-white versions: the deep-blue bands become solid black ink, the body stays paper with ink outline.
- Personality to convey: tired of everyone, but intellectually alert; dry, sarcastic, never aggressive, never a villain.

CHARACTER 2 — "the white rabbit" (original character, adult male, small and compact):
- Always stands upright on his hind legs. Silhouette: a compact pear (the belly is the widest part) on SHORT stubby legs, with two long ears like antennas. Not lanky, no long thin legs.
- Unit H = the height of the blue sphinx lying down (if the sphinx is not in the image, use: head 0.35 H, body 0.4 H). Body plus head 0.75 H tall; with ears up 1.35 H; with ears dropped 0.8 H. Body width 0.4 H.
- Head: round with full cheeks. Ears: long (0.6 H each), wide, rounded tips, pink inside. HIS LEFT EAR (on the viewer's right when he faces us) has a small V-shaped notch near the tip. The notch never changes ear and is visible in EVERY figure (also when the ear is folded or drooping).
- Eyes: round, medium, black pupil with one small white highlight; the upper eyelid covers only 20% of the eye: calm and attentive, NOT sleepy and NOT half-lidded (half-lidded eyes belong only to the other character), not naive, not cute-baby. Small short eyebrow dashes.
- Nose: small rounded triangle; mouth: short "Y". Front teeth only show when surprised.
- One accessory only: a GOLD neckerchief #D9A441, a triangle tied with a knot at the front, short tips. No other clothes, no glasses, no hat, no pocket watch.
- Tail: small cotton ball. Hands: round, 3 fingers. Feet: long and flat.
- Colors: body pure white #FFFFFF (it reads against the cream paper thanks to the black ink outline); flat cool-grey shadow #D8DCE3; inner ears and nose pink #F2B8B5; neckerchief #D9A441 (always this warm gold, never khaki or olive). In black-and-white versions everything stays paper with ink outline; the inner ears get no fill.
- Personality to convey: polite, organized, serene and alert, firm when needed. Not naive, not childish, not a mascot.

INK STYLE (the most important rule of this image):
- A traditional daily newspaper comic strip drawn by hand with a brush and a dip pen in black India ink (#1A1A1A) on cream paper, then scanned. It must look INKED BY HAND, not digitally drawn.
- Bold black brush outlines with clearly visible thick-and-thin variation: lines swell on curves and taper to a point at their ends; slightly wobbly, organic, a little imperfect; occasional tiny dry-brush breaks in the thickest strokes. The outer silhouette contour is about twice as thick as the inner detail lines.
- Spotted blacks: dark areas may be filled with solid black ink.
- Hatching only where needed: at most 3 to 5 short parallel pen strokes for the ground shadow. Never hatching or texture on the bodies.
- COLOR: make the BLACK-AND-WHITE version: pure black ink on cream paper, no color fills at all. (Only if a later message asks for the color version: keep the identical ink drawing and add a few flat, slightly faded spot colors under the ink, taken from the character description, printed slightly off-register like an old newspaper, no shading.)
- Never: gradients, airbrush, soft cel shading, glow, 3D render, clean vector lines of uniform width, realistic fur/feathers/scales, painterly card-illustration style, anime or manga style, corporate mascot look.
- Original characters. Do NOT imitate Calvin and Hobbes, Garfield, Snoopy/Peanuts, Mafalda, Disney, Watership Down, Alice in Wonderland or any Magic: The Gathering card art.

STAGING (same in all panels): a game-store table seen from the front, drawn as one simple wobbly horizontal ink line near the bottom of each panel. The sphinx lies on the LEFT in the sphinx pose, facing right. The rabbit stands on the RIGHT, facing left. Same scale in all four panels: the rabbit with ears up is slightly taller than the lying sphinx. Leave the TOP THIRD of every panel as EMPTY paper for speech balloons that will be added later (do not draw balloons).
Panel 1 (top left): seven playing cards lie face-up in a messy row on the table in front of the rabbit, each card drawn as a plain rounded rectangle with a tiny mountain doodle (no real card art, no text). The rabbit looks down at them, ears drooping to the sides, disappointed. The sphinx is bored, eyelids 60% closed.
Panel 2 (top right): the rabbit stands firm, fists at his sides, ears rigid and straight up like antennas, frowning: determined. The sphinx unchanged, one eyebrow slightly up.
Panel 3 (bottom left): the sphinx lifts one front paw a little as if asking to speak, with a sly half smile, half-lidded eyes. The rabbit listens calmly, ears up, hands together.
Panel 4 (bottom right): silence. The rabbit is frozen, ears slowly drooping halfway down, embarrassed, looking at the floor. The sphinx has his eyes closed in a downward curve and a tiny satisfied smile at one corner of the mouth, front paws crossed on the table. No sweat drops, no motion lines.

OUTPUT CONTRACT:
- ONE image, highest resolution available, aspect ratio 4:5.
- Background: cream paper #F4EFE3, no scenery beyond the table line and the cards.
- Absolutely NO text, letters, numbers, speech balloons, captions, logos, Magic: The Gathering symbols or card frames, signatures or watermarks.
- Both characters keep exactly the same anatomy, proportions and line weight in all four panels.
```

---

## 3. Erros que obrigam a refazer

- Traço limpo de vetor com a mesma grossura em todo o lado, degradê, sombreado suave, render 3D, estilo anime, estilo de ilustração de carta, estilo de mascote corporativa.
- Esfinge com cara de leão, juba, asas grandes abertas na neutra, coroa, cobra, joias, olhos grandes ovais, **tronco ou braços humanos**, **asas ou cauda que desaparecem** de uma figura para outra.
- Coelho de quatro patas, pelo realista, roupa (colete, casaco), relógio de bolso, óculos, **olhos sonolentos**, **pernas compridas**, **entalhe que some ou muda de orelha**, lenço caqui.
- Qualquer letra, número, balão, logótipo, símbolo de mana ou moldura de carta.
- Anatomia diferente entre figuras da mesma folha.
