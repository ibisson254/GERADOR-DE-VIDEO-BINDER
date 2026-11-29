# Ficha · Lambe-lambe · LL-MOOD01 · «O peso do domingo»

## Identificação
- ID editorial: LL-MOOD01 (Reel experimental de atmosfera; prefixo novo `MOOD`)
- Estado no registo: EM PRODUÇÃO (render final validado; falta a aprovação final do fundador e a publicação, que é do fundador)
- Origem: missão de produção do fundador, 29/11/2026 (18:34): «O peso do domingo», melancolia do fim de domingo, 4 cartas pela ordem dada, 15 s, mudo, sem texto. Música escolhida pelo fundador: *Everything In Its Right Place* (Radiohead), adicionada por ele na biblioteca de áudio do Instagram.

## Classificação
- Frente: **Lambe-lambe** (espontânea). Peça emocional, não publicitária.
- Formato: Reel 9:16, 1080×1920, 30 fps, **15,000 s exatos (450 quadros)**, **sem faixa de áudio**.
- Motor: `reel.py` (nesta pasta). Zero créditos externos.

## Exceções pontuais pedidas pelo fundador (não mudam a identidade da frente)
- Sem o rosa do Lambe-lambe: paleta azul-ardósia, azul-petróleo escuro, cinzento frio e papel envelhecido.
- Sem texto, legendas, títulos, logótipo, autocolantes, CTA, **fecho do scanner** (exceção à regra de AGENTS.md §2, pedida explicitamente na missão), efeitos sonoros nem música no ficheiro.
- Não usa a linguagem do `kit_video` (cartazes que voam e batem, tremor, som próprio): o motor genérico não foi alterado. O script reutiliza do `kit_carrossel` a fibra real do papel (`motor_padrao.kraft`) e as bordas rasgadas (`compor.rasgo_alpha`).

## Originalidade (`memoria.py pauta`, 29/11/2026)
PAUTA LIVRE: sem conflito no registo (objetos: Drown in Sorrow, Fading Hope, Bereaved Survivor, Farewell; tema: melancolia do fim de domingo).

## Gancho visual (SHOWRUNNER §4.1, adaptado a peça sem texto)
1. Quadro 0: a ilustração de Drown in Sorrow já colada no muro, figura curvada sob o céu em brasa; nada antes dela
2. Objeto: quatro artes oficiais de Magic, só a ilustração
3. Ação: câmara que observa, quase imóvel; dissoluções lentas
4. Som: a música do fundador, no Instagram
5. Descoberta até 3 s: o contraste do vermelho da 1.ª arte com o muro frio
6. Promessa: uma sensação, não uma história
7. Pagamento: Farewell que fica e assenta, sem mensagem

## Rubrica (SHOWRUNNER §4.2, 1–5, medida na folha de contacto sem som)
Impacto do gancho 4 · originalidade 4 · compreensão 4 (não há nada a compreender, só a sentir) · potencial visual 4 · partilha 3 · recompensa 3 · identidade 3 (exceção pedida: sem rosa nem fecho). Relevância, clareza e identidade > 2.

## Cartas (ordem obrigatória) e arte
Não vieram imagens de referência anexadas (os uploads do projeto são prints de outras missões). Usada a arte oficial do Scryfall (`art_crop`, só a área da ilustração), impressão original de cada ilustração, conferida pelo nome no JSON antes de usar (`cartas.json`):

| # | Carta | Impressão | Artista | Tempo |
|---|---|---|---|---|
| 1 | Drown in Sorrow | Born of the Gods (bng 65) | Noah Bradley | 0–3,75 s |
| 2 | Fading Hope | Innistrad: Midnight Hunt (mid 51) | Rovina Cai | 3,75–7,5 s |
| 3 | Bereaved Survivor (face da frente) | Innistrad: Midnight Hunt (mid 4) | Zara Alfonso | 7,5–11,25 s |
| 4 | Farewell | Kamigawa: Neon Dynasty (neo 13) | Seb McKinnon | 11,25–15 s |

