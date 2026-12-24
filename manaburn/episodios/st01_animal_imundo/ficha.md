# MB-ST01 · Story «Feliz Natal, seu animal imundo»

- **Frente · formato:** Mana & Burn · Story 9:16, 8,1 s, 1080×1920, 30 fps, **sem faixa de áudio**
- **Pedido do fundador (24/12/2026 23:21, Lisboa):** story engraçado com o áudio do Reel https://www.instagram.com/reel/DhVR9K0Shdp/
- **Estado:** EM PRODUÇÃO; vídeo entregue, falta pôr o áudio no Instagram, aprovar e publicar
- **Piada:** o amigo baixa o Ragavan no turno 1 e o Burn, de gorro, responde com 20 Lightning Bolts (60 de dano num 2/1)
- **Pauta:** `memoria.py pauta --objeto "Ragavan, Nimble Pilferer"` → LIVRE. «Birds of Paradise» estava bloqueada (MB-VIT04)

## Áudio
Dublagem brasileira de «Esqueceram de Mim 2» (cena do filme de gângster). É de terceiros: não foi descarregado nem está no vídeo; põe-se no Instagram.
Tempos medidos pelo vidIQ, margem de ±0,1 s segundo a própria análise, não conferidos com a faixa: fala 0,0–2,4 · rajada 2,4–3,6 · riso 3,9–4,8 · «E um feliz ano novo» 4,9–6,6 · último tiro 7,0 · fim 8,1. Mudar a constante `A` do `story.js` ressincroniza a imagem (e os tempos do `data.js`, a boca).

## Cartas (Scryfall, 24/12/2026)
- Ragavan, Nimble Pilferer, MH2 138, 2/1, arte de Simon Dominic
- Lightning Bolt, CLU 141, 3 de dano, arte de Christopher Moeller
- 20 cópias é exagero cômico, não é deck legal

## Desvios
- Gorro de Natal no Burn e planos em preto e branco: só neste Story, alusão à cena do áudio
- Lightning Bolts por cima da carta: é a piada; a carta aparece limpa e inteira nos primeiros 2,4 s
- Sem fecho do scanner, como os outros Stories da casa

## Reproduzir
Cópia de `manaburn/` fora do repositório com os `.js` e o `cap.py` desta pasta; `cards/ragavan.png`, `cards/bolt.png` (Scryfall PNG) e `cards/bolt_s.png` (372×520); `python3 kit/vitrine/aura_quadros.py cards/aura 30 15 vermelho=cards/ragavan.png:7`; no `index.html`, acrescentar `${window.GORRO||""}` depois de `${mouth}${sweat}` no `burnFace` e `<script src="story.js"></script>` antes de `</body>`; `python3 cap.py fr` e ffmpeg a 30 fps.

## Textos
- Autocolante: enquete «Exagerou?» · «Exagerou» / «Faltou um»
- Texto alternativo: Burn, de gorro de Natal, dispara 20 Lightning Bolts contra um Ragavan, Nimble Pilferer. Mana olha para ele em silêncio.

Custos: 0 créditos do ElevenLabs, 25 do vidIQ (análise do Reel).
Vídeo: `/mnt/project-files/manaburn/st01/`
