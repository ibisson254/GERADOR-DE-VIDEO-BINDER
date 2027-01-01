# Ficha · LAMBE-LAMBE · LL-NP4 · «Quanto vale essa mítica?»

**Vale a v2 (01/01/2027, 17:12 UTC: verso oficial de Magic na pilha, pedido do fundador), 23,87 s. Falta o fundador ouvir, aprovar a versão exata e publicar.** Variável em teste: o TUBO como apresentador de uma demonstração do app.

## Identificação
- Frente: Lambe-lambe, série «Na prática» (LL-NP1 a NP3) · Reel 9:16 · demonstração do app (Pilar A) · público: colecionador do Brasil · métrica: toques no link e contas novas com a primeira carta.
- Pedido: fundador, 01/01/2027 16:21 (duas gravações do tutorial do TUBO no app); opção A e voz liberadas às 16:47 (`nucleo/DECISOES.md`).
- Originalidade: `memoria.py pauta` BLOQUEADA (MB-EP49, LL-CUR05, LL-R01, LL-NP3, LL-ECO01; com o tema geral, LL-ST01). Liberada pelo fundador com a gravação existente. Parente próximo: LL-R01 (mesma carta e gravação; ali o tema é carta repetida, aqui é adivinhar o valor).

## Gancho visual
1. Quadro 0: carta real, «Quanto vale essa mítica?» e o TUBO. 2. Objeto: Iron Man Armor (MSH 248). 3. Ação: a carta cresce; três valores aos 1,6 s. 4. Som: impacto e tiques. 5. Descoberta: o valor lido aos 8,0 s. 6. Promessa: o TUBO sabe a resposta. 7. Pagamento: R$ 15,00 no app. Nenhuma das três opções é a certa, para o «Errou» valer para todos.

## Roteiro definitivo (tempos medidos)
| Tempo | Imagem | Fala |
|---|---|---|
| 0–4,3 | carta, R$ 5 / 50 / 150, TUBO | Mítica do Homem de Ferro. Quanto vale? Chuta. |
| 4,3–5,6 | TUBO grande | Errou. Aponta a câmera. |
| 5,6–10,8 | scanner real, valor ampliado, Confirmar | Quinze reais de referência. |
| 10,8–13,6 | tela «Binder» do tutorial | Confirma, e ela entra no seu Binder. Com o valor da coleção. |
| 13,6–17,4 | pilha de cartas, «R$ ?» | E aquela pilha de cartas na sua casa? Essa eu ainda não calculei. |
| 17,4–20,0 | tela «Agora é com você» | Baixe o BINDER Vision. Link na bio. |
| 20,0–23,9 | fecho padrão | (música) |

## Fontes e evidências
`fontes.md`.

## Material e limites
- Telas do app: gravação do fundador de 01/01/2027 (tutorial do colecionador) e `comum/outro/scan/` (leitura real de 24/10/2026). O valor R$ 15,00 é o dessa data; o ecrã diz «VALOR DE MERCADO», a voz e a nota dizem «referência» (`PRODUTO.md`).
- Os quadros do scanner com a carta já reconhecida foram abrandados para acompanhar a fala: o vídeo não prova a velocidade da leitura e nenhum texto a promete.
- O círculo no Confirmar e a carta a entrar no ícone do Binder são animação nossa. A foto de perfil na barra do app está desfocada; os dados de teste ficaram fora do enquadramento. A pilha usa o verso oficial (`verso_oficial.png`, https://cards.scryfall.io/back.png, © Wizards of the Coast).
- A gravação da loja não foi usada (funções de loja congeladas).
- TUBO: o do app, sem redesenho; o LED segue a voz nova. Música: `oraculo/musica/tubo_tema.mp3` a partir de 4,6 s, ducking de 20 dB. Easter egg: 0.
- Voz: Antonio de Jesus, eleven_v4, atempo 1,10, uma geração, 266 créditos (`faixa_elevenlabs.txt`).

## Controlo de qualidade (`qc.json`, folha de contacto vista; o agente não ouve)
1080×1920, 30 fps, H.264 + AAC; −14,5 LUFS; pico −2,3 dBTP (P1 da ferramenta: o perfil Lambe-lambe pede < −6; aqui há voz e segue o alvo das séries, −14 LUFS e < −1 dBTP); fecho presente; sem corte lateral.
**Ouvir:** «Mítica», «Binder Vision», «Errou» e o ritmo das pausas.

## Ficheiros finais
- Vídeo final: `LL-NP4_FINAL.mp4` e capa: `LL-NP4_CAPA.png`, entregues ao fundador na conversa do projeto claude.ai «Binder Marketing» a 01/01/2027 (não versionados).
- Legenda, comentário fixado e texto alternativo nesta pasta.

## Montagem
`render/render.py` (`stills`, `capa`, `final`). Os quadros `f/t`, `f/b`, `f/g` saem da gravação «1787» (0,3 s, 16,9 s e 33,4 s; recortes 1080×1115 em y 285, 1080×780 em y 1425, 1080×1100 em y 1085). Vídeo e capa entregues na conversa, não versionados.
UTM: `utm_source=instagram&utm_medium=reel&utm_campaign=LL-NP4`.
