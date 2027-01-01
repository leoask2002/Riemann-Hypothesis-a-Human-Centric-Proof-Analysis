"""Exact small tests of the stabilization and period argument in late42.md."""
from itertools import permutations, product
from fractions import Fraction


def compose(a, b):
    return tuple(a[i] for i in b)


def cosets():
    # K=Z x S3, Gamma=Z x H. The integer coordinate cancels in the coset formula.
    G = list(permutations(range(3)))
    H = [g for g in G if g[0] == 0]
    identity = G[0]
    total = changed = nonnormal = 0
    for q in G:
        qi = tuple(q.index(i) for i in range(3))
        J = [g for g in H if compose(q, compose(g, qi)) in H]
        reps = sorted({min(compose(j,g) for j in J) for g in H})
        assert len(J)*len(reps) == len(H)
        for coeffs in product(range(-1,2),repeat=3):
            # u constant on left H-orbits. F(x,y)=int(y)-int(x)+u(y)-u(x).
            def u(g):
                return coeffs[g.index(0)]

            def transfer(a,b,t):
                return sum(Fraction(t+u(compose(q,compose(c,b))) -
                                    u(compose(q,compose(c,a))),len(reps)) for c in reps)

            for g,t in product(H, range(-2,3)):
                assert u(g)==u(identity)
                assert transfer(identity,g,t) == t
                total += 1
                nonnormal += len(reps)>1
            for g in G:
                changed += transfer(identity,g,0) != u(g)-u(identity)
    assert changed and nonnormal
    # Replacing K by Z semidirect {1,-1} destroys the extension of the
    # translation character. One coset, conjugation reverses every period.
    def mul(x,y):
        return x[0]+x[1]*y[0], x[1]*y[1]
    q=(0,-1)
    assert mul(q,(1,1))[0]-mul(q,(0,1))[0]==-1
    return total,nonnormal,changed


def denominator():
    # q=M/2, q^(-1)=2 adj(M)/det(M). d=2|det M| clears both matrices.
    def mul(x,y):
        return tuple(sum(x[2*i+k]*y[2*k+j] for k in range(2))
                     for i,j in product(range(2),repeat=2))
    I=(1,0,0,1)
    total=0
    for M in product(range(-2,3),repeat=4):
        a,b,c,e=M
        t=a*e-b*c
        if not t:
            continue
        d=2*abs(t)
        q=tuple(Fraction(x,2) for x in M)
        r=tuple(Fraction(2*x,t) for x in (e,-b,-c,a))
        assert mul(q,r)==I
        for i in (1,2):
            g=tuple(x+int(j==i)*d*d for j,x in enumerate(I))
            h=mul(q,mul(g,r))
            assert all(x.denominator==1 for x in h)
            assert h[0]*h[3]-h[1]*h[2]==1
            total+=1
    return total


if __name__=='__main__':
    print('period checks, two-coset checks, changed non-cycle values',cosets())
    print('denominator conjugations',denominator())
