# Ficha · Mana & Burn · Vitrine #15 · «O custo também dispara habilidades?» (MB-VIT15)

## Identificação
- ID editorial: MB-VIT15 (dado pelo fundador; livre no registo a 02/01/2027) · formato Mana & Burn · Vitrine, com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026).
- Estado no registo: EM PRODUÇÃO. **Prévia sem voz entregue; voz por autorizar.**
- Pedido do fundador: 02/01/2027 09:50 UTC, «PROMPT MASTER» da MB-VIT15. Print do comentário às 10:02 («Tem que colocar esse comentário»).
- **Aprovação do fundador: por escrever, depois de ver e ouvir o vídeo com voz.**

## Originalidade
- `memoria.py pauta --objeto "Lembas, Fanatical Offering" --tema "sacrifício como custo dispara habilidade, pilha"` → **LIVRE** (02/01/2027).
- Continua a MB-VIT07 (pilha), a MB-VIT13 (ativada) e a MB-VIT14 (desencadeada). Nova aqui: o gatilho que nasce durante o pagamento e espera.

## Editorial
- Tese: pagar um custo pode disparar uma habilidade, que espera o fim da conjuração e resolve primeiro.
- Classe: regra / tutorial, com participação da comunidade. Complexidade: média.

## Gancho visual (7 campos)
1. Quadro 0: Lembas inteiro, «O CUSTO TAMBÉM DISPARA?».
2. Objeto: Lembas (LTR 243).
3. Ação no primeiro segundo: carimbo «SACRIFICADO!» aos 0,4 s e o disparo aos 0,6 s.
4. Som: pancada grave e estalo.
5. Até 3 s: o comentário real, aos 1,2 s.
6. Promessa: saber se o custo dispara outra habilidade.
7. Pagamento: o disparo na F3b e a pilha na F4c.

## Roteiro
`roteiro_temporizado.md`, com duas versões:
- **A, integral:** roteiro do fundador, sem mudar uma palavra. 54,3 s estimados, 772 caracteres de voz.
- **B, curta:** cortada para caber no alvo de 30 a 35 s. 34,9 s, 490 caracteres. **É proposta: as falas mudam e precisam de aprovação.**

O roteiro pedido não cabe em 35 s ao ritmo da VOZ IBISSON. Falta o fundador escolher.

## Rubrica do gancho (SHOWRUNNER §4.1, prevista, 1 a 5)
Relevância visual 5 · impacto 4 · clareza 4 · curiosidade 4 · pagamento 5 · identidade 5. Falta a medida no vídeo com voz.
Rubrica de seleção: não se aplica, o tema e o roteiro vieram do fundador.

## Comentário da comunidade
Recorte do print real, sem edição (foto, @, texto). Só os cantos foram arredondados e entrou uma moldura amarela. `comentarios/minhascartinhasmtg.png`.

## Cartas e auras
`cards/FONTES.md`. Uma carta dominante por cena; na compra, a ficha de Mapa domina e os dois versos ficam pequenos.

## Produção
- Pipeline `render/plano.py <trabalho> [integral|curta]` → `render.py` → `audio.py` → `capa.py`, a partir da MB-VIT14. Novo: print real, pilha em pé, grimório a embaralhar, marca-texto translúcido em vez de contorno (o contorno riscava as letras).
- **Trilha:** `manaburn/musica.mp3` a partir de 8 s. Na prévia, trilha e efeitos, sem voz. Easter egg: nenhum.
- **Voz:** por gerar. `voice_id` em `series.yaml`; texto em `audio/texto_voz_*.txt`. Estimativa pela MB-VIT14 (cerca de 1 crédito por caractere): A ≈ 775, B ≈ 490.
- Cabeçalho «MAGIC SEM MISTÉRIO», como nas MB-VIT06 a 14; o pedido não o refere.

## Controlo de qualidade (prévias, `qc.json`)
| Critério | Alvo | A | B |
|---|---|---|---|
| Resolução / fps / codecs | 1080×1920, 30, H.264 + AAC 48 kHz | sim | sim |
| Duração | 30 a 35 s | 54,3 s (fora) | 34,9 s |
| Loudness / pico | −14 LUFS / < −1 dBTP | −14,0 / −2,2 | −14,0 / −2,9 |
| Maior intervalo entre planos | ≤ 6 s | 4,6 s | 3,9 s |
| Render determinista | igual com sementes diferentes | igual (1 quadro) | mesmo código |
| Cortes laterais | carta inteira | sim | sim |
| Fecho do scanner | não se usa | ausente | ausente |
| Voz menos música | ≥ 20 dB | por medir, sem voz | por medir, sem voz |

Visto em quadros parados, não em reprodução. O QC final só fecha com a voz.

## Por ouvir quando houver voz
«Lembas», «Fanatical Offering», «desencadeada» e «grimório».

## Ficheiros (não versionados)
- `ManaBurn_Vitrine15_PREVIA_A_integral.mp4` e `ManaBurn_Vitrine15_PREVIA_B_35s.mp4`, entregues na conversa de 02/01/2027. Refazem-se com os scripts de `render/`.
- Capa: `capa.jpg`, nesta pasta.

## Pacote de publicação
- [x] `legenda.txt` (texto do fundador; acrescentados só créditos e hashtags) · [x] `comentario_fixado.txt` · [x] `texto_alternativo.txt` · [x] `fontes.md` · [x] `capa.jpg` · [ ] vídeo com voz

## Depois de publicar
- Convite de collab a @minhascartinhasmtg, se o fundador quiser. Data, hora e métricas: por preencher.
