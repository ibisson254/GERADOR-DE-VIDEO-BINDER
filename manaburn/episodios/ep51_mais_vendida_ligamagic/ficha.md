# Ficha · Mana & Burn · EP51 · A carta mais vendida de 2026 na LigaMagic (MB-EP51)

## Identificação
- ID editorial: MB-EP51 · Formato: Sofá · Horário: 26/12/2026 21:15 (Lisboa)
- Origem: briefing do Muse e prompt do lote do fundador (24/12/2026 15:40).
- Estado: EM PRODUÇÃO, vídeo final à espera da revisão das 19:30. O post não saiu.

## v3 (24/12/2026 22:44, pedido do fundador): é a versão a publicar
- **Gancho, capa e legenda:** agora dizem «A **comum** mais vendida de 2026 na LigaMagic», que é o que o ranking por raridade prova. Saiu «não é mítica» e a troca de falas que a preparava.
- **Moonshadow:** entra em grande, com brilho, na fala dela.
- Fala nova do Mana no gancho: «A comum mais vendida de 2026 na LigaMagic: Sneaky Snacker.» As outras são as da v2, à letra.
- Duração de 27,9 s para 24,8 s.
- Voz nova: só o gancho do Mana, dois takes, 68 créditos.
- Medidas: 1080×1920, 30 fps, 24,8 s, −14,0 LUFS, pico −2,1 dBTP, 6,20 MB. QC automático sem problemas; o ficheiro descodifica inteiro; folha de contacto conferida.
- As secções abaixo descrevem a v1 e a v2. Os ficheiros desta pasta (`episode.js`, `data.js`, legenda) são os da v3.

## Confirmar antes de publicar (resolvido na v3)
O vídeo, a capa e a legenda dizem que **a carta mais vendida de 2026 na LigaMagic é comum**. O ranking transcrito no briefing é **por raridade**: prova que Sneaky Snacker é a nº 1 **entre as comuns**, não que vendeu mais do que as nº 1 das outras raridades. Conferir no carrossel da @ligamagic (23/12/2026) se há um nº 1 geral.
- Se houver e for Sneaky Snacker, o vídeo está certo.
- Se não houver, a abertura precisa de outra redação e de uma v2.

Montei à letra porque o briefing diz que o texto é final. Não consegui ver a fonte: o site da LigaMagic recusou o acesso (403) e a pesquisa não encontrou o carrossel.

## Tese e gancho
- Tese: a carta mais vendida de 2026 na LigaMagic não é mítica, é comum (**por confirmar**: o ranking transcrito é por raridade).
- Quadro 0: Sneaky Snacker em grande, com «A CARTA MAIS VENDIDA DE 2026».
- Pauta: `memoria.py pauta` acusou a carta Sneaky Snacker (MC-PAU02 e MC-PAU03, série TUBO). Montado na mesma: outra série, outra tese, item da fila do fundador, que disse «Está liberado» (24/12/2026).

## Roteiro
| N.º | Quem | Fala |
|---|---|---|
| 1 | Mana | A carta mais vendida de 2026 na LigaMagic não é mítica. |
| 2 | Burn | Então é rara cara. |
| 3 | Mana | É comum. |
| 4 | Mana | Comum número um: Sneaky Snacker. Na frente de Sewer-veillance Cam e Thraben Charm. |
| 5 | Burn | O Brasil comprou o lanchinho. |
| 6 | Mana | Incomum número um: Requiting Hex. Spell Snare em segundo. |
| 7 | Burn | Quem diria. |
| 8 | Mana | Rara número um: Practiced Offense. Sunderflock em segundo, Formidable Speaker em terceiro. |
| 9 | Burn | Ninguém acertava essa lista. |
| 10 | Mana | E a mítica mais vendida: Moonshadow. Wistfulness em segundo, Bloom Tender em terceiro. |
| 11 | Burn | Bloom Tender em terceiro? Essa eu comprei. |
| 12 | Mana | Retrospectiva da LigaMagic. Você comprou qual dessas? |
| 13 | Burn | Eu comprei a errada, certeza. |
| 14 | Mana | A, eu comprei. B, nunca vi na vida. |
| 15 | Burn | Comenta a sua. Quero ver quem acertou o ano. |
| 16 | Mana | Escaneia a sua coleção no BINDER Vision. Link na bio. |

