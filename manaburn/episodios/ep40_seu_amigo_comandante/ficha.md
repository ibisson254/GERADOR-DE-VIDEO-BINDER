# Ficha · Mana & Burn · EP40 · «Seu amigo pelo comandante dele» (MB-EP40 · Sofá)

## Identificação
- ID editorial: MB-EP40
- Formato: Mana & Burn · Sofá, com as exceções de `nucleo/DECISOES.md` 22/12/2026. Episódio 2 do horóscopo de Magic (o 1.º é o MB-EP39).
- Estado no registo: PUBLICADO pela regra de 28/11 (vozes autorizadas a 22/12/2026 00:27); por publicar no Instagram, só depois da aprovação da versão exata
- Pedido: pacote do fundador (22/12/2026 00:14 Lisboa), roteiro fechado, substitui a versão «pelo deck dele».
- Publicação sugerida pelo fundador: terça 22/12/2026, 21:15 Lisboa, sem impulsionamento nas primeiras 24 h; só depois da aprovação da versão exata e da leitura de 24 h do MB-EP39 (22/12, 20:45 Lisboa).

## Classificação
- Classe: humor de identidade. Estratégia: marcação do amigo pelo comandante.
- Público: o jogador de Commander (o MB-EP39 foi entregue a 96,7 % de homens, sobretudo 18–34; dados do fundador).
- Tese: o comandante descreve o amigo.

## Originalidade
- `memoria.py pauta` (22/12/2026) → PAUTA LIVRE. Comparação manual: mesmo formato do MB-EP39 (cor → namorado); aqui o objeto são quatro comandantes e a relação é a amizade.

## Teste (critério do fundador, 24 h, orgânico separado do pago)
- Views orgânicas, skip rate, tempo médio, comentários com marcação ou nome de comandante, Follows, Profile activity. Views sozinhas não aprovam a série.
- Referência: MB-EP39, publicado a 21/12/2026 às 20:38 Lisboa; às 21:56: 932 views (867 orgânicas), 93,9 % de não seguidores, skip 18,8 %, 0 follows, 0 profile activity.
- Parte 2, só depois da leitura: Krenko, Mob Boss; Kaalia of the Vast; Yuriko, the Tiger's Shadow; Miirym, Sentinel Wyrm.

## Gancho visual (7 campos)
1. Quadro 0: o Mana olha para a câmera sob «Seu amigo pelo comandante dele».
2. Objeto: os cinco símbolos de mana (o roteiro pede «sem carta»).
3. Ação: os símbolos crescem um a um.
4. Som: música de abertura; zap de canal em cada comandante.
5. Até 3 s: «Me diz o comandante do seu amigo que eu te digo quem ele é.»
6. Promessa: o comandante do seu amigo vai aparecer.
7. Pagamento: quatro comandantes, o primeiro aos ~5 s.

## Roteiro (13 falas; o Mana abre; `episode.json`)
Falas iguais às do fundador, palavra por palavra. Só a grafia para a voz muda (`tts`: Yashtôla, Ur-Dragon, Atráksa, Á/Bê, Báinder Víjon).

| N.º | Quem | Fala | Ecrã |
|---|---|---|---|
| 1 | Mana | Me diz o comandante do seu amigo que eu te digo quem ele é. | título + símbolos, sem carta |
| 2 | Burn | Horóscopo de novo. | os dois no sofá |
| 3 | Mana | Y'shtola: quieto, sabe tudo, some e volta com a solução. | carta com brilho branco, azul e preto |
| 4 | Burn | Ele leu o manual. Dos outros também. | TV com a carta |
| 5 | Mana | Edgar: chega na mesa e já traz a família inteira. | carta com brilho vermelho, branco e preto |
| 6 | Burn | Ele convida um amigo. Aparecem doze. | os dois no sofá, braços no ar |
| 7 | Mana | Ur-Dragon: pra ele, tudo tem que ser o maior plano possível. | carta com brilho das cinco cores |
| 8 | Burn | Era um churrasco. Virou um evento. | TV com a carta |
| 9 | Mana | Atraxa: quer tudo, faz tudo, e ainda melhora o plano dos outros. | carta com brilho verde, branco, azul e preto |
| 10 | Burn | Ele tem três empregos. E dorme quatro horas. | os dois no sofá |
| 11 | Mana | Acertou o seu amigo? A, acertou. B, errou feio. | caixas A / B |
| 12 | Burn | Marca ele pelo comandante. Quero ver a defesa. | TV com as quatro cartas → TV desliga |
| 13 | Mana | Escaneia o comandante dele no BINDER Vision. Link na bio. | scanner real |

