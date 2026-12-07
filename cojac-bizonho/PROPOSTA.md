# Cojac & Bizonho · proposta, estado e handoff

**Atualização 07/12/2026:** a pedido do fundador (17:03) a série entrou na `main` na pasta `cojac-bizonho/` e na grade como frente em desenvolvimento (passos 1–5 e a linha do registo do §4 feitos; `nucleo/DECISOES.md` 07/12). Personagens = folha sépia (`kit/personagens/REFERENCIA_FIXA_dupla_sepia.jpg`). Continuam abertos os pontos 2–5 do §3 e as folhas em alta resolução.

**Estado (06/12/2026):** série de tirinhas **em desenvolvimento**, não ativa e fora do catálogo e de `series.yaml`.
- **Decidido pelo fundador:** nomes, papéis, direção de diálogo e Bizonho como menino de capuz de coelho (`nucleo/DECISOES.md`, 06/12/2026).
- **PROPOSTA:** o resto.
- **Nada foi commitado:** o trabalho está na branch local `proposta/quadrinhos-esfinge-coelho` e no patch `/mnt/project-files/quadrinhos/quadrinhos.patch`.

## 1. Documentos

| Ficheiro | Conteúdo | Estado |
|---|---|---|
| `CONTEXTO.md` | Bíblia: conceito, nomes, papéis, Cojac, Bizonho, dinâmica, **bíblia de diálogo** (§7), mundo, restrições, quadro de estado | reescrito a 06/12 |
| `IDENTIDADE_VISUAL.md` | Ponto de partida e avaliação das folhas, mestras (vistas), proporções e escala, 12 expressões e gestos de cada um, paletas, traço, regras por situação, o que nunca muda | novo a 06/12 (substitui `DESIGN_V2.md`) |
| `MODELO_CARROSSEL.md` | Modelos A e B, grelha 1080 × 1350, zonas seguras, balões, **cabeçalho com o símbolo BINDER** e como dizer «Magic» sem o logótipo de Magic | novo a 06/12 (marca revista às 01:59) |
| `REVISAO_FOLHAS_2026-12-06.md` | Avaliação das 3 folhas geradas no Gemini a 06/12 e prompts de correção R-B e R-C | novo a 06/12 |
| `comum/marcas/binder_simbolo.png` + `comum/marcas/LEIA-ME.md` | Símbolo BINDER (cópia sem alterações do PNG de 09/11) e a sua linha no LEIA-ME | novo a 06/12 |
| `TIRINHAS_EXEMPLO.md` | As 5 tirinhas de validação (T01–T05), texto final e composição | reescrito a 06/12 |
| `PROMPTS_GEMINI.md` | Prompts A–F com blocos ESTILO e PERSONAGENS, separação entre visual, narrativa, texto, composição e originalidade | reescrito a 06/12 |
| `PERFIL.md` | Perfil operacional pelo modelo `nucleo/modelos/PERFIL_SERIE.md` | reescrito a 06/12 |
| `carrosseis/montar.py` | Montagem dos carrosséis (modo prova/final, cabeçalho BINDER, modelos A/B), zero créditos | novo a 06/12 |
| `carrosseis/t01…t05/roteiro.json` | Texto final e balões das 5 tirinhas | novo a 06/12 |
| `referencias/REFERENCIAS.md` | O que é cada referência recebida e os princípios tirados | novo a 06/12 |
| `referencias/FONTES.md` | Pesquisa de Magic (esfinges, azul; coelhos ficam como contexto) | atualizado |
| `NOMES.md` | Estudo de nomes de 04/12, encerrado pela decisão de 06/12 | atualizado (só registo) |
| `REVISAO_FOLHAS_2026-12-04.md` | Correções das folhas de 04/12 (válidas para o Cojac) | nota de 06/12 |
| `historico/` | Toda a proposta Contra & Ficha de 04–05/12 (bíblia, design v2, prompts, linha de carrosséis, tiras e protótipos) | arquivo |

Imagens fora do Git, em `/mnt/project-files/quadrinhos/`:
- `folhas/`: as folhas de 04/12 em nanquim;
- `referencias/anexos_2026-12-06/`: os anexos de 06/12;
- `carrosseis/provas_2026-12-06/`: as provas de layout das 5 tiras, sem arte.

## 2. Diferenças exatas em relação à versão anterior (Contra & Ficha, 05/12)

