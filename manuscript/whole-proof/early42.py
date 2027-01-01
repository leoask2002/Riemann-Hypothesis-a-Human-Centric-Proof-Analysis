"""Finite checks of the precision lemma in early42.md. Run python -B early42.py."""
from fractions import Fraction
from itertools import product


def val(x, prime):
    assert x != 0
    v = 0
    while x % prime == 0:
        v += 1
        x //= prime
    return v


def gain(p, m, k):
    return m + val(k, p) + int(p == 2 and m == 1 and k % 2 == 0)


def threshold(p, n, k, r):
    if r == 0:
        return n
    debt = val(r.denominator, p)
    if gain(p, n, k) >= debt:
        return n
    return debt - val(k, p)


def check():
    pairs = minima = cases = sharp = 0
    for p, m, k in product((2, 3, 5, 7), range(1, 6), range(1, 27)):
        observed = []
        for b in range(1, 20):
            if b % p == 0:
                continue
            for offset in range(1, 10):
                a = b + offset * p**m
                observed.append(val(a**k - b**k, p))
                pairs += 1
        assert min(observed) == gain(p, m, k)
        minima += 1
    for p, n, k, power in product((2, 3, 5, 7), range(1, 6), range(1, 27), [None, *range(-10, 5)]):
        r = Fraction(0) if power is None else Fraction(p) ** power / 11
        m = threshold(p, n, k, r)
        assert n <= m <= n + abs(power or 0)
        for b in (1, 1+p, 1+2*p):
            for a in (b, b+p**m, b+p**(m+1)):
                assert ((a**k - b**k)*r).denominator % p != 0
        if m > n:
            assert (((1+p**(m-1))**k - 1)*r).denominator % p == 0
            sharp += 1
        cases += 1
    return pairs, minima, cases, sharp


if __name__ == "__main__":
    print("power differences, minima, precision cases, failures one level lower", check())
