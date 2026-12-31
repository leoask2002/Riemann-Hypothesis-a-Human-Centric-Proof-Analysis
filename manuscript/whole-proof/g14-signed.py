"""Finite arithmetic and group controls for g14-signed.md. Python 3, no dependencies."""
from collections import Counter, defaultdict
from itertools import product
from math import gcd, lcm, prod


def valuation(a, p):
    assert a > 0
    i = 0
    while a % p == 0:
        a //= p
        i += 1
    return i


def first_factor(a):
    b = 2
    while b * b <= a:
        if a % b == 0:
            return b
        b += 1
    return a


def phi(a):
    return sum(gcd(i, a) == 1 for i in range(a))


def group_control():
    # A character is a tuple of exponents on cyclic generators.  A generator
    # of its cyclic subgroup determines exactly the same kernel.  The last
    # two factors are the quadratic characters at q,d.  Include varying
    # dyadic factors and either possible sign on the cyclic base character.
    totals = Counter()
    for a, o in product(range(2, 6), range(1, 14)):
        factors = [2**a, o, 2, 2]
        n = prod(factors)
        r = o >> valuation(o, 2)
        for sign in range(1 + (o % 2 == 0)):
            masses = defaultdict(set)
            slots = Counter()
            seen = set()
            for u in product(*(range(s) for s in factors)):
                parity = (u[-1] + u[-2] + sign*u[1]) % 2
                order = lcm(*(s // gcd(s, x) for x, s in zip(u, factors)))
                if order % 2:
                    assert parity == 0 and u[0] == u[-1] == u[-2] == 0
                slots[parity, order % 2] += 1
                if u not in seen:
                    seen.update(tuple((i*x) % s for x,s in zip(u,factors))
                                for i in range(order) if gcd(i,order)==1)
                    masses[parity].add((u,order))
            assert slots == Counter({(0,1): r, (0,0): n//2-r, (1,0): n//2})
            for parity in [0, 1]:
                assert sum(phi(d) for _, d in masses[parity]) == n // 2
            totals['profiles'] += 1
            totals['characters'] += n
    return dict(totals)


def arithmetic_control():
    primes = [p for p in range(3, 514, 2) if first_factor(p) == p]
    count = marks = 0
    for u in range(1, 257):
        for p in primes:
            pairs = [h for h in range(1, u+1) if (2*h) % (p-1) == 0]
            assert len(pairs) == 2*u//(p-1)
            assert sum(h % 2 == 0 for h in pairs) == u // lcm(2, (p-1)//2)
            for b in range(4):
                # b=v_p(N).  Test the exact weight aggregate of nuBound.
                k = u if b else u//(p-1)
                direct = sum(max(b,1)+valuation(h,p) for h in range(1,u+1)
                             if b or h % (p-1) == 0)
                fact = 0
                a = k
                while a:
                    a //= p
                    fact += a
                assert direct == k*max(b,1) + fact
                count += 1
    for m, disc in product(range(1, 7), [7,11]):
        A = 30*m*disc
        r = first_factor(A*A + 1)
        # It suffices to test a small explicit collection in this control.
        if A*r > 2000000:
            continue
        s = first_factor((A*r)**2 + 1)
        assert r != s and r % 4 == s % 4 == 1
        for q,d in product([3,11,19,43], [7,23,71]):
            N = lcm(2**6, m)*q*d
            assert gcd(r*s,30*N*disc)==1
            marks += 1
    return {'nu_sums': count, 'mark_pair_tests': marks}


def negative_control():
    # O=Z_3[zeta_3], pi=zeta_3-1. On O/pi, the three characters of
    # C3 reduce to the identity. All three eigenspaces are the same line.
    assert sum(pow(1,i,3)==1 for i in range(3))==3>1
    # On Z/2 both involution signs cut out the whole module.
    assert pow(-1,1,2)==pow(-1,2,2)
    # Splitting matters. The two nontrivial characters of C3 over F_5^2
    # are invisible over F_5, although 3 is a unit.
    assert [x for x in range(1,5) if x**3 % 5 == 1]==[1]
    # Threshold/order controls. Distinct successful windows need not intersect.
    assert 16**2 < 512 and 512**2 <= 16**5
    # Per-weight bounds do not constitute the same total bound.
    assert max(1,1) == 1 < sum((1,1))
    # p=3 is never exterior. For the raw cutoff p=5 can recur.
    assert [h for h in range(1,7) if 2*h % (5-1)==0] == [2,4,6]


if __name__ == '__main__':
    print(group_control())
    print(arithmetic_control())
    negative_control()
    print('negative controls passed')
