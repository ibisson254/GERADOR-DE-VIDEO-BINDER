# Meta em Curto · motor de edição padrão (desde 19/11/2026)

Padrão aprovado pelo fundador no MC-ESP03 (v4 + capa v2). Regras em `oraculo/CONTEXTO.md` §7.4; lições de custo em `oraculo/PERFIL.md`.
Episódios publicados ou aprovados não se refazem com este motor; o ESP03 mantém o seu `esp03_render.py`.

## Ordem de trabalho (cada passo só depois do anterior)
1. **Dados** abertos e verificados (navegador integrado no PC do fundador se o site usa JavaScript). Cálculos com `oraculo/episodios/esp03_dc500/dados/calcular.py` (Newcombe para diferenças). Capturas em `<pasta>/capturas/` (recortes sem alterações; logótipo de terceiros só com decisão registada).
2. **Cartas** do Scryfall em `<pasta>/cartas/` + `creditos.json`.
3. **`dados/episodio.json`** a partir de `episodio_modelo.json`, com as `frases` da locução (a primeira diz a fonte).
4. **Orçamento da voz:** ≈ 11,8 caracteres por segundo (Antonio de Jesus, atempo 1,10) → 35 s ≈ 390 caracteres no total. `estimate_only` no ElevenLabs e **uma** pergunta ao fundador com o texto final e o custo.
5. **Voz:** uma geração. Depois `python3 -I oraculo/motor/mc_voz.py <pasta> voz.mp3` → `voz_montada.wav` e `voz_tempos` no JSON (alinha as falas às frases pelo tamanho do texto, números lidos por extenso; encurta pausas até ao alvo).
6. **Fotogramas:** `python3 -I oraculo/motor/mc_render.py <raiz> <pasta> stills 0.5 2.4 4 ...` → folha de contacto → corrigir.
7. **Um render:** `... final voz_montada.wav` (vídeo + trilha até ao fim do fecho + loudness −14 LUFS).
8. **Capa:** `... capa` → `CAPA.png`, `CAPA_grelha.png`, `CAPA_grelha_mini.png` (conferir a miniatura). Desde 03/12/2026 os episódios novos usam a v3 (`"capa_sistema": 3`: marca Magic fixa e, quando aplicável, quem o episódio trata; `CONTEXTO.md` §7.3.1). Sem a chave sai a v2, igual píxel a píxel à de antes.
9. **QC:** `python3 -I comum/qc/qc_video.py MC_FINAL.mp4 --frente tubo` + folha de contacto a olho.

## Cenas disponíveis (`seq`)
| Plano | Argumentos | O que faz |
|---|---|---|
| `gancho` | — | Quadro 0: cartas A e B + captura da matriz/prova + pergunta no topo + selo de fonte |
| `tubo_abertura` | t_voo, t_mergulho | TUBO a falar (LED com a voz), cartas ao lado; a carta A voa para o ecrã e o vídeo mergulha |
| `carta` | lado (A/B/L), número, unidade, posição, [t, `top5`/`matriz`, rótulo] | Carta grande ao centro (troca em rotação 3D), número em caixa; prova opcional a meio |
| `duas` | t da definição | As duas cartas lado a lado com indicador e denominador |
| `tubo` | expressão, [t ecrã «ESCOLHE ≠ GANHA», expressão 2] | TUBO sai do ecrã (zoom-out) e fala; legenda no topo |
| `dif` | — | Painel da diferença: ponto, margem de 95 %, veredito, nota de robustez |
| `pergunta` | — | Cartas frente a frente com a pergunta final |
Ao voltar do `tubo` para um plano de dados, o motor mergulha no ecrã automaticamente.

## O que ainda é específico de episódios «popularidade × desempenho»
As cenas `dif` e `duas` e os campos `iA/iB/dif_*` foram feitos para comparar dois comandantes. Outros tipos de episódio (deck, previsão, campeão) reutilizam o fundo, as legendas, `carta`, `tubo`, `gancho`, a voz e a capa; uma cena nova acrescenta-se aqui, não num motor novo.

## Performance e regressão (26/11/2026, `nucleo/auditorias/2026-11-26_engenharia.md`)
- Brilhos (`glow_box`, `circulo`, flash do mergulho) desfocam só a zona desenhada (`_desfoque_local`), não o quadro inteiro; o render faz **uma** codificação (quadros em bruto direto no grafo que junta o fecho). MC-PAU08 prévia: 105–108 s → 49–51 s; quadros iguais píxel a píxel; fecho idêntico; corpo mais fiel aos quadros compostos (menos uma geração de compressão).
- Antes de integrar qualquer alteração ao motor que não deva mudar a imagem: `python3 -I oraculo/motor/mc_render_regressao.py` (compara com a `HEAD`, todos os episódios com `dados/episodio.json`; `--ref <commit>`, `--passo N`). Sai com erro se algum quadro mudar.
- Paralelizar a composição foi medido e **não** compensou numa máquina de 2 núcleos (o ffmpeg disputa a CPU); não foi adotado.

