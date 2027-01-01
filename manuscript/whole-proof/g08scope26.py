"""Small arithmetic checks for the supporting-prime argument. Standard library only."""
from itertools import product
from math import isqrt

def prime(n):
    return n > 1 and all(n % a for a in range(2, isqrt(n) + 1))

def row(l, x, p):
    assert prime(l) and (l-1) % p == 0
    if p == 2:                       # x is the reduction of sqrt(-17)
        assert (x*x + 17) % l == 0
        z, values = -1, (-1, 2, 1+x)
    elif p == 3:                     # x is the reduction of zeta_3
        assert (x*x + x + 1) % l == 0
        z, values = x, (x, 1-x)
    else:
        raise ValueError(p)
    roots = [pow(z, j, l) for j in range(p)]
    assert len(set(roots)) == p and pow(z, p, l) == 1
    return tuple(roots.index(pow(b, (l-1)//p, l)) for b in values)

def test(p, places, expected):
    mat = tuple(row(l, x, p) for l, x in places)
    assert mat == expected
    assert len(mat[0]) == len(places)
    vectors = tuple(product(range(p), repeat=len(places)))
    def evalv(v):
        return tuple(sum(a*b for a,b in zip(r,v)) % p for r in mat)
    assert len(set(map(evalv, vectors))) == len(vectors)
    for j in range(len(places)):
        assert sum(all(y == 0 for i,y in enumerate(evalv(v)) if i != j)
                   for v in vectors) == p
    print("p =", p, "rows", mat, "characters separated", len(vectors))

def reduced_forms(D):
    # Reduced primitive positive binary quadratic forms ax²+bxy+cy².
    from math import gcd
    for a in range(1, isqrt((-D)//3) + 1):
        for b in range(-a, a+1):
            c, rem = divmod(b*b - D, 4*a)
            if rem or a > c or (b < 0 and (abs(b) == a or a == c)):
                continue
            if gcd(a,b,c) == 1: yield a,b,c

def main():
    if not __debug__: raise RuntimeError("Run with assertions")
    forms = sorted(reduced_forms(-68))
    assert forms == [(1,0,17), (2,2,9), (3,-2,6), (3,2,6)]
    assert list(reduced_forms(-3)) == [(1,1,1)]
    assert all(a*a+17*b*b not in (2,3) for a in range(-2,3) for b in range(-2,3))
    assert 17 % 8 == 1 and 1+17 == 2*3**2
    print("D = -68 reduced forms", forms)
    test(2, ((23,11),(13,3),(7,2)), ((1,0,0),(0,1,0),(1,0,1)))
    test(3, ((13,9),(19,11)), ((1,0),(0,1)))

if __name__ == "__main__": main()