Integridade: a ilustração inteira (sem moldura, nome, custo nem texto), sem filtro, sem cor alterada, proporção preservada; só escala (Lanczos, ~1,55×; a arte do Scryfall tem ~626 px de largura) e uma inclinação de 0,2–0,35° de «colado à mão». Luz, vinheta, profundidade e grão só no muro.

## Direção
- Muro físico: duas gerações de cartazes velhos colados em grelha solta, a de cima rasgada com a alma branca do papel à vista, fibra real, rugas, marcas de cola; luz fria de janela de cima à esquerda; muro escuro para a ilustração ser a única luz da cena.
- Câmara: 1 Drown aproxima 4 % e a imagem desce devagar (peso); 2 Fading deriva lateral lenta; 3 Bereaved quase imóvel (0,7 %); 4 Farewell aproxima e assenta até parar no último quadro. Respiração de câmara sub-píxel.
- Passagens: dissolução de 1,2 s centrada em 3,75 / 7,5 / 11,25 s, curva suave, cada carta num sítio diferente do muro (uma memória substitui outra). Sem fade a preto: o último quadro é a Farewell limpa.

## Produção
```
sh comum/ferramentas/preparar_ambiente.sh --sem-fontes
python3 -I lambe-lambe/episodios/ll-mood01_o_peso_do_domingo/reel.py <cache> O_PESO_DO_DOMINGO_FINAL.mp4   # ~2 min, 4 núcleos
```
v1 rejeitada no QC visual (muro em retalhos contrastados, parecia camuflado/digital) → v2/v3 com cartazes em camadas; v3 subiu a ilustração 55 px e estreitou para 950 px para ficar acima dos botões do Reels.

## Controlo de qualidade (29/11/2026) · ver `QC.md`
Passou. `qc.json` nesta pasta.

## Publicação (fundador)
No Instagram: Adicionar áudio → *Everything In Its Right Place* (Radiohead). Sugestão: o trecho de abertura (teclado), para o ritmo lento casar com as dissoluções. Legenda e créditos dos artistas na legenda (o vídeo não tem texto).

## Métrica
Guardados e partilhas por alcance; tempo médio de visualização vs 15 s. UTM do link: `utm_campaign=LL-MOOD01`.

## Ficheiros finais (não versionados)
`/mnt/project-files/lambe-lambe/ll-mood01/`: `O_PESO_DO_DOMINGO_FINAL.mp4`, `O_PESO_DO_DOMINGO_FOLHA_CONTACTO.png`, `folha_contacto_qc.png`, `reel.py`, `QC.md`.

## v2 · pedido do fundador (29/11/2026, 19:24)
«Coloque um vídeo de chuva no fundo […] melhore a hierarquia visual das cartas, coloque mais cartas que tenham ilustrações melancólicas […] e melhore as transformações». Script `reel_v2.py` (`reel.py` fica como registo da v1).
- **Fundo:** vídeo de chuva no vidro de banco livre, escolhido: Pexels 32661246 «Rainy Window View with Drops on Glass» (Soner Sen, licença Pexels, vertical 2160×3840, 13 s → esticado para 15 s). A cloud não consegue descarregar do Pexels/Pixabay: o fundador descarrega e envia; até lá, a v2 usa uma chuva sintetizada provisória (`O_PESO_DO_DOMINGO_v2_CHUVA_PROVISORIA.mp4`). Render final: `python3 -I reel_v2.py <cache> O_PESO_DO_DOMINGO_FINAL_v2.mp4 --chuva <video>`. Grade fria, escurecida e desfocada só no fundo.
- **Cartas (7):** Drown in Sorrow · Moorland Haunt (isd 244, James Paick) · Fading Hope · Haunted Fengraf (dka 157, Adam Paquette) · Bereaved Survivor · Silent Departure (isd 75, John Avon) · Farewell. As quatro do fundador mantêm a ordem relativa. Candidatas vistas e postas de parte: Memory's Journey (nudez), Grief, Forlorn Pseudamma, Doomed Traveler e outras (menos melancólicas ou com ação). `cartas_v2.json`.
- **Hierarquia:** uma ilustração de cada vez, 1000 px (93 % da largura), sozinha e iluminada sobre a chuva escura; sombra suave; aproximação lenta 4 % com leve descida. Tempos: 2,6 s na 1.ª, ~1,9 s no meio, 2,8 s na última (Farewell assenta até parar).
- **Passagens:** «água a escorrer»: a imagem seguinte desce sobre a anterior como água no vidro, com frente irregular e escorridos (1,0 s); cada píxel mostra uma arte ou a outra, sem mistura de cores fora da borda.
- **QC v2 (chuva provisória):** 15,000 s, 450 quadros, 1080×1920, 30 fps, sem áudio, `qc_video` sem problemas, 0 pretos, PSNR das artes 39,7–41,4 dB.

