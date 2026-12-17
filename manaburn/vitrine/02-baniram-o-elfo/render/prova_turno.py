"""MB-VIT02 · prova exaustiva: em que turno o combo arranca, com um terreno por turno e as três peças na mão?
Peças: Arco {R} + equipar {1} (feitiço) · Silver Myr {2}, T: U · Freed {2}{U}, {U}: desvira.
Terrenos: hipótese mais favorável = cada um faz U ou R à escolha. 'extra' = manas extra de aceleração (uso único).
Loop = Arco no Myr + Freed no Myr + (Myr desvirado apto, ou virado com U disponível para o desvirar)."""
import sys
from functools import lru_cache
def arranca(max_turno, extra=0):
    # estado: turno, terrenos por usar, azul do Myr a flutuar, extra, arco(0 mao,1 mesa,2 equipado), myr(0 mao,1 enjoado,2 apto,3 virado), freed(0/1)
    vistos=set(); pilha=[(1,1,0,extra,0,0,0)]; melhor=None
    while pilha:
        s=pilha.pop()
        if s in vistos: continue
        vistos.add(s); T,L,u,x,a,m,f=s
        if a==2 and f==1 and (m==2 or (m==3 and L+u+x>0)):
            melhor=T if melhor is None else min(melhor,T); continue
        tot=L+u+x
        def paga(n):  # todas as combinações de pagamento
            return [(L-i,u-j,x-(n-i-j)) for i in range(min(L,n)+1) for j in range(min(u,n-i)+1) if 0<=n-i-j<=x]
        if m==2: pilha.append((T,L,u+1,x,a,3,f))            # vira o Myr por mana
        if a==0:
            for p in paga(1):
                if p[1]==u: pilha.append((T,*p,1,m,f))       # {R}: não pode ser a azul do Myr
        if m==0:
            for p in paga(2): pilha.append((T,*p,a,1,f))
        if a==1 and m>0:
            for p in paga(1): pilha.append((T,*p,2,m,f))
        if f==0 and m>0:
            for p in paga(3): pilha.append((T,*p,a,m,1))
        if f==1 and m==3:
            for p in paga(1): pilha.append((T,*p,a,2,f))
        if T<max_turno: pilha.append((T+1,T+1,0,x,a,{0:0,1:2,2:2,3:2}[m],f))
    return melhor
for e in (0,1,2): print(f"aceleração extra={e}: primeiro turno em que o loop arranca = {arranca(6,e)}")
