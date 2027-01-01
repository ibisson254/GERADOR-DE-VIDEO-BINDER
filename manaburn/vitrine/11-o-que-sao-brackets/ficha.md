# Ficha · Mana & Burn · Vitrine #11 · «Magic sem mistério: o que são Brackets?» (MB-VIT11)

## Identificação
- ID editorial: MB-VIT11 (livre, conferido a 01/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: EM ANÁLISE. Prévia sem voz pronta; **voz e pauta por autorizar**.
- Pedido do fundador: 01/01/2027 13:47 UTC, «MISSÃO MASTER — BINDER ORIGINALS · MB-VIT11».
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo.**

## Classificação
- Classe de conteúdo: tutorial para iniciante sobre regra oficial recente. Complexidade: baixa. Molde: lista de cinco em duas passagens.

## Originalidade
- `memoria.py pauta` com os nomes dos Brackets → **BLOQUEADA** pelo MB-EP36 (EM ANÁLISE, não publicado), que fala da mudança de 14/12 e do que conferir no deck. Este explica do zero o que são os Brackets. A decidir pelo fundador.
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

## Roteiro (narrador único: Ibisson) e plano visual (tempos da prévia)
| # | Tempo | Fala | O que se vê |
|---|---|---|---|
| F1 | 0,1 a 5,0 s | Brackets não são uma nota: são um guia para combinar o tipo de partida. | carimbo riscado; corte para Navigator’s Compass, zoom na arte |
| F2 | 5,1 a 10,1 s | São cinco: Exhibition, Battlecruiser, Clash, High-Power e Unlimited. | «SÃO 5 BRACKETS»; um corte e uma carta por nome, com número |
| F3 | 10,3 a 17,3 s | Quer entender o cEDH, que se relaciona com esse último Bracket? Assista ao nosso próximo episódio! | verso de Magic; Armageddon em «último»; o verso começa a virar e volta |
| F4 | 17,5 a 29,2 s | Exhibition é experimental; Battlecruiser é mais tranquilo; Clash traz mais interação; High-Power é mais explosivo; e Unlimited não tem restrições adicionais de construção. | as cinco cartas, zoom e palavra-chave na etiqueta; texto marcado na Clash of Wills e na Ancient Tomb |
| F5 | 29,5 a 33,5 s | Mas atenção: nem todo deck do Bracket 5 é cEDH! | Armageddon encolhe para 0,66; crédito; «INCLUI cEDH · MAS NÃO SÓ cEDH»; logótipo |

- **Alterações ao roteiro de origem:** nenhuma. Na voz, «cEDH» escreve-se «cê é dê agá» e «5», «cinco» (`audio/texto_voz.txt`).
- Chamada para o próximo episódio: 15,0 a 17,3 s de 34,4 s (44 a 50 %).

## Produção
- Pipeline `render/plano.py` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT09 (mesma base da MB-VIT06). Nada partilhado mudou.
- Medidas para o MB-VIT12: carta 860 px (80 % da largura, para a etiqueta não a tapar), zoom até 1075 px; etiqueta em y 390; legenda em Bangers 84; aura 0,6 a 1,0.
- **Plano de voz:** VOZ IBISSON `oS20b1i76568OLHHI5St`, `eleven_v4`, uma tomada, cerca de 250 créditos (451 caracteres; a MB-VIT09 gastou 230,5 com 435). Sem efeitos nem mudança de velocidade. O `plano.py` corta pelas marcas de palavra e pára se o total sair dos 30 a 35 s.
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s; com voz, −22 LUFS nas pausas e 22,5 dB abaixo da voz na fala (`audio.py`).
- Sem A/B: o roteiro não tem pergunta de escolha. Easter egg: nenhum.

## Controlo de qualidade (prévia sem voz, `qc.json`)
| Critério | Alvo | Medido | OK |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | igual | sim |
| Duração | 30 a 35 s | 34,40 s (estimada) | sim, a confirmar com a voz |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −1,6 | sim |
| Maior intervalo sem troca de plano | ≤ 6 s | 4,0 s | sim |
| Cinco Brackets, nomes e ordem | fonte oficial | iguais | sim |
| Chamada a meio | cerca de 50 % | 44 a 50 % | sim |
| Corte lateral | nenhum | carta no máximo a 1075 de 1080 px | sim |
| Render determinista | igual com sementes diferentes | igual | sim |
| Fecho do scanner | não se usa | ausente | sim |
| Loop | corte seco para o quadro 0 | sim | sim |
| Voz menos música | ≥ 20 dB | — | por medir com a voz |

## Por fazer
- Fundador: liberar a pauta ao lado do MB-EP36 e autorizar a voz. Depois: gerar, montar, repetir o QC, encerrar.
- Ouvir «cEDH», «Battlecruiser», «High-Power» e «Brackets».
- Reler a página da Wizards no dia da publicação. Publicar antes do MB-VIT12.

## Ficheiros (não versionados)
- `/mnt/project-files/manaburn/vitrine/11-o-que-sao-brackets/`: `PREVIA_sem_voz_MB-VIT11.mp4`, capa, textos e `dados_de_render/`.
