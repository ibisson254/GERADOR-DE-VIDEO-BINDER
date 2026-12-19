# Ficha · Conde de Manaforte · CM-EP007 · Gabriel Angelfire: o anjo que não parece ter pressa

**Estado: EM PRODUÇÃO.** Prévia sem voz a 19/12/2026 (~18h25 UTC). Falta o fundador ver a prévia e a tabela «Alterações ao roteiro de origem» e autorizar a voz (uma geração; referência do EP006: 832 créditos).
Scripts: `conde/montar_ep007.py` (copiado de `montar_ep006.py`: abertura de objeto, mistura com o fundo 26 dB abaixo da voz, fecho), `conde/ep007/tempos_previa.py` (só prévia). Dados: `conde/ep007/`. Para a voz: copiar `encurtar_narracao_ep006.py` → `_ep007.py` (trocar a pasta).

## Identificação
- ID: CM-EP007 · Série: Conde de Manaforte · O Tribunal Estético · processo nº 007
- Pedido: fundador, 19/12/2026 18:14 UTC, thread do projeto: pacote do ChatGPT (escolha, sete campos, roteiro, capa, legenda, comentário) para produzir. Roteiro de outro agente → `nucleo/SHOWRUNNER.md` §4.3.

## Classificação
- Classe: comentário sobre uma obra · Complexidade: baixa/média · Estratégia: análise estética (observação / interpretação / facto separados).
- Router: crítica de ilustração → Conde. Episódio de série, não especial.

