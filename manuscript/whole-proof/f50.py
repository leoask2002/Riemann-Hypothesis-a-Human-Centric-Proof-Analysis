"""Finite character and selection checks for the common integer in f50.md."""
from collections import Counter
from itertools import product
from math import gcd


def units(n):
    return [a for a in range(n) if gcd(a,n)==1]


def characters(n,U):
    # Extend successively across cyclic relative quotients. Exponents
    # are multiples of 1/|U| in Q/Z, by the finite group order.
    m=len(U)
    chars=[{1%n:0}]
    for a in U:
        if a in chars[0]:
            continue
        powers=[1%n]
        b=a
        while b not in chars[0]:
            powers.append(b)
            b=b*a%n
        k=len(powers)
        chars=[{u*v%n:(t+j*x)%m for u,t in c.items() for j,v in enumerate(powers)}
               for c in chars for x in range(m) if k*x%m==c[b]]
    assert len(chars)==m==len({tuple(c[u] for u in U) for c in chars})
    assert all((c[u]+c[v]-c[u*v%n])%m==0 for c in chars for u in U for v in U)
    return chars


def test():
    checks=0
    for n in range(1,81):
        U=units(n)
        chars=characters(n,U)
        m=len(U)
        for q,e in product(U,(1,2)):
            d=next(i for i in range(1,m+1) if pow(q,i,n) in {1%n,-1%n})
            sign=-1 if pow(q,d,n)==-1%n and n>2 else 1
            obs=Counter((-c[q])%m for c in chars if 2*c[-1%n]% (2*m)==e*m%(2*m))
            if n<=2 and e==1:
                assert not obs
            else:
                targets={a for a in range(m) if 2*d*a%(2*m)==(0 if sign**e==1 else m)}
                assert len(targets)==d and set(obs)==targets
                assert set(obs.values())=={m//(d*len({1%n,-1%n}))}
            checks+=1
    # A different witness can win at each label. Certificate arithmetic
    # only. The entries here are not actual arithmetic module lengths.
    tests=0
    for a,b,c,d in product(range(5),repeat=4):
        direct=max(a,b)+max(c,d)
        assert direct==max(x+y for x in [a,b] for y in [c,d])
        tests+=1
    print(checks,"parity fibers and",tests,"maximum comparisons")


if __name__=='__main__':
    if not __debug__:
        raise ValueError("Enable assertions")
    test()
