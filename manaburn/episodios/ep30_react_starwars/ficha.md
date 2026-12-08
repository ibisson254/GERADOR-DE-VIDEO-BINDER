# MB-EP30 · «Magic × Star Wars? Os dois.» (Mana & Burn · React ao teaser oficial)

- **Pedido:** fundador, 08/12/2026 17:10 UTC (via coordenador, a partir da thread do MB-EP29): react de Mana & Burn ao teaser oficial Magic × Star Wars, roteiro de 20–25 s e prompt «ESTILO: MANABURN PARADOXO — REACT, PADRÃO DE QUALIDADE V2». Trechos curtos e transformativos, pausas, zoom, reações; não usar o teaser como fundo contínuo nem fingir que é nosso; payoff «2027» até 7 s; não inventar cartas, Vader comandante, data nem formato; scanner limpo; entregar vídeo, capa, legenda e comentário separados; não publicar.
- **Revisão do fundador (17:30 UTC):** «Tire da tv. coloque em tela cheia atras deles e pode colocar a voz cuidado com o volume do áudio de fundo e cada um deve fazer especulação de como deve ser as principais cartas dos personagens. Refine essa idéia e já terminei o vídeo». Vozes autorizadas nessa mensagem.
- **Frente:** Mana & Burn, React (personagens) com o ritmo do Paradoxo. Roteiro externo: SHOWRUNNER §4.3 (só verificação, encaixe e as alterações abaixo).
- **ID:** MB-EP30 (MB-EP29 em produção noutra thread).
- **Originalidade:** `memoria.py pauta --objeto "teaser Magic × Star Wars (anúncio 2027)"` (08/12/2026): PAUTA LIVRE.

## Factos verificados (`fontes.md`)
O teaser (46,1 s, enviado pelo fundador) mostra cartas a voar, a silhueta de uma figura feita de cartas diante de dois sóis, as marcas Magic: The Gathering e Star Wars e «THE JOURNEY BEGINS 2027». Não mostra cartas, data exata, formato nem produto. Pesquisa web de 08/12 ~17h30 UTC sem cobertura de imprensa: «é oficial» apoia-se no teaser com as duas marcas e na indicação do fundador; falta o link do post original.

## Alterações ao roteiro do fundador (§4.3)
1. «Vader comandante» dito como desejo do Burn («Eu já quero…»), nunca como carta anunciada.
2. «Ainda não há cartas» → «Ainda não mostraram nenhuma carta» (o que o teaser permite afirmar).
3. v2: palpites pedidos pelo fundador, ditos como «chute» e marcados «PALPITE DO BURN/MANA» no ecrã: Burn = Vader preto e vermelho, sacrificando as próprias criaturas; Mana = Yoda verde e branco, pequenininho, protegendo o time.
4. Fim: scanner + logo do fecho e nada depois (regra do fundador de 08/12 01:00), em vez de loop.
5. Scanner com o Sol Ring (carta real; «dois sóis» → Anel Solar), sem o estado interno «BUSCANDO… aguardando texto legível…» (`limpa_scan.py`).

## Roteiro final (v2, 10 falas; tempos em `plano.json`)
B «Isso é Magic ou Star Wars?!» · M «Os dois. E é oficial.» · B «2027?! Eu já quero um Vader comandante!» · M «Calma. Ainda não mostraram nenhuma carta.» · B «Tá, mas dá pra chutar: Vader preto e vermelho, sacrificando as próprias criaturas pra ficar mais forte.» · M «Então o meu chute: Yoda verde e branco, pequenininho, protegendo o time todo.» · M «Mas, por agora, é só o anúncio: a jornada começa em 2027.» · B «Eu voto genial!» · M «Eu desconfio... e você?» · B «Quando sair, escaneia no BINDER.»

## Produção
- v1 (17:25): TV desenhada com o teaser dentro, prévia sem voz 23,37 s (`render_react.py`).
- v2 (18h): teaser em tela cheia atrás da dupla (`render_v2.py`), sprites do kit (`sprites.py`), vozes 290 + 284 = 574 créditos (`faixas_elevenlabs.txt`, `vozes_v2.py`, atempo 1,22), áudio `audio_react.py`: fundo (música Paradoxo + som do teaser) **24 dB abaixo da voz** durante a fala, −14 LUFS. «2027» no ecrã aos 4,5 s. Duração 30,87 s.
- Capa `capa_react.py` (Geist no «2027»: o Bangers desenha o 7 como 1).

## Controlo de qualidade (v2)
`qc_video.py --frente manaburn`: −14,1 LUFS, pico −1,6 dBTP. P0 «fecho ausente» e P1 «quadros pretos 28,5–29,0 s» = parte da logo do fecho padrão (1,5–3,87 s) usada como no Paradoxo (MB-EP28 v6), aceite.

## Falta o fundador
1. Ver o vídeo, aprovar capa, legenda e comentário fixado, publicar e escrever «Aprovação final: <nome> · <data>» aqui; depois `python3 comum/ferramentas/eventos.py concluir MB-EP30 --qc <qc.json>`.
2. Link do post oficial do teaser (para citar a data em `fontes.md`).

## Handoff
08/12/2026 ~18h UTC · MB-EP30 v2 com vozes entregue em `/mnt/project-files/manaburn/ep30_react_starwars/` (vídeo final, capa, grelha, folha, legenda, comentário, alt, fontes); v1 em `v1/`. Vozes autorizadas = PUBLICADO (`eventos.py vozes`). Próximo: aprovação final → `eventos.py concluir MB-EP30`.