Falas, textos na tela, legenda, comentário fixado e texto alternativo: do briefing, à letra.

## Teste (ficha 2.5 do briefing)
- Hipótese: retrospectiva com fonte nomeada e paradoxo nos 2 s gera mais guardados do que a lista pura.
- Variável: gancho-paradoxo de ranking com fonte nomeada.
- Métrica principal: Saves/Views aos 7 dias.
- Leituras: 28/12/2026 21:15 e 02/01/2027 21:15 (Lisboa).

## Vozes (24/12/2026)
- Geração automática autorizada pelo fundador. ElevenLabs `eleven_v4`, uma geração cada, depois de vista a prévia sem voz: Burn (Talis) 146,5, Mana (Erik) 323. Total: 469,5 créditos.
- A ouvir: «LigaMagic» (2 a 3 s e 25 s; a transcrição automática ouviu «Liga Médica» na primeira), «o lanchinho» (9 a 10 s), «Practiced Offense» e «Sunderflock» (14 a 16 s), «Wistfulness» (21 s), «Bloom Tender» (22 a 24 s), «A… B…» (28 a 30 s), «BINDER Vision» (34 s). O ritmo é rápido e os nomes em inglês são o ponto fraco. A sincronia labial só foi conferida pela imagem.

## Desvios
1. **Duração 37,0 s**, contra 30 a 36 s no briefing. As falas ficaram à letra, com o ritmo acelerado (Burn 1,25×, Mana 1,32×).
2. **Fecho com o scanner real sem carta do episódio.** O briefing pede «Fim: fecho», mas na última cena diz para terminar no A/B se não houver gravação com carta do episódio. Segui o prompt do lote, que manda todo Reel acabar com o scanner real.
3. **Sneaky Snacker já apareceu no TUBO** (MC-PAU02 e MC-PAU03), noutra série e com outra tese. A verificação do repositório assinala a carta. Segui porque o item está na fila do Ibisson.

## Controlo de qualidade (`qc.json`)
- 1080×1920, 30 fps, 37,03 s com fecho, −14,1 LUFS, −1,9 dBTP. Sem problemas mensuráveis. `bordas.py` OK; `check_quadro.py` OK. Folha de contacto vista a olho.

## Ficheiros finais (não se versionam)
- Vídeo, capa e vozes: `/mnt/project-files/manaburn/ep51/` (`ManaBurn_Ep51_Mais_Vendida_916.mp4`, `MB_EP51_CAPA.png`).
- Versão até 6,5 MB, folha de contacto e registo: Drive, `02_prontos-revisao/`.

## Pendências
- Rever, ouvir as palavras acima e publicar; métricas a 48 h e 7 dias.

## v2 no design publicado (24/12/2026, 16:25)
- **Fundador:** o design publicado no Instagram «é muito mais bonito que o do lote novo»; refazer igual, com os áudios prontos. A v2 é a versão a rever; o que está acima descreve a v1.
- História dentro da TV Telefunken, carta grande com brilho sobre a sala escurecida, dupla no sofá, caixas cinza com texto branco, chiado na troca de canal. `episode.js`, dados e `qc.json` desta pasta são os da v2; os da v1 estão no histórico do git.
- 27,87 s com fecho, −14,1 LUFS, −2,6 dBTP. Vozes reaproveitadas, 0 créditos. Saíram os 2.º e 3.º lugares, «Bloom Tender em terceiro?» e «Eu comprei a errada, certeza».
- Ficheiro: `/mnt/project-files/manaburn/ep51/ManaBurn_Ep51_Mais_Vendida_916_v2.mp4`; capa `MB_EP51_CAPA_v2.png`. Registo da entrega: Drive, `02_prontos-revisao/`.
