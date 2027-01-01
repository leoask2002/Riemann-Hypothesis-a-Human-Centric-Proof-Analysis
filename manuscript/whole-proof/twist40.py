"""Finite checks of identities in twist40.md, independent of the Lean build."""
from itertools import product
from math import factorial, gcd, lcm, prod


def test_commutator():
    # Affine model of (b, f) with nonconstant b. Check every pair, not
    # just the coboundaries. The translation subgroup supplies obstruction.
    count = 0
    for p in (3, 5, 7, 11, 13):
        def mul(g, h):
            a, c = g
            b, d = h
            return a*b % p, (c+a*d) % p

        def inv(g):
            a, c = g
            b = pow(a, -1, p)
            return b, -b*c % p

        for a, b, c, d in product(range(1, p), range(2, p), range(p), range(p)):
            g, t = (a, c), (b, d)
            commutator = mul(mul(g, t), inv(mul(t, g)))
            assert commutator == (1, ((a-1)*d-(b-1)*c) % p)
            exists = any((a-1)*x % p == c and (b-1)*x % p == d for x in range(p))
            assert exists == (commutator == (1, 0))
            count += 1
        # Without nontrivial b, all translations commute but nonzero
        # translation is never a coboundary.
        assert mul((1, 1), (1, 2)) == mul((1, 2), (1, 1))
        assert all((1-1)*x % p != 1 for x in range(p))
    return count


def test_twist():
    # Determinant-one generators of Q8, with the scalar iI adjoining
    # determinant -1. Check all matrices as candidate intertwiners.
    count = 0
    for p, i in [(5, 2), (13, 5)]:
        assert i*i % p == p-1

        def mul(g, h):
            a, b, c, d = g
            x, y, z, w = h
            return ((a*x+b*z) % p, (a*y+b*w) % p,
                    (c*x+d*z) % p, (c*y+d*w) % p)

        def det(g):
            a, b, c, d = g
            return (a*d-b*c) % p

        def twist(g):
            return tuple(x*det(g) % p for x in g)

        base = ((i, 0, 0, p-i), (0, 1, p-1, 0))
        gens = (*base, (i, 0, 0, i))
        assert [det(g) for g in gens] == [1, 1, p-1]
        assert all(twist(twist(g)) == g and det(twist(g)) == det(g) for g in gens)
        for X in product(range(p), repeat=4):
            a, b, c, d = X
            assert all(mul(X, g) == mul(g, X) for g in base) == (a == d and b == c == 0)
            assert all(mul(X, g) == mul(twist(g), X) for g in gens) == (not any(X))
            count += 1
        # A reducible restriction permits a self-twist.
        swap, diag = (0, 1, 1, 0), (1, 0, 0, p-1)
        assert det(swap) and mul(swap, diag) == mul(twist(diag), swap)
    return count


def test_counts():
    # Products of cyclic groups model the character group. Check all
    # nontrivial involutions on the dual as possible sign evaluations.
    groups = 0
    for sizes in product(range(1, 11), repeat=2):
        B = prod(sizes)//2
        O = prod(n // (n & -n) for n in sizes)
        chars = list(product(*(range(n) for n in sizes)))
        for u in product(*((0, 1) if n % 2 == 0 else (0,) for n in sizes)):
            if not any(u):
                continue
            tally = [[0, 0, 0] for _ in range(2)]
            for x in chars:
                parity = sum(a*b for a, b in zip(x, u)) % 2
                order = lcm(*(n//gcd(n, a) for n, a in zip(sizes, x)))
                tally[parity][0 if order == 1 else 1 if order % 2 == 0 else 2] += 1
            assert tally == [[1, B-O, O-1], [0, B, 0]]
            groups += 1

    rows = 0
    for t in range(2, 129):
        n = t-1
        N = 16*(2*t+2)**2  # smaller than any Big host, suffices by monotonicity
        M = N*t
        assert M >= (4*t)**3
        for d in range(2, n+1):
            p = 2*d+1
            if any(p % r == 0 for r in range(2, d+1)):
                continue
            ex = [e for e in range(1, t) if 2*e % (p-1) == 0]
            assert len(ex) == n//d
            assert all(8*(p*N*e)**3 <= M**4 for e in ex)
            z = [e for e in ex if e % 2 == 0]
            assert len(z) == n//lcm(2, d)
            assert sum(e % (p-1) == 0 for e in z) == n//(2*d)
            for e in z:
                if e % (p-1):
                    assert p % 4 == 1
                    assert all(pow(a, e, p) == pow(a, d, p) for a in range(1, p))
            rows += 1

    # Check the factorial replacement before taking logs.
    for t, F in product(range(2, 35), [1, 3, 4, 7, 151]):
        A = (t-1)*(t+2)//2
        assert sum(k for k in range(2, t+1)) == A
        raw = prod(16*F**(k+1)*factorial(k) for k in range(2, t+1))
        upper = 16**(t-1)*F**(A+t-1)*t**A
        assert raw <= upper <= (t*F)**(6*t*t)
    return groups, rows


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print(test_commutator(), 'affine pairs,', test_twist(), 'candidate matrices')
    groups, rows = test_counts()
    print(groups, 'group and sign choices,', rows, 'prime and window pairs, 165 factorial bounds')