## Originalidade
- `python3 comum/ferramentas/memoria.py pauta --objeto "Gabriel Angelfire" --tema "anjo de guerra sentado: contraste entre a pose contemplativa e as quatro habilidades de combate"` (19/12/2026): **PAUTA LIVRE**, sem conflito.
- Carta na lista de candidatos de `conde/CONTEXTO.md` §10, fora do «Não usar».
- Continuidade: o CM-EP006 perguntou A (Sorrow's Path) ou B (Chains of Mephistopheles). O EP007 não julga nenhum dos dois (escolha do fundador/ChatGPT); a promessa A/B fica aberta em `comum/continuidade/conde.md`.

## Editorial (briefing)
- **Tese:** o nome promete um anjo de guerra imponente; a ilustração mostra um anjo sentado de pernas cruzadas, quase contemplativo. O Conde defende a solenidade da obra e acaba a revelar a própria arrogância.
- Objetivo: fazer parar, observar a pose, rir da solenidade do Conde e enviar o Reel a outro jogador (métrica: envios, respostas, guardados).
- Easter egg: nenhum.

## Gancho visual (sete campos, do pacote de origem; medidos na prévia)
| # | Campo | Valor |
|---|---|---|
| 1 | Quadro 0 | arte inteira (leg/226) em largura total, lupa nas pernas cruzadas, «RÉU · 1994» e «Um anjo de guerra… sentado?» no papel sob a obra |
| 2 | Objeto | Gabriel Angelfire |
| 3 | Ação | carimbo «RÉU · 1994» entra com escala 1,2→1,0 em 0,18 s; a obra recua para o Tribunal em 0,3 s em «O Tribunal…» |
| 4 | Som | pancada do carimbo do Tribunal no quadro 0 |
| 5 | Até 3 s | «Um anjo de guerra… sentado?» legível sem som, no quadro 0 |
| 6 | Promessa | por que a pose contrasta com o nome e as habilidades |
| 7 | Pagamento | ~12 s «sentada» (elipse nas pernas); ~27–30 s as quatro escolhas; ~34 s «tempo para se sentar» (lupa nas pernas); veredito ~37–42 s |

## Alterações ao roteiro de origem (SHOWRUNNER §4.3 passo 5)
| Rascunho (ChatGPT) | Final | Porquê |
|---|---|---|
| «O Tribunal recebe hoje um réu de 1995: Gabriel Angelfire.» | «… um réu de 1994. Gabriel Angelfire.» | **Facto:** a carta e a arte saíram em Legends (01/06/1994, nº 226; rodapé «Illus. © 1994 Daniel Gelon»). Chronicles (1995, nº 76) é reimpressão com a mesma arte. O Conde usa o ano da obra (EP006: Antiquities 1994). Muda uma afirmação → mostrar ao fundador antes da voz. |
| Edição de referência Chronicles 1995, nº 76 (legenda, capa, registo) | Legends 1994, nº 226 na carta mostrada, no crédito, na capa («réu de 1994») e no registo; Chronicles citada no comentário | mesmo motivo; a carta mostrada é a de Legends (borda dourada) |
| «Observem as asas abertas…» | «Observem: as asas abertas…» | só pontuação (pausa da abertura de análise, como no EP006) |
| Capa: «CADÊ A BATALHA?» em caixa alta | «Cadê a batalha?» no itálico do modelo | modelo fixo da capa (PERFIL «Capa»): frase em Lora SemiBold Italic |
| Legenda acaba em «→ Baixe a beta para Android. Link na bio.» | acaba em «Para julgar a sua coleção, baixe o BINDER Vision» | regra comum (PERFIL «Divergências»; igual ao EP006) |
| Comentário acaba em «Envie este processo… ⚖️» | mantém a frase sem emoji e fecha com «Tem um detalhe escondido. Diga o segundo.»; acrescentei as reimpressões e o «até a manutenção seguinte» | regra comum do comentário; factos do Scryfall |
| Draftsim citado como origem da escolha | fora do vídeo e dos textos | opinião editorial, não verificada; o vídeo não precisa dela |

Revisão narrativa (§4.2): a fórmula da bíblia está completa (abertura, nome, análise séria, insolência, facto, ferroada, veredito, fecho); duração estimada 45,8 s + fecho (referência 42–48 s); sem P1 de tom ou estrutura. Nota sem correção: «composição» aparece duas vezes seguidas na análise; fica, por ser estilo do roteiro aprovado.

## Roteiro (para a voz, à espera de autorização)
1. **Abertura** · Meus caros apreciadores do duvidoso... O Tribunal recebe hoje um réu de 1994. Gabriel Angelfire.
2. **Análise séria** · Observem: as asas abertas, a espada atravessando a composição e a figura central, sentada, quase contemplativa. Há uma solenidade interessante nesta composição.
3. **A insolência** · Mas, senhores... estamos diante de um anjo de guerra ou de alguém aguardando o início da cerimônia?
4. **O facto** · Sua habilidade permite escolher, a cada manutenção, entre voar, iniciativa, atropelar ou rampage 3.
5. **A ferroada** · Sete manas, quatro possibilidades de combate... e o cavalheiro encontrou tempo para se sentar.
6. **Veredito** · Parecer: obra notável. A batalha pode esperar. A pose, aparentemente, não.
7. **Fecho** · Qual réu o Tribunal julga a seguir?

100 palavras; narração estimada 44,5 s (`ep007/tempos_previa.py`, calibração do EP004).

### Texto a enviar ao TTS (proposta; 1 geração, só com autorização)
```
[calm, dry, aristocratic] Meus caros apreciadores do duvidoso... [pause] O Tribunal recebe hoje um réu de mil novecentos e noventa e quatro. Gabriél Êinjelfáier. [pause] Observem: as asas abertas, a espada atravessando a composição e a figura central, sentada, quase contemplativa. Há uma solenidade interessante nesta composição. [pause] [slow] Mas, senhores... estamos diante de um anjo de guerra... ou de alguém aguardando o início da cerimônia? [pause] Sua habilidade permite escolher, a cada manutenção, entre voar, iniciativa, atropelar ou rêmpeidj três. [pause] Sete manas, quatro possibilidades de combate... [deadpan] e o cavalheiro encontrou tempo para se sentar. [pause] Parecer: obra notável. A batalha pode esperar. [deadpan] A pose, aparentemente, não. [pause] Qual réu o Tribunal julga a seguir?
```
Voz «Conde de Manaforte» (bbnQVGWT7UMdmoK4URLr), eleven_v4. Legendas com a grafia real (Gabriel Angelfire, 1994, rampage 3).

## Camadas
| Camada | No episódio |
|---|---|
| Observação | asas abertas; espada na diagonal; figura central sentada de pernas cruzadas; rosto |
| Interpretação | «quase contemplativa», «solenidade», «anjo de guerra ou… cerimônia?», «encontrou tempo para se sentar», «obra notável», «a pose não pode esperar» |
| Facto | ano, coleção, nº, artista, custo e texto Oracle (Scryfall) |

## Plano visual (prévia, tempos estimados)
| # | Trecho | Execução |
|---|---|---|
| 0 | 0–2,8 s | abertura de objeto: obra inteira, lupa nas pernas, «RÉU · 1994» + «Um anjo de guerra… sentado?»; recua para o Tribunal |
| 1 | 2,8–6,6 s | carta inteira; «RÉU · 1994» na margem em «1994»; nome destacado em «Gabriel» |
| 2 | 6,6–17,2 s | arte: elipses nas asas → seta na espada → elipse no rosto → elipse nas pernas em «sentada» → elipse na figura em «Há uma», inserto «admirado» em «solenidade» |
| 3 | 17,2–23,8 s | inserto «desconfiado»; elipses nas asas em «anjo», seta na espada em «guerra», lupa no rosto em «alguém» |
| 4 | 23,8–30,3 s | carta com a caixa de texto; painel «A cada manutenção, escolha:» e as quatro escolhas, uma por palavra |
| 5 | 30,3–36,6 s | carta: custo em «Sete», texto em «quatro»; arte com lupa nas pernas e inserto «indignado» em «cavalheiro» |
| 6 | 36,6–42,2 s | carta; «OBRA NOTÁVEL» na margem; arte destacada em «batalha», pernas em «pose» |
| 7 | 42,2–45,8 s | Conde + «PARECER EMITIDO» + «Qual réu o Tribunal julga a seguir?»; depois `outro_binder_916.mp4` |

## Controlo de qualidade (prévia sem voz, 19/12/2026)
| Critério | Resultado |
|---|---|
| `qc_video.py --frente conde` | só o P1 de loudness (−23,1 LUFS): esperado na prévia muda (música no nível de ducking); a final normaliza a −14 |
| Formato | 1080×1920, 30 fps, H.264 + AAC; 45,8 s + fecho = 49,67 s |
| Fecho oficial | presente a partir de 45,8 s (dif. 0,06) |
| Carta e arte inteiras, sem corte lateral | conferido na folha de contacto (1 quadro/s) |
| Texto sobre a ilustração | nenhum: pergunta e carimbos no papel; na arte só elipses, seta, lupa e inserto do Conde na areia à esquerda (longe do rosto, das pernas e da assinatura «Gelon») |
| Retenção | quadro 0 com a obra e a pergunta; mudança visual ≤ 3 s em todo o corpo; som no carimbo do quadro 0, em OBRA NOTÁVEL e PARECER EMITIDO |
| Pagamento do gancho | ~12,1 s «sentada» (estimado); confirma-se com a voz |

Rubrica prevista: Relevância 4 · Impacto 4 · Clareza 5 · Curiosidade 4 · Pagamento 4 · Identidade 5.

## Ficheiros
- Prévia: `/mnt/project-files/conde/cm-ep007/CM_EP007_PREVIA_SEM_VOZ.mp4` (não versionada; recria-se com `python3 conde/montar_ep007.py`).
- Folha de contacto da prévia: `/mnt/project-files/conde/cm-ep007/CM_EP007_folha_contacto_previa.png`.
- Capa: `/mnt/project-files/conde/cm-ep007/CM_EP007_CAPA.png` (+ `_grelha.png`): `capa_cm.py --arte ep007/art.jpg --ano 1994 --frase "Cadê a batalha?" --foco CONTEMPLATIVO --expressao desconfiado --processo 7`.

## Pacote de publicação
`legenda.txt`, `comentario_fixado.txt`, `texto_alternativo.txt`, `fontes.md` nesta pasta. O texto alternativo descreve a prévia; confere-se depois do render final.

## Handoff
19/12/2026 ~18h30 UTC. Feito: pauta livre, factos no Scryfall (ano corrigido para 1994), revisão §4.3, motor `montar_ep007.py`, prévia sem voz 49,67 s, capa e pacote. Falta: fundador ver a prévia e a tabela de alterações e autorizar a voz → gerar (1 geração), `encurtar_narracao_ep007.py`, render final, QC, `eventos.py vozes CM-EP007`, entregar.
