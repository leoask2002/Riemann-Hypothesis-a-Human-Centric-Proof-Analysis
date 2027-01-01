"""Exact finite tests for field46.md. No asymptotic or RH claim."""
from collections import Counter
from itertools import product
from math import comb


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def mul(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(c % 3 for c in out)


def projective_line():
    # Sections of O(3) on P^1(F3), using coefficients by degree in the
    # affine variable. The fourth coefficient is evaluation at infinity.
    ps = {f for f in product(range(3), repeat=4) if f[3] and
          all(sum(a*x**i for i, a in enumerate(f)) % 3 for x in range(3))}
    gs = {(1,), (2,)}
    for _ in range(3):
        gs = {mul(g, l) for g in gs for l in [(1, 0), (0, 1), (1, 1), (2, 1)]}
    a = {mul(f, g) for f in ps for g in gs}
    sums = {add(x, y) for x in a for y in a}
    prods = {mul(x, y) for x in a for y in a}
    assert len(ps) == 16 and len(gs) == 2*comb(6, 3)
    assert len(a) == len(ps)*len(gs)//2
    assert len(sums) <= 3**7
    assert len(prods)*2 <= len(ps)**2 * comb(9, 3)
    print('P, G, PG, sums, products', *(len(s) for s in (ps, gs, a, sums, prods)))


def divisors(degree):
    # E: y^2=x^3-x over F3, rational points identified with C2 x C2.
    # Its rational points consist of infinity and the three order-two points.
    out = Counter()
    for a in range(degree+1):
        for b in range(degree-a+1):
            for c in range(degree-a-b+1):
                out[(a%2) ^ (2*(b%2)) ^ (3*(c%2))] += 1
    assert sum(out.values()) == comb(degree+3, 3)
    return out


def elliptic():
    assert [(x,y) for x,y in product(range(3), repeat=2)
            if (y*y-x**3+x)%3 == 0] == [(0,0), (1,0), (2,0)]
    # L = O(sum of the four rational points). At the last inclusion-
    # exclusion term the residual bundle is trivial and has 3 sections.
    predicted = (3-1)**4
    actual = sum((-1)**k * comb(4,k)*3**(4-k) for k in range(4)) + 3
    assert (actual, predicted) == (18, 16)
    successes = 0
    for d in range(1, 33):
        x, y = divisors(d), divisors(2*d)
        b, b2 = comb(d+3, 3), comb(2*d+3, 3)
        assert sum(y[j ^ j] for j in range(4)) <= 4*b2
        eligible = [j for j in range(4) if 8*x[j]*b2-y[j ^ j]*b >= b*b2]
        assert eligible
        for j in eligible:
            assert 8*x[j] >= b
            assert y[j ^ j]*b*b <= 16*b2*x[j]**2
            successes += 1
    print('elliptic threshold, claimed count', actual, predicted)
    print('eligible classes across 32 degrees', successes)


def ratios():
    calls = 0
    for x, n in product((1, 2, 3, 7, 32, 128), range(2, 102)):
        b = comb(x*n+n-1, n-1)
        b2 = comb(2*x*n+n-1, n-1)
        assert b >= (x+1)**(n-1) and b2 <= 2**(n-1)*b
        calls += 1
    print('binomial tests', calls)


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    projective_line()
    elliptic()
    ratios()
