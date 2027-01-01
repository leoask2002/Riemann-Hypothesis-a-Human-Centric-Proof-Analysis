"""Exact arithmetic controls for G14. Synthetic parameters test inequalities only.

No character, representation, tower centre or cohomological witness is asserted.
Run with Python 3.10+ and assertions enabled.
"""

from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm


def prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p) + 1))


def totient(n):
    return sum(gcd(n, i) == 1 for i in range(1, n + 1))


def part2(n):
    assert n > 0
    return n & -n


def dyadic(ell):
    return max(part2(ell - 1), part2(ell + 1))


def round_up(n):
    assert n >= 1
    return 1 << (n - 1).bit_length()


def auxiliary(n):
    p = 5
    while not prime(p) or n % p == 0:
        p += 2
    return p


def rank_four():
    """Evaluate the bound even on enlarged numerical ranges for both branches."""
    q, d = 131, 151
    assert prime(q) and q % 8 == 3 and prime(d) and d % 16 == 7
    moduli = (1, 3, 5, 8, 11, 16, 29, 64, 75, 91, 130)
    tests = 0
    for m, page in product(moduli, (2, 7, 16)):
        o = totient(m)
        limit = totient(4 * o)
        N = lcm(2 ** (page + 2), m) * q * d
        n = 2 ** (page + 2) * o
        assert n * o <= N
        for ell in filter(prime, range(3, q)):
            w = dyadic(ell)
            assert w <= ell + 1
            for f in range(1, limit + 1):
                power = part2(ell**f - 1)
                if f % 2:
                    assert power <= w
                else:
                    assert power == w * part2(f)
                assert power**2 <= 16 * o**2 * w**2
            power = part2(ell**limit - 1)
            II = round_up(max(ell * N * power**2,
                              64 * part2(N) * o * ell**3 * m**2))
            for s in (1, 3, 7, 61, 127):
                z = II if s == 1 else round_up(max(ell * m * s * power**2, 8 * ell**2))
                assert z * s <= 128 * ell * N**2 * w**2
                p = auxiliary(ell * N * s)
                L, k = ell * z * N * s, (ell - 1) * z * 2 * o
                assert p >= 5 and prime(p) and L % p and (2 * ell * N * s) % p
                assert p <= 2 * ell * N * s + 10 <= N**3
                for A, C, h in product((0, 1, 4, 12), (0, 1, 37), (2, 32, 63)):
                    b, D = 2 * A + 2, 1536 * C * 128**A
                    # Divide by log N and use log p / log N <= 3.
                    left = 6 * C * k * (L * (h + 1))**A
                    right = D * o * N**(3 * A + 2) * (ell * w)**b * (h + 1)**A
                    assert left <= right
                    c4 = 4 * A + 4 + (D * 2**(b + A)).bit_length()
                    assert right * N <= (ell * N * h)**c4  # log N <= N
                    tests += 1
    return tests


def summation():
    """Replace primes by every odd integer for the upper-bound stress test."""
    tests = 0
    for t in list(range(2, 258)) + [1023, 1024, 1025, 4097]:
        odds = range(3, 2 * t, 2)
        assert (t - 1) * (2 * t + 5) <= 3 * t**2
        for A in (0, 1, 2, 7, 20):
            b = 2 * A + 2
            assert sum(dyadic(p)**b for p in odds) <= 16 * t * (2 * t)**(b - 1)
            cost = 0
            for p in odds:
                count = (2 * (t - 1)) // (p - 1)
                assert p * count <= 3 * t
                cost += count * (p * dyadic(p))**b * t**A
            assert cost <= 48 * 2**(2 * b - 2) * t**(5 * A + 4)
            tests += 1
    return tests


def absorption():
    """Majorize log ell by ell, and log N by N, before testing absorption."""
    tests = 0
    P = (3, 5, 13, 29)
    for m, a, t, B, A, C in product((1, 8, 29), (2, 8), (2, 9, 50),
                                  (0, 1, 10**200), (0, 1, 4), (0, 3)):
        N = lcm(2**(a + 2), m) * 131 * 151
        n, M = 2**(a + 2) * totient(m), N * t
        b, D = 2 * A + 2, 1536 * C * 128**A
        c4 = 4 * A + 4 + (D * 2**(b + A)).bit_length()
        Dprime = 48 * 2**(2 * b - 2) * D
        cI, E = 7, max(c4, 3, 9)
        F = max(cI + 1, 5 * A + 5, 2 * E + 2, 9)
        U = 1 + Dprime
        cost = t * M**cI + Dprime * N**(3 * A + 4) * t**(5 * A + 4)
        for p in P:
            dp = p * m * p**3
            U += 2 * m * dp + 2
            cost += m * p * (B + 2 * dp * N * t**2)
            cost += n * t * ((p * M)**E + M**6 * p)
        assert cost <= U * M**F + m * B * sum(P)
        assert U * M**F <= M**(F + (U - 1).bit_length())
        tests += 1
    return tests


def windows():
    """Use exact log_Y coordinates. Endpoints are powers of two symbolically."""
    tests = 0
    T = 401
    for eps, K in product((Fraction(1, 53), Fraction(1, 100), Fraction(1, 1009)),
                          (Fraction(1), Fraction(3, 2), Fraction(17, 5))):
        sigma, rho = 3 * eps / 4, eps / 4
        H, delta = 2 * K * T / sigma, rho / sigma
        for count in range(9):
            for order in product((rho, Fraction(0)), repeat=count):
                a, b = order.count(rho), order.count(0)
                J = 2 * H**b * (H**a + delta * (H**a - 1) / (H - 1))
                assert J < 4 * (4 * K * T / eps)**count
                u = Fraction(1)
                entries = []
                for penalty in order:
                    lo, hi = (sigma * u - penalty) / K, 2 * T * u
                    assert 0 < lo < hi
                    v = H * u + penalty / sigma
                    assert (sigma * v - penalty) / K == hi
                    assert all(x <= (sigma * u - l) / K for l, x in entries)
                    # The chosen upper endpoint obstructs precisely [u, v).
                    assert hi / (2 * T) == u and (K * hi + penalty) / sigma == v
                    entries.append((penalty, hi))
                    u = v
                assert 2 * u <= J
                assert (2 * u == J) == (list(order) == sorted(order, reverse=True))
                # Taking Y=2^denom (or any positive integral power thereof)
                # realizes these exact log_Y weights by positive integers.
                denom = lcm(*(x.denominator for _, x in entries))
                assert all((x * denom).denominator == 1 for _, x in entries)
                assert all(x <= (sigma * u - l) / K for l, x in entries)
                tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    print("Rank-four numerical comparisons", rank_four())
    print("Exterior sums over odd integers", summation())
    print("Budget absorptions", absorption())
    print("Trial orders and exact endpoints", windows())
