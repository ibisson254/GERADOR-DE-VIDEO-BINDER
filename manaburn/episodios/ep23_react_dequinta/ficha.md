# MB-EP23 · React «O Krenko do turno um» (@magic_dequinta)

Estado: **PRONTO PARA PUBLICAR** (30/11/2026). Cortes A e B com vozes entregues; falta a escolha do corte, a publicação e a aprovação final do fundador.
Origem: pedido do fundador (28/11/2026, 17:27–17:32, thread do projeto claude.ai): «Podemos tentar outros influenciadores ou vídeos para fazer esse react» + «quero desse vídeo» (Reel https://www.instagram.com/reel/De4ad-xCfL5/ de @magic_dequinta, 24/10/2026; ~555 mil views e ~3,7 mil seguidores segundo a pesquisa da sessão do projeto, não verificado aqui). Método «episódio pronto primeiro» (`comum/parcerias.md`). Pauta: `memoria.py pauta` LIVRE.

## 1. Identificação
- ID: MB-EP23 (último no registo: MB-EP22). Frente: Mana & Burn · formato React (molde MB-EP17), encurtado para ~40–45 s (o EP17 teve 80 s, 5.020 views e tempo médio de 24 s, print do fundador de 28/11).
- Fonte audiovisual: MP4 do Reel enviado pelo fundador (46,30 s, 720×954, 30 fps, com áudio, média −17,8 dB).
- Transcrição: local, sem créditos (sherpa-onnx + Whisper small int8, modelo do GitHub k2-fsa). Um flow vazio ficou criado no ElevenLabs (RytSWMCNZst6X1OFBpk6) sem gerar nada.

## 2. Mapa do original (tempos do Reel)
| Tempo | Fala (transcrição) | Uso |
|---|---|---|
| 0–13 s | «acho que não dá… vai dar» · «Sol Ring(zinho)?» | fora |
| 13,5–15,1 | «Cofre de mana!» | Mana Vault em tela cheia |
| 15,5–17,9 | «Então tem uma na pool, mais três na pool» | fora (tempo) |
| 18,7–19,85 | «Pétala de lótus» | Lotus Petal em tela cheia |
| 20,6–22,55 | «Eu vou exilar isso daqui (pra fazer a Mox)» | Chrome Mox em tela cheia |
| 26,35–29,25 | «Duas aqui, então tem duas vermelhas, mais quatro na pool» | original |
| 29,25–30,65 | «Krenko» | Krenko em tela cheia |
| 31,6–34,15 | «com as duas que sobrou, botinha» | Grevas em tela cheia, destaque «ímpeto e manto» |
| 34,15–38,4 | Krenko com ímpeto vira: sai um goblin · reação da mesa | original |
| 43–46 s | palavrão | fora |

## 3. Factos (Oracle no Scryfall, 28/11/2026)
- Krenko, Mob Boss {2}{R}{R}: «{T}: Create X 1/1 red Goblin creature tokens, where X is the number of Goblins you control.» PT RVR 114: «sendo X o número de Goblins que você controla». Turno 1: só o Krenko → X = 1.
- Conta da mana do vídeo: terreno (1) → Sol Ring ({1}, dá 2) → Mana Vault ({1}, dá 3) = «uma na pool + três» → Lotus Petal + Chrome Mox (vermelho) = «duas vermelhas + quatro» = 6. Krenko 4 + Lightning Greaves 2 (equipar {0}). Swiftfoot Boots não fecha (equipar {1}).
- Lightning Greaves: «haste and shroud»; manto = não pode ser alvo de mágicas nem de habilidades (de ninguém).
- Dobra: com um Krenko e sem remoção, cria 1, 2, 4, 8… por ativação.
- Mana Vault (comentário): não desvira sozinho e dá 1 de dano na etapa de compra se estiver virado.
- Putómetro: Salt do Krenko no EDHREC 1,50 (json.edhrec.com, 28/11/2026; 103.727 decks) ÷ 4 = 38 %.

## 4. Gancho (7 campos)
1. Quadro zero: Krenko em tela cheia, habilidade destacada, selo «TURNO 1». 2. Objeto: Krenko, Chefe da Turba. 3. Ação: carta bate e voa para a TV SAL. 4. Som: pancada + Burn a gritar. 5. Descoberta até 3 s: «turno um, com ímpeto». 6. Promessa: o exército. 7. Pagamento: sai UM goblin (vídeo real) + Mana lê a carta aos 18 s.

## 5. Roteiro (episode.json)
1. B: Krenko no turno UM, com ímpeto… quantos goblins saem? → Reel (≈12 s a 1,08x) (v1: «Vai sair um exército!»)
2. M: Lê a carta. X é o número de Goblins que você controla. No turno um, só ele.
3. B: Gastou seis manas pra fazer UM goblin?!
4. M: Um agora. Depois dois, quatro, oito: dobra todo turno.
5. B: Então é só matar ele antes!
6. M: Com as Grevas? Manto: ninguém mira nele. Nem você.
7. B: A: passa o rodo na mesa. B: deixa o Krenko viver.
8. M: Segue pra próxima correção. (fecho pedido para este episódio; a música para 2,25 s antes da pancada: `music.stop_len`)

## 6. Montagem
- Kit da `main` + `previa_sem_voz.py` (EP22, a guardar também os stems) → `render.py` → `montar_dq.py` (do `montar_react.py` do EP17: original 3:4 centrado sobre o próprio vídeo desfocado, sem corte lateral; Reel a 1,08x com tom preservado; crédito fixo «Partida: @magic_dequinta»).
- Com vozes: `stems_kit.py burn.mp3 mana.mp3` → ajustar `music.body_start` = 125,05 − início da última fala → `render.py` → `montar_dq.py`.
- Easter egg: relógio da TV SAL «06:01» = seis manas, um goblin.

## 7. QC da prévia (28/11/2026)
- 1080×1920 · 30 fps · 42,40 s (38,53 + fecho) · −15,6 LUFS (sem voz) · pico −1,4 dBTP · fecho presente. `bordas.py` OK (578 quadros). `check_quadro.py` OK.
- Silêncio 35,6–37,7 s = parada da música sob a última fala (sem voz na prévia).
- A rever com o fundador: o goblin criado aparece pequeno no plano original (34–36 s).

## 8. Parceria
- `manaburn/autorizacoes/2026-11-28_magic_dequinta_react.md`. O vídeo não afirma parceria.

## 9. Prévia v2 (29/11/2026, 01:19, pedido do fundador «Aplique»)
Ajustes da comparação com reacts de sucesso (Virlo 11/2026: mediana de 32 s nos reacts que batem 2× as views; gancho em pergunta/teaser 35 % vs afirmação 21–27 %; Emplifi 03/2026: fala nos 3 primeiros segundos):
- Gancho em pergunta: «Krenko no turno UM, com ímpeto… quantos goblins saem?»
- Dupla em picture-in-picture (330×362, canto superior direito) durante todo o Reel: `pip_frames.py` (poses de reação, bocas fechadas, numa cópia do kit sem TV nem prova). Cartas do Reel a 760 px, abaixo do PiP.
- Cortado o trecho «duas aqui… quatro na pool» (26,35–29,25 s do original).
- QC: 39,67 s (35,80 + fecho) · resposta do Mana aos 15,4 s · −15,7 LUFS e pico −0,9 dBTP sem voz (a medir de novo com as vozes) · bordas OK.

## 10. Vozes e cortes finais (30/11/2026)
- Fundador, 29/11 01:36: pergunta se o formato é o ideal para viralizar → proposta de dois cortes com as mesmas vozes (A pergunta primeiro, B recompensa primeiro) e teste com Reel de teste do Instagram. 30/11 12:46: «Faz o corte b e já coloque as vezes».
- Vozes: `faixas_elevenlabs.txt` (541 créditos, uma geração cada). Corte pelo tts (`stems_kit.py`): 4 + 4 cortes conferidos por transcrição local. `music.body_start` = 125,05 − 21,91 = 103,14; `stop_len` 1,7.
- **Corte A** (`montar_dq.py`): `ManaBurn_Ep23_KrenkoTurno1_A_916.mp4` · 39,87 s (36,00 + fecho) · −14,7 LUFS · pico −1,3 dBTP · QC sem problemas (`qc_A.json`, `folha_contacto_final_A.png`). Mana responde aos 15,3 s.
- **Corte B** (`montar_dq_b.py`, recompensa primeiro): Burn «Gastou seis manas pra fazer UM goblin?!» com a TV «6 MANAS = 1 GOBLIN» no quadro 0 (o zapping CH 06 do início da fala é tapado pelo quadro de +0,6 s; áudio intacto) → goblin solitário no vídeo real → como chegou lá (Cofre, Pétala, Mox, Krenko, Grevas) → Mana lê a carta → resto. A fala 1 não entra. 36,80 s (32,93 + fecho) · −15,0 LUFS · pico −1,5 dBTP · QC sem problemas (`qc_B.json`, `folha_contacto_final_B.png`).
- Capa: `capas/capa_mb.py --carta krenko.png --frase "Seis manas pra..." --foco "1 GOBLIN" --selo "TURNO 1" --selo-y 440 --ep 23 --tag REACT`.
- Teste proposto: um dos cortes como Reel de teste (não seguidores), comparar retenção aos 3 s e tempo médio às 24 h; o vencedor vai para o feed. Mensagem de collab: `mensagem_collab.txt` (prazo 05/12).
- Ficheiros: `/mnt/project-files/manaburn/ep23/` (vídeos, vozes, capa; fora do Git).
- Aprovação final: (por escrever pelo fundador: «Aprovação final: <nome> · <data>»)

## Controlo de qualidade (ficheiros finais, 30/11/2026)
- `qc_video.py --frente manaburn`, os dois cortes a 1080x1920, 30 fps, sem problemas mensuráveis, `bordas.py` OK:
  - Corte A: 39,87 s · −14,7 LUFS · pico −1,3 dBTP (`qc_A.json`). Resposta do Mana aos 15,3 s.
  - Corte B: 36,80 s · −15,0 LUFS · pico −1,5 dBTP (`qc_B.json`). Recompensa no quadro 0.
- Folhas de contacto: `folha_contacto_final_A.png`, `folha_contacto_final_B.png`. Sem P0/P1.

## Ficheiros finais
- Vídeos: `/mnt/project-files/manaburn/ep23/ManaBurn_Ep23_KrenkoTurno1_A_916.mp4` e `..._B_916.mp4` (não versionados). Prévias sem voz e faixas MP3 na mesma pasta.
- Capa: `MB_EP23_CAPA.png` (+ `_grelha`) nesta pasta e na pasta do projeto.

## Pacote de publicação
`legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md`, `mensagem_collab.txt`. UTM: `utm_campaign=MB-EP23`.

## Handoff
MB-EP23 feito a 30/11/2026, 541 créditos de voz, dois cortes (A pergunta primeiro, B recompensa primeiro). Pendente do fundador: escolher o corte (ou testar um como Reel de teste), enviar a mensagem de collab ao @magic_dequinta, publicar, escrever a aprovação final (depois `eventos.py concluir MB-EP23 --qc qc_B.json` ou `qc_A.json`).
