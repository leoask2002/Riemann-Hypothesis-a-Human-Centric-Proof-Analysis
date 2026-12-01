"""Exact arithmetic checks for the two worked comparisons in Chapters 3 and 3A."""

from fractions import Fraction


def check_scalar_budget():
    # Every power of x below is integral for x = 2^128 and epsilon = 1/8.
    x = 2**128
    eps = Fraction(1, 8)

    def xpow(exponent):
        exponent_of_two = 128 * Fraction(exponent)
        assert exponent_of_two.denominator == 1
        return Fraction(2) ** int(exponent_of_two)

    half = Fraction(1, 2)
    n = 2**80
    u = n // 8
    v = n // int(xpow(eps))
    m = 2**64
    b = 3
    k = x * m
    a = 2 * x * b
    q = u * m * b
    density = Fraction(v, n)

    assert 0 < u <= n and 0 < v <= n and 0 < b
    assert Fraction(n, u) <= 2 * xpow(eps / 8)
    assert xpow(-eps) <= density
    assert xpow(half - eps) <= m <= xpow(half + eps / 2)
    assert x * m <= k <= n**2 * xpow(half - eps)
    assert 0 <= a <= 2 * x * b and xpow(3 * eps / 8) >= 26

    bracket = u * a * (1 + Fraction(m**2, k)) + m * (
        2 * n * m * b * xpow(eps)
        + v * k * b * xpow(eps) / (n * n * xpow(-eps))
    )
    terms = (
        Fraction(a, m * b),
        Fraction(a * m, b * k),
        2 * Fraction(n, u) * m * xpow(eps),
        Fraction(v, u) * Fraction(k, n**2) * xpow(2 * eps),
    )
    bounds = (
        2 * xpow(half + eps),
        2,
        4 * xpow(half + 13 * eps / 8),
        2 * xpow(half + 9 * eps / 8),
    )
    assert sum(terms) == bracket / q
    assert all(term <= bound for term, bound in zip(terms, bounds))

    loss = 5
    error = xpow(loss * eps) * bracket
    # Largest permitted G in the averaged scalar inequality.
    g = 4 * xpow(half + eps) + 2 * (error / q + Fraction(2, x)) / density
    assert g <= xpow(half + (loss + 3) * eps)
    level_order = 2
    assert 1 + 4 * level_order <= xpow(eps)
    assert g + 4 * level_order * xpow(half + eps) <= xpow(half + 9 * eps)
    assert loss + Fraction(13, 8) + 1 + Fraction(3, 8) + 1 == 9
    assert half + Fraction(9, 200) == Fraction(109, 200)


def check_toy_examples():
    # Characters k |-> i^(a*k) evaluated at k=0,2 have exact real values.
    averages = [Fraction(1 + (-1) ** a, 2) for a in range(4)]
    assert averages == [1, 0, 1, 0]
    x = 10**6
    lengths = (100, 1_000, 10_000)
    assert [max(Fraction(x, m), m) for m in lengths] == [10_000, 1_000, 10_000]


if __name__ == "__main__":
    check_scalar_budget()
    check_toy_examples()
    print("Passed: bracket identity, four term bounds, density, absorption and toy examples.")
