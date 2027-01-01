"""Arithmetic and finite cocycle controls for mark-inputs.md, stdlib only."""
from math import gcd, isqrt, lcm


def divisor(n):
    return next((t for t in range(2, isqrt(n)+1) if n % t == 0), n)


def prime_in_class(k, a, avoid, lower=2):
    n = lower + (a-lower) % k
    while gcd(n, avoid) > 1 or n < 2 or divisor(n) != n:
        n += k
    return n


def mark(m, r):
    pK = prime_in_class(4, 3, m, 7)
    return pK, prime_in_class(r, 1, 2*m*pK)


def primes():
    assert mark(1, 1) == (7, 3)
    assert mark(3, 1)[1] == 5
    checks = 0
    for m in range(1, 101):
        a = 6*m
        b = divisor(a*a+a+1)
        assert gcd(b, a) == 1 and b % 3 == 1
        assert pow(a, 3, b) == 1 and a % b != 1
        for r in (3, 5, 7, 9, 15, 21, 27):
            # Test the divisibility hypotheses alone, not existence of
            # a primitive character of every proposed order and modulus.
            f = m*b if r == 3 else m
            k, p = mark(f, r)
            assert p >= 7 and (p-1) % (2*r) == 0
            floor = max(k, p, f, 20)+1
            q = prime_in_class(8, 3, f, floor)
            d = prime_in_class(16, 7, f, floor)
            N = lcm(16, f)*q*d
            assert gcd(p, 30*N*k) == 1
            checks += 1
    return checks


def images():
    for i in range(10):
        o = 2**i
        # Angles in units of 1/(3o).
        residues = {(3*x+o*y) % (3*o) for x in range(o) for y in range(3)}
        assert len(residues) == 3*o
    # Two cubic components can cancel.
    assert (1+2) % 3 == 0


def cocycles():
    # A cocycle inflated from C3 for the trivial inertia action is
    # determined by the image of a generator. A local coboundary is zero.
    for ell in (2, 3, 5, 7, 11):
        for e in range(1, 5):
            n = ell**e
            z = [x for x in range(n) if (3*x) % n == 0]
            assert len(z) == (3 if ell == 3 else 1)
            for inertia_gen in (1, 2):
                assert [x for x in z if inertia_gen*x % n == 0] == [0]
            if ell == 3:
                assert n//3 in z and n//3 != 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    images()
    cocycles()
    print(primes(), 'prime configurations, 10 character products, 20 cyclic modules passed')
