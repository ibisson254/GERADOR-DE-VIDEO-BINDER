# QC · Mana & Burn · Sofá

Soma-se a `nucleo/CHECKLIST_QUALIDADE.md` e aos «Critérios de aceitação próprios» de `manaburn/PERFIL.md`. Medir, não adjetivar. Guardar o `qc.json` na pasta do episódio.

## Automático
- [ ] `python3 -I comum/qc/qc_video.py <final>.mp4 --frente manaburn`: 1080×1920, 30 fps, −14 LUFS (±0,5), pico < −1 dBTP, **fecho presente**. Se o `juntar_fecho.py` passar o pico, refazer só o áudio (limitador com sobreamostragem; caso do MB-EP25).
- [ ] `python3 kit/v3/check_quadro.py`: trocas de expressão do Conde só em cortes.
- [ ] `python3 bordas.py`: TV SAL sem cortes nos zooms.

## Identidade (P0 se falhar)
- [ ] Burn e Mana no sofá, sala v3 com luz padrão, TV SAL, quadro do Conde na parede.
- [ ] Vozes Talis (Burn) e Erik (Mana), geradas com autorização e plano com licença comercial.
- [ ] Fecho: pergunta A/B do Burn → «Comenta aí.» do Mana na parada seca da música → TV desliga no ponto verde → fecho do scanner.
- [ ] Factos com fonte (Oracle, rulings, Regras Completas, EDHREC com data); putômetro = Salt ÷ 4 com conta e fonte, ou não aparece.

## Leitura e ritmo (P1)
- [ ] Quadro 0: abertura de carta (carta inteira, linha do gancho destacada, selo com o número fora do texto e da criatura); saída quando o Burn diz o número (1–2,5 s).
- [ ] ≥ 3 correções do Mana, cada uma com a carta e a linha destacada no ecrã.
- [ ] Carta de que se fala a 680 px, nítida, a flutuar, com aura nas cores dela e fundo quase preto; nada por cima da carta (duas cartas, só em comparação, a 500 px).
- [ ] Informação escrita só em caixa cinza sobre a carta grande; nada sobre rostos.
- [ ] Nenhum intervalo > 3 s sem mudança visual (medir o maior).
- [ ] Legenda paginada (≤ 2 linhas) na zona segura, sem tapar carta nem rosto.
- [ ] Pergunta A/B igual à 1.ª linha do comentário fixado.

## Entrega
- [ ] Capa pelo `capa_mb.py`, conferida no recorte 3:4 (`*_grelha.png`).
- [ ] Legenda PT-BR com «você», CTA só com funções reais do app, até 5 hashtags; comentário fixado; texto alternativo; `fontes.md`.
- [ ] Folha de contacto vista a olho.
