# AGENTS.md · Estúdio BINDER (@binder_vision)

Conta do Instagram: **@binder_vision** («BINDER Vision») (confirmado pelo fundador a 16/11/2026; o nome antigo era @binderthetrade (`nucleo/DECISOES.md`). Fichas, legendas e scripts de conteúdos já publicados mantêm o nome antigo).

Ponto de entrada para qualquer agente (Claude, ChatGPT ou outro). As instruções de cada plataforma só remetem para este ficheiro (textos prontos em `nucleo/prompts/`). Este repositório é a fonte de verdade do estúdio (constituição §1).

## 1. Ordem de leitura

1. `STATUS.md`: estado atual, bloqueios e próxima tarefa.
   - Produto: `binder-vision/LEIA-ME.md`: o que é o app BINDER Vision e para que existe o estúdio; `PRODUTO.md` antes de mostrar ou citar o app; `ESTRATEGIA.md` antes de planear a semana ou uma campanha.
2. `nucleo/CONSTITUICAO_EDITORIAL_BINDER_ORIGINALS.md`: regras do estúdio; §1 tem a hierarquia documental.
3. `nucleo/CATALOGO_EDITORIAL.md`: frentes, classificação e estado.
4. `nucleo/SHOWRUNNER.md`: como classificar o pedido, escolher a frente e preparar o briefing.
5. Bíblia e perfil da frente, e só dessa frente:

   | Palavra | Frente | Tipo | Ler |
   |---|---|---|---|
   | `manaburn` / `mana burn` | Mana & Burn · **Sofá** (padrão quando se pede «mana burn», desde 14/12) | Série | `padroes/README.md` → `padroes/sofa/PADRAO.md` → `manaburn/PERFIL.md` → skill `binder-mana-burn-episodio` → `manaburn/LEIA-ME.md` |
   | `vitrine` | Mana & Burn · **Vitrine** (só cartas + narração na VOZ IBISSON, `MB-VITNN`) | Série | `padroes/README.md` → `padroes/vitrine/PADRAO.md` → `nucleo/DECISOES.md` 14/12/2026 e 29/12/2026 |
   | `paradoxo` | Mana & Burn · Paradoxo V3 (só quando pedido pelo nome) | Série | `manaburn/PERFIL.md` → `manaburn/paradoxo_v3/PROMPT.md` |
   | `tubo` / `meta` / `oraculo` | Meta em Curto | Série | `oraculo/PERFIL.md` → `oraculo/PROMPT_MESTRE_MONTAGEM.md` (montagem desde 08/12/2026, prevalece) → `oraculo/CONTEXTO.md` |
   | `tubo segunda` / `tubo quinta` | Meta em Curto · ciclo semanal | Série | `oraculo/CICLO_SEMANAL.md` → `python3 -I oraculo/previsoes/ciclo.py segunda` ou `quinta` |
   | `conde` | Conde de Manaforte | Série | `conde/PERFIL.md` → `conde/CONTEXTO.md` |
   | `especial` | Especiais e homenagens | Pontual | constituição §14 + bíblias das séries envolvidas |
   | `orbita` | Órbita · Star Trek | Temática | `orbita/CONTEXTO.md` → `orbita/gerador/LEIA-ME.md` |
   | `lambe` / `post` | Lambe-lambe | Espontânea | `lambe-lambe/CONTEXTO.md` → skill `binder-posts-instagram` |
   | `cojac` / `bizonho` / `tirinha` | Cojac & Bizonho (tirinhas em carrossel; em desenvolvimento desde 07/12) | Série | `cojac-bizonho/PERFIL.md` → `cojac-bizonho/CONTEXTO.md` → `cojac-bizonho/IDENTIDADE_VISUAL.md` |
   | `lisa marie` / `lisamarie` / `no ar` | Lisa Marie no Ar (série em desenvolvimento desde 19/11; sem master, voz nem trilha aprovados) | Série | `lisa-marie/PERFIL.md` → `lisa-marie/CONTEXTO.md` → `lisa-marie/IDENTIDADE_VISUAL.md` |
   | `vince` / `vinci` / `mercado` / `preco` | Vince Vault · Multiverse Capital (frente aprovada 12/11, em desenvolvimento) | Série | `vince/PERFIL.md` → `vince/CONTEXTO.md` (direção 2D; o material 3D é arquivo: `vince/MODELO_3D.md`, `vince/V03_PLANO.md`) |

