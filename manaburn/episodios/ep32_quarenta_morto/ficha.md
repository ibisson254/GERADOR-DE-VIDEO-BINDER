# MB-EP32 «40 de vida. Morto?» · Mana & Burn · Paradoxo V3 (2.º do teste de 5)

- **Pedido:** fundador, 09/12/2026 10:40 UTC, «MANABURN PARADOXO RECONSTRUÇÃO V3» (teste de 5); executado a 09/12/2026 16:12 («Escolha um episódio e execute»). Escolhido porque o MB-EP31 termina a prometer «Próximo paradoxo: 40 de vida, morto num ataque».
- **Formato:** **sala do Mana & Burn** (kit `manaburn/index.html`, como o MB-EP25), por pedido do fundador de 09/12/2026 16:42: «Não faça o modelo deles. Na sala». A primeira prévia (modelo recortado do Paradoxo V3, `plano.json` + `out/`) fica como arquivo e não se usa. Termina com o fecho padrão (`comum/outro/outro_binder_916.mp4`), como os episódios da sala.
- **Estado:** EM PRODUÇÃO. Prévia sem voz feita; faltam as vozes (autorização do fundador), o render final e o QC de áudio.
- **Pauta:** `memoria.py pauta --objeto "Blightsteel Colossus"` (09/12/2026 16h) só bloqueia contra a própria linha reservada do MB-EP32 (IDEIA, pauta LIVRE às 10:40). Sem outro conflito.
- **Motor:** `paradoxo_v3/motor.py` ganhou duas opções retrocompatíveis (sem elas o MB-EP31 sai igual): `"payoff_fx": "nenhum"` (a carta não cai: o colosso é indestrutível, quem perde é o jogador) e `"veneno"` no ecrã (contador à direita, com contagem `[t0, t1, de, até]`) + `"veneno_beats"`.

## Versão na sala (09/12/2026, 16h50) · a que vale
- Ficheiros: `sala/episode.json`, `sala/episode.js`, `sala/telas_quarenta.py` (telas da TV SAL: 40 DE VIDA / MORTO?, VIDA 40 × VENENO 11, A/B JUSTO × ROUBADO); prévia com `previa_sem_voz.py` do MB-EP25 sem alterações, numa cópia do kit fora do repositório (copiar estes três ficheiros e `cards/src/2xm_235.png` = `blightsteel_colossus.png` para a raiz da cópia).
- Abertura de carta (selo «40 DE VIDA. MORTO?», linha «Trample, infect, indestructible» destacada) → TV → prova com a linha do infect → painel VIDA 40 / VENENO 11 aos **7,07 s** → rosto do Burn → prova «INDESTRUTÍVEL · VOLTA PRO DECK» → A/B na TV → Mana «Comenta A ou B. Próximo: 4 jogadores, 0 vencedores» → TV desliga → fecho do scanner.
- Tempos estimados: 21,6 s + fecho 3,87 s = 25,5 s. Medidor «VENENÔMETRO 11/10». Expressões do Conde por fala.
- Controlo: `bordas.py` OK; `kit/v3/check_quadro.py` OK (todas as trocas num corte); `qc_video.py`: fecho presente; P1 volume −16,4 LUFS e P2 silêncio 17,5–20,9 s, ambos por não haver vozes (prévia). Folha: `folha_contacto_previa.png`.
- Vídeo: `MB_EP32_SALA_PREVIA_SEM_VOZ_916.mp4`, fora do Git e entregue na conversa.

## Gancho visual (7 campos) · versão Paradoxo V3 (arquivo)
1. **Quadro 0:** «40 DE VIDA. MORTO?» a vermelho sobre a carta Blightsteel Colossus (760 px de largura), com a dupla à frente (Burn de braços no ar). Encurtado de «40 DE VIDA. MORTO NUM ATAQUE.» para ler na miniatura.
2. **Objeto:** Blightsteel Colossus (2XM 235, arte de Chris Rahn).
3. **Ação:** pancada de entrada da carta e tremor; o número pulsa aos 0,9 s; a carta voa para a TV a 1,58–1,9 s.
4. **Som:** pancada no quadro 0 e troca de canal no voo (biblioteca da série, na montagem final).
5. **Descoberta até 3 s:** «40 de vida» + «infect: o dano vira veneno» (linha «Trample, infect, indestructible» destacada a verde aos 2,7 s).
6. **Promessa:** como alguém com a vida cheia morre num só ataque.
7. **Pagamento:** veneno 0 → 11 de 5,85 a 6,6 s com a VIDA parada em 40; «PERDEU / COM 40 DE VIDA» aos 6,75 s (estimado; confere-se com as vozes).

