# Ficha · Mana & Burn · Vitrine #05 · 1 comandante. 2 verbos. (MB-VIT05)

## Identificação
- ID: MB-VIT05 · frente «manaburn vitrine» · banco evergreen, slot por atribuir pelo Muse · slug e utm_campaign `vitrine-vito-primeiro-deck`
- Origem: ordem de trabalho do fundador, 26/12/2026 (roteiro final, sem alterações).
- Estado: EM PRODUÇÃO, vídeo final à espera de revisão. O post não saiu.
- Exceção ao padrão Vitrine, vinda da ordem: sala, TV, personagens, scanner e fecho, no design v2/v3 do Sofá.

## Roteiro
| Quem | Fala |
|---|---|
| Burn | Um comandante. Dois verbos. A mesa inteira entende. |
| Mana | Vito: quando você ganha vida, um oponente perde a mesma quantidade. |
| Burn | Verbo um, ganhar. Cada carta que entra, entra escaneada. |
| Mana | Verbo dois, drenar. O contador dele cai, o seu sobe, e a coleção mostra quanto isso vale. |
| Burn | Deck escaneado exporta para a LigaMagic. Sem planilha, sem foto torta de caixa. |
| Mana | Escaneie o Vito do seu deck para saber quanto a sua coleção vale antes de emprestar esse deck de novo. |

## Reproduzir
- Copiar `manaburn/` para uma pasta de trabalho, juntar estes ficheiros e as capturas de `fontes.md`; os caminhos nos scripts são os da máquina da corrida.
- `sn()` no `episode.js` e o arredondamento do início das falas no `processar_vozes.py` alinham os cortes à grelha de 30 fps. Sem eles, o `data-risca` deixava quadros soltos com a imagem encolhida, que o `qc_video.py` não apanha. `flash.py` deteta isso.
- O módulo `parada.py`, importado nos episódios do lote, não está no repositório; aqui não é usado.

- **Ficheiro e versão:** `2026-12-26_0000_manaburn_vitrine-vito-primeiro-deck_v1.mp4` · v1
- **Frente · formato · título:** manaburn vitrine · Reel 9:16 · «1 comandante. 2 verbos.» (MB-VIT05)
- **Slot:** por atribuir pelo Muse (`0000`), banco evergreen
- **Estado:** `pronto-revisao` · entregue a 26/12/2026 às 18:03 (Europe/Lisbon)
- **Slug e utm_campaign:** `vitrine-vito-primeiro-deck`
- **Medidas:** 1080×1920, 30 fps, 30,9 s, −14,0 LUFS, pico −2,5 dBTP, 6,23 MB
- **Junto:** `_capa.jpg`, `_contact-sheet.jpg` (um quadro por segundo), `_voz_burn.mp3`, `_voz_mana.mp3` e os dois `_take-alternativo.mp3`

## Verificação antes de montar
- Pauta: `memoria.py pauta` no repositório deu «PAUTA LIVRE». Vito não aparece no `REGISTRO_EDITORIAL.md` nem no `STATUS.md`.
- Lidos no Drive: prompt mestre (versão de 26/12), regra 2.5 e manifesto. No repositório: padrão v2/v3 do Sofá.

## Carta real
- Vito, Thorn of the Dusk Rose · Core Set 2021 (M21) nº 127 · {2}{B} · 1/3 · arte de Lie Setiawan. Nome, custo, tipo e texto iguais aos da ordem de trabalho.
- Fonte: Scryfall, conferido a 26/12/2026, https://scryfall.com/card/m21/127/vito-thorn-of-the-dusk-rose. A imagem é o PNG oficial de lá, porque a pasta `assets/` do Drive não existe (o manifesto também o diz).
- Sem cartas de apoio: os dois verbos são provados só com o Vito e os contadores.

## CTA e footage do app
- CTA, na voz do Mana: «Escaneie o Vito do seu deck para saber quanto a sua coleção vale antes de emprestar esse deck de novo.»
- **Não existe gravação do Vito no scanner.** Usei a gravação real do acervo: Iron Man Armor, 24/10/2026, aos 9,7 s e no fecho oficial.
- Coleção, valor e botão Exportar: capturas reais do app já usadas na campanha «Pare de digitar» (11/11/2026). São a coleção do Ibisson (R$ 1.940,82), não um deck do Vito.
- Valor de referência com fonte, moeda e data no ecrã, das 17,3 s às 18,3 s: «Estimativa em R$ · Scryfall, US$ convertido · 11/11/2026».
- O menu aberto depois do toque em Exportar não aparece: não há captura dele.

## Música e sons
- `midnight_throttle`: faixa da série, feita pelo Ibisson no Gemini. Efeitos sintetizados pelo kit da série.

## Vozes e créditos ElevenLabs
- Burn: Talis `E9a8LlXPNWtyvvSoZzrb` · Mana: Erik `nfiLpQ54jEQninp3nNqL` · `eleven_v4`, dois takes de cada. No vídeo: Burn take 1, Mana take 2.
- Consumo: 520 créditos (Burn 2 × 114, Mana 2 × 146). Saldo lido depois: 62.087 de 120.130 usados, 58.043 livres. Renova a 13/01/2027.
- «LigaMagic» foi enviada à voz como «Liga Médjic», para não repetir o erro de pronúncia já registado. A legenda mostra «LigaMagic».

