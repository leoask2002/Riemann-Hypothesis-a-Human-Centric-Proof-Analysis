"""Exact finite cross-checks for the G13 reductions and one G14 denominator."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, gcd, isqrt, prod


def primitive_blocks():
    cases = 0
    for m in range(1, 97):
        units = [u for u in range(m) if gcd(m,u)==1]
        for a in range(m):
            g = gcd(a,m)
            r = m//g
            values = Counter(((-a*u) % m)//g for u in units)
            primitive = [v for v in range(r) if gcd(v,r)==1]
            multiplicity, remainder = divmod(len(units),len(primitive))
            assert not remainder
            assert values == Counter({v:multiplicity for v in primitive})
            cases += 1
    assert {1,4} == {(-u)%5 for u in (1,4)} and {(2*u)%5 for u in (1,4)} != {1,4}
    return cases


def finite_maxima():
    # Enumerate all subsets of two available classes at each of two indices.
    choices = list(product((0,1),repeat=4))
    cases = 0
    for entries in product((F(-1),F(0),F(1,2),F(3,2)), repeat=4):
        sup = max(sum(x*y for x,y in zip(entries,s)) for s in choices)
        assert sup == sum(max(v,0) for v in entries)
        assert all(sum(x*y for x,y in zip(entries,s)) <= ceil(sup) for s in choices)
        assert ceil(sup)-1 < sup
        cases += 1
    tied = [(2,0),(0,3)]
    assert max(map(sum,tied)) == 3 < sum(map(max,zip(*tied))) == 5
    assert ceil(2*F(1,2)) == 1 < 2*ceil(F(1,2))
    assert max([1,1]) < sum([1,1])  # singleton tests do not pay for two classes
    return cases


def two_primes():
    primes = (2,3,7,11,13)
    number = lambda v: prod(p**e for p,e in zip(primes,v))
    cases = 0
    for both in product(range(3),repeat=10):
        a,b=both[:5],both[5:]
        caps = tuple(0 if p==2 else y if p==7 else x if p==11 else min(x,y)
                     for p,x,y in zip(primes,a,b))
        n,n2=number(a),number(b)
        m=number(caps)
        assert n*n2 % m == 0
        for p,e,x,y in zip(primes,caps,a,b):
            if p==2:
                assert not e
                continue
            available = [v for q,v in ((7,x),(11,y)) if p!=q]
            assert all(e<=v for v in available) and e in available
        cases += 1
    # At the two exceptions a plain gcd can lose both available bounds.
    assert gcd(11,7)==1 and number((0,0,1,1,0))==77
    return cases


def denominator():
    bernoulli = [F(1)]
    for n in range(1,181):
        bernoulli.append(-sum(comb(n+1,j)*b for j,b in enumerate(bernoulli))/(n+1))
        if n%2 == 0:
            factors = [p for p in range(2,n+2)
                       if n%(p-1)==0 and all(p%k for k in range(2,isqrt(p)+1))]
            assert prod(factors)==bernoulli[n].denominator
    assert bernoulli[180].denominator == 7225713885390
    return bernoulli[180].denominator


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("cyclic elements",primitive_blocks())
    print("finite selection problems",finite_maxima())
    print("two-prime valuation pairs",two_primes())
    print("90 even indices through 180, final denominator",denominator())
