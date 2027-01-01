"""Exact scalar check of the cancellation after the two limits in testPoly_eq_slX."""
from fractions import Fraction as F
from itertools import product


def verify():
    # delta, d, N are a positive scale, mass and dimension plus one.
    positive = [F(1, 2), F(1), F(3)]
    signed = [F(-2), F(0), F(1, 2), F(1), F(3)]
    errors = [F(-1, 3), F(0), F(1, 3)]
    total = exact = aligned = cancelled = 0
    for delta, d, n, L, a, g, r, s in product(
            positive, positive, [1, 2, 4], signed, signed, positive, errors, errors):
        P = (a * L + r) / delta
        V = (g * d + s) / delta
        if V <= 0:
            continue
        slope = L / (n * d)
        discrepancy = P - n * V * slope
        correction = (a - g) * L + r - L * s / d
        assert delta * discrepancy == correction
        assert abs(delta * discrepancy) <= abs(a - g) * abs(L) + abs(r) + abs(L) * abs(s) / d
        total += 1
        if r == s == 0:
            exact += 1
            assert (discrepancy == 0) == (a == g or L == 0)
            if a == g:
                assert P == n * V * slope
                aligned += 1
        elif a == g and discrepancy == 0:
            cancelled += 1
    # A single nonzero limit and different factors with the same positive scale and mass.
    delta = d = L = V = F(1)
    P, n = F(2), 2
    assert delta * P == 2 * L and delta * V == d
    assert P != n * V * (L / (n * d))
    print("Scalar cases, exact, exact and aligned, aligned with cancelling errors",
          total, exact, aligned, cancelled)


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    verify()
