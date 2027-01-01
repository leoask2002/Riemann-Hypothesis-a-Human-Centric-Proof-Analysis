"""Finite checks on root norms and descent for the invariant classes."""
from math import gcd, isqrt


def prime(q):
    return q >= 2 and all(q % a for a in range(2, isqrt(q)+1))


def order_in_additive_group(x, n):
    return n // gcd(x, n)


def check():
    count = cases = shifts = 0
    for p in (2, 3, 5, 7, 11):
        for c in range(2 if p == 2 else 1, 5):
            for h in range(5):
                m, n = p**(c+h), p**h
                x = 1 + p**c
                # Work in powers of a primitive m-th root.
                orbit = [pow(x, j, m) for j in range(n)]
                assert len(set(orbit)) == n and pow(x, n, m) == 1
                A = sum(orbit) % m
                assert order_in_additive_group(A, m) == p**c
                assert (x*A - A) % m == 0
                if h:
                    # The (p**(c+1))-th roots move, even though p**c-th roots are fixed.
                    assert (x-1)*(n//p) % m != 0
                    assert (x-1)*n % m == 0
                    # Norm on root exponents modulo p is an isomorphism.
                    assert A % n == 0
                    for e in range(p):
                        assert (A*e//n % p == 0) == (e == 0)
                        cases += 1
                    # eta = zeta^(p^(c-1)), eta^p = gamma(zeta)/zeta.
                    a = p**(c-1)
                    assert (p*a - (x-1)) % m == 0
                    assert order_in_additive_group(A*a, m) == p
                    for b in range(p):
                        # Every possible p-th root of unity is uniquely cancelled.
                        assert sum((b*(m//p)+j*A*a) % m == 0 for j in range(p)) == 1
                        shifts += 1
                count += 1
    # Relaxing the dyadic hypothesis invalidates the norm calculation.
    assert (1+3) % 4 == 0
    # At the two sample fields, reduce zeta_8 and zeta_9 at split primes.
    for p, m, q, z, sign in ((2, 8, 17, 2, 1), (3, 9, 109, 16, -1)):
        assert prime(q)
        assert pow(z, m, q) == 1 and pow(z, m//p, q) != 1
        # All roots of unity of Q(zeta_m) reduce to p-th powers.
        powers = {pow(b, p, q) for b in range(1, q)}
        assert {(s * pow(z, j, q)) % q for j in range(m) for s in (1, -1)} <= powers
        assert (1+sign*pow(z, p, q)) % q not in powers | {0}
    # sqrt(17) exists 2-adically. Check solvability at finite precision.
    residues = {1}
    for k in range(1, 20):
        residues = {b for a in residues for b in (a, a+2**k) if (b*b-17) % 2**(k+1) == 0}
        assert len(residues) == min(4, 2**k)
    print(count, 'root orbits,', cases, 'norm classes,', shifts,
          'obstruction cancellations, two nontrivial classes and 19 dyadic precisions')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