6. `comum/REGISTRO_EDITORIAL.md` (memória editorial de todas as frentes) e `comum/easter_eggs.md`: não repetir tema, objeto nem egg. Auditoria de originalidade em `nucleo/SHOWRUNNER.md` §2.3.
7. Domingo, com prints do Instagram Insights: `comum/insights/LEIA-ME.md`.

`series.yaml` tem a configuração técnica de cada frente (pastas, vozes, trilhas, episódio de referência).

## 2. Produzir um conteúdo

1. Pauta: auditoria de originalidade (`python3 comum/ferramentas/memoria.py pauta …`) e linha nova em `comum/REGISTRO_EDITORIAL.md`.
2. Ficha a partir de `nucleo/modelos/FICHA_EPISODIO.md`; estratégia pela constituição §3; **gancho visual (7 campos) e revisão narrativa antes do roteiro e da voz** (`nucleo/SHOWRUNNER.md` §4.1–4.2). Roteiro pensado noutro agente (ex.: ChatGPT): não se refaz; segue `nucleo/SHOWRUNNER.md` §4.3.
3. Produzir; validar com `nucleo/CHECKLIST_QUALIDADE.md` e os critérios do perfil.
4. Entregar: vídeo, capa, legenda, comentário fixado, texto alternativo, fontes, e as limitações reais.
5. **Encerramento obrigatório** (`nucleo/SHOWRUNNER.md` §6): pacote e ficha na pasta do episódio, registo, histórico, STATUS, handoff, `memoria.py encerramento <ID>` OK, commit enviado e conferido no GitHub. Nunca vídeos renderizados. Não se declara um episódio arquivado sem o commit conferido.

Previsões do TUBO: toda produção de Meta em Curto começa por `python3 -I oraculo/previsoes/ciclo.py continuacao` e toda previsão nova entra em `oraculo/previsoes/registo.yaml` antes da voz (`oraculo/CICLO_SEMANAL.md` §0).

Regras que nunca mudam: não inventar factos nem funções/telas do app; todo vídeo termina com `comum/outro/outro_binder_916.mp4` (exceto Órbita, Expedição com fecho próprio desde 14/11 e exceções registadas em especiais); sem corte lateral no formato da frente, conferido no ficheiro final.

Frente nova: fim de `nucleo/CATALOGO_EDITORIAL.md`. Mudança de regra: `nucleo/DECISOES.md`. Conteúdos publicados ou aprovados não se reabrem.

## 3. Segurança

- Não apagar ficheiros sem autorização do Ibisson.
- Nada de force push nem de reescrever histórico.
- **Git direto para a `main`** (fundador, 13/11/2026): com o render feito e `memoria.py encerramento <ID>` + `validar` sem erros, o conteúdo entra na `main` na mesma sessão (commit na `main` ou merge imediato da branch), sem PR à espera de aprovação. Alterações pedidas depois entram como commit novo na `main`. Se o encerramento ou a validação falharem, o trabalho fica numa branch e o handoff diz porquê.
- Não sobrescrever originais nem versões sem comparar.
- Nunca versionar credenciais, chaves API ou dados de testadores.
- Não publicar no Instagram.
- Não gastar créditos de serviços externos (ElevenLabs, música, imagem, vídeo) sem autorização explícita.
- Não mudar a identidade visual, sonora ou editorial de uma série por preferência própria.
- Perante uma decisão irreversível, um conflito de versões ou um custo: parar só essa ação, preservar o estado e pedir autorização.

## 4. Retoma entre sessões e plataformas

- Clonar com profundidade 1 e ler `STATUS.md` antes de qualquer outra coisa.
- No fim de cada sessão: commit, `STATUS.md` atualizado e handoff no formato de `nucleo/modelos/HANDOFF.md`.
- O `STATUS.md` guarda só o estado ativo (≤ 6 KB); o que fecha passa para o topo de `comum/status_arquivo.md` (decisão de 26/11/2026). Não se lê o arquivo no arranque, só quando um item antigo é preciso.
- Nada do que importa fica só na conversa: decisões em `nucleo/DECISOES.md`, conteúdos e estados em `comum/REGISTRO_EDITORIAL.md`, cronologia em `comum/historico.md`, números em `comum/insights/`, episódios nas fichas.
- Antes de fechar: `python3 comum/ferramentas/memoria.py validar` sem erros.
