# Ficha · Mana & Burn · Especial de Natal · «O melhor presente de Natal de Magic» (MB-ESP08 · Sofá)

## Identificação
- ID editorial: MB-ESP08
- Formato: especial de Natal associado a Mana & Burn · Sofá (14 falas, Burn abre, A/B, «Comenta aí.», fecho do scanner).
- Estado no registo: EM ANÁLISE. Prévia sem voz pronta; roteiro e vozes por aprovar.
- Pedido: prompt de produção do fundador (24/12/2026 00:10 UTC).
- Aprovação final: pendente.

## Classificação
- Frente: Mana & Burn. Classe: carta curiosa / sazonal. Complexidade: média. Estratégia: verificação rápida.

## Originalidade
- Objeto: Stocking Tiger. `memoria.py pauta` (24/12/2026), objeto e tema do pedido: LIVRE. Coal Golem (carta de apoio): LIVRE.
- Comparação manual: CM-EP008 (Goblin Snowman) é crítica de arte, outra carta e outra frente; MB-EP09 (Dack Fayden) já brinca com «presente», mas é dar criaturas aos adversários; MB-EP44 (Feldon's Candy Cane) também é promo de Natal, com outra carta, outra mecânica e outra piada. Nenhum conta a história de atacar alguém para abrir um presente.
- Relações: MB-EP44, CM-EP008.

## Editorial
- Tese: em Magic, até o presente de Natal pode exigir dano de combate.
- Proposta de valor: rir de um jogador capaz de atacar a própria avó por um booster, e lembrar-se de um amigo assim.
- Objetivo: partilhas e respostas à pergunta A/B.
- Ângulos comparados: (a) «a carta que dá booster» (curiosidade; fraca em história); (b) **escolhido**: Burn ganhou meia, e o tigre do booster também é uma meia. Supera o outro porque liga a frustração, a carta e a piada final numa só história, com a prova na própria arte.
- Duração (prévia): 38,06 s + fecho de 3,87 s = 41,93 s; com vozes muda um pouco; a história não precisa de mais.

## Gancho visual (7 campos, definido antes do roteiro)
1. Quadro 0: a carta inteira em cima de um booster lacrado, «UM TIGRE COM UM BOOSTER!».
2. Objeto: Stocking Tiger (PNG oficial); booster em desenho próprio, porque a arte da carta não mostra um.
3. Ação: a carta cai com tremor; aos ~1 s o booster sai mais de baixo dela.
4. Som: pancada e pop da biblioteca (`sfx.py`).
5. Até 3 s: há um booster debaixo do tigre e o Burn ganhou meia.
6. Promessa: por que esse presente só abre depois de atacar alguém.
7. Pagamento: ~24–27 s (desembrulha) e ~27–30 s (Burn procura quem está sem bloqueador).

| Rubrica (1–5, opinião interna) | Prevista | Medida na prévia |
|---|---|---|
| Relevância visual | 5 | 5 |
| Impacto inicial | 4 | 4 |
| Clareza | 5 | 5 |
| Curiosidade | 4 | 4 |
| Pagamento | 5 | 5 |
| Identidade | 5 | 4 (abre na carta; a sala entra aos ~2,5 s) |

Abertura: carta a 560 px, para o booster caber por baixo; sai em «E eu ganhei», ~2,5 s.

## Roteiro (`episode.json`)
| N.º | Quem | Fala | Ecrã | Conde |
|---|---|---|---|---|
| 1 | Burn | Um tigre com um booster de Natal embaixo?! E eu ganhei meia! | carta sobre o booster → sofá, «GANHEI: MEIA» | neutro |
| 2 | Mana | Lê a carta. Esse tigre também é uma meia. | carta grande → nome → arte de perto | neutro |
| 3 | Burn | Meia com booster dentro?! Baixa logo e abre! | rosto | admirado |
| 4 | Mana | Embaixo. E ele entra lacrado. | 1.ª linha destacada, booster por baixo → «LACRADO» | neutro |
| 5 | Burn | Tá bom! Então eu ataco e abro! | TV SAL com a carta | neutro |
| 6 | Mana | Só atacar não abre. Tem que causar dano de combate. | 2.ª linha → «combat damage» de perto | neutro |
| 7 | Burn | Causei! No golem que bloqueou! Cadê meu booster?! | tigre bate no Coal Golem → rosto | indignado |
| 8 | Mana | Golem não vale. Tem que ser num jogador. | «to a player» de perto | neutro |
| 9 | Burn | Peraí. Pra abrir o meu presente… eu preciso bater num amigo? | rosto, vira-se para o Mana | desconfiado |
| 10 | Mana | Acertou o amigo, desembrulha e põe na mão. | o booster rasga, as cartas vão para a mão | neutro |
| 11 | Burn | Quem tá sem bloqueador? Beto, não… Lu, não… A minha VÓ! | rosto; BETO 2, LU 3, VÓ 0 bloqueadores | indignado |
| 12 | Mana | Burn. A sua vó nem tá jogando. | os dois no sofá, silêncio antes | indignado |
| 13 | Burn | Seu amigo faz o quê? A: ataca todo mundo por um booster. B: bloqueia só de maldade. | TV SAL: «PLANTÃO: VÓ PASSA BEM», depois A e B | neutro |
| 14 | Mana | Comenta aí. | controlo, TV desliga | neutro |

Correções do Mana pelo Oracle: (1) o booster está embaixo e lacrado, não abre ao entrar; (2) atacar não basta, é preciso causar dano de combate; (3) dano numa criatura não conta, tem de ser num jogador.

Escalada: desejo (1–4) → descoberta da condição (5–10) → consequência (11–12).

## Fontes e evidências
`fontes.md` e `creditos_cartas.json`. Bíblia da série no Drive e skill da série lidas a 24/12/2026.

## Escolhas de produção (dentro do pedido)
- Capa: modelo fixo + Burn e booster, como o pedido manda (o modelo fixo não tem personagens; precedente MB-EP40).
- Calendário da sala em 25 DEZ (`EP.calendario`, chave já existente). Nenhuma mudança no motor.
- Sem putômetro (não há Salt verificado para a carta).
- Easter egg: relógio da TV SAL «20:13» = 2013, ano da promo.

## Produção
- `cartas_tigre.py` → `aura_quadros.py cards/aura 90 15 incolor=cards/tiger.png:13` → `previa_sem_voz.py` → `sons_tigre.py` → `render.py` → `juntar_fecho.py`. Fontes em `cards/src/`: `tiger` (HHO 13), `golem` (DRK 99), PNG do Scryfall.
- Com vozes: gravar os tempos reais em `DATA.m['fala:palavra']`; `episode.js` e `sons_tigre.py` já os leem.
- Vozes: por autorizar, ~470 créditos (938 caracteres; Burn 544, Mana 394), uma geração por personagem. `faixas_elevenlabs.txt`.

## Controlo de qualidade (prévia; `qc.json`)
- `qc_video.py --frente manaburn`: sem problemas mensuráveis. 1080×1920, 30 fps, 41,93 s, −14,5 LUFS, pico −2,2 dBTP, fecho presente a partir de 38,07 s. Loudness a 0,5 do alvo, dentro da tolerância; medir de novo com vozes.
- `bordas.py`: OK (571 quadros de TV). `check_quadro.py`: todas as trocas do Conde caem num corte.
- Maior intervalo entre cortes detetados: 3,1 s (33,2–36,3 s, fala 13). Conferido a olho: dentro dele entram o cartaz B, o destaque do Coal Golem e a legenda nova, por isso nenhum trecho fica mais de 3 s sem mudança.
- A olho (folha de contacto e quadros ampliados): destaques «combat damage» e «to a player» alinhados; carta sem nada por cima do texto; cartazes dentro da caixa.
- Por conferir só com vozes: pronúncia, sincronia por palavra, mistura.
- Limitação: na prévia, o preview da página avisa de um ficheiro em falta (ERR_FILE_NOT_FOUND) não identificado; nenhum quadro visto mostra falta de imagem.

## Ficheiros (não se versionam; pasta `/mnt/project-files/manaburn/esp08/`)
- Vídeo (prévia sem voz): `MB_ESP08_PREVIA_SEM_VOZ.mp4`
- Capa: `MB_ESP08_CAPA.png` (também nesta pasta, com o recorte 3:4)

## Pendências
- Fundador: aprovar o roteiro e autorizar as vozes (~470 créditos).
- Depois: vozes, tempos por palavra, render final, QC, aprovação da versão exata e publicação até 25/12.
