"""Exact numerical tests for the scalar subargument of mbarTop_squeeze.
Run with assertions on. No geometric realization of the endpoints is assumed.
"""
from fractions import Fraction
from itertools import product


def run():
    thresholds = wider = 0
    for i, j, k, l in product(range(1, 11), repeat=4):
        root, t5, t6, t = (Fraction(z, 5) for z in (i, j, k, l))
        s0 = root ** 2
        old = min(t5, t6, 1, s0)
        revised = min(t5, t6, 1, root)
        assert 0 < old <= revised
        assert (t <= revised) == (t <= t5 and t <= t6 and t <= 1 and t ** 2 <= s0)
        wider += int(old < t <= revised)
        thresholds += 1
    # B = 2^v, theta = 2^-k. Divide both endpoint bounds and the output by log 2.
    feasible = zero_degree = coincident = improved = 0
    for a, b, d, degree, v, k in product(range(-3, 4), range(-3, 4), range(1, 5),
                                      range(4), range(1, 9), range(6)):
        scale = v + 2 * k
        lo = -d * a * scale * degree
        hi = d * b * v * degree
        if lo > hi:
            continue
        # The two endpoints immediately certify the optimum on the entire interval.
        exact = max(abs(lo), abs(hi))
        uniform = d * max(0, a, b) * scale * degree
        old = d * (max(0, a) + max(0, b)) * scale * degree
        assert exact == d * max(0, a * scale, b * v) * degree
        assert exact <= uniform <= old
        assert degree or lo == hi == 0
        feasible += 1
        zero_degree += int(degree == 0)
        coincident += int(degree > 0 and lo == hi)
        improved += int(uniform < old)
    assert (feasible, zero_degree, coincident, thresholds) == (24228, 9408, 1416, 10000)
    print(thresholds, 'threshold tests,', wider, 'newly allowed')
    print(feasible, 'feasible scalar intervals,', zero_degree, 'zero degrees,',
          coincident, 'coincident endpoints with positive degree,', improved, 'smaller bounds')


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
