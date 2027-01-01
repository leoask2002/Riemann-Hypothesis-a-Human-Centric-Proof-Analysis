"""Finite checks for prime-input.md. Standard library only. No asymptotic claims."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def leg(x, p):
    assert prime(p) and p % 2
    v = pow(x, (p - 1) // 2, p)
    return v if v <= 1 else -1


def norm2(z):
    # Integer complex arithmetic here stays below 2**53 in both coordinates.
    assert z.real.is_integer() and z.imag.is_integer()
    return int(z.real) ** 2 + int(z.imag) ** 2


def parity_moments():
    ps = (3, 5, 7, 11)
    weights = (3 + 4j, 0 - 2j, -1 + 0j, -4 + 3j)
    absw = (5, 2, 1, 5)
    assert all(norm2(a) == b * b for a, b in zip(weights, absw))
    V = sum(b*b for b in absw)
    signs = list(product((-1, 1), repeat=len(ps)))
    for k in range(1, 5):
        mass = Counter()
        for tup in product(range(len(ps)), repeat=2*k):
            mask = 0
            for i in tup:
                mask ^= 1 << i
            mass[mask] += prod(absw[i] for i in tup)
        for mask in range(1 << len(ps)):
            walsh = sum(sum(s*b for s, b in zip(row, absw))**(2*k) *
                        prod(s for j, s in enumerate(row) if mask >> j & 1)
                        for row in signs)
            assert walsh == len(signs)*mass[mask] <= len(signs)*mass[0]
        assert mass[0] <= prod(range(1, 2*k, 2)) * V**k
        coeff = Counter()
        for tup in product(range(len(ps)), repeat=k):
            coeff[prod(ps[i] for i in tup)] += prod(weights[i] for i in tup)
        # Products that permute the same multiset have the same phase.
        coeff_abs = {m: isqrt(norm2(complex(b))) for m, b in coeff.items()}
        assert all(coeff_abs[m]**2 == norm2(complex(b)) for m, b in coeff.items())
        assert sum(a*b for m, a in coeff_abs.items() for n, b in coeff_abs.items()
                   if isqrt(m*n)**2 == m*n) == mass[0]
        for r in (19, 43, 59, 67):
            assert r % 4 == 3
            assert all(leg(p, r) == leg(-r, p) for p in ps)
            polynomial = sum(b*leg(m, r) for m, b in coeff.items())
            assert polynomial == sum(a*leg(p, r) for a, p in zip(weights, ps))**k
    # Marginal cancellation does not control the mixed twist.
    rows = [(1, 1), (-1, -1)]
    assert sum(x for x, _ in rows) == sum(y for _, y in rows) == 0
    assert sum(x*y for x, y in rows) == 2


def interval_test():
    # Replace logarithms by integer weights. The interpolation is weight-free.
    terms = {3: 4, 5: -5, 7: 6, 11: -3, 13: 2}
    Y, X = F(9, 2), F(25, 2)
    knots = [Y, *(F(p) for p in terms if Y < p < X), X]
    for r in (19, 43, 59, 67):
        def S(t):
            return sum(a * leg(p, r) * min(1, t / p) for p, a in terms.items())

        for left, right in zip(knots, knots[1:]):
            slope = sum(F(a*leg(p, r), p) for p, a in terms.items() if p > left)
            assert S(right) - S(left) == slope * (right-left)
            for beta in (1, 2):  # beta / 100 is the exponent above the variance scale
                def ratio(t):
                    return S(t)**200 / t**(100+beta)
                assert all(ratio(left + (right-left)*j/20) <= max(ratio(left), ratio(right))
                           for j in range(21))
    # Omitting interior corners is unsafe, even with three prime ramps.
    def bump(t):
        return sum(a*min(F(1), F(t, p)) for p, a in ((3,3), (5,-10), (7,7)))
    assert bump(3) == bump(7) == 0 and bump(5) == -2


def stages():
    # Actual congruences with a toy cutoff w=5. Sizes do not model late scales.
    ds = {}
    for q in (59, 67, 83, 107):
        assert prime(q) and q % 8 == 3
        ds[q] = [d for d in range(7, 400000, 16)
                 if (d+1) % (15*q) == 0 and prime(d)]
        assert ds[q] and all(q < d for d in ds[q])
    count = sum(len(x) for x in ds.values())
    assert F(len(ds[59]), count) != F(1, len(ds))
    # The strict two-stage cardinality test works against every placement of failures.
    # A non-strict test can leave only bad first choices.
    for n in range(2, 8):
        for bad in range(1, n):
            first_failure = set(range(bad))
            for c in (bad, bad+1):
                choices = {q: set(range(c)) for q in range(c)}
                usable = [(q,d) for q in choices if q not in first_failure
                          for d in choices[q] if d not in set(range(bad))]
                assert bool(usable) == (c > bad)
    return {q:len(v) for q,v in ds.items()}


def exponents():
    eps = F(1, 100)
    for a in (F(1), F(3, 2), F(2)):
        for beta in (eps, 2*eps):
            for lam in (F(1, 2), F(1)):
                target = lam*(beta - eps/(5*a))
                for logB in (a, 2*a, 400*a):
                    assert lam*(beta - eps/(5*logB)) >= target > 0
                    logU = 10**10 + 1
                    k = lam*logU // logB
                    assert lam*logU - logB < k*logB <= lam*logU
                    assert k*logB <= lam*logU < (k+1)*logB
    assert eps - eps/5 == 4*eps/5
    assert 2*eps - eps/5 == 9*eps/5
    assert 1 - 4*eps/5 > F(9, 10)  # coarse population alone would fail


if __name__ == "__main__":
    parity_moments()
    interval_test()
    exponents()
    print("Moment, interpolation, conditioning and exponent checks passed.", stages())
