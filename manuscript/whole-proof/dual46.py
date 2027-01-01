"""Finite arithmetic checks for dual46.md. No cohomology groups are computed."""
from itertools import combinations, product
from math import factorial, isqrt, lcm, log, log2


def vp(n, p):
    assert n > 0
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def odd_primes(n):
    return [p for p in range(3, n+1, 2)
            if all(p % i for i in range(3, isqrt(p)+1, 2))]


def layer(p, e):
    """Number of primes over p in the real layer by direct orbit length."""
    m = 2**(e+2)
    x = 1
    for period in range(1, 2**e + 1):
        x = x*p % m
        if x in (1, m-1):
            g = 2**e // period
            assert g == 2**min(e, vp(p*p-1, 2)-3)
            return period, g
    raise ValueError('no orbit')


def odd_totals(p, e, hmax, q, d):
    # E = real layer times the two independent quadratic fields.
    # Away from 2, a ramified quadratic comes from the p-power roots.
    period, g = layer(p, e)
    inertia = 2 if p in (q, d) else 1
    for r in (q, d):
        if r != p and pow(p, (r-1)//2, r) != 1:
            period = lcm(period, 2)
    places = 4 * 2**e // (inertia * period)
    assert places * inertia <= 4*g
    tame = (p-1)//inertia
    k = hmax//tame
    weight = k + vp(factorial(k), p)
    # Test the valuation independently on generators of the image.
    generator = next(a for a in range(2, p+1)
                     if len({pow(a, j, p) for j in range(1, p)}) == p-1)
    direct = sum(min(vp((p+1)**h - 1, p),
                     vp(generator**(inertia*h) - 1, p))
                 for h in range(1, hmax+1))
    assert direct == weight
    assert places * weight * (p-1)**2 <= 4 * g * hmax * p
    return (places-1) * weight


def dyadic_total(e, hmax):
    # At two the odd fields give one unramified quadratic and one split
    # algebra, so there are two places. Global and local indices agree.
    x = 1 + 2**(e+2)
    weights = [1 if h % 2 else vp(x**h - 1, 2)
               for h in range(1, hmax+1)]
    k = hmax//2
    assert sum(weights) == hmax-k + k*(e+3) + vp(factorial(k), 2)
    return sum(weights)


def test_bound():
    count = 0
    for q, d in [(3, 23), (11, 263)]:
        assert q % 8 == 3 and d % 16 == 7 and (d+1) % q == 0
        assert q in odd_primes(d) and d in odd_primes(d)
        for e, hmax in product((0, 1, 2, 4, 6, 9), (1, 5, 11, 32, 64, 131)):
            m = 1 + 4*hmax
            z = dyadic_total(e, hmax)*log(2)
            for p in odd_primes(m):
                z += odd_totals(p, e, hmax, q, d)*log(p)
                count += 1
            bound = 4*hmax * ((e+5)*log(2) + 1.5*log(m)*(1+log(m))*log2(m+1))
            assert 0 <= z <= bound
    print('72 host arithmetic cases, odd prime instances', count)


def test_characters():
    frob = [tuple(int(pow(p, (r-1)//2, r) != 1) for r in (5, 13))
            for p in (3, 11, 7)]
    assert frob == [(1, 0), (0, 1), (1, 1)]
    traces = [tuple((-1)**(a*x+b*y) for x, y in frob)
              for a, b in product((0, 1), repeat=2)]
    desired = (1, 1, -1)
    for pair in combinations(range(3), 2):
        assert sum(all(t[i] == desired[i] for i in pair) for t in traces) == 1
    assert desired not in traces
    print('three two-place tests passed separately, no common quadratic character')


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test_bound()
    test_characters()
