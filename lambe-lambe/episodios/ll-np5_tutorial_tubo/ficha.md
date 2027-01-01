# Ficha · LAMBE-LAMBE · LL-NP5 · «O Tubo mostra o app»

**Vale a v3 (01/01/2027, 21:06 UTC), 30,20 s. Falta o fundador ouvir, aprovar a versão exata e publicar.** A v1 e a v2 não são publicáveis.

## Identificação
- Frente: Lambe-lambe, «Na prática» · Reel 9:16 · demonstração do app · público: colecionador.
- Pedido: fundador, 01/01/2027 17:12 UTC: «Era só o tutorial que te enviei montar com a voz que estava faltando e música de fundo» (`nucleo/DECISOES.md`). Variável em teste: 0.

## Revisão de direção (v3)
Ordem de revisão do fundador (20:38–20:42 e 21:06 UTC): sem «Três coisas» nem «Ler suas cartas», até 35 s, VOZ IBISSON, avatares com rostos de planinautas. Tese: a sua pasta de Magic cabe no celular, com valor, e começa com uma carta.

| Critério | Resultado |
|---|---|
| Total ≤ 35,0 s com fecho | 30,20 s |
| Primeira troca de tela ≤ 3,6 s | 2,8 s |
| Nenhum intervalo > 3 s sem mudança | máximo medido 2,4 s |
| Sem «Três coisas», «Ler suas cartas», «um minuto», «eu sou o Tubo», Lives | cumprido |
| Uma só voz; marcas de palavra iguais ao texto | cumprido (marcas do ElevenLabs; o agente não ouve) |
| Valor visível ≥ 1,2 s antes do fecho | 1,9 s |
| Essencial entre y 220 e 1540 e fora da faixa direita | cumprido na folha de contacto; título e balão estreitados em relação à ordem. O pulso à volta do botão passa dos 1540 |
| «328,02 €» no quadro 0; carta inteira em `salva` | cumprido |
| Nenhum boneco genérico | cumprido; **falta o recorte do Ajani**, a Liliana repete-se |

## Gancho visual
Quadro 0: «Você sabe tudo o que tem na sua pasta de Magic?», três telas com cartas e «328,02 €», TUBO à frente.

## Rubrica (1–5, medida no final)
| Relevância visual | Impacto inicial | Clareza | Curiosidade | Pagamento | Identidade |
|---|---|---|---|---|---|
| 5 | 4 | 5 | 4 | 4 | 4 |

Sem seleção entre candidatos: é montagem por ordem do fundador.

## Roteiro definitivo
| Entrada | Fala | Tela |
|---|---|---|
| 0,00 | Você sabe tudo o que tem na sua pasta de Magic? | leque de telas |
| 2,81 | No BINDER, você vê a sua coleção e quanto ela vale. | Binder, valor ampliado |
| 6,37 | Toda carta que você salva vem para cá. | a carta entra na coleção |
| 9,00 | Falta alguma? | Explorar, busca |
| 9,87 | Em Explorar, tem cartas de colecionadores e lojas. | par de cartas ampliado |
| 13,29 | Toque em «Quero». | «Quero» ampliado |
| 14,47 | As mensagens ficam no balão. | balão |
| 16,57 | No perfil, ficam as suas vitórias. | campeonatos |
| 19,20 | Agora é com você. | botão do scanner |
| 20,48 | Toque neste botão e aponte para uma carta. | botão grande |
| 23,03 | O app diz qual é e quanto vale. | leitura real, R$ 15,00 |
| 26,33 | (música) | fecho padrão |

## Fontes e evidências
`fontes.md`; cinco prints do fundador (01/01/2027, 20:16–20:17); leitura real de 24/10/2026 (`comum/outro/scan/`), acelerada para a fala: nenhum texto promete rapidez.

## O que foi trocado nas telas (`render/telas.py`)
- Avatares: o do fundador passou a ser o TUBO; os colecionadores, rostos de planinautas (arte oficial, sem nome escrito); as lojas, um ícone desenhado. Nomes: «Você», «Colecionador», «Loja», «Jogador», «BINDER».
- «Teste», «Opson» e «Neuza lanches» no perfil: «Campeonato» e «Loja». **A contagem, o formato, o número de jogadores e as datas são os do print.** Os retratos das medalhas passaram a taça.
- Perfil: tirado o aviso «Seleção IA fechada»; o título cortado por ele ficou «Cartas».
- Destaques ampliados, anéis de toque e a carta a entrar no Binder são animação nossa. O print vazio de Lives («Você viu tudo por agora») não foi usado.
- Os prints estão em euros e a leitura do scanner em reais.

## Controlo de qualidade
`qc.json`: 1080×1920, 30 fps, −14,3 LUFS, pico −2,2 dBTP (P1 só do perfil Lambe-lambe, que pede < −6), fecho presente, sem corte lateral. O agente não ouve: **conferir «Magic», «BINDER» e as pausas**.

## Ficheiros finais
- Vídeo `LL-NP5_Tutorial_Colecionador_v3.mp4` e capa `LL-NP5_CAPA_v3.png`, entregues na conversa do projeto «Binder Marketing» a 01/01/2027 (não versionados). Montagem: `render/telas.py` e `render/telas_video_v3.py` (os prints originais, com rostos de terceiros, não vão para o repositório). `render/tutorial.py` é o da v1 e do LL-NP6.
