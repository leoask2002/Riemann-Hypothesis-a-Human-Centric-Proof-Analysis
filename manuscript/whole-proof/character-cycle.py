"""Exact tests of two local character operations. Run with Python 3.10+."""
from fractions import Fraction
from itertools import permutations, product

S3 = tuple(permutations(range(3)))
C2 = (0, 1)
G = tuple(product(C2, S3))
one = (0, (0, 1, 2))


def mul(x, y):
    return x[0] ^ y[0], tuple(x[1][i] for i in y[1])


def inv(x):
    return x[0], tuple(x[1].index(i) for i in range(3))


def class_id(x):
    # GAP's column order within each C2 coset is identity, swap, 3-cycle.
    fixed = sum(i == j for i, j in enumerate(x[1]))
    return 3 * x[0] + {3: 0, 1: 1, 0: 2}[fixed]


def row(k):
    return {x: k[class_id(x)] for x in G}


def ip(f, h):
    return Fraction(sum(f[x] * h[inv(x)] for x in G), len(G))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert all(mul(x, inv(x)) == one for x in G)
    for x in G:
        assert {mul(mul(y, x), inv(y)) for y in G} == {
            y for y in G if class_id(x) == class_id(y)}
    weights = [sum(class_id(x) == c for x in G) for c in range(6)]
    assert weights == [1, 3, 2, 1, 3, 2]

    # Trivial and nontrivial C2 characters, then S3 sign, standard and trivial.
    # The standard trace is the permutation trace less the trivial summand.
    pairs = list(product(((1, 1), (1, -1)), ((1, -1, 1), (2, 0, -1), (1, 1, 1))))
    table = [tuple(a * b for a in al for b in be) for al, be in pairs]
    assert table == [
        (1, -1, 1, 1, -1, 1), (2, 0, -1, 2, 0, -1), (1, 1, 1, 1, 1, 1),
        (1, -1, 1, -1, 1, -1), (2, 0, -1, -2, 0, 1), (1, 1, 1, -1, -1, -1),
    ]  # GAP 9b669a85, lib/ctbl.gd 3760–3765
    chars = [row(r) for r in table]
    assert all(ip(f, h) == (i == j)
               for i, f in enumerate(chars) for j, h in enumerate(chars))
    assert sum(h[one] ** 2 for h in chars) == len(G)
    for x in G:
        assert sum(h[one] * h[inv(x)] for h in chars) == len(G) * (x == one)

    # Check expansion on a basis and nested coefficients on all point masses.
    for c in range(6):
        f = {x: int(class_id(x) == c) for x in G}
        assert all(sum(ip(f, h) * h[x] for h in chars) == f[x] for x in G)
    for p in G:
        f = {x: int(x == p) for x in G}
        for (al, be), h in zip(pairs, chars):
            inner = {s: Fraction(sum(f[a, s] * al[a] for a in C2), len(C2))
                     for s in S3}
            nested = sum(inner[s] * be[class_id(inv((0, s)))] for s in S3) / len(S3)
            assert nested == ip(f, h)
    # Multiplicity must survive the list of pairs.
    L = [0, 1, 1, 4]
    chi = {x: sum(chars[i][x] for i in L) for x in G}
    assert [ip(chi, h) for h in chars] == [L.count(i) for i in range(6)]

    # Removing one row loses its class function, even with all others tested.
    for i, f in enumerate(chars):
        assert f[one] > 0 and all(ip(f, h) == 0 for j, h in enumerate(chars) if i != j)

    # Two conjugate transpositions cancel in every character coefficient.
    u, v = (0, (1, 0, 2)), (0, (0, 2, 1))
    f = {x: int(x == u) - int(x == v) for x in G}
    assert class_id(u) == class_id(v) and f[u] != f[v]
    assert all(ip(f, h) == 0 for h in chars)
    # The unnormalised matrix sum on the S3 standard plane still acts nontrivially.
    w = (1, -1, 0)
    Tw = tuple(sum(f[x] * w[x[1][i]] for x in G) for i in range(3))
    assert Tw == (-2, 1, 1)
    print("12 elements, 6 GAP rows, 36 inner products, 6 class indicators, 72 nested tests")
    print("Multiplicity and 6 omitted-row controls passed")
    print("Nonclass control: all 6 coefficients zero, operator sends", w, "to", Tw)


if __name__ == "__main__":
    main()
