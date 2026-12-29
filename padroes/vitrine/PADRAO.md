# Padrão · Mana & Burn · Vitrine

**Quando:** o fundador pede «vitrine». **IDs:** `MB-VITNN`, fora da numeração MB-EPNN. **Referência:** MB-VIT01 «Vitrine #01 · Doomsdrop», **v2** (`manaburn/vitrine/01-doomsdrop/`; a v1 não é publicável).

## Fonte das regras (não copiar, ler)

| O quê | Onde |
|---|---|
| Regras e exceções do formato (sem personagens, sem sala nem TV SAL, sem fecho do scanner nem `outro_binder_916.mp4`, logo por baixo da última carta, marca d'água, fundo carvão, carta ~85 %, aura, cortes, crédito, troca ≤ 6 s, mistura) | `nucleo/DECISOES.md` 14/12/2026 (18:39) |
| **Voz e trilha** (VOZ IBISSON, `manaburn/musica.mp3`, mistura) | `nucleo/DECISOES.md` 29/12/2026; valores em `series.yaml`, `manaburn.formatos.vitrine` |
| Cores da aura (preto, branco, incolor) | `manaburn/kit/vitrine/aura_carta.py` (`TIPOS`) |
| Ajustes aprovados na revisão R3 (insert da carta citada no gancho, carta a 0,66 com A/B por baixo, crédito 28 px, sementes fixas) | `manaburn/vitrine/01-doomsdrop/ficha.md` («Revisão de direção») |
| Tom da série (gíria, acidez só para o meta); as vozes da dupla não entram na Vitrine | `manaburn/PERFIL.md` |

## Estrutura do episódio (o que a v2 provou)

1. **0–3 s:** quadro 0 = carta do gancho inteira com aura + gancho escrito igual à fala (2 linhas, palavra-chave a amarelo). Se a fala 1 cita outra carta («a mais jogada»), essa carta entra em insert enquanto é dita.
2. **Corpo:** um só narrador (Ibisson) pergunta, responde e corrige; uma carta de cada vez, troca de plano ≤ 6 s; punch-in (máx. 2 por carta) só na linha ou na arte que a fala cita; sheen só na carta incolor.
3. **Fim:** a carta encolhe para 0,66, crédito logo abaixo, caixas A/B por baixo (sem tapar a carta), logótipo BINDER por baixo das caixas e corte seco para o quadro 0 (loop).
4. Duração: a que a história pede (MB-VIT01 = 42,2 s, 11 falas). CTA do app só na legenda.

## Como produzir (pipeline da v2)

Copiar `manaburn/vitrine/06-como-funciona-um-turno/render/` (a primeira com um só narrador; mesma base da MB-VIT01 v2) para `manaburn/vitrine/NN-<slug>/render/` e trocar só os dados do episódio:

1. **Cartas:** PNG do Scryfall **da impressão tratada** (nunca outra) em `cards/`, com `cards/FONTES.md` (coleção, número, artista).
2. **Voz** (com autorização): um só nó no ElevenLabs com a VOZ IBISSON e as falas separadas por parágrafos; as marcas de palavra vêm do `creative_get_flow_run_status` → `audio/words.json` (não é preciso transcrever).
3. **`render/plano.py`:** a tabela `L` (fala, texto com *destaque*, pausa antes e depois) → `audio/plano.json` + `voz.wav`.
4. **`render/render.py`:** cartas, tipo de aura por carta, eventos (inserts, punch-ins com foco, sheen, A/B). Render em PIL, 4 processos (≈ 1 min para 1.266 quadros).
5. **`render/audio.py`:** trilha e níveis da regra de 29/12/2026; boom sintetizado nos cortes e som ligado a cada ação.
6. QC (`QC.md`) → entrega em `/mnt/project-files/manaburn/vitrine/NN-<slug>/` → encerramento.

## Cuidados técnicos

- **Sementes fixas por carta** no fumo e nas partículas. Nunca `hash()` do Python (muda por processo e o padrão salta entre blocos de render).
- **Cor ainda sem aura:** o componente tem `preto`, `branco`, `incolor`, `vermelho`, `azul` e `verde` (os três últimos desde o MB-VIT02). Carta multicolor ou terreno → acrescentar o tipo a `TIPOS` em `aura_carta.py` (sem mudar os três que existem) e registar a cor na ficha.
- Legenda gerada das marcas de palavra no mesmo plano que coloca o áudio (desvio 0 quadros); nunca por cima do texto que a fala cita.
- Sem logótipos de terceiros (Magic, Marvel…) fora das próprias cartas.