### Alterações ao roteiro de origem
| Rascunho | Final | Porquê |
|---|---|---|
| 28 s | 35,20 s (31,33 + fecho de 3,87); 37,5 s na prévia | as 13 falas não cabem em 28 s ao ritmo da série; cortar falas é decisão do fundador |
| v1: carta de 540 px, linha de apoio na caixa cinza | v2: carta de 680 px, só o nome do comandante, fundo escuro inteiro, legenda por baixo e centrada | fundador, 22/12 00:35: «AUMENTE O TAMANHO DA CARTA QUE APARECE FLUTUANDO MELHORE A HIERAQUIA VISUAL» |

## TV SAL
- Sem putômetro; coluna com os quatro rostos que acendem por turno. Cabeçalho do «Plantão» em cinza-claro (pedido: sem painéis amarelos).
- Easter egg: relógio «20:07» = 20/07, Dia do Amigo no Brasil.

## Produção
- Cartas inteiras e oficiais, primeira impressão em papel. `cartas_comandantes.py` faz recortes, nada é redesenhado.
- Auras: `python3 kit/vitrine/aura_quadros.py cards/aura 90 15 yshtola@branco+azul+preto=cards/yshtola.png:11 edgar@vermelho+branco+preto=cards/edgar.png:7 urdragon@branco+azul+preto+vermelho+verde=cards/urdragon.png:19 atraxa@verde+branco+azul+preto=cards/atraxa.png:13` (90 quadros = 6 s por fala).
- Motor (opcional, retrocompatível): aura multicolor, `tv.inteira` (chassis inteiro no quadro), `tv.plantaoCor`. Regressão: 10 quadros do MB-EP39 (sem aura) e as seis auras simples iguais byte a byte.
- Capa: `capa_ep40.py` (pedido do fundador; exceção ao modelo fixo). Arte: Y'shtola, Magali Villeneuve.
- Vozes: autorizadas pelo fundador a 22/12/2026 00:27 («Gerar vozes, ~37 s»); uma geração por personagem, 447 créditos (Burn 176, Mana 271). Textos em `faixas_elevenlabs.txt`.

## Rubrica de seleção (SHOWRUNNER §4.2)
- Pauta e roteiro do fundador; não se refaz a ideação (§4.3).

## Controlo de qualidade
- v2 (a publicar): só mudaram os quadros das quatro cartas (e 2 quadros aos 26,8 s); mesma voz, 0 créditos.
- Final: 35,20 s, −14,6 LUFS, pico −2,2 dBTP, fecho presente, sem problemas mensuráveis; `bordas.py` e `check_quadro.py` OK com os tempos da voz; cortes iguais às marcas de tempo das palavras; quadros conferidos a olho. A voz não foi ouvida nem transcrita.
- Prévia: `bordas.py` OK (tela da TV entre 107 e 770 px, chassis inteiro); `check_quadro.py` OK; fecho presente. Avisos do QC (−16,1 LUFS e silêncio aos 30,7–32,9 s) vêm da falta de voz. Folha de contacto conferida a olho.

## Ficheiros finais
- Final: `/mnt/project-files/manaburn/ep40/ManaBurn_Ep40_Seu_Amigo_916_v2.mp4` (não se versiona; a v1, sem sufixo, não se publica).
- Prévia: `/mnt/project-files/manaburn/ep40/MB_EP40_PREVIA_SEM_VOZ.mp4` (não se versiona). Capa: `manaburn/episodios/ep40_seu_amigo_comandante/MB_EP40_CAPA.png`.

## Pendências
- O fundador vê o final e aprova a versão exata. Pronúncias a ouvir: Y'shtola, Ur-Dragon, Atraxa.

## Handoff
- 22/12/2026 · Claude. Feito: pauta, factos, motor, prévia, capa, textos, vozes, final e QC. Falta: aprovação da versão exata, leitura de 24 h do MB-EP39, publicação pelo fundador.
