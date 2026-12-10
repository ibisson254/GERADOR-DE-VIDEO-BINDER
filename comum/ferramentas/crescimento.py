#!/usr/bin/env python3
"""Sistema de crescimento do Estúdio BINDER: comparar conteúdos e acompanhar experiências.

Lê só ficheiros do repositório; não chama serviços externos nem gasta créditos.
Criado a 10/12/2026 (missão de crescimento, `nucleo/auditorias/2026-12-10_sistema_crescimento.md`).

  python3 comum/ferramentas/crescimento.py publico                    # último snapshot público, por frente
  python3 comum/ferramentas/crescimento.py publico --por formato --min-idade 7
  python3 comum/ferramentas/crescimento.py lacunas                    # Reels públicos sem ID no registo
  python3 comum/ferramentas/crescimento.py scorecard                  # taxas por 1.000 visualizadores (Insights)
  python3 comum/ferramentas/crescimento.py experimentos               # matriz de hipóteses e estado
  python3 comum/ferramentas/crescimento.py validar

Regras de leitura (constituição §12, `comum/insights/LEIA-ME.md`):
- Tudo o que esta ferramenta divide é **calculado** e diz-se assim; nada é gravado nos CSV.
- Plays públicos não são «visualizações» do Insights: servem para ordenar, não para somar com o Insights.
- Peças com menos de `--min-idade` dias ficam fora das medianas (por defeito 7).
- Grupos com menos de 3 peças aparecem, mas marcados «n pequeno».

Códigos de saída: 0 = ok · 1 = erros de validação.
"""
import argparse
import csv
import datetime as dt
import statistics
import sys
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError:  # o CI instala PyYAML; sem ele só o subcomando «experimentos» fica indisponível
    yaml = None

COLS_PUBLICO = ['snapshot', 'publicado_em', 'shortcode', 'id_editorial', 'confianca_id', 'frente',
                'formato', 'duracao_s', 'plays', 'curtidas', 'comentarios', 'legenda_inicio', 'notas']
CAMPOS_EXP = ['id', 'hipotese', 'teste_da_missao', 'frente', 'variavel', 'controlo', 'tratamento',
              'metrica_principal', 'metricas_apoio', 'janela', 'repetir_se', 'melhorar_se',
              'abandonar_se', 'estado', 'pecas']
ESTADOS_EXP = {'proposta', 'aprovada', 'em curso', 'lida', 'repetir', 'melhorar', 'abandonada', 'pausada'}
MIN_N = 3


def raiz_repo():
    return Path(__file__).resolve().parents[2]


def num(txt):
    txt = (txt or '').strip().replace(' ', '')
    if not txt:
        return None
    try:
        return float(txt.replace(',', '.'))
    except ValueError:
        return None


def data(txt):
    return dt.date.fromisoformat(txt.strip()[:10])


# ---------------------------------------------------------------- snapshots públicos

def snapshots(raiz):
    return sorted((raiz / 'comum/insights/publico').glob('*_reels.csv'))


