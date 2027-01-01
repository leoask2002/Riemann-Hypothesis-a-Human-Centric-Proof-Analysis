"""Finite checks for the torsion calculation. No class numbers are estimated here."""
from itertools import product
from math import gcd


def quotient_case(a, t, d, sign, m, swap):
    # Y = Z² + Z/t.  The shear of the first coordinate for swap=False
    # cannot be removed by a change of section (t is even). Both g² and gI² are 1.
    def g(x, y, z):
        if swap:
            return y, x, (z+x-y) % t
        return x, -y, (z+(t//2)*x+y) % t

    def div(x, y, z):
        if swap:
            return d*(x+sign*y)
        return d*(x if sign == 1 else y)

    def delta(x, y, z):
        u, v, w = g(x, y, z)
        return u-a*x, v-a*y, (w-a*z) % t

    # Original W by cosets in Y, killing every torsion translate.
    # In the swap case the two column relations give y_basis = a*x_basis,
    # (a²-1)*x_basis = 0.  In the diagonal case take coordinate residues.
    def label(x, y, z):
        if swap:
            return (x+a*y) % (a*a-1), 0
        return x % (a-1), y % (a+1)

    xs, ys = ((a*a-1, 1) if swap else (a-1, a+1))
    W = {label(x, y, z) for x, y, z in product(range(xs), range(ys), range(t))
         if div(x, y, z) % (a-sign) == 0}
    Wm = {(x, y) for x, y in W if label(m*x, m*y, 0) == (0, 0)}
    sel, restricted, seen = {}, set(), 0
    for x, y, z in product(range(m), range(m), range(t)):
        u, v, w = delta(x, y, z)
        assert g(*g(x, y, z)) == (x, y, z)
        assert div(*g(x, y, z)) == sign*div(x, y, z)
        assert label(u, v, w) == (0, 0)
        if div(x, y, z) % m:
            continue
        if (u+(a-1)*x) % m == (v+(a-1)*y) % m == 0:
            restricted.add((x, y))
        if u % m or v % m:
            continue
        # A torsion remainder is allowed even when not divisible by m.
        seen += w % gcd(t, m) != 0
        key = label(u//m, v//m, 0)
        assert div(u//m, v//m, 0) % (a-sign) == 0
        assert sel.setdefault((x, y), key) == key
        for i, j in ((1, 0), (0, -1)):
            r, s, _ = delta(x+m*i, y+m*j, z)
            assert label(r//m, s//m, 0) == key
    assert set(sel.values()) == Wm and len(sel) == len(Wm)
    if (a-1) % m == 0:
        assert set(sel) == restricted
    return seen, len(sel) != len(restricted)


def check_quotients():
    cases = remainders = failures = 0
    for args in product(range(2, 10), (2, 4), (0, 1, 2, 3, 6), (-1, 1), range(1, 10), (False, True)):
        r, f = quotient_case(*args)
        cases += 1
        remainders += r
        failures += f
    assert remainders and failures
    assert sum(4*x % 2 == 0 for x in range(2)) == 2 < 4
    print(cases, 'quotients,', remainders, 'torsion remainders,',
          failures, 'failures without the congruence')


def check_norms():
    tests = thresholds = 0
    for p in (2, 3, 5, 7):
        for c in range(2 if p == 2 else 1, 4):
            for nu in range(c, c+4):
                x, m, n = 1+p**c, p**nu, p**(nu-c)
                norm = sum(pow(x, j, m) for j in range(n)) % m
                # Powers of a primitive root, for the p-primary component.
                assert {norm*i % m for i in range(m)} == set(range(0, m, n))
                assert {i for i in range(m) if norm*i % m == 0} == {
                    (x-1)*i % m for i in range(m)}
                tests += 1
                # Base contains the c-th cyclotomic layer. Its local indices
                # can include extra factors. Only inspect possible indices.
                for extra, k in product(range(8), range(1, 7)):
                    base = (p-1)*p**(c-1)*p**extra
                    phi = (p-1)*p**(nu-1)
                    for j in range(nu-c+1):
                        if base*p**j % phi:
                            continue
                        if nu >= k+1+(c-1+extra):
                            assert j >= k
                            thresholds += 1
    print(tests, 'norm images and kernels,', thresholds, 'ramification thresholds')


def check_growth():
    # Synthetic finite abelian groups with up to three p-primary factors.
    def log_torsion(factors, k):
        return sum(min(i, k) for i in factors)

    sizes = [u for u in product(range(7), repeat=3) if tuple(sorted(u)) == u]
    trials = savings = 0
    for cl, h in product(sizes, range(1, 6)):
        dims = [sum(e >= k for e in cl) for k in range(1, h+1)]
        assert all(sum(dims[:k]) == log_torsion(cl, k) for k in range(1, h+1))
        for group in sizes:
            if any(sum(e >= k for e in group) > dims[k-1] for k in range(1, h+1)):
                continue
            for s in range(9):
                bound = sum(dims[:s])+max(s-h, 0)*dims[-1]
                assert log_torsion(group, s) <= bound <= s*dims[0]
                trials += 1
                savings += bound < s*dims[0]
    assert savings
    print(trials, 'growth bounds,', savings, 'strict improvements')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_quotients()
    check_norms()
    check_growth()
