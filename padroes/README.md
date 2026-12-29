# Padrões de produção · qual usar em cada pedido

Pasta criada a 14/12/2026 a pedido do fundador («o padrão vitrine e esse agora… quando eu pedir vitrine e esse quando eu pedir mana burn e eles no sofá»; `nucleo/DECISOES.md` 14/12/2026 19:54). Cada padrão tem três ficheiros: **`PADRAO.md`** (o que é, onde estão as regras, como se produz), **`QC.md`** (checklist medível antes de entregar) e **`FICHA_MODELO.md`** (o que a ficha do episódio tem de levar além do modelo geral).

Estes ficheiros **não repetem regras**: apontam para a fonte. Se algo aqui divergir, vale a fonte (`nucleo/DECISOES.md` → perfil da série → `padroes/`). Regra nova muda na fonte e regista-se em `nucleo/DECISOES.md`; aqui só se atualiza o ponteiro.

## Que padrão usar

| O fundador pede… | Padrão | Pasta | IDs |
|---|---|---|---|
| «vitrine», «Mana & Burn · Vitrine», «só as cartas» | **Vitrine**: só cartas grandes com aura na cor da carta, narração em off só com a VOZ IBISSON (`nucleo/DECISOES.md` 29/12/2026) | [`vitrine/`](vitrine/PADRAO.md) | `MB-VITNN` (fora da numeração) |
| «mana burn», «manaburn», «Mana & Burn», «eles no sofá», «na sala» | **Sofá**: Burn e Mana no sofá, sala v3, TV SAL, quadro do Conde, bate-volta, fecho do scanner | [`sofa/`](sofa/PADRAO.md) | `MB-EPNN` |
| «paradoxo» (pedido pelo nome) | Paradoxo V3 (teste de 5, MB-EP31–35) | `manaburn/paradoxo_v3/PROMPT.md` | `MB-EPNN` |

- Na dúvida entre os dois, **«mana burn» sem mais nada = Sofá**. O Paradoxo só entra quando é pedido pelo nome.
- Uma Vitrine nunca leva personagens; um Sofá nunca dispensa a sala, a TV SAL nem o fecho do scanner sem uma entrada nova em `nucleo/DECISOES.md`.
- Ficha, linha do registo e faixa da capa dizem sempre o formato (`Mana & Burn · Vitrine` / `Mana & Burn · Sofá`).

## O que vale para os dois

- Ordem de arranque do `AGENTS.md` §1 e `nucleo/SHOWRUNNER.md` (pesquisa de pauta, `memoria.py pauta`, gancho em 7 campos, revisão narrativa).
- Vozes (`series.yaml`): Sofá = Burn (Talis) e Mana (Erik); Vitrine = Ibisson, narrador único (`manaburn.formatos.vitrine`). Uma geração por voz e **só com autorização do fundador**; prévia sem voz antes, quando o pedido não autoriza já a voz.
- Áudio −14 LUFS, pico < −1 dBTP, música ≥ 20 dB abaixo da voz durante a fala.
- QC automático: `python3 -I comum/qc/qc_video.py <final>.mp4 --frente manaburn` + `nucleo/CHECKLIST_QUALIDADE.md` + o `QC.md` do padrão.
- Entrega: vídeo, capa, legenda PT-BR com «você», comentário fixado, texto alternativo, fontes. Nunca publicar nem versionar vídeos.
- Encerramento: `nucleo/SHOWRUNNER.md` §6 (`eventos.py vozes`, registo, STATUS, `memoria.py validar`, `validar_repo.py`, push na `main` com o workflow `validar` verde).