## v3 · pedido do fundador (29/11/2026, 19:42)
«Faça transições mais suaves e elegantes e textura nas bordas das ilustrações.» Mesmo `reel_v2.py`:
- **Bordas:** papel de impressão desfiado (irregular em três escalas, fibras soltas, orla clara da alma do papel); só a margem exterior (≤ ~10 px no ecrã) é afetada, o interior da ilustração fica intacto (PSNR 39,6–41,3 dB).
- **Passagens:** 1,4 s, frente da água larga e difusa (±150 px), com aceleração e travagem suaves e percurso só sobre a ilustração (antes atravessava o ecrã todo e passava na arte em ~0,3 s). Maior salto de luminância entre quadros: 2,1 níveis (era 5,1).
- Contrapartida: com 7 cartas, as do meio ficam ~0,5 s sem passagem; se precisar de mais respiração, passar a 6 cartas ou `LAV = 1.1`.

## v4 · pedido do fundador (29/11/2026, 20:26)
«Coloque trinta segundos o vídeo, tire essa transição que tem de uma carta para a outra e coloque o zoom aut[o?]» → lido como **zoom out**. Script `reel_v4.py` (reaproveita `reel_v2.py`):
- **30,0 s (900 quadros)**, as mesmas 7 cartas e bordas de papel; **corte seco** entre cartas (sem a «água a escorrer»).
- **Zoom out** lento em cada carta, de 1,08× a 1,00× (largura de ~1010 → ~975 px, nunca corta nos lados); a última (Farewell) assenta até parar.
- Tempos: 4,6 s na 1.ª, ~4,05 s no meio, 5,2 s na última.
- Chuva para 30 s: abranda até 1,25× e repete com fusão de 1 s (testado com um vídeo de 13 s).
- **QC v4 (chuva provisória):** 30,00 s, 1080×1920, 30 fps, sem áudio, `qc_video` sem problemas, 0 pretos, PSNR das artes 39,4–40,9 dB.
- A missão original pedia «sem cortes bruscos»: o corte seco é agora pedido explícito do fundador.

## Handoff
29/11/2026 (20h40): v4 (30 s, corte seco, zoom out) entregue com chuva provisória; à espera do vídeo do Pexels: `reel_v4.py <cache> O_PESO_DO_DOMINGO_FINAL.mp4 --chuva <video>`. Antes, 20h05: v3 (passagens suaves, bordas de papel) entregue, com chuva provisória; à espera do vídeo do Pexels. Antes, 19h50: v2 com chuva provisória entregue; à espera do vídeo do Pexels para o render final. (19h: v1 entregue.) Falta: o fundador ver no telemóvel, escrever «Aprovação final: <nome> · <data>» nesta ficha e publicar com a música. Depois: `eventos.py concluir LL-MOOD01 --qc lambe-lambe/episodios/ll-mood01_o_peso_do_domingo/qc.json`.
