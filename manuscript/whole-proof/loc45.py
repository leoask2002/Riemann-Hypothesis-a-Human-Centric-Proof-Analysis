#!/usr/bin/env python3
"""Exact local tests only. Two starts 0, 2 in degree four, p = 5, m = 2.

Witt matrices here have integer entries in the inverse frame, so Frobenius
fixes them. No global hypotheses or arbitrary extension lifts are tested.
"""
from collections import Counter
from itertools import product
from math import comb

P = 5
E = P**2 - 1
TOTAL = 2 * E


def lines(q, m):
    # Only labels are needed to enumerate first-nonzero-normalized vectors.
    for pivot in range(m + 1):
        for tail in product(range(q), repeat=m - pivot):
            yield (0,) * pivot + (1,) + tail


def line_counts(q, m):
    counts = Counter((bool(z[0]), sum(bool(x) for x in z[1:])) for z in lines(q, m))
    for i in range(m + 1):
        assert counts[True, i] == comb(m, i) * (q - 1)**i
    for k in range(1, m + 1):
        assert counts[False, k] == comb(m, k) * (q - 1)**(k - 1)
    assert sum(counts.values()) == (q**(m + 1) - 1) // (q - 1)
    return sum(counts.values())


def frame(z, lift):
    # Complete the normalized first row to an invertible inverse frame.
    pivot = z.index(1)
    top = tuple(a + P * lift * (j + 1) for j, a in enumerate(z))
    rows = [tuple(int(k == j) for k in range(3)) for j in range(3) if j != pivot]
    return (top, *rows)


def power_block(col):
    # U = a X0 + w b X1 + w c X2. Each monomial has exactly w^(i+j)
    # outside its stored integer coefficient, even after subtraction.
    a, b, c = col
    terms = {}
    for i in range(E + 1):
        for j in range(E - i + 1):
            h = E - i - j
            coeff = comb(E, i) * comb(E - i, j) * a**h * b**i * c**j
            if coeff:
                terms[h, i, j] = coeff
    return terms


def carrier(col):
    block = power_block(col)
    return {x + y: a * b for x, a in block.items() for y, b in block.items()}


def initial(poly):
    # Divide by the exact common w-power, then reduce modulo w.
    order = None
    lead = {}
    for mon, a in poly.items():
        if not a:
            continue
        v = mon[1] + mon[2] + mon[4] + mon[5]
        while a % P == 0:
            v += 2
            a //= P
        if order is None or v < order:
            order, lead = v, {}
        if v == order:
            lead[mon] = a % P
    assert lead
    return order, lead


def multiply(left, right):
    out = Counter()
    for x, a in left.items():
        for y, b in right.items():
            out[tuple(i + j for i, j in zip(x, y))] += a * b
    return {x: a % P for x, a in out.items() if a % P}


def check(matrix, types, orders):
    (a, b, c), (d, e, f), (g, h, i) = matrix
    assert (a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)) % P
    z = tuple(bool(x % P) for x in matrix[0])
    columns = list(zip(*matrix))
    anchor = carrier(columns[0])
    factors = []
    for j in (1, 2):
        diff = Counter(anchor)
        diff.subtract(carrier(columns[j]))
        v, lead = initial(diff)
        types[z[0], z[j]] += 1
        expected = (1 if z[0] else TOTAL) if z[0] == z[j] else 0
        assert v == expected
        factors.append((v, lead))

    # Exact order of the full product follows by multiplying its normalized
    # factors modulo w. This checks cancellation at the predicted degree.
    for start in (0, 1):
        linear = {tuple(int(k == 3*start + j) for k in range(6)): value
                  for j, value in enumerate(columns[0])}
        val, form = initial(linear)
        for v, lead in factors:
            val += v
            form = multiply(form, lead)
        k = sum(z[1:])
        assert form and val == (k if z[0] else 1 + TOTAL * (2 - k))
        orders[val] += 1


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    for q, m in [(5, 2), (5, 4), (25, 3), (625, 2)]:
        print('q, m, lines', q, m, line_counts(q, m))

    cases = [frame(z, lift) for z in lines(5, 2) for lift in (0, 1)]
    # Mix the trailing rows into both variables and overlap the two supports.
    for top in [(1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 1, 1)]:
        cases.append((top, (1, 1, 2), (1, 2, 1)))
    types, orders = Counter(), Counter()
    for matrix in cases:
        check(matrix, types, orders)
    assert len(types) == 4
    print('inverse frames', len(cases))
    print('pair types (nonzero first, nonzero other)', sorted(types.items()))
    print('locExpr order, count', sorted(orders.items()))