| Antes | Agora |
|---|---|
| Nomes em proposta: Contra (esfinge) e Ficha (coelho) | **Cojac** e **Bizonho**, decididos |
| Ficha = coelho branco antropomórfico (e, no design v2, branco-verde com «primos» 1/1) | **Bizonho = menino de 8–9 anos com capuz de orelhas de coelho**. O entalhe na orelha esquerda e o código de orelhas O1–O6 passam para o capuz; o lenço dourado e os primos saem; entram a caixa de deck vermelha, as sardas e os ténis mostarda |
| Design v2 do Contra: juba de penas no lugar do nemes | **Volta o nemes de faixas** (é a marca mais forte de «esfinge» e vem da folha de 04/12). Ficam a **gema em gota**, as asas de penas maiores e sempre visíveis e a cauda com tufo; sai a juba |
| Linha «pose contra decisão» (aggro × combo, cada tira um preconceito de estilo de jogo) | **Conversa inteligente** entre um imaginativo e um irónico, sobre o comportamento de jogadores; o aggro × combo passa a ser um dos territórios possíveis |
| Contra «ganha» pela antecipação; Ficha certinho das regras | Papéis do fundador: Bizonho provoca e imagina, Cojac contrapõe; **igualdade** obrigatória |
| C01/C02 de 4 quadros em 5 slides, sem cabeçalho | Mesmo ritmo (modelo A) + modelo B (uma tira por página), **cabeçalho fixo com o símbolo BINDER e o nome da série** em cima à esquerda (sem logótipo de Magic, decisão de 06/12 01:59), zonas mortas do Instagram |
| Prompts R1–R4 e V2-A–D | Prompts A–F (mestra da dupla, Cojac, Bizonho, dupla, tirinha quadro a quadro, montagem) |
| `montar.py` com recortes das folhas | `carrosseis/montar.py` com roteiro JSON, artes por quadro, logótipo oficial obrigatório no modo final |

## 3. Pendências do fundador

Não há nenhuma pendência externa: o símbolo BINDER já está no repositório.

1. **Corrigir as folhas do Gemini** com os prompts R-B (Cojac) e R-C (Bizonho) de `REVISAO_FOLHAS_2026-12-06.md`, escolher e depois gerar a D (dupla).
   - Cojac: rosto claro, pelo liso, patas e asas maiores.
   - Bizonho: orelhas sempre presentes e segundo o código, traço de pincel.
2. Decidir a escala do Cojac: 1,0 B, como proposto, ou pequeno, como saiu no Gemini.
3. Aprovar ou ajustar: o cabeçalho com o símbolo BINDER e o nome da série, e o modelo A como padrão.
4. Escolher a fonte de lettering (provisória: Patrick Hand, OFL) e a ordem do título («Cojac & Bizonho»).
5. Aprovar as 5 tirinhas de validação ou pedir outras.
6. **Criar a frente** (catálogo e `series.yaml`), quando quiser.
7. Dizer se esta proposta entra já no Git (`main`) como série em desenvolvimento.

## 4. O que se promove depois da aprovação

| Passo | Ficheiro | Alteração |
|---|---|---|
| 1 | `cojac-bizonho/` | renomear para a pasta definitiva se o fundador quiser (ex.: `cojac-bizonho/`) |
| 2 | `nucleo/CATALOGO_EDITORIAL.md` | secção «Cojac & Bizonho» (série, em desenvolvimento, território, formatos, relação com o app) |
| 3 | `series.yaml` | entrada nova (palavra de arranque, pasta, sem vozes nem trilhas) |
| 4 | `AGENTS.md` §1 | linha na tabela (`cojac` / `bizonho` / `tirinha`) |
| 5 | `STATUS.md` | linha em «Em desenvolvimento» |
| 6 | `cojac-bizonho/kit/personagens/` | mestras aprovadas (as PNG só entram depois da aprovação) |
| 7 | cada tira | ID, `memoria.py pauta`, linha no registo, pasta `carrosseis/tNN_<nome>/` com as artes |

Antes de cada commit: `python3 -I comum/ferramentas/validar_repo.py` e `python3 comum/ferramentas/memoria.py validar`.

## 5. Handoff

