"""Direct coefficient tests for the common Witt frame at p = 5 and d = 1.

All entries are ordinary integers, fixed by Witt Frobenius. These tests
use the prime field or its embedded subring, not a sample from the full
even-degree residue field. We evaluate integer lifts in characteristic zero.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def order(x):
    """The uniformizer has square 5, so integer coefficients have even order."""
    if x == 0:
        return float("inf")
    h = 0
    while x % 5 == 0:
        h += 2
        x //= 5
    return h


def all_two_by_two():
    """Take one integer lift of each invertible matrix modulo 25."""
    hits = Counter()
    for a, b, c, d in product(range(25), repeat=4):
        det = a * d - b * c
        if det % 5 == 0:
            continue
        hits[0] += 1
        minor = alpha = float("inf")
        for k in range(6):
            # U_0^5 and U_1^5, coefficient of X_0^(5-k) X_1^k minus its w^k factor.
            x = comb(5, k) * a ** (5 - k) * c**k
            y = comb(5, k) * b ** (5 - k) * d**k
            # Multiply the contraction error by the unit determinant. The
            # Z_1 pairing costs one order, whereas Y_1 adds one in the minor.
            alpha = min(alpha, order(x * d - y * c - det * (k == 0)) + k,
                        order(y * a - x * b) + k - 1)
            minor = min(minor, order(x * b - y * a) + k, order(x * d - y * c) + k + 1)
        assert minor == 1
        for threshold in (1, 2, 3):
            hits[threshold] += int(alpha >= threshold)
    assert hits == {0: 300000, 1: 300000, 2: 60000, 3: 4000}
    shares = [Fraction(hits[t], hits[0]) for t in (1, 2, 3)]
    assert shares == [1, Fraction(1, 5), Fraction(1, 75)]
    print("GL2 mod 25, total and thresholds 1, 2, 3", [hits[t] for t in range(4)])


def three_by_three_completions():
    """Complete (0,0,a) over F_5 using every possible pair of lower rows.

    The lifted top row already meets the scalar and ratio precisions for
    threshold four. These are conditional counts over residual completions.
    """
    counts = Counter()
    for a0 in (1, 2, 3, 4):
        a = pow(a0, 25, 125)
        assert a % 5 == a0 and pow(a, 5, 125) == a
        for x, y, z, t, u, v in product(range(5), repeat=6):
            det = a * (x * u - y * t)
            if det % 5 == 0:
                continue
            top, mid, low = (0, 0, a), (x, y, z), (t, u, v)
            rows = (top, mid, low)
            adj = ((y * v - z * u, a * u, -a * y),
                   (z * t - x * v, -a * t, a * x),
                   (x * u - y * t, 0, 0))
            minor = alpha = float("inf")
            for i in range(6):
                for j in range(6 - i):
                    h = i + j
                    # Strip the common w^h from the coefficient of
                    # X_0^(5-h) X_1^i X_2^j in each of the three fifth powers.
                    scale = comb(5, h) * comb(h, i)
                    powers = tuple(scale * top[k] ** (5 - h) * mid[k]**i * low[k]**j
                                   for k in range(3))
                    for b in range(3):
                        w = powers[0] * rows[b][1] - powers[1] * rows[b][0]
                        minor = min(minor, order(w) + h + (b > 0))
                        f = sum(powers[k] * adj[k][b] for k in range(3))
                        if h == 0 and b == 0:
                            f -= det
                        alpha = min(alpha, order(f) + h - (b > 0))
            assert (alpha >= 4) == (z == v == 0)
            counts[minor, alpha] += 1
    assert counts == {(6, 3): 46080, (6, 4): 1920}
    assert Fraction(counts[6, 4], sum(counts.values())) == Fraction(1, 25)
    print("GL3 residual completions by (minor order, error order)", dict(sorted(counts.items())))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    all_two_by_two()
    three_by_three_completions()