## Roteiro (tempos estimados da prévia)
| Fala | Quem | Tempo | Texto | Estado |
|---|---|---|---|---|
| B1 | Burn | 0,05–2,00 | Quarenta de vida... e morri num ataque?! | choque |
| M1 | Mana | 2,15–4,30 | Blightsteel tem infect: o dano vira veneno. | manafala |
| B2 | Burn | 4,45–5,60 | Então a minha vida nem conta! | genial |
| M2 | Mana | 5,75–7,60 | Onze de veneno. Dez já é derrota. | calma |
| B3 | Burn | 7,80–9,45 | Peraí... e se eu matar o colosso? | quer |
| M3 | Mana | 9,60–11,85 | Indestrutível. E do cemitério ele volta pro deck. | manafala |
| B4 | Burn | 12,05–14,60 | Blightsteel na mesa: justo ou roubado? | desconf |
| M4 | Mana | 14,80–18,20 | Comenta A ou B. Próximo paradoxo: quatro jogadores, zero vencedores. | manafala |

Total 20,5 s. Regra dita uma vez (M2). A/B (JUSTO / ROUBADO, mesmo tamanho) de 12,0 s até ao fim. Último texto principal: «Segue pra ver o próximo» (18,4 s), que aponta para o MB-EP33.

## Controlo da prévia (09/12/2026)
- `motor.py . movimento`: maior intervalo sem evento 1,15 s (12,05–13,20), OK.
- Folha de contacto: `out/contact_sheet.png` (19 quadros). TV inteira em todos e um texto principal por vez.
- Capa: `out/MB_EP32_CAPA.png` + grelha 3:4 + miniatura de 270 px; «40 DE VIDA. / E MORTO?» legível na miniatura; selo «11 VENENO» sem tapar o colosso.
- `qc_video.py --frente manaburn` na prévia: P0 «fecho do scanner não encontrado» (esperado: sem gravação real, PROMPT §2) e P1 «sem áudio» (esperado: prévia). Nada mais.
- Vídeo: `MB_EP32_PREVIA_SEM_VOZ_916.mp4`, fora do Git e entregue na conversa.

## Factos
Ver `fontes.md`. Todos **C**; a partida é EXEMPLO.

## Limitações
- Sem scanner: não há gravação do app a ler o Blightsteel (`manaburn/paradoxo_v3/PROMPT.md` §2). O CTA do app fica na legenda.
- Prévia sem áudio; os tempos mudam com as vozes.
- 903.7 (40 de vida no Commander) não foi relida no documento nesta sessão (media.wizards.com fora da lista de acesso).

## Handoff (09/12/2026, 16h55) · versão na sala
1. O fundador vê a prévia na sala e autoriza (ou não) as vozes (~550 créditos, uma geração; `faixas_elevenlabs.txt`).
2. Com as vozes: na cópia do kit, `python3 process.py burn.mp3 mana.mp3` (com cortes como `ep25_paga_um/processar_vozes_cortes.py` se preciso), `bordas.py`, `check_quadro.py`, `render.py`, `juntar_fecho.py` (do MB-EP25), QC a −14 LUFS.
3. `eventos.py vozes MB-EP32`; aprovação final do fundador; `eventos.py concluir`.

## Handoff (09/12/2026, 16h40) · versão Paradoxo V3 (substituída)
1. O fundador vê a prévia e a capa e autoriza (ou não) as vozes: ~550 créditos, uma geração (`faixas_elevenlabs.txt`). Pode autorizar o EP31 e o EP32 juntos (~1.100).
2. Com as vozes: medir tempos → `plano.json`; mixar a −14 LUFS com a música ≥ 20 dB abaixo; `PREVIA=0 motor.py . video`; juntar o áudio; `qc_video.py --frente manaburn`.
3. `eventos.py vozes MB-EP32` depois da autorização; aprovação final do fundador; `eventos.py concluir`.
4. Sprites: `python3 ../ep30_react_starwars/sprites.py ../.. spr` a partir do kit (`manaburn/index.html`); fontes em `$FONTES`.
