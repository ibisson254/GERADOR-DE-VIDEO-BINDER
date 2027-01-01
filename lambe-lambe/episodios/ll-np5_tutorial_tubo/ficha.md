# Ficha · LAMBE-LAMBE · LL-NP5 · «O Tubo mostra o app»

**Vale a v2 (01/01/2027, 20:19 UTC), 48,1 s; a v1 (gravação corrida, 50,4 s) está no histórico do git. Falta o fundador ouvir, aprovar a versão exata e publicar.**

## Identificação
- Frente: Lambe-lambe, «Na prática» · Reel 9:16 · demonstração do app · público: colecionador.
- Pedido: fundador, 01/01/2027 17:12 UTC: «Era só o tutorial que te enviei montar com a voz que estava faltando e música de fundo» (`nucleo/DECISOES.md`). Variável em teste: 0.

## v2 · cada fala na sua tela
Fundador, 01/01/2027 20:19 UTC, com cinco prints do app: «cada fala dele deve mudar pra tela em questão desfoque ou coloque outros avatar no lugar dos avatares que estao aparecendo e nomes e onde aparece teste. Refine essa ideia».

## Gancho visual
Quadro 0: TUBO à frente de três telas do app com cartas de Magic, «Oi, eu sou o Tubo». Primeira troca de tela aos 6,6 s; daí em diante cada fala tem a sua.

## Rubrica (1–5, medida no final)
| Relevância visual | Impacto inicial | Clareza | Curiosidade | Pagamento | Identidade |
|---|---|---|---|---|---|
| 5 | 3 | 5 | 3 | 4 | 5 |

Sem seleção entre candidatos: é montagem pedida pelo fundador.

## Roteiro definitivo
| Tempo | Fala | Tela |
|---|---|---|
| 0–6,6 | Oi, eu sou o Tubo. (…) Me dê um minuto e eu mostro o que o BINDER faz | três telas em leque |
| 6,6–14,5 | Três coisas: ler, achar, jogar | três aparelhos; scanner; «Quero»; campeonatos do perfil |
| 14,5–23,0 | Explorar; Procura uma?; Toque em «Quero»; mensagens no balão | Explorar, com busca, «Quero» e balão ampliados |
| 23,0–29,1 | Binder; quanto vale; toda carta salva vem para cá | Binder, valor ampliado, a carta entra na coleção |
| 29,1–33,2 | Lives | Lives (Gravações e Agenda) |
| 33,2–37,1 | Perfil; foto, vitórias, configurações | Perfil, três destaques |
| 37,1–44,2 | Agora é com você; o botão; aponte para uma carta | botão do scanner; leitura real, R$ 15,00 |
| 44,2–48,1 | (música) | fecho padrão |

## Fontes e evidências
Cinco prints do fundador (01/01/2027, 20:16–20:17), voz da gravação do tutorial e `faixa_elevenlabs.txt` (0 créditos novos), leitura real de 24/10/2026 (`comum/outro/scan/`).

## O que foi trocado nas telas (`render/telas.py`)
- Avatares: o do fundador passou a ser o TUBO; os outros, bonecos e lojas desenhados. Nomes: «Você», «Colecionador», «Loja», «Jogador», «BINDER».
- «Teste», «Opson» e «Neuza lanches» no perfil: «Campeonato» e «Loja». **A contagem, o formato, o número de jogadores e as datas são os do print.** Os retratos das medalhas passaram a taça.
- Lives: vídeo desfocado (rosto e aviso de ligação perdida), canal «Canal de Magic». O ícone de play é nosso.
- Perfil: tirado o aviso «Seleção IA fechada»; o título cortado por ele ficou «Cartas».
- Destaques ampliados, anéis de toque e a carta a entrar no Binder são animação nossa. O print vazio de Lives («Você viu tudo por agora») não foi usado.
- Os prints estão em euros e a leitura do scanner em reais.

## Controlo de qualidade
`qc.json`: 1080×1920, 30 fps, −14,2 LUFS, pico −2,3 dBTP (P1 só do perfil Lambe-lambe, que pede < −6), fecho presente, sem corte lateral. O agente não ouve: **conferir a passagem entre a voz original e a nova** (timbre e volume).

## Ficheiros finais
- Vídeo `LL-NP5_Tutorial_Colecionador.mp4` e capa `LL-NP5_CAPA.png`, entregues na conversa do projeto «Binder Marketing» a 01/01/2027 (não versionados). Montagem: `render/telas.py` e `render/telas_video.py` (os prints originais, com rostos de terceiros, não vão para o repositório). `render/tutorial.py` é o da v1 e do LL-NP6.
