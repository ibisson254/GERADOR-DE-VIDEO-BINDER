# MB-EP31 «Vida -10. Vivo?» · Mana & Burn · Paradoxo V3 (1.º do teste de 5)

- **Pedido:** fundador, 09/12/2026 10:40 UTC, «MANABURN PARADOXO RECONSTRUÇÃO V3» («Refine esse prompt e depois execute»). Prompt afinado: `manaburn/paradoxo_v3/PROMPT.md`.
- **Formato:** Paradoxo V3 (dupla a reagir em frente à TV SAL inteira; sem scanner, porque não há gravação real da carta).
- **Estado:** EM PRODUÇÃO. A prévia sem voz está feita; faltam as vozes (autorização do fundador), o render final e o QC de áudio.
- **Pauta:** `memoria.py pauta --objeto "Platinum Angel"` deu LIVRE (09/12/2026).

## Gancho visual (7 campos)
1. **Quadro 0:** «VIDA -10. VIVO?» a vermelho sobre a carta Platinum Angel (760 px de largura), com a dupla à frente (Burn de braços no ar).
2. **Objeto:** Platinum Angel (CN2 214, arte de Brom).
3. **Ação:** pancada de entrada da carta (escala 1,06 → 1) e tremor; o número pulsa aos 0,9 s; a carta voa para a TV a 1,58–1,9 s.
4. **Som:** pancada no quadro 0 e troca de canal no voo (biblioteca da série, na montagem final).
5. **Descoberta até 3 s:** «-10 de vida» + «você não pode perder» (a linha da carta destacada a verde aos 2,6 s).
6. **Promessa:** como alguém com vida negativa continua no jogo, e quando deixa de continuar.
7. **Pagamento:** 6,75 s, «PERDEU NA HORA» sobre o anjo a cair (estimado; confere-se com as vozes).

## Roteiro (tempos estimados da prévia)
| Fala | Quem | Tempo | Texto | Estado |
|---|---|---|---|---|
| B1 | Burn | 0,05–1,95 | Menos dez de vida... e eu tô vivo?! | choque |
| M1 | Mana | 2,15–4,25 | Platinum Angel: você não pode perder. | manafala |
| B2 | Burn | 4,40–5,50 | Então eu sou imortal! | genial |
| M2 | Mana | 5,65–7,55 | Até o anjo sair. Aí você perde na hora. | calma |
| B3 | Burn | 7,80–9,50 | Peraí... então ninguém encosta no anjo! | quer |
| M3 | Mana | 9,65–11,85 | Um removedor, e o menos dez volta a valer. | manafala |
| B4 | Burn | 12,05–14,60 | Platinum Angel na mesa: justo ou chato? | desconf |
| M4 | Mana | 14,80–18,20 | Comenta A ou B. Próximo paradoxo: quarenta de vida, morto num ataque. | manafala |

Total 20,5 s. Regra dita uma vez (M2). O A/B (JUSTO / CHATO, mesmo tamanho) fica no ecrã de 12,0 s até ao fim. O último texto principal é «Segue pra ver o próximo» (18,4 s).

## Controlo da prévia (09/12/2026)
- `motor.py . movimento`: o maior intervalo sem evento é de 1,15 s (12,05–13,20), OK.
- Folha de contacto: `out/contact_sheet.png` (18 quadros com timestamp). TV inteira em todos os quadros e um texto principal por vez.
- Capa: `out/MB_EP31_CAPA.png` com a grelha 3:4 e a miniatura de 270 px; «VIDA -10. / E VIVO?» legível na miniatura.
- Vídeo da prévia: `MB_EP31_PREVIA_SEM_VOZ_916.mp4`, fora do Git e entregue na conversa.

## Factos
Ver `fontes.md`. Todos marcados como **C**; o «-10» é EXEMPLO.

## Limitações
- Sem scanner: não há gravação real do app a ler o Platinum Angel (`manaburn/paradoxo_v3/PROMPT.md` §2).
- Prévia sem áudio. Os tempos são estimados e mudam com as vozes.
- Os dados da análise dos 28 vídeos são do fundador e não foram reconfirmados nesta sessão.

## Handoff (09/12/2026)
1. O fundador vê a prévia e a capa e autoriza (ou não) as vozes: ~550 créditos, uma geração (`faixas_elevenlabs.txt`).
2. Com as vozes: medir os tempos e passar para `plano.json`; mixar a −14 LUFS com a música ≥ 20 dB abaixo; `PREVIA=0 motor.py . video`; juntar o áudio; `qc_video.py --frente manaburn`.
3. `eventos.py vozes MB-EP31` depois da autorização (regra de 28/11); aprovação final do fundador; `eventos.py concluir`.
