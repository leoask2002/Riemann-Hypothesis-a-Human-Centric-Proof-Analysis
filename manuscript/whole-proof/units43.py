"""Reproduce the finite character computations in units43.md, standard library only."""
from collections import Counter
from itertools import product
from math import gcd, lcm, prod


def residues(n):
    return {a for a in range(n) if gcd(a, n) == 1}


def logs(n, gen):
    # Verify the order and the subgroup before using the coordinate.
    table = {1: 0}
    x = gen % n
    while x not in table:
        table[x] = len(table)
        x = x*gen % n
    assert x == 1
    return table


def verify():
    q, d, P, ell, t = 11, 23, 7, 5, 2
    assert all(residues(n) == set(range(1, n)) for n in (q,d,P,ell))
    assert q % 8 == 3 and d % 16 == 7 and min(q,d) > max(2*t+1,P)
    assert (-P) % ell not in {a*a % ell for a in range(ell)}  # inert
    two = {(-1)**i * 5**j % 16: (i,j) for i,j in product(range(2),range(4))}
    Q, D, K, T = logs(q,2), logs(d,5), logs(P,2), logs(ell,2)
    assert two.keys() == residues(16)
    assert Q.keys() == residues(q) and D.keys() == residues(d)
    assert K.keys() == {a*a % P for a in residues(P)}
    assert T.keys() == residues(ell)
    assert len(Q) == 10   # quotienting out the 5-part leaves its parity
    mod = (2,4,2,len(D),len(K),len(T))
    A = list(product(*(range(n) for n in mod)))
    assert len(A) == 4224 and len(A) == prod(mod)
    exponent = lcm(*mod)
    zero = (0,)*len(mod)

    def coord(a, k, z):
        return (*two[a%16], Q[a%q] % 2, D[a%d], K[k%P], T[z%ell])

    def add(x, y):
        return tuple((i+j)%n for i,j,n in zip(x,y,mod))

    def times(k, x):
        return tuple(k*i%n for i,n in zip(x,mod))

    def pair(x, y):
        return sum(i*j*(exponent//n) for i,j,n in zip(x,y,mod)) % exponent

    I = coord(1,1,2)
    r = coord(-1,1,-1)
    # Frobenius over the prime of K uses norm 5^2. Take any lift through inertia.
    frob = coord(ell**2,ell**2,1)
    assert frob == (0,2,0,2,2,0)
    omega = (0,0,0,0,0,1)
    assert pair(omega,r) == exponent//2 and pair(omega,I) == exponent//4
    dec = {add(times(i,I),times(j,frob)) for i,j in product(range(4),range(exponent))}
    assert len(dec) == 264 and r not in dec
    triv = {x for x in A if pair(x,I) == pair(x,r) == 0}
    perp = {x for x in A if pair(x,I) == pair(x,frob) == 0}
    assert len(perp) == len(A)//len(dec) == 16
    assert len(perp & triv) == 8 and len(triv) == 528
    # All characters of the host, using the even dyadic and two quadratic factors.
    X = {(0,j,u,11*v,0,0) for j,u,v in product(range(4),range(2),range(2))}
    odd = {x for x in X if pair(x,r) == exponent//2}
    useful = {zero} | {times(i,add(x,omega)) for x in odd for i in (-2,-1,1,2)}
    assert len(useful) == 19 and all(pair(x,r) == 0 for x in useful)
    assert useful & triv == {zero}
    assert len(odd & perp) == 4
    assert {x for x in perp if add(omega,x) in useful} == odd & perp
    # Free S-unit character regular - 1 + Ind_D^A 1. Then add torsion.
    radicals = Counter(A)
    radicals[zero] -= 1
    radicals.update(perp)
    radicals[omega] += 1
    # Apply the Kummer twist after dualizing, with multiplicities.
    weights = Counter()
    for chi,n in radicals.items():
        weights[add(omega,times(-1,chi))] += n
    expected = Counter(A)
    expected[omega] -= 1
    expected[zero] += 1
    expected.update(add(omega,x) for x in perp)
    assert weights == expected and min(weights.values()) == 1
    discarded = sum(n for x,n in weights.items() if x not in useful)
    retained = sum(n for x,n in weights.items() if x in useful)
    assert (discarded,retained,sum(weights.values())) == (4216,24,4240)
    assert discarded == len(A)-len(useful)-1 + len(perp)-len(odd & perp)
    print("A, decomposition order, parity-even trivial on inertia, useful",
          len(A),len(dec),len(triv),len(useful))
    print("S-unit quotient dimensions (excluded, retained, total)", discarded,retained,
          discarded+retained)


if __name__ == "__main__":
    verify()
