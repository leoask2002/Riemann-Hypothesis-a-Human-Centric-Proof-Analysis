"""Exact arithmetic checks for g31-back.md. Standard library only.

These test scalar identities and finite local models, not full admissible
families or the analytic frame theorem. No logarithms are approximated.
"""

from fractions import Fraction as F
from itertools import product
from random import Random


def mean(values, ranks):
    return sum(x * d for x, d in zip(values, ranks)) / F(sum(ranks))


def cut(z, p, gaps, d):
    u = mean([g + max(z - y, 0) for y, g in zip(p, gaps)], d)
    s = mean([min(y, z) - g for y, g in zip(p, gaps)], d)
    assert s + u == z
    return s, u


def profiles():
    """Check the optimal choice at fixed s+u against arbitrary larger heights."""
    count = 0
    for p in product((-3, 0, 5), repeat=3):
        for gaps in product((0, 2), repeat=3):
            for d in ((1, 1, 1), (1, 2, 9), (31, 5, 1)):
                for raises in product((0, 1, 5), repeat=3):
                    top = [y - a for y, a in zip(p, raises)]
                    s = mean([x - g for x, g in zip(top, gaps)], d)
                    for z in (max(top), max(top) + F(1, 3)):
                        best, u = cut(z, p, gaps, d)
                        assert best >= s and 0 <= u <= z - s
                        count += 1
    # Two words. Ignoring ranks or retaining the original maximum changes the cost.
    assert cut(10, (0, 10), (0, 0), (99, 1)) == (F(1, 10), F(99, 10))
    assert cut(0, (0, 10), (0, 0), (99, 1)) == (0, 0)
    assert cut(10, (0, 10), (0, 0), (1, 1)) == (5, 5)
    return count


def lattice_checks():
    """Use log weights in units of one formal logarithm."""
    rng = Random(31017)
    for _ in range(500):
        ranks = [rng.randint(1, 7) for _ in range(4)]
        tau, ram, weights = (1, 0, 3), (2, 3, 1), (2, 5, 7)
        total = 0
        costs = []
        us = []
        rhs = []
        lam = rng.randint(-15, 15)
        for d in ranks:
            sg = [F(rng.randint(-40, 40), 7) for _ in ram]
            gain = sum(w * e * (v - t) for w, e, v, t in zip(weights, ram, sg, tau))
            shift = frac = cost = low = 0
            for w, e, v, t in zip(weights, ram, sg, tau):
                floor = (e * v) // 1
                orders = [e * t + rng.randint(0, 6) for _ in range(d)]
                shift += w * (floor - F(sum(orders), d))
                frac += w * (e * v - floor)
                extra = w * (sum(orders) - d * e * t)
                total += extra
                cost += F(extra, d)
                low += w * (min(orders) - e * t)
            assert shift == gain - frac - cost and 0 <= low <= cost
            costs.append(cost)
            mu = rng.randint(-20, 20)
            mx = mu + rng.randint(0, 10)
            n = mu + shift
            nmax = (n + mx + gain - frac - low) / 2
            assert nmax >= n
            residual = rng.randint(-10, 10)
            margin = rng.randint(0, 5)
            y = nmax - gain - residual + margin
            u = nmax - n + max(lam - y, 0)
            cap = cost - mu + max(mx - low, lam + frac + residual - margin)
            assert u <= cap
            us.append(u)
            rhs.append(cap - cost)
        assert mean(costs, ranks) == F(total, sum(ranks))
        assert mean(us, ranks) <= F(total, sum(ranks)) + mean(rhs, ranks)
    # Equal determinant orders, different inclusion at k = 1.
    assert sum((0, 2)) == sum((1, 1)) and min((0, 2)) < 1 <= min((1, 1))
    return 500


def quotient_checks():
    rng = Random(311)
    for _ in range(500):
        # d0 bounds -mu_M, w bounds muMax_M plus its quotient allowance.
        d0, w, r = 7, 8, 9
        lam = w - r
        ranks = [1, 5, 8, 13]
        losses = []
        widths = []
        for _ in ranks:
            m = rng.randint(-d0, w)
            mx = rng.randint(m, w)
            loss = rng.randint(0, 10)
            residual = rng.randint(-100, r)
            margin = rng.randint(0, 30)
            n = rng.randint(m - loss, mx)
            nmax = rng.randint(n, mx)
            y = nmax - residual + margin
            u = nmax - n + max(lam - y, 0)
            assert u <= loss - m + max(mx, lam + residual - margin)
            assert u <= loss + d0 + w
            losses.append(loss)
            widths.append(u)
        assert mean(widths, ranks) - lam <= mean(losses, ranks) + d0 + r
        # Joint signed comparison with a deliberately unconstrained margin.
        e, mu_c, h, fo, main, cd, at, e_star, al = [rng.randint(-20, 20) for _ in range(9)]
        z = e - e_star + al - at
        margin = main + al - e_star + cd + fo - mu_c - h - at
        assert z - margin == e + mu_c + h - fo - main - cd
        v = nmax - n + max(lam - (nmax - z + margin), 0)
        assert v <= loss + d0 + w + max(z - margin - r, 0)
    return 500


def translate_checks():
    # Profiles of the form sum_{s in T2} f(s+a). Only finite averaging is tested.
    count = 0
    for n in range(1, 9):
        f = [((j + 1) ** 3 % 17) - 5 for j in range(n)]
        for mask in range(1, 2 ** n):
            subset = [i for i in range(n) if mask >> i & 1]
            vals = [sum(f[(s + a) % n] for s in subset) for a in range(n)]
            assert sum(vals) == len(subset) * sum(f)
            assert max(vals) * n >= len(subset) * sum(f)
            count += 1
    # Proper subgroup {0,2} of Z/4. Ambient and subgroup means differ.
    vals = (0, -5, 4, -5)
    assert vals[0] < F(vals[0] + vals[2], 2)
    assert F(sum(vals), 4) < 0 < F(vals[0] + vals[2], 2)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    print("Frame comparisons", profiles())
    print("Local index profiles", lattice_checks())
    print("Quotient profiles", quotient_checks())
    print("Subgroup sums", translate_checks())
