"""Exact finite controls for lattice-live.md. No numerical simulation of the host."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod
from random import Random

rng = Random(31020)


def positive(x):
    return max(x, 0)


def dot(xs, ys):
    return sum(x*y for x, y in zip(xs, ys))


def loss(d, weights, rows, q):
    """Rows list the sorted finite elementary exponents at each place."""
    H = [dot(weights, col) for col in zip(*rows)]
    L = sum(positive(q-x) for x in H)
    assert L == max(k*q-sum(H[:k]) for k in range(len(H)+1))
    return Q(L, d)


def realized(d, weights, rows, q, k):
    return positive(q-dot(weights, k)) + Q(sum(
        w*sum(positive(t-a) for a in row)
        for w, row, t in zip(weights, rows, k)), d)


def minimizer(weights, rows, q):
    cols = list(zip(*rows))
    H = [dot(weights, c) for c in cols]
    i = sum(h < q for h in H)
    if 0 < i < len(H):
        r = Q(q-H[i-1], H[i]-H[i-1])
        return [(1-r)*x+r*y for x, y in zip(cols[i-1], cols[i])]
    k = list(cols[i-1 if i else 0]) if H else [0]*len(weights)
    k[0] += Q(q-dot(weights, k), weights[0])
    return k


def profiles():
    for _ in range(1000):
        d, places = rng.randint(1, 7), rng.randint(1, 5)
        rank = rng.randint(0, d)
        rows = [sorted(rng.randint(-5, 5) for _ in range(rank)) for _ in range(places)]
        weights = [Q(rng.randint(1, 9), rng.randint(1, 9)) for _ in rows]
        q = Q(rng.randint(-20, 20), 3)
        phi = loss(d, weights, rows, q)
        k = minimizer(weights, rows, q)
        assert dot(weights, k) == q and realized(d, weights, rows, q, k) == phi
        trial = [Q(rng.randint(-25, 25), 4) for _ in rows]
        assert phi <= realized(d, weights, rows, q, trial)
        S = dot(weights, trial)
        ceil = [-(-x//1) for x in trial]
        assert phi <= positive(q-S) + realized(d, weights, rows, S, ceil)
        # Simulated ramification by different indices at each place.
        ram = [rng.randint(1, 5) for _ in rows]
        assert phi == loss(d, [w/r for w, r in zip(weights, ram)],
                           [[r*a for a in row] for r, row in zip(ram, rows)], q)
        shifts = [rng.randint(-6, 6) for _ in rows]
        assert phi == loss(d, weights, [[a+t for a in row] for t, row in zip(shifts, rows)],
                           q+dot(weights, shifts))


def val(x, p):
    assert x
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


def det(a):
    return sum((-1)**sum(i > j for i, j in combinations(perm, 2)) *
               prod(a[i][j] for i, j in enumerate(perm)) for perm in permutations(range(len(a))))


def image_tests():
    count = 0
    for entries in product(range(4), repeat=4):
        a, b, c, d = entries
        # Matrix A over Z/4, denominator 4. Compare image count with all minors.
        image = {((a*i+b*j) % 4, (c*i+d*j) % 4) for i, j in product(range(4), repeat=2)}
        B = [[4, 0, a, b], [0, 4, c, d]]
        minors = [det([[row[i], row[j]] for row in B]) for i, j in combinations(range(4), 2)]
        defect = 4 - min(val(x, 2) for x in minors if x)
        assert len(image) == 2**defect
        with_zero = [0] + [2-val(x, 2) for x in entries if x]
        if a*d-b*c:
            with_zero.append(4-val(a*d-b*c, 2))
        assert defect == max(with_zero)
        count += 1
    return count


def shared_direction():
    # Exact squared exponential sums for all possible nonzero word differences.
    # Reduce the difference counts modulo 1+Z+...+Z^(p-1).
    p = 23
    assert p*p >= 20*p
    for a, b in product(range(p), repeat=2):
        residues = [(a*j*j+b*j) % p for j in range(p)]
        counts = [0] * p
        for i, j in product(residues, repeat=2):
            counts[(i-j) % p] += 1
        expected = p*p if (a, b) == (0, 0) else (p if a else 0)
        assert all(counts[i] == counts[-1] for i in range(1, p))
        assert counts[0]-counts[-1] == expected
    # In units of log 2 the common target charge is paid once at rank p.
    assert loss(1, [2], [[-31]], 0) == 62
    assert Q(62, p) < 62


def controls():
    # Every single rank between 1 and d-1 can be essential.
    for d in range(2, 10):
        for j in range(1, d):
            a = [0]*(j-1) + [17, 17] + [34]*(d-j-1)
            b = [0]*j + [34]*(d-j)
            assert [k for k in range(d+1) if sum(a[:k]) != sum(b[:k])] == [j]
            assert loss(d, [1], [b], 17) - loss(d, [1], [a], 17) == Q(17, d)
    # Concentrating the twist at the wrong place loses everything.
    assert realized(3, [1, 1], [[0]*3, [8]*3], 8, [8, 0]) == 8
    assert loss(3, [1, 1], [[0]*3, [8]*3], 8) == 0
    # A strict rational interpolation gap at one place, rank two.
    assert loss(2, [1], [[0, 1]], Q(1, 2)) == Q(1, 4)
    assert min(realized(2, [1], [[0, 1]], Q(1, 2), [k]) for k in range(-3, 4)) == Q(1, 2)
    # Scalar compressed frame. Units of log 5, twenty identical words.
    m = 37
    sigma = Q(1, 20)
    assert 1/sigma == 20 and m-5*sigma*m > 0
    assert loss(1, [1], [[-m]], 0) == m
    assert loss(1, [1], [[0]], m) == m
    # Rank-two unitary example. Both Gaussian primes over 5 are necessary.
    assert loss(2, [1, 1], [[-m, m], [-m, m]], 0) == m


if __name__ == "__main__":
    profiles()
    shared_direction()
    controls()
    print("1000 exact profiles,", image_tests(), "image counts, 529 frame differences and negative controls passed.")
