# Padrão · Mana & Burn · Sofá

**Quando:** o fundador pede «mana burn» (ou «manaburn», «Mana & Burn», «eles no sofá», «na sala») sem dizer «vitrine» nem «paradoxo». **IDs:** `MB-EPNN`. **Referências:** `manaburn/episodios/ep15_felidar/` (referência completa do kit v3 + abertura + quadro do Conde) e `manaburn/episodios/ep25_paga_um/` (o Sofá completo mais recente, com informação escrita em caixa cinza e fecho do scanner). Revalidado a 09/12/2026 pelo MB-EP32 («Não faça o modelo deles. Na sala»).

## Fonte das regras (não copiar, ler)

Todas em `manaburn/PERFIL.md`, salvo indicação. É o «Padrão v3» da série: molde MB-EP11 + kit v3 + os padrões que se somaram depois.

| Peça | Secção / ficheiro |
|---|---|
| Molde de roteiro: 14 falas em bate-volta, Burn exagera → Mana corrige com o Oracle (≥ 3 correções), pergunta A/B, «Comenta aí.» | «Base do episódio: o que o MB-EP11 (Numot) ensinou»; skill `binder-mana-burn-episodio` §2 |
| Gancho e fecho (TV desliga no ponto verde → fecho do scanner) | «Gancho e fecho» |
| Abertura de carta no quadro 0 | «Abertura de carta»; `manaburn/LEIA-ME.md` (kit/abertura) |
| **Carta grande com aura (desde 23/12/2026)** | «Carta grande com aura»; referências `episodios/ep40_seu_amigo_comandante/` e `episodios/ep43_tres_regras_morreram/` |
| Plano de prova e flip entre cartas | «Plano de prova e flip entre cartas»; `manaburn/LEIA-ME.md` (kit/prova) |
| Informação escrita só em caixa cinza sobre a carta grande | «Informação escrita» (referência `episodios/ep26_um_vira_cinco/episode.js`) |
| Uma imagem real por fala, troca ≤ 3 s | «Feedback visual em cada fala» |
| Quadro do Conde na parede | «Quadro do Conde»; `manaburn/kit/v3/` |
| Sala v3, luz, calendário, TV acesa no quadro 0 | «Luz e cenário»; `manaburn/LEIA-ME.md` |
| Capa (modelo fixo) com faixa «MANA & BURN · EP. NN» | «Capa»; `manaburn/capas/capa_mb.py` |
| Episódio de combo (variante recorrente) | «Episódio de combo» |
| Decisões | `nucleo/DECISOES.md` (21/11 quadro do Conde e kit v3; 21/11 abertura; 22/11 prova; 05/12 caixa cinza; 08/12 dois formatos; 09/12 16:42 «na sala»; 14/12 19:54 este roteamento; 23/12 carta grande com aura) |

## Como produzir

Pipeline do kit em `manaburn/LEIA-ME.md` e na skill `binder-mana-burn-episodio` §6, resumido:

1. Cópia de trabalho do kit `manaburn/` fora do repositório; `episode.js` + `episode.json` a partir do `ep25_paga_um/` (já tem `abertura`, `prova` com `info`, `quadro`/`quadroDir`), com o bloco `prova` do `ep40_seu_amigo_comandante/` (carta a 680 px com aura).
2. Telas e inserts: `telas_<nome>.py` no estilo de `ep25_paga_um/telas_paga_um.py` (744×1040, só cartas e textos oficiais, crédito em cada tela).
3. Prévia sem voz (`ep25_paga_um/previa_sem_voz.py`) para o fundador ver movimento e ritmo antes da voz.
4. Vozes (com autorização): um nó por personagem, falas separadas por pausas, `processar_vozes` pelos cortes.
5. `preview.py` nos tempos de cada plano → `bordas.py` → `render.py` → `kit/v3/check_quadro.py` → `juntar_fecho.py` com `comum/outro/outro_binder_916.mp4` (fecho do scanner obrigatório).
6. QC (`QC.md`) → entrega → encerramento.