```
HANDOFF · 06/12/2026 ~02h20 UTC · Claude
Repositório: ibisson254/GERADOR-DE-VIDEO-BINDER · branch local proposta/quadrinhos-esfinge-coelho sobre main dd81e29 · nada commitado nem enviado (conferido: git status) · patch em /mnt/project-files/quadrinhos/quadrinhos.patch (git apply --check OK sobre dd81e29)

Objetivo atual: deixar pronta a identidade editorial e visual da série de tirinhas Cojac & Bizonho, sem créditos e sem ativar a série.

Conteúdos tocados (comum/REGISTRO_EDITORIAL.md): nenhum (as tirinhas T01–T05 são de validação, sem ID de conteúdo).

Encerramento: não se aplica (nenhum episódio).

Decisões tomadas nesta sessão:
- Nomes COJAC e BIZONHO, papéis, igualdade e direção de diálogo (fundador) · registada em nucleo/DECISOES.md 06/12: sim (no patch, não commitada)
- Bizonho = menino de capuz de coelho (fundador, 01:05) · registada: sim (no patch)
- Marca BINDER no lugar do logótipo de Magic (fundador, 01:59) · registada: sim (no patch)
- Propostas: nemes + gema no Cojac; design do Bizonho; modelo A/B; cabeçalho com o símbolo BINDER · em PROPOSTA.md

Documentos consultados:
- AGENTS.md, STATUS.md, nucleo/CONSTITUICAO_EDITORIAL_BINDER_ORIGINALS.md, nucleo/CATALOGO_EDITORIAL.md, nucleo/SHOWRUNNER.md, nucleo/DECISOES.md, nucleo/modelos/HANDOFF.md, nucleo/modelos/PERFIL_SERIE.md, comum/marcas/LEIA-ME.md
- cojac-bizonho/ (toda a proposta de 04–05/12) e /mnt/project-files/quadrinhos/
- Regras Abrangentes 903.5a (100 cartas no Commander, com o comandante)

Alterações realizadas (sem commit):
- cojac-bizonho/CONTEXTO.md, PERFIL.md, TIRINHAS_EXEMPLO.md, PROMPTS_GEMINI.md · reescritos
- cojac-bizonho/IDENTIDADE_VISUAL.md, MODELO_CARROSSEL.md, referencias/REFERENCIAS.md, carrosseis/montar.py, carrosseis/t01–t05/roteiro.json · novos
- cojac-bizonho/NOMES.md, REVISAO_FOLHAS_2026-12-04.md, referencias/FONTES.md, PROPOSTA.md · atualizados
- cojac-bizonho/REVISAO_FOLHAS_2026-12-06.md, comum/marcas/binder_simbolo.png e a linha em comum/marcas/LEIA-ME.md · novos
- cojac-bizonho/historico/ · arquivo da proposta Contra & Ficha
- nucleo/DECISOES.md · entrada de 06/12
- Não tocados: CATALOGO_EDITORIAL, series.yaml, AGENTS, STATUS, outras frentes

Validação: validar_repo.py 1 problema P2 já existente (vince/kit/v1/), 0 graves; memoria.py validar OK.

Tarefas pendentes:
- corrigir as folhas (R-B, R-C) e gerar a D · depende do fundador (quota de imagem)
- aprovar design, modelo de carrossel, fonte e tirinhas · depende do fundador
- decidir commit na main e criação da frente · depende do fundador

Próximo passo concreto: o fundador cola os prompts R-B e R-C de cojac-bizonho/REVISAO_FOLHAS_2026-12-06.md no Gemini, com as folhas de 06/12 anexadas, e envia o resultado ao Claude.
```

## 6. Registo de revisões

- 04/12 23h35 UTC: proposta inicial «Contra & Ficha» (missão do fundador de 04/12 23:18) · sem commit
- 04/12 23h55 UTC: revisão em nanquim (pedido do fundador): PROMPTS_GEMINI.md com estilo nanquim e R1–R4; CONTEXTO.md §5 e §9 (asas e cauda sempre visíveis, corpo de leão, pernas curtas e olhos calmos do coelho, toucado de faixas largas); REVISAO_FOLHAS_2026-12-04.md novo · sem commit
- 04/12 ~00h UTC: tirinha T2 «Sete terrenos» montada a partir das folhas em nanquim (P&B e cor) + prompt T2 em PROMPTS_GEMINI.md §4 · sem commit
- 05/12 ~00h20 UTC: o fundador pediu carrossel e a linha do comentário aggro × combo: LINHA_CARROSSEIS.md, C01 (9 slides P&B e cor), prompt C01, PERFIL (formato carrossel) e CONTEXTO §7 · sem commit
- 05/12 ~00h45 UTC: o fundador recusou o C01 de 9 slides e enviou como referência tiras de jornal em carrossel (4 quadros + tira inteira). Formato v2: C01 «Exige cérebro» e C02 «É simples» (5 slides cada, P&B e cor) em carrosseis/v2_tiras/, prompts V2, LINHA §3–4 e PERFIL atualizados · sem commit
- 05/12 ~00h55 UTC: design v2 dos personagens a partir dos arquétipos do Magic (DESIGN_V2.md, nota em CONTEXTO §5) · sem commit
- 06/12 ~01h50 UTC: missão «Cojac & Bizonho»: nomes e papéis decididos, Bizonho = menino de capuz de coelho; CONTEXTO, PERFIL, TIRINHAS_EXEMPLO e PROMPTS_GEMINI reescritos; IDENTIDADE_VISUAL, MODELO_CARROSSEL, REFERENCIAS e carrosseis/montar.py novos; proposta anterior arquivada em historico/; DECISOES 06/12 · sem commit
- 06/12 ~02h20 UTC: o fundador trocou a marca de Magic pela marca BINDER (01:59). Cabeçalho com o símbolo BINDER e o nome da série; MODELO_CARROSSEL §3–4, montar.py, PERFIL, PROMPTS e DECISOES atualizados. Avaliação das 3 folhas do Gemini em REVISAO_FOLHAS_2026-12-06.md, com os prompts R-B e R-C · sem commit
