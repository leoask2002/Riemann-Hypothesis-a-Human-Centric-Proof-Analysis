"""Exact finite controls for budget-fifteen.md. Standard Python 3.9+."""
from fractions import Fraction
from itertools import permutations, product
from math import isqrt, lcm


def prime(p):
    return p > 1 and all(p % n for n in range(2, isqrt(p) + 1))


def valuation(a, p):
    assert a
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    return n


def mark(a, j, lower=1, m=1, D=7):
    modulus = lcm(m, 2**(a+2))
    assert j in (1, 2) and modulus % D
    b = 1 + (j-1) * modulus
    while b <= lower or b % D != D-1 or not prime(b):
        b += 2 * modulus
    assert b > 5 and b % 4 == 1 and pow(-D, (b-1)//2, b) == b-1
    assert b**2 % modulus == 1
    for p in (11, 23):
        assert b != p and pow(b**2, (p-1)//2, p) == 1
    return b


def traces(ell, e):
    # Host a=2, conductor one. Gamma = C4 x C2 x C2.
    # Represent roots by exponents mod M, using inverse pairs to record
    # residual traces 1+x+x^-1 (equal iff the inverse pairs agree).
    assert prime(ell) and ell not in (2, 3, 7)
    M = lcm(4, ell-1)
    domain = []
    for x, y, z in product(range(4), range(2), range(2)):
        for u in range(ell-1):
            if (ell == 11 and u % 2 != y) or (ell == 23 and u % 2 != z):
                continue
            domain.append((x, y, z, u))
    images = {}
    for i, j, k in product(range(4), range(2), range(2)):
        if (j+k-e) % 2:
            continue
        def val(row):
            x, y, z, u = row
            h = i*x*(M//4) + (j*y+k*z)*(M//2) + u*e*(M//(ell-1))
            return min(h % M, -h % M)
        images[i, j, k] = tuple(map(val, domain))
    assert len(images) == 8
    return images


def scalar_slot(b, ell, s):
    B = b**4  # inert prime, e=2
    assert ell != b and B >= ell**(s+1)
    A = (1+B+B*B+ell**s) % ell**(s+1)
    assert 0 <= Fraction(A, B) <= 1
    # Cleared gap B(t - T), since ell does not divide B.
    gap = A - (1+B+B*B)
    assert 0 < abs(gap) <= 2*B**2
    assert valuation(gap, ell) == s
    return gap


def sorted_cost(rows):
    # Padding by zeros does not affect the result, so zip may truncate.
    return sum(map(min, zip(*(sorted(row, reverse=True) for row in rows))))


def array_tests():
    depths = (0, Fraction(1, 3), 1)
    for xs in product(depths, repeat=3):
        for ys in product(depths, repeat=3):
            possible = [sum(map(min, xs, zs)) for zs in permutations(ys)]
            assert max(possible) == sorted_cost([xs, ys])
    # Optimistic arbitrary pairing can undercharge the actual worst case.
    x, y = (9, 1), (1, 9)
    assert sum(map(min, x, y)) == 2 < sorted_cost([x, y]) == 10
    # A row may need a different mark from its neighbour.
    assert min(sum(x), sum(y)) == 10 and sum(map(min, x, y)) == 2


def avoidance():
    # Six normalized rows over F5, covering every F5 coefficient pair by
    # their kernels. Using 1,u over F25=F5[u]/(u^2-2) avoids all six.
    rows = [(1, t) for t in range(5)] + [(0, 1)]
    assert all(any((x*a+y*b) % 5 == 0 for x, y in rows)
               for a, b in product(range(5), repeat=2))
    assert all(x*x % 5 != 2 for x in range(5))
    assert all((x*x-2*y*y) % 5 for x, y in rows)  # norm of x+yu


def run():
    for a in range(2, 7):
        for m in (1, 4, 9, 20, 24):
            assert mark(a, 1, m=m) != mark(a, 2, m=m)
    for ell in (5, 11, 13, 17, 19, 23, 29):
        for e in (1, 2, 3, 4):
            # e=3,4 test only the group calculation beyond the t=3 window.
            if e == 4:
                assert 2*(e+1)+1 >= 11
            data = traces(ell, e)
            if (2*e) % (ell-1):
                assert len(set(data.values())) == 8
    collision = traces(5, 2)
    assert collision[1, 0, 0] == collision[3, 0, 0]
    print("Host CRT and inertia at 11, 23 checked. Inverse collision at ell=5, e=2.")
    for k in (2, 3, 4, 5):
        ell = 13
        minimum = isqrt(isqrt(ell**(k*k+1)))
        marks = [mark(2, j, minimum) for j in (1, 2)]
        rows = [[k*k]+[1]*(k-1), [k]*k]
        gaps = [[scalar_slot(b, ell, s) for s in row] for b, row in zip(marks, rows)]
        assert [[valuation(g, ell) for g in gs] for gs in gaps] == rows
        single = min(map(sum, rows))
        paired = sorted_cost(rows)
        assert single == k*k and paired == 2*k-1
        print(f"k={k}, marks={marks}, characterwise={8*single}, joint={single}, sorted={paired}")
    # Even a unit cleared gap at its own mark is unusable there.
    b = mark(2, 1)
    c = mark(2, 2, b)
    assert 4 % (b-1)
    self_gap = -(1+b**4+b**8)  # t=0
    other_gap = scalar_slot(c, b, 1)
    assert valuation(self_gap, b) == 0 and valuation(other_gap, b) == 1
    print(f"At ell={b}, mark {c} alone is available, with depth one.")
    array_tests()
    avoidance()
    print("Sorted fractional arrays and the small-residue-field obstruction checked.")


if __name__ == "__main__":
    run()
