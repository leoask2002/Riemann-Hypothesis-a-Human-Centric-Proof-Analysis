"""Exact checks for the common-field interval lemma and the two curve examples.

Run with Python 3. Add --examples-only to skip the historical register.
"""

from collections import Counter
from fractions import Fraction
from math import ceil
from pathlib import Path
import runpy
import sys


def interval_checks():
    cases = 0
    equal_ends = 0
    for epsilon in (Fraction(1, 1000), Fraction(1, 100), Fraction(1, 53)):
        nu = 2 + 8 * epsilon
        # Exact log_2(c); fractional values allow noninteger log_2(c).
        for scale in (Fraction(0), Fraction(1, 2), Fraction(3), Fraction(12)):
            for m in (10, 11, 45, 400):
                u_end = Fraction(3 * m, 2) + scale / 2
                cells = list(range(m + 1, ceil(u_end) + 1))
                assert len(cells) == ceil(Fraction(m, 2) + scale / 2)
                equal_ends += u_end.denominator == 1
                knots = {Fraction(m), u_end}
                for cell in cells:
                    left = max(Fraction(m), Fraction(cell-1))
                    right = min(u_end, Fraction(cell))
                    knots.update((left, right, (left+right)/2))
                for u in knots:
                    e = max(m + 1, ceil(u))
                    assert e in cells
                    log_a = (scale + e - 1) / nu
                    log_b = (scale + e) / nu
                    log_x = (scale + u) / nu
                    assert log_x/2 <= log_a <= log_x <= log_b <= 2*log_a
                    assert nu*log_x <= scale + e <= 1 + nu*log_x
                    assert 400*log_x <= 400*log_b
                    assert epsilon*log_a <= epsilon*log_x
                    assert (401*log_a >= 400*log_b) == (log_a >= 400/nu)
                    cases += 1
    # Disjoint pairs can cover every cell separately.
    witnesses = [{e % 2} for e in range(11, 16)]
    assert all(witnesses) and not set.intersection(*witnesses)
    print(f"{cases} exact log-scale checks, {equal_ends} blocks ending at a tie.")


def sparse_failures():
    bad = [2]
    while bad[-1] <= 200000:
        bad.append(ceil(Fraction(3*bad[-1], 2)))
    # For every integer start in range, the next bad layer belongs to its block.
    index = 0
    for m in range(2, 100001):
        while bad[index] <= m:
            index += 1
        assert m < bad[index] <= (3*m+1)//2
    print(f"Only {sum(e <= 100000 for e in bad)} marked layers through 100000; all tested blocks hit.")


def curve_checks():
    p = 13
    def f(x):
        return (x-1)*(x-2)*(x-3) % p
    def g(x):
        return (x-4)*(x-5)*(x-6) % p
    roots = Counter(v*v % p for v in range(p))
    affine = [(x, y) for x in range(p) for y in range(p) if y*y % p == f(x)]
    order = 1+len(affine)
    assert order == 8 and roots[f(0)] == 0
    counts = []
    for twist in (1, 2):
        # For t=-x/y, t^6*g(x) has residue 1 at the origin at infinity.
        counts.append(roots[twist] + sum(roots[twist*g(x) % p] for x, _ in affine))
    assert counts == [6, 10] and sum(counts) == 2*order
    assert all(f(x) != 0 for x in (4, 5, 6))
    origin = None
    group = [origin, *affine]

    def add(left, right):
        if left is origin:
            return right
        if right is origin:
            return left
        x, y = left
        X, Y = right
        if x == X and (y+Y) % p == 0:
            return origin
        if left == right:
            slope = (3*x*x-12*x+11)*pow(2*y, -1, p) % p
        else:
            slope = (Y-y)*pow(X-x, -1, p) % p
        new_x = (slope*slope+6-x-X) % p
        return new_x, (slope*(x-new_x)-y) % p

    torsion = [P for P in group if add(P, P) is origin]
    evaluation_sum = origin
    for point in torsion:
        evaluation_sum = add(evaluation_sum, point)
    assert len(torsion) == 4 and evaluation_sum is origin
    usable = [P for P in group if P is not origin and add(P, P) != evaluation_sum]
    assert order > 1+len(torsion) and len(usable) == 4
    print(f"Curve order {order}; two cover counts {counts}; {len(usable)} usable divisor classes.")

if __name__ == "__main__":
    interval_checks()
    sparse_failures()
    curve_checks()
