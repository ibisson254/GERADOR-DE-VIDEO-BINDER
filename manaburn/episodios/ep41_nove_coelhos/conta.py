"""MB-EP41: refaz a conta por simulação (um gatilho de cada vez), sem usar a fórmula n(n+1)/2.
Condições: Impact Tremors em jogo antes do primeiro coelho; os coelhos continuam em jogo; ninguém ganhou vida.
Uso: python3 -I conta.py"""
VIDA = 40


def simular(n, baylen_depois=False):
    coelhos = fichas = dano = 0; linhas = []
    if baylen_depois: dano += 1                     # o próprio Baylen entra com o Impact Tremors já em jogo
    for k in range(1, n + 1):
        coelhos += 1; dano += 1                     # entra o coelho: 1 gatilho
        novas = coelhos - 1                         # outras criaturas chamadas Hare Apparent (a ficha chama-se Rabbit)
        for _ in range(novas): fichas += 1; dano += 1   # cada ficha que entra: 1 gatilho
        linhas.append((k, novas, dano, max(0, VIDA - dano), novas // 2))
    return linhas


if __name__ == '__main__':
    print('coelho fichas dano vida manas_das_fichas_novas')
    for l in simular(9): print('%6d %6d %4d %4d %4d' % l)
    s = simular(9)
    assert [l[2] for l in s] == [1, 3, 6, 10, 15, 21, 28, 36, 45] and s[7][3] == 4 and s[8][3] == 0
    assert simular(8, True)[-1][2] == 37                             # ainda insuficiente
    assert next(l[0] for l in s if l[4] >= 2) == 5                   # 4 fichas = 2 manas = {1}{W}
    print('OK')
