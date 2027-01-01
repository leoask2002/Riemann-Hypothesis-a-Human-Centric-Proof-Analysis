"""Exact checks for arith35.md. Python 3.9+, no external packages."""
from fractions import Fraction
from math import gcd, isqrt, prod


def divisors(n):
    small = [k for k in range(1, isqrt(n)+1) if n % k == 0]
    return sorted(set(small + [n//k for k in small]))


def primes(n):
    return [p for p in divisors(n) if len(divisors(p)) == 2]


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


# Polynomials in ascending order. For p=0 divide only by monic polynomials.
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def rem(a, b, p=0):
    a = trim(a[:])
    if p:
        inv = pow(b[-1], -1, p)
    else:
        assert b[-1] == 1
        inv = 1
    while len(a) >= len(b):
        c, k = a[-1] * inv, len(a) - len(b)
        for j, x in enumerate(b):
            v = a[k+j] - x*c
            a[k+j] = v % p if p else v
        trim(a)
    return a


def mul(a, b):
    c = [0]*(len(a)+len(b))
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return trim(c)


def modpow_x(n, H, p):
    a = [1]
    for _ in range(n):
        a = rem([0]+a, H, p)
    return a


def reduced_count(H, p, m):
    """Multiplicity of roots of exact order m in H over an algebraic closure."""
    assert m % p
    counts = {}
    d = len(H)-1
    h = [x % p for x in H]
    for k in divisors(m):
        u = modpow_x(k, h, p) or [0]
        u[0] = (u[0]-1) % p
        v = [1]
        for _ in range(d):
            v = rem([x % p for x in mul(v, u)], h, p)
        a = h
        while v:
            a, v = v, rem(a, v, p)
        counts[k] = len(a)-1-sum(counts[j] for j in counts if k % j == 0)
    return counts[m]


def det(cols):
    if len(cols) == 1:
        return cols[0][0]
    return sum((-1)**i*x*det([a[:i]+a[i+1:] for a in cols[1:]])
               for i, x in enumerate(cols[0]) if x)


def full_resultant(H, r):
    """Compute Res(H,X^r-1) by multiplication on Z[X]/H."""
    d = len(H)-1
    a = [1]
    for _ in range(r):
        a = rem([0]+a, H)
    a[0] -= 1
    cols = []
    for _ in range(d):
        cols.append(a+[0]*(d-len(a)))
        a = rem([0]+a, H)
    return abs(det(cols))


def lucas(M, x, r):
    """Independent recurrence for one rational scaled trace x."""
    a, b = 2, x
    for _ in range(r):
        a, b = b, x*b-M*M*a
    return abs(M**(2*r)-a+1)


def primitive_values(H, M, xs, limit):
    D = {}
    for r in range(1, limit+1):
        v = full_resultant(H, r)
        if xs is not None:
            assert v == prod(lucas(M, x, r) for x in xs)
        base = prod(D[k] for k in divisors(r)[:-1])
        D[r], residue = divmod(v, base)
        assert not residue and D[r] > 0
    return D


def check():
    # Lee. The residue of sqrt(-2) at (3+sqrt(-2)) is -3.
    # The quotient still needs i with i^2=-1, so it has size 121.
    assert (3*3+2)**2 == 121 and all((i*i+1) % 11 for i in range(11))
    assert gcd(121, 8) == 1 and pow(2, (121-1)//8, 11) == 10
    assert gcd(121, 5) == 1 and 121 % 5 == 1
    assert gcd(121, 7) == 1 and 121 % 7 != 1
    # Ray and Shah. The orders for the trefoil at cover indices 2 and 3.
    assert [full_resultant([1, -1, 1], m) for m in [2, 3]] == [3, 4]
    # t=1, M=7. Equality at the boundary phi(4)=2 does not suffice.
    h = [49, 0, 1]
    v = primitive_values(h, 7, [0], 64)
    assert valuation(v[4], 2) == 8 and reduced_count(h, 2, 1) == 2
    assert v[64] == (7**32+1)**2 and valuation(v[64], 2) == 2
    assert valuation(primitive_values([49, -1, 1], 7, [1], 7)[7], 7) == 1
    totals = dict(orders=0, valuations=0, absences=0, large=0)
    for p, e in [(7, 1), (7, 2), (11, 1)]:
        M = p**e
        samples = []
        for xs in [[-4*M], [-4*M+1], [2*M], [0], [1], [M, M], [1, -M]]:
            H = [1]
            for x in xs:
                H = mul(H, [M*M, -x, 1])
            samples.append((H, xs))
        # t=1 +/- 2i, x= +/- 2Mi. Integral and closed under conjugation.
        samples.append(([M**4, 0, 6*M*M, 0, 1], None))
        for H, xs in samples:
            d = len(H)-1
            s = d//2
            for r, v in primitive_values(H, M, xs, 144).items():
                totals['orders'] += 1
                rprimes = primes(r)
                step = r//prod(rprimes)
                # 1+E+E^2/2+E^3/6 <= exp(E). Cross-multiply the bound.
                z = Fraction(17, 4*M)**step
                E = d*z/(1-z)
                bound = 1+E+E**2/2+E**3/6
                main = M**(d*phi(r))
                assert max(v, main) <= min(v, main)*bound
                for ell in set(rprimes+[2, 3, 5, 7, 11, p]):
                    power = ell**valuation(r, ell)
                    m = r//power
                    if m > ell**d-1:
                        assert v % ell
                        totals['absences'] += 1
                    if phi(power) > d:
                        assert valuation(v, ell) == reduced_count(H, ell, m)
                        totals['valuations'] += 1
                if r > max(2*d*(d+1)**d, p**d):
                    for ell in set(rprimes+[2, p]):
                        assert valuation(v, ell) <= d
                        v //= ell**valuation(v, ell)
                    assert v > 1
                    assert all(v % ell for ell in range(2, isqrt(r)+1)
                               if ell**d <= r)
                    totals['large'] += 1
    print(totals)


if __name__ == '__main__':
    check()
