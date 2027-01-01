# Ficha · Mana & Burn · Vitrine #11 · «Magic sem mistério: o que são Brackets?» (MB-VIT11)

## Identificação
- ID editorial: MB-VIT11 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: PUBLICADO pela regra de 28/11 (voz autorizada a 01/01/2027, 14:10 UTC); ainda não saiu no Instagram. Vídeo final com a VOZ IBISSON.
- Pedido do fundador: 01/01/2027 13:47 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB-VIT11».
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre regra oficial recente. Complexidade: baixa. Molde: lista de cinco em duas passagens.

## Originalidade
- `memoria.py pauta` com os nomes dos Brackets → **BLOQUEADA** pelo MB-EP36 (EM ANÁLISE, não publicado), que fala da mudança de 14/12 e do que conferir no deck. Este explica do zero o que são os Brackets. Liberada pelo fundador a 01/01/2027 14:10 UTC, só para este episódio (`nucleo/DECISOES.md`).
- `memoria.py pauta` com as sete cartas → **LIVRE**.
- Relações: primeiro capítulo; segue-se o MB-VIT12 (cEDH).

## Editorial
- Objetivo: saber que há cinco Brackets, os nomes, para que servem e que Unlimited inclui cEDH sem ser só cEDH.
- Tese: Brackets não são nota, são um guia para combinar a partida.
- Ângulos para a imagem: (a) tabela com os cinco; (b) uma carta real por Bracket, a mesma nas duas passagens. **Vencedor: b**, porque a carta fixa o nome e a tabela pareceria uma escala de força.

## Gancho visual (7 campos)
1. Quadro 0: Commander’s Sphere inteira, «BRACKETS NÃO SÃO NOTA!» e o carimbo «MEU DECK É 7?».
2. Objeto: uma carta com «Commander» no nome.
3. Ação no primeiro segundo: a carta entra com impacto e brilha; o carimbo é riscado em «nota».
4. Som: pancada grave no quadro 0 e risco.
5. Até 3 s: não são nota, são um guia.
6. Promessa: saber o que são, então.
7. Pagamento: os cinco nomes a partir dos 6 s; o que cada um quer dizer a partir dos 17 s.

## Roteiro definitivo (narrador único: Ibisson) e plano visual (tempos do vídeo final)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 5,0 s | Brackets não são uma nota: são um guia para combinar o tipo de partida. | carimbo riscado; corte para Navigator’s Compass, zoom na arte |
| F2 | 5,1 a 10,7 s | São cinco: Exhibition, Battlecruiser, Clash, High-Power e Unlimited. | «SÃO 5 BRACKETS»; um corte e uma carta por nome, com número |
| F3 | 10,9 a 16,7 s | Quer entender o cEDH, que se relaciona com esse último Bracket? Assista ao nosso próximo episódio! | verso de Magic; Armageddon em «último»; o verso começa a virar e volta |
| F4 | 16,9 a 27,7 s | Exhibition é experimental; Battlecruiser é mais tranquilo; Clash traz mais interação; High-Power é mais explosivo; e Unlimited não tem restrições adicionais de construção. | as cinco cartas, zoom e palavra-chave na etiqueta; texto marcado na Clash of Wills e na Ancient Tomb |
| F5 | 28,1 a 32,0 s | Mas atenção: nem todo deck do Bracket 5 é cEDH! | Armageddon encolhe para 0,66; crédito; «INCLUI cEDH · MAS NÃO SÓ cEDH»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma. Na voz, «cEDH» escreve-se «cê é dê agá» e «5», «cinco» (`audio/texto_voz.txt`).
- Chamada para o próximo episódio: 14,8 a 16,7 s de 33,2 s (44 a 50 %).

## Rubrica de seleção (SHOWRUNNER §4.2)
| Critério | Resposta |
|---|---|
| Tese central | sim: Brackets são um guia, não uma nota |
| Originalidade | sim: pauta conferida a 01/01/2027 e liberada pelo fundador ao lado do MB-EP36 |
| Clareza | sim: a tese está no ecrã no quadro 0 |
| Progressão | sim: o que são, nomes, próximo episódio, o que cada um quer dizer, ressalva do cEDH |
| Evidência | sim: uma carta real por Bracket; fontes oficiais em `fontes.md` |
| Ritmo | sim: no máximo 2,0 s sem novidade no ecrã |
| Recompensa | sim: os cinco nomes dos 6,2 aos 10,7 s, os significados dos 16,9 aos 27,7 s |
| Relevância | sim: nomes em vigor desde 14/12/2026 |
| CTA natural | sim: assistir ao próximo episódio, que explica o cEDH |

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT09 (mesma base da MB-VIT06). Nada partilhado mudou.
- Medidas para o MB-VIT12: carta 860 px (80 % da largura, para a etiqueta não a tapar), zoom até 1075 px; etiqueta em y 390; legenda em Bangers 84; aura 0,6 a 1,0.
- **Voz:** VOZ IBISSON `oS20b1i76568OLHHI5St`, `eleven_v4`, uma tomada, **481 créditos** (flow `klTD5bcYoxV7idw2eLLa`; não gerar de novo). A previsão dada ao fundador era de cerca de 250, a partir da MB-VIT09 (230,5 com 435 caracteres): saiu quase o dobro. Marcas de palavra do próprio ElevenLabs; só o início de «experimental» foi acertado (18,24 s) pela transcrição. Sem efeitos nem mudança de velocidade. O `plano.py` corta pelas marcas de palavra e pára se o total sair dos 30 a 35 s.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s; com voz, −22 LUFS nas pausas e 22,5 dB abaixo da voz na fala (`audio.py`).
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (vídeo final, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 33,20 s | sim |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,4 | sim |
| Maior intervalo sem troca de plano | ≤ 6 s | 4,0 s, no fecho (a carta encolhe aos 29,2 s e fica) | sim |
| Retenção | quadro 0 com Magic; mudança visual ≤ 3 s; som em cada revelação | carta inteira no quadro 0; no máximo 2,0 s entre corte, carta, etiqueta ou marca nova; som em cada uma | sim |
| Cinco Brackets, nomes e ordem | fonte oficial | iguais | sim |
| Chamada a meio | cerca de 50 % | 44 a 50 % | sim |
| Corte lateral | nenhum | carta no máximo a 1075 de 1080 px | sim |
| Render determinista | igual com sementes diferentes | igual (medido na prévia) | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | 22,5 dB | sim |
| Texto falado | igual ao roteiro | transcrição local da voz e da mistura: todas as palavras, «cEDH» lido nas duas vezes | sim; falta o ouvido do fundador |

## Por fazer
- Fundador: ouvir «cEDH», «Battlecruiser», «High-Power» e «Brackets», escrever a aprovação final, publicar e fixar o comentário.
- Reler a página da Wizards no dia da publicação. Publicar antes do MB-VIT12.

## Ficheiros finais (não versionados)
- `/mnt/project-files/manaburn/vitrine/11-o-que-sao-brackets/`: `ManaBurn_Vitrine11_O_Que_Sao_Brackets.mp4`, capa, textos e `dados_de_render/`.