def ler_publico(caminho):
    with open(caminho, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def validar_publico(caminho):
    erros = []
    linhas = ler_publico(caminho)
    if not linhas:
        return [f'{caminho.name}: vazio']
    if list(linhas[0].keys()) != COLS_PUBLICO:
        erros.append(f'{caminho.name}: colunas diferentes de {COLS_PUBLICO}')
        return erros
    vistos = set()
    for i, l in enumerate(linhas, 2):
        sc = l['shortcode']
        if sc in vistos:
            erros.append(f'{caminho.name}:{i} shortcode repetido {sc}')
        vistos.add(sc)
        try:
            snap, pub = data(l['snapshot']), data(l['publicado_em'])
            if pub > snap:
                erros.append(f'{caminho.name}:{i} publicado depois do snapshot')
        except ValueError:
            erros.append(f'{caminho.name}:{i} data inválida')
        for c in ('plays', 'curtidas', 'comentarios', 'duracao_s'):
            v = num(l[c])
            if v is None or v < 0:
                erros.append(f'{caminho.name}:{i} {c} inválido: {l[c]!r}')
        if l['id_editorial'] != 'SEM-ID' and l['confianca_id'] not in ('alta', 'média', 'baixa'):
            erros.append(f'{caminho.name}:{i} confianca_id deve ser alta/média/baixa')
    return erros


def por_mil(a, b):
    return None if not b else 1000.0 * a / b


def fmt(v, casas=0):
    if v is None:
        return '—'
    return f'{v:,.{casas}f}'.replace(',', ' ')


def mediana(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def resumo_publico(linhas, por='frente', min_idade=7):
    """Devolve (grupos, excluidas). Cada grupo: n, mediana de plays, curtidas e comentários por 1.000 plays."""
    grupos = defaultdict(list)
    excluidas = []
    for l in linhas:
        idade = (data(l['snapshot']) - data(l['publicado_em'])).days
        if idade < min_idade:
            excluidas.append((l, idade))
            continue
        grupos[l[por] or '—'].append(l)
    saida = []
    for g, ls in grupos.items():
        plays = [num(l['plays']) for l in ls]
        saida.append({
            'grupo': g, 'n': len(ls),
            'plays_med': mediana(plays),
            'curt_mil': mediana([por_mil(num(l['curtidas']), num(l['plays'])) for l in ls]),
            'com_mil': mediana([por_mil(num(l['comentarios']), num(l['plays'])) for l in ls]),
            'dur_med': mediana([num(l['duracao_s']) for l in ls]),
        })
    saida.sort(key=lambda d: -(d['plays_med'] or 0))
    return saida, excluidas


def colisoes(linhas):
    """Dias com mais de um Reel: a 2.ª peça compete com a 1.ª pela mesma audiência."""
    dias = defaultdict(list)
    for l in linhas:
        dias[l['publicado_em']].append(l)
    return {d: sorted(ls, key=lambda l: -num(l['plays'])) for d, ls in dias.items() if len(ls) > 1}


def cmd_publico(raiz, args):
    snaps = snapshots(raiz)
    if not snaps:
        print('Sem snapshots em comum/insights/publico/.')
        return 0
    cam = raiz / 'comum/insights/publico' / f'{args.snapshot}_reels.csv' if args.snapshot else snaps[-1]
    linhas = ler_publico(cam)
    grupos, excl = resumo_publico(linhas, args.por, args.min_idade)
    print(f'Snapshot público {cam.name} · {len(linhas)} Reels · plays públicos (não são Insights)')
    print(f'Medianas por {args.por}, só peças com ≥ {args.min_idade} dias; taxas CALCULADAS por 1.000 plays.\n')
    print(f'| {args.por} | n | plays (med.) | curtidas/1.000 | comentários/1.000 | duração (med., s) |')
    print('|---|---|---|---|---|---|')
    for g in grupos:
        aviso = ' (n pequeno)' if g['n'] < MIN_N else ''
        print(f"| {g['grupo']}{aviso} | {g['n']} | {fmt(g['plays_med'])} | {fmt(g['curt_mil'], 1)} | "
              f"{fmt(g['com_mil'], 1)} | {fmt(g['dur_med'])} |")
    if excl:
        print(f'\nFora das medianas por idade < {args.min_idade} d: ' +
              ', '.join(f"{l['id_editorial']}/{l['shortcode']} ({i} d)" for l, i in excl))
    col = colisoes(linhas)
    if col:
        print('\nDias com mais de um Reel (a mesma audiência dividida; ler como contexto, não como causa):')
        for d in sorted(col, reverse=True):
            print(f'- {d}: ' + ' · '.join(f"{l['id_editorial']} {fmt(num(l['plays']))}" for l in col[d]))
    return 0


def cmd_lacunas(raiz, args):
    snaps = snapshots(raiz)
    if not snaps:
        print('Sem snapshots públicos.')
        return 0
    linhas = ler_publico(snaps[-1])
    sem = [l for l in linhas if l['id_editorial'] == 'SEM-ID']
    duv = [l for l in linhas if l['confianca_id'] in ('média', 'baixa')]
    print(f'{snaps[-1].name}: {len(sem)} Reels públicos sem ID no registo editorial; {len(duv)} com ID por confirmar.')
    for l in sem:
        print(f"- SEM-ID {l['publicado_em']} {l['shortcode']} · {fmt(num(l['plays']))} plays · «{l['legenda_inicio'][:60]}» · {l['notas']}")
    for l in duv:
        print(f"- {l['id_editorial']} ({l['confianca_id']}) {l['publicado_em']} {l['shortcode']} · {l['notas']}")
    return 0


# ---------------------------------------------------------------- Insights (registo_posts.csv)

def cmd_scorecard(raiz, args):
    cam = raiz / 'comum/insights/registo_posts.csv'
    with open(cam, encoding='utf-8') as f:
        linhas = list(csv.DictReader(f))
    ultima = {}
    for l in linhas:  # a última leitura de cada ID (o CSV só cresce)
        i = l['id_editorial']
        if not i or i == 'SEM-ID':
            continue
        ant = ultima.get(i)
        if ant and ant['semana_fim'] == l['semana_fim']:
            # duas linhas da mesma leitura (ex.: print + export): campos vazios herdam da anterior
            l = {k: (v if (v or '').strip() else ant.get(k, '')) for k, v in l.items()}
        ultima[i] = l
    print('Scorecard das últimas leituras do Insights · taxas CALCULADAS por 1.000 visualizadores (coluna alcance).')
    print('Vazio = o Insights não mostrou o número. Idades diferentes: comparar só com a coluna «leitura» ao lado.\n')
    print('| ID | frente | leitura | impulso | alcance | seguid./1.000 | guard./1.000 | partilhas/1.000 | coment./1.000 | tempo médio ÷ duração |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for i, l in sorted(ultima.items(), key=lambda kv: -(num(kv[1]['alcance']) or 0)):
        alc = num(l['alcance'])
        tm, du = num(l.get('tempo_medio_s')), num(l.get('duracao_s'))
        ratio = f'{100 * tm / du:.0f} %' if tm and du else '—'
        print(f"| {i} | {l['frente']} | {l['semana_fim']} | {l['impulsionado']} | {fmt(alc)} | "
              f"{fmt(por_mil(num(l['novos_seguidores']) or 0, alc) if l['novos_seguidores'] else None, 1)} | "
              f"{fmt(por_mil(num(l['guardados']) or 0, alc) if l['guardados'] else None, 1)} | "
              f"{fmt(por_mil(num(l['partilhas']) or 0, alc) if l['partilhas'] else None, 1)} | "
              f"{fmt(por_mil(num(l['comentarios']) or 0, alc) if l['comentarios'] else None, 1)} | {ratio} |")
    sem_alc = [i for i, l in ultima.items() if not num(l['alcance'])]
    if sem_alc:
        print(f"\nSem alcance (taxas impossíveis): {', '.join(sorted(sem_alc))}")
    return 0


# ---------------------------------------------------------------- experiências

def ler_experimentos(raiz):
    cam = raiz / 'comum/crescimento/experimentos.yaml'
    if not cam.exists():
        return []
    dados = yaml.safe_load(cam.read_text(encoding='utf-8')) or {}
    return dados.get('experimentos', [])


def validar_experimentos(exps):
    erros, ids = [], set()
    for e in exps:
        nome = e.get('id', '?')
        for c in CAMPOS_EXP:
            if c not in e:
                erros.append(f'{nome}: falta o campo {c}')
        if nome in ids:
            erros.append(f'{nome}: id repetido')
        ids.add(nome)
        if e.get('estado') not in ESTADOS_EXP:
            erros.append(f"{nome}: estado {e.get('estado')!r} fora de {sorted(ESTADOS_EXP)}")
        if isinstance(e.get('variavel'), list) and len(e['variavel']) > 1:
            erros.append(f'{nome}: mais de uma variável principal')
    return erros


def cmd_experimentos(raiz, args):
    if yaml is None:
        print('PyYAML indisponível.')
        return 1
    exps = ler_experimentos(raiz)
    print('| ID | frente | variável | métrica principal | janela | estado | peças |')
    print('|---|---|---|---|---|---|---|')
    for e in exps:
        pecas = ', '.join(e.get('pecas') or []) or '—'
        print(f"| {e['id']} | {e['frente']} | {e['variavel']} | {e['metrica_principal']} | {e['janela']} | {e['estado']} | {pecas} |")
    return 0


def cmd_validar(raiz, args):
    erros = []
    for s in snapshots(raiz):
        erros += validar_publico(s)
    if yaml is not None:
        erros += validar_experimentos(ler_experimentos(raiz))
    for e in erros:
        print('ERRO', e)
    print('crescimento: OK' if not erros else f'crescimento: {len(erros)} erro(s)')
    return 1 if erros else 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--raiz', default=None)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('publico', help='medianas por frente/formato do snapshot público')
    p.add_argument('--snapshot', help='AAAA-MM-DD (por defeito o último)')
    p.add_argument('--por', default='frente', choices=['frente', 'formato', 'id_editorial'])
    p.add_argument('--min-idade', type=int, default=7)
    sub.add_parser('lacunas', help='Reels públicos sem ID ou com ID por confirmar')
    sub.add_parser('scorecard', help='taxas por 1.000 visualizadores a partir do registo do Insights')
    sub.add_parser('experimentos', help='matriz de hipóteses')
    sub.add_parser('validar', help='valida snapshots públicos e a matriz de hipóteses')
    args = ap.parse_args(argv)
    raiz = Path(args.raiz) if args.raiz else raiz_repo()
    return {'publico': cmd_publico, 'lacunas': cmd_lacunas, 'scorecard': cmd_scorecard,
            'experimentos': cmd_experimentos, 'validar': cmd_validar}[args.cmd](raiz, args)


if __name__ == '__main__':
    sys.exit(main())
