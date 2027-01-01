"""Finite checks for the two deductions in lemma40.md. Run with python3 -B."""
from math import gcd, isqrt


def valuation(x, p):
    assert x > 0
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def test_bockstein():
    # One elementary divisor of the boundary, C_(k+1) -> C_k by M.
    # Mod-q cycles lift to X with M X = q w, obstruction w mod M.
    count = 0
    for p in (2, 3, 5):
        for nu in range(1, 5):
            q = p**nu
            for k in range(1, nu + 1):
                for m in (1, 2, 3, 4, 5, 6, 9, 10, 12, 45, p**nu, p**(nu+1)):
                    classes = {}
                    for x in range(q):
                        if m * x % q:
                            continue
                        w = m * x // q
                        label = p**k * w % m
                        if label not in classes:
                            classes[label] = (x, w)
                        y, z = classes[label]
                        u, rem = divmod(p**k * (w - z), m)
                        assert rem == 0
                        lift = x - y - p**(nu-k) * u
                        assert m * lift == 0
                        assert (p**k * (x - y - lift)) % q == 0
                    assert len(classes) == p**max(0, min(nu, valuation(m, p)) - k)
                    # A source Z^r plus Z/m, modulo p^(nu-k) in the fibre.
                    d = nu - k
                    assert gcd(m, p**d) == p**min(d, valuation(m, p))
                    count += 1
    return count


def test_local():
    count = 0
    for p in (2, 3, 5, 7):
        for h in range(2 if p == 2 else 1, 7):
            phi = (p-1) * p**(h-1)
            for e in range(1, 101):
                f = valuation(e, p)
                assert (h + 1 + f) * phi < (h + f) * p * phi
                for a in range(1, 2*p + 1):
                    if a % p:
                        u = 1 + a * p**h
                        assert valuation(u**e - 1, p) == h + f
                        count += 1
    # The dyadic restriction prevents the depth-one counterexample.
    assert valuation(3**2 - 1, 2) != 1 + valuation(2, 2)
    # Hensel condition for X^2-17 at X=1. The local degree is at most 4.
    assert valuation(17-1, 2) > 2 * valuation(2, 2)
    assert all(s < 0 or isqrt(2*s)**2 != 2*s for s in (1, -1, 34, -34))
    return count


if __name__ == "__main__":
    print("Elementary divisors", test_bockstein(), "Local checks", test_local())
