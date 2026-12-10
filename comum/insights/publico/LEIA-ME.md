# Snapshots públicos dos Reels (@binder_vision)

Criado a 10/12/2026 (missão de crescimento, `nucleo/auditorias/2026-12-10_sistema_crescimento.md`).

Um ficheiro `AAAA-MM-DD_reels.csv` por leitura do **perfil público** (vidIQ `vidiq_ig_profile_reels`, 5 créditos por página de 12 Reels). Serve quando o Insights não está disponível: dá data exata de publicação, duração, plays, curtidas e comentários de cada Reel.

## O que isto não é

- **Não é o Insights.** «Plays» públicos não são as «visualizações» do Insights e não se somam com elas. Não há alcance, seguidores, guardados, partilhas, visitas ao perfil nem taxa de saltos.
- **Não é uma lista completa.** A leitura de 10/12 não trouxe o MB-EP13 (publicado a 20/11, com Insights), por isso a ausência de um Reel aqui **não prova** que não foi publicado.
- **Não distingue pago de orgânico.**
- Valores acima de mil vêm arredondados pelo perfil (5.2K → 5200).

## Regras

- Um ficheiro por data; nunca se reescreve um anterior.
- `id_editorial` só com correspondência segura (legenda + duração); senão `SEM-ID` e a dúvida em `notas`. `confianca_id`: alta · média · baixa.
- Medianas e taxas: `python3 comum/ferramentas/crescimento.py publico` (calculadas, nunca gravadas). Peças com menos de 7 dias ficam fora das medianas.
- Reels sem ID: `python3 comum/ferramentas/crescimento.py lacunas` → o fundador identifica → linha nova em `comum/REGISTRO_EDITORIAL.md`.
- Quando a @binder_vision estiver ligada por OAuth no vidIQ, o Insights passa a ser a fonte principal (`comum/crescimento/ACOMPANHAMENTO.md`) e estes snapshots ficam só para datas e lacunas.
