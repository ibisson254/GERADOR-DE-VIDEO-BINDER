# Modelo de acompanhamento · sistema de crescimento

Criado a 10/12/2026. Instrumento de trabalho da missão de crescimento (`nucleo/auditorias/2026-12-10_sistema_crescimento.md`). Não cria regras: aplica a constituição §12 e `comum/insights/LEIA-ME.md`. Hipóteses em `experimentos.yaml` (mesma pasta).

## 1. O que se mede, por ordem de importância nesta fase

Fase atual (proposta, depende do fundador: decisão D1 do relatório): **audiência e confiança primeiro**.

| # | Métrica | Pergunta que responde | Fonte |
|---|---|---|---|
| 1 | Seguidores por 1.000 visualizadores | O conteúdo transforma desconhecidos em audiência? | Insights do Reel (`follows` ÷ visualizadores, calculado) |
| 2 | Partilhas (envios) por 1.000 visualizadores | Alguém achou que valia mandar a um amigo? (o sinal que mais pesa para chegar a não seguidores) | Insights do Reel |
| 3 | Taxa de saltos e tempo médio ÷ duração | O gancho e o ritmo seguram? | Insights do Reel |
| 4 | Guardados por 1.000 visualizadores | É referência útil? | Insights do Reel |
| 5 | Comentários por 1.000 visualizadores | Abriu conversa? | Insights do Reel |
| 6 | Visitas ao perfil por 1.000 visualizadores | Deu vontade de ver mais? | Insights do Reel (`profile_visits`) |
| 7 | % de não seguidores | Chegou a gente nova? | Insights do Reel |
| 8 | Seguidores líquidos por semana | A conta cresce? | Insights da conta |
| 9 | Contas novas e primeira carta em 7 dias | A audiência chega ao app? | `comum/insights/registo_app.csv` (secundária nesta fase) |

Regras: o que o Insights não mostra fica vazio; pago e orgânico nunca se misturam (`impulsionado`); só se comparam peças da mesma frente e formato com idade igual (24 h com 24 h, 7 dias com 7 dias).

## 2. Linhas de base (do nosso histórico; atualizar quando houver mais leituras)

| Frente | Métrica | Valor | Fonte e limites |
|---|---|---|---|
| Mana & Burn | Taxa de saltos (mediana) | 43,5 % | 28 Reels, análise do fundador a 09/12 (DECISOES 09/12) |
| Mana & Burn | Tempo médio (mediana) | 17,5 s em 47,5 s (≈ 37 %) | idem |
| Mana & Burn | Seguidores por Reel (mediana) | 3 | idem |
| Mana & Burn | Plays públicos (mediana, ≥ 7 dias) | 1.350 | snapshot público de 10/12, n = 10 |
| Mana & Burn | Melhor orgânico confirmado | MB-EP13: 4,6 seguidores, 25,8 guardados e 20,1 partilhas por 1.000 visualizadores | Insights 22/11 (antes de qualquer impulso; o fundador diz que depois houve tráfego pago: as leituras posteriores não entram aqui) |
| Meta em Curto | Tempo médio ÷ duração | ≈ 40 % | MC-EP09, MC-EP10 (Insights 01/12) |
| Meta em Curto | Seguidores por 1.000 visualizadores | 2,3–4,2 | idem (n = 2) |
| Meta em Curto | Plays públicos (mediana, ≥ 7 dias) | 1.600 | snapshot público de 10/12, n = 7 |
| Collab com loja | Comentários por 1.000 visualizadores | 47,1 | MB-ESP05 (n = 1) |
| Cojac & Bizonho | — | sem histórico | a primeira tira cria a base |

Comandos: `python3 comum/ferramentas/crescimento.py scorecard` (Insights) · `... publico` (perfil público).

## 3. Ficha de leitura de cada peça (colar na ficha do episódio, secção «Resultados»)

```
Teste: <ID da hipótese> · variável: <…> · controlo: <ID(s)>
Publicado: AAAA-MM-DD HH:MM · impulso: NÃO / SIM / A CONFIRMAR
24 h: visualizadores … · não seguidores …% · saltos …% · tempo médio … s de … s · partilhas … · guardados … · comentários … · visitas ao perfil … · seguidores …
7 dias: (mesmos campos)
Calculado (crescimento.py): seguidores/1.000 … · partilhas/1.000 … · guardados/1.000 … · comentários/1.000 …
Comparação: <peça de controlo, mesma idade> → acima / abaixo / igual na métrica principal
Leitura: facto · interpretação · hipótese · recomendação (uma só)
Decisão do teste: repetir / melhorar / abandonar (pelos critérios de experimentos.yaml) · ou «sem dados»
```

## 4. Rotina

| Quando | O quê | Quem | Custo |
|---|---|---|---|
| 24 h depois de cada peça | Ficha de leitura (24 h) | agente com vidIQ ligado, ou print do fundador | 5 créditos vidIQ por pedido (até 25 IDs num pedido) |
| Domingo | Snapshot semanal da conta + leitura de 7 dias das peças da semana anterior; `memoria.py semana` | agente | 5 + 5 créditos vidIQ |
| Domingo | Uma aprendizagem acionável no relatório da semana | agente | — |
| Fim dos 14 dias (24/12) | Leitura do plano: o que repete, o que melhora, o que sai; decisões para o fundador | agente | — |

Orçamento vidIQ (saldo de 130 a 10/12; renova a 24/12): ~10 pedidos de leitura em 14 dias = ~50 créditos. Leituras públicas (`vidiq_ig_profile_reels`) só quando o Insights falhar.

## 5. Quando uma hipótese vira regra

Nunca por um resultado isolado. Precisa de padrão em 2+ semanas ou de decisão do fundador, registada em `nucleo/DECISOES.md` e incorporada no documento canónico que muda (constituição §1 e §12).
