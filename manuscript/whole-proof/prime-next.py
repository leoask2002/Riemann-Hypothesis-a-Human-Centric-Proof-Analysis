"""Exact checks for prime-next.md. No analytic or cohomological oracle."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def bands(top, step):
    low = F(1)
    while True:
        yield low, min(top, low * step)
        if low * step >= top:
            return
        low *= step


def menus():
    # Exponents in base Y, with log_Y(kappa) <= 1/12 eventually.
    total = 0
    for top in [F(1), F(5, 4), F(10, 9), F(7, 3), F(10), F(600)]:
        for original, step in [(True, F(5, 4)), (False, F(10, 9))]:
            edge = F(1)
            for lo, hi in bands(top, step):
                assert lo == edge and hi >= lo
                edge = hi
                for s in (lo, (lo + hi)/2, hi):
                    if original:
                        z = F(4, 3)*lo
                        assert z >= s + F(1, 12)
                        assert F(3, 2)*z <= 2*s <= 2*top
                    else:
                        z = lo
                        assert F(9, 10)*s <= z <= s
                        assert 4*z <= 4*s <= 4*top
                        for x in (z, s, 2*s, 4*z):
                            u = s if x <= 2*s else 2*s
                            assert F(4, 5)*u < x <= 2*u
                            assert 400*x <= 800*u
                total += 1
            assert edge == top
    return total


def counts():
    # Unequal fibre sizes, arbitrary scales, arbitrary deleted second choices.
    tests = 0
    for K in (2, 3):
        for a, b, c in product(range(K), repeat=3):
            for colors in product(range(K), repeat=4):
                rows = [(a,), (b, c), colors]
                bins = [Counter(row) for row in rows]
                labels = [counter.most_common(1)[0][0] for counter in bins]
                chosen, n = Counter(labels).most_common(1)[0]
                assert n*K >= len(rows)
                for row, label in zip(rows, labels):
                    if label == chosen:
                        assert K*row.count(chosen) >= len(row)
                tests += 1
    # A two-by-two coloring has sharp separate factor 1/2, with no common
    # scale across all rows. Different second menus do not form a product.
    assert max(Counter([0, 1]).values()) == 1
    assert set((0, 0)).isdisjoint((1, 1))
    # A positive density of individual successes alone need not
    # synchronize the full original power-2 windows.
    for n in range(2, 24):
        starts = [F(1) + F(i, n) for i in range(n)]
        assert all(sum(s <= z and 2*z <= 2*s for s in starts) == 1 for z in starts)
    return tests


def uniform():
    tests=0
    for m in range(13):
        for A in map(F,["1/50","1/2","1","4","17/3","10000"]):
            for R in map(F,["2","21/10","11/3","4","100","901/2"]):
                B=max(F(2),A*R**m)
                P=R*B
                top=max(F(1),A*P**m)
                J=P*top
                assert top<=B**(m+1)
                end=F(1)
                for j in range(m+1):
                    left=B**j
                    if left>top: break
                    z=B*left
                    right=min(top,z)
                    assert left==end
                    for s in (left,(left+right)/2,right):
                        assert 1<=s<=z and z*R<=s*P<=J
                        tests+=1
                    end=right
                assert end==top
    # m cells cannot cover [1, A P^m] by scale ratio P/R if A R^m > 1.
    assert F(3)*8**2 > (F(8)/2)**2
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print(uniform(), "uniform-exponent tests")
    print(menus(), "menu cells and", counts(), "unequal-fibre colorings passed")
