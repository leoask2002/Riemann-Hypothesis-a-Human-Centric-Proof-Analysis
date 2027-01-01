"""Finite arithmetic checks for volume24.md. No geometric existence is simulated."""
from fractions import Fraction as F
from math import floor, log, sqrt
from random import Random

rng = Random(240018)
draw = rng.randint
pick = rng.choice


def le(a, b):
    # Floating-point comparisons are used only for log terms and component sums.
    assert a <= b + 1e-11 * max(1, abs(a), abs(b)), (a, b)


def test_generators():
    for n in range(1, 41):
        for _ in range(20):
            coeff = [F(draw(-200, 200), pick([2, 3, 4, 5, 8])) for _ in range(n)]
            shift = [floor(x + F(1, 2)) for x in coeff]
            rest = [x - y for x, y in zip(coeff, shift)]
            assert all(a + b == c for a, b, c in zip(rest, shift, coeff))
            assert sum(map(abs, rest)) <= F(n, 2)


def test_short():
    for _ in range(1500):
        f, r, L, m = draw(8, 90), draw(100, 900), draw(2, 100), draw(2, 200)
        X, d = f * r * L, f * r * (r - 1) // 2
        P = X**12 * draw(1, 8)
        T = P**2 * d**2 * draw(m, m**2)
        # b upper-scale freedom here exercises TP ≤ sqrt(b) independently of L.
        root = T * P * draw(1, 3)
        b = root**2
        rho = F(draw(0, 6) * r**2, d * P)
        z = 7 * (F(d**2, T) + d * rho)
        G = 6 * d + 10 + T * (z + 2 * rho)
        assert G * P <= 77 * r**2 * T
        # Bound (2), normalized by Cg. Saturate T||u||_1 ≤ 8frb.
        u = F(8 * f * r * b, T)
        assert G * (X**3 * u + X**5) * X**5 <= 693 * f * b
        # (3) only needs the other bound on T||u||_1.
        u = F(834 * f * m * b, T)
        C = F(draw(1, 100), 11)
        theta = (200000 * X**2 + C * (u + (f * r)**8)) / 2 + 10 * P
        assert T * theta <= 100010 * root + C / 2 * (834 * f * m * b + root)


def test_hs():
    for _ in range(2500):
        d = draw(1, 1500)
        T = pick([14 * d * d, draw(14, 1000) * d * d])
        z = pick([7 * d**2 / T, 0.5])
        P = draw(100, 1500)
        root = T * P * draw(1, 12)
        b = root**2
        assert log(b) <= P
        K = pick([b, b / z])
        U = K / T
        W = 27 * (U + P) + 65 * P
        J = 4 * (d * (U + P) + T * P) + 2 * U * d
        # Saturate both frame log bounds and the two endpoint bounds.
        G = (d + 1) * (P + 1) / 2 + 1
        terms = (J, 26 * d**2 * (W + log(T)), (T + d + 1) * P,
                 (T + d**2) * (G + 2), 2 * z * (T * (log(2) + W + P / 2) + 2 * K))
        for term, cap in zip(terms, (9, 300, 2, 10, 200)):
            le(term, cap * b)
        A = 26 * (26 * d**2 + 2 * z * T)
        le(A, 75 * T)
        le(A * log(A), b)
        le(A * log(A) + sum(terms), 522 * b)


def test_weighted():
    for _ in range(3000):
        # Use small dimension to include large relative defects.
        d = draw(1, 25)
        T = draw(14, 300) * d * d
        rho = pick([0, (1 / 14 - d * d / T) / d])
        z = 7 * (d**2 / T + d * rho)
        cs, cc, X0, R = (pick([0, 3, 100, 100000]) for _ in range(4))
        A = 26 * (26 * d**2 + 2 * z * T)
        n = draw(1, 15)
        sl = [draw(-1000000, 1000000) for _ in range(n - 1)]
        sl.append(-X0 * n - sum(sl))
        # Place larger degrees on smaller slopes.
        weights = [1 / (1 - rho) if s + cs <= 0 else 1 for s in sl]
        heights = [max(-cs, (1 - rho) * max(0, s + cs) - cs - cc) for s in sl]
        mean = sum(w * h for w, h in zip(weights, heights)) / sum(weights)
        le((1 - rho)**2 * max(0, cs - X0) - cs - cc, mean)
        le(-X0 - cc - (2 * rho - rho**2) * cs, mean)
        # Normalize rank and degree by the common binomial coefficient.
        ranks = [pick([w, w / (1 - z)]) for w in weights]
        deg = sum(w * (T * h - 3 * (d + 1) * abs(h) - A * log(2 + abs(h)) - R)
                  for w, h in zip(weights, heights))
        G = 6 * d + 10 + T * (z + 2 * rho)
        le(-2 * (T * (X0 + cc) + G * cs + A * log(A) + R), 2 * deg / sum(ranks))


def test_descent():
    signs = set()
    for _ in range(5000):
        b = draw(1, 1000)
        K = b * pick([1, 2, 100, 1000000])
        M = pick([-K, K, 0])
        cost = pick([0, b, 10 * K])
        t = -M - cost - 2 * b
        signs.add((t + 2 * K > 0) - (t + 2 * K < 0))
        q = pick([F(1), F(K, K + b)])
        assert -M - cost - 7 * b <= q * t - 2 * K * (1 - q) - 2 * b
        # Group denominator and maximal slope both saturate Q. Bad share
        # reaches 3 Delta, including the endpoint Delta = 1/12.
        delta = pick([F(0), F(1, 12), F(1, 10000)])
        bad = 3 * delta
        Q = draw(1, 1000000)
        mu = pick([-Q, Q, 0, 2 * Q])
        good = (mu - 2 * Q * bad) / (1 - bad)
        assert mu - 12 * delta * Q <= good
    assert signs == {-1, 0, 1}


if __name__ == "__main__":
    for test in (test_generators, test_short, test_hs, test_weighted, test_descent):
        test()
        print(test.__name__, "passed")