## Original
- O original (10,3 MB) foi entregue ao Ibisson na conversa do Claude desta corrida: `MB_VIT05_vitrine-vito-primeiro-deck_v1_original.mp4`. A pasta `/mnt/project-files/` não estava montada, por isso **não há caminho no projeto**.

## Ouvir às 19:30
«Vito» (3,9 s e 24 s), «Thorn of the Dusk Rose» (só escrito, não é falado), «dois verbos» (1,5 s), «ganhar» (9 s), «drenar» (13 s), «LigaMagic» (19,9 s), «escaneie o Vito do seu deck» (23,4 s), e os números falados: «um», «dois», «verbo um», «verbo dois». Ouvir também a passagem «vale | antes de emprestar», aos 27 s, onde a frase entra no fecho.
**A pronúncia não está verificada.** A transcrição automática devolveu o próprio guião, com as marcas de direção, e não serve de prova.

## Desvios e conflitos
1. **CTA com 5,5 s**, contra o máximo de 3,5 s do prompt mestre. A ordem de trabalho fixa o texto e proíbe reescrevê-lo; mantive-o inteiro.
2. **Duração de 30,9 s**, dentro dos 30–35 s desta ordem e acima dos 20–29 s do slot nobre.
3. **Tempos das falas** seguem a voz real: a chamada final começa aos 23,4 s, não aos 25 s.
4. **Vitrine com sala e TV:** o padrão `padroes/vitrine/` não usa personagens, TV nem scanner. Prevaleceu esta ordem, que pede o design v2/v3 com a TV.
5. **Corte seco para o fecho**, sem a animação da TV a desligar, para a última frase não ficar partida.
6. **Legenda do post** entregue no texto exato pedido, sem a linha «Conteúdo de fã não oficial» que os outros episódios levam. No vídeo essa linha aparece.

## Revisão do Diretor de Narrativa Visual
- Todos os quadros da sala passaram por deteção automática de saltos; vi a olho dois quadros por segundo e os cortes que ela assinalou. O ficheiro descodifica inteiro, sem pretos, sem congelados e sem corte lateral.
- **P0:** nenhum por resolver no que consigo ver. Corrigidos antes da entrega: quadros soltos em que a carta encolhia (cintilação) e painéis que passavam por cima da legenda.
- **P1, por confirmar por quem ouve:** pronúncia e sincronia labial. A boca segue o volume da voz; não reproduzi vídeo com som.
- **P2:** o scanner mostra Iron Man Armor enquanto a fala é sobre o Vito; o contador do oponente cai antes de o seu subir, na ordem da fala, quando no jogo a vida é ganha primeiro.
- Gancho: carta e «1 COMANDANTE.» no quadro 0; «2 VERBOS.» com a TV inteira a 1,5 s. Payoff: «GANHA VIDA, DRENA VIDA» aos 6,9 s.

## Ficha 2.5
- HIPÓTESE: dois verbos mais scanner com motivo seguram retenção e geram comentários com o primeiro comandante da pessoa.
- Variável: a chamada final nova. Métrica: comentários por 1.000 Views orgânicas, 48 h e 7 dias. Secundária: Bio link taps por 1.000 Views (proxy).
- Referência de nicho: proxy de terceiro, lido pelo Muse a 26/12/2026. Só o princípio foi usado.
- Evidência histórica própria: SEM EVIDÊNCIA HISTÓRICA SUFICIENTE (a chamada final nova ainda não tem leituras). Limitação: mudam também o tema e a duração, por isso o resultado não prova a causa.

## Legenda
Um comandante, dois verbos: ganhar vida e drenar a mesa. Vito, Thorn of the Dusk Rose transforma cada ponto de vida que você ganha em vida perdida de um oponente. E o deck inteiro, escaneado carta a carta, vira coleção organizada no BINDER Vision, com valor de referência e exportação para a LigaMagic. Escaneie o Vito do seu deck e veja quanto a sua coleção vale. Link na bio. #MagicTheGathering #MTGBrasil #Commander #EDH #Vito #ManaEBurn #BINDEROriginals

## Comentário fixado
Qual foi o seu primeiro comandante de Commander? Comenta o nome dele e a carta que nunca sai desse deck. Quem ainda tem o primeiro deck montado, escaneia ele inteiro e me diz quanto a coleção vale.

## Texto alternativo
Carta Vito, Thorn of the Dusk Rose em destaque com brilho escuro atrás, ao lado de telas do app BINDER Vision escaneando cartas e organizando a coleção.

## Bloco final da corrida
- Item pronto: 1 (`2026-12-26_0000_manaburn_vitrine-vito-primeiro-deck_v1`). Com erro: 0. Não iniciados: 0.
- Hora em que parou: 26/12/2026 18:03 (Europe/Lisbon)

## Controlo de qualidade (`qc.json`)
- 1080×1920, 30 fps, 30,9 s, −14,0 LUFS, pico −2,5 dBTP, 6,23 MB na versão do Drive. QC automático sem problemas; `flash.py` sem quadros soltos; folha de contacto vista a olho.

## Ficheiros finais (não se versionam)
- Vídeo e capa: Drive, `02_prontos-revisao/`, radical `2026-12-26_0000_manaburn_vitrine-vito-primeiro-deck_v1`. Original entregue ao fundador na conversa do Claude.