- **27/11/2026 (MC-EP09 v2):** cenas `mosaico` (gancho: arte dos comandantes de todos os jogadores, scanner apaga até ficar o campeão; `p=[t0,'mosaico',scan0,scan1,zoom,carimbo]`, dados em `D['mosaico']`) e `evento` (mapa Natural Earth com alfinete + cartão da loja/evento; `p=[t0,'evento',t_alfinete,t_cartao]`, `D['evento']`). Deixas de efeitos por episódio em `D['sfx']` (`[tempo|@âncora, nome, ganho, dur?]`; ficheiros opcionais em `D['sfx_banco']`, senão sintetizados), `D['abalos']` e `D['transicoes']`. Episódios sem estas chaves não mudam (regressão ESP03/PAU02/PAU08).
- **28/11/2026 (fundador):** ducking da trilha sob a voz passa de 12 para **20 dB** nos episódios novos (chave `ducking_db` no `episodio.json`, já no modelo). Sem a chave, 12 dB: episódios antigos re-renderizados não mudam. Motivo: o Instagram não traduz Reels com «música de fundo muito alta» (MC-EP10).
- **09/12/2026 (MC-PAU03, formato «aposta», `PROMPT_MESTRE_MONTAGEM.md`):** cenas `veredito` (quadro 0: TUBO em plano próximo, zoom ≤ 1,3 sem cortar o chassi, + veredito com a cor do estado), `confronto` (carta + dois blocos, `aposta.confronto`), `consequencia` (carta + caixa cinza), `placar` (antes → meio → depois, de `ciclo.py placar`, + cartão âmbar da nova aposta) e `ab` (A/B iguais + «VOLTO DIA …» + loop para o quadro 0). Chaves: `aposta`, `formato: "aposta"` (sem corte seco nem efeitos padrão), `sem_fecho` (sem o fecho do scanner; áudio preenchido até ao último quadro), `capa_tela` e `capa_tubo_x` na capa. Fundo liso e sem legenda no topo nas cenas novas. Regressão dos 9 episódios antigos: igual.
- **09/12/2026 23h55:** `aposta.estilo = "classico"` (fundador: voltar ao estilo de antes) → cenas novas com chuva de código, legenda da fala no topo e fecho; sem glitch nem loop; placar 110 px abaixo; `consequencia_classico`.
- **10/12/2026 00h40:** `aposta.carta_q0` (carta real no quadro 0, à direita do TUBO inteiro recortado com fundo transparente; `carta_q0_w`, `carta_q0_tubo`), `veredito_y`/`veredito_size`, `consequencia_extra` ([segundos, texto] a meio do bloco).
- **10/12/2026 01h00:** cena `heroi` (carta real gigante no quadro 0, `aposta.heroi` = [x, y, largura], `carimbo`, `carimbo_y`, `carimbo_size`, `carimbo_rot`, `selo`) e ramo em `tubo_abertura` para quando vem da `heroi` (a carta encolhe para o lado do TUBO e voa para o ecrã). `confronto_carta_w/_y`, `confronto_y`, `consequencia_carta_w`, `consequencia_box_y`; `tela_ab: []` + `ab_expr` = o TUBO só com expressões no A/B.
- **10/12/2026 01h20:** `luz_atras`/`card_luz` (contraluz com halo e raios, com `aposta.luz` = cor), `rodape: null`, `confronto_box_h` e subtítulos opcionais, `consequencia_classico: []` (sem caixa), `consequencia_carta_y`, `nova_carta` = [largura, y] (a carta entra na nova aposta, com contraluz âmbar).
- **10/12/2026 01h40:** `"tubo": "v2"` → imagem-mestra nova (`assets/tubo_mestra_v2_916.png`) e geometria (`assets/tubo_mestra_v2.json`: SCR, EYES, LED); a chuva e as expressões são as mesmas. Padrão no `episodio_modelo.json`; sem a chave, v1 (episódios publicados). Contraluz: `luz_int`, `luz_raios`, `luz_alcance`.
- **10/12/2026 02h00:** `luz_estilo: "borda"` + `luz: "auto"` → `luz_borda` (halo justo, cor da moldura via `cor_carta`, impulso de entrada com `t0`; `card_luz(…, t0)` dá também +6 % de escala). LED do v2 acende e apaga com `ENV` (voz real no final; `led_previa: true` = sílabas sintéticas na prévia).
- **10/12/2026 02h30:** `aposta.cores` → `COR_IDENTIDADE` (W, U, B, R, G, multicolor = dourado, incolor = prateado; W/dourado/prateado contidos), `luz_pulso`; `aposta.chuva` (chuva só nas bordas, opacidade baixa); `confronto_linha` + `confronto_selo` («FICA = FICOU» numa linha); `placar_titulo: ""`; `ab_carta` = [largura, y] (nova aposta + A/B com a carta, sem o TUBO), `ab_y`, `volto_y`, `volto_size`.
- **22/12/2026 (MC-EP13):** cena `rota` (mapa da Europa com arco entre duas cidades, `aposta.rota` = {mapa, caixa, de, para, credito}, `aposta.rota_extra` = etiqueta por baixo; `p=[t0,'rota',t_arco,t_chegada]`); `aposta.ab_barras` = duas barras [data, rótulo, valor, estado] no `ab` (a pendente sai em âmbar tracejado); no `ab`, `p[3]` = entrada das caixas A/B e `p[4]` = entrada da 2.ª barra. Na capa v3: `capa_estado` = cor do estado no destaque; sem imagem em `capa_parceiro.img`, o nome sobe para o lugar do círculo. `evento.anel` = cor do anel do logótipo no `evento_v3` (sem a chave, dourado). Regressão igual.
- **23/12/2026 (MC-EP13 v2):** `lista` aceita `p[2]` = chave de outra lista e as chaves `corpo_sub` e `passo`; `decklist` em páginas aceita `metade` (linhas na 1.ª coluna) e `ajusta` (nome inteiro em corpo menor, sem reticências). Regressão igual.
