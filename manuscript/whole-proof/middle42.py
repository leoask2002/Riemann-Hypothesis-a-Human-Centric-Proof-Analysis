"""Finite checks of the local jet argument in middle42.md. Run python -B middle42.py.

The input models local Taylor coefficients, not global theta functions. Integer
elimination checks rank over the rationals (hence over the complex numbers).
"""
from itertools import product
from math import comb, gcd, isclose, log, pi


def rank(rows):
    pivots = {}
    for row in rows:
        for k in range(len(row)):
            x = row[k]
            if not x:
                continue
            if k not in pivots:
                pivots[k] = row
                break
            other = pivots[k]
            row = [other[k]*u - x*v for u, v in zip(row, other)]
            d = gcd(*row) or 1
            row = [t//d for t in row]
    return len(pivots)


def matrix(g, n, defect=None):
    indices = sorted((a for a in product(range(n+1), repeat=g) if sum(a) <= n), key=sum)
    zero = indices[0]
    one = [tuple(int(i == j) for j in range(g)) for i in range(g)]

    def mul(a, b):
        result = {}
        for u, x in a.items():
            for v, y in b.items():
                w = tuple(s+t for s, t in zip(u, v))
                if sum(w) <= n:
                    result[w] = result.get(w, 0) + x*y
        return result

    # The gradient matrix is I plus the all-ones matrix, with eigenvalues 1, g+1.
    base = {a: (-1)**sum(a)*(1+sum(a)) for a in indices}
    base[zero] = 0 if defect == 'base' else 2
    sections = []
    for j in range(g):
        p = {a: 1+a[j] for a in indices if sum(a) > 1}
        p.update({v: 1+int(i == j) for i, v in enumerate(one)})
        if defect == 'gradient' and j == 0:
            p.update({v: 0 for v in one})
        sections.append(p)
    columns = []
    for a in indices:
        value = {zero: 1}
        for section, exponent in zip([base, *sections], [n-sum(a), *a]):
            for _ in range(exponent):
                value = mul(value, section)
        columns.append([value.get(b, 0) for b in indices])
    return columns


if __name__ == '__main__':
    count = 0
    for g in range(1, 4):
        for n in range(1, 6):
            size = comb(n+g, g)
            assert rank(matrix(g, n)) == size
            for failure in ('base', 'gradient'):
                assert rank(matrix(g, n, failure)) < size
            count += 1
    savings = 0
    c = log(2*pi)/4
    for g, h, C3, K in product((1, 3, 7, 20), (0, 2, 11), (0, 1, 8), (1, 2, 8, 11)):
        t = 3*K*K
        def term(a):
            phi = h/2 + a*g
            return 2*(phi+C3*g*log(2+g+phi))/t
        gain = 2*g/t*(1-c+C3*log((2+2*g+h/2)/(2+(1+c)*g+h/2)))
        assert term(1) > term(c)
        assert isclose(term(1)-term(c), gain, rel_tol=1e-11)
        savings += 1
    print(savings, 'positive fixed-level savings')
    print(count, 'full jet ranks and', 2*count, 'rank losses after removing a condition')
    towers = 0
    for C3, Cf, P in product((0, 1, 5, 100), repeat=3):
        def end(a):
            C2 = C3*(1+log(1+a))
            Cs = max(9+a+C2, 0)+2
            u = Cs+Cf*(2+P)
            Ch = 2*P+3+max(u*(log(3+u)+2), 0)
            return 2*max(Ch+4/2, 0)+17
        def direct(a):
            u = 11+a+C3*(1+log(1+a))+Cf*(2+P)
            return 4*P+27+2*u*(log(3+u)+2)
        assert all(isclose(end(a),direct(a)) for a in (1,c))
        assert end(1)>end(c)
        towers += 1
    print(towers, 'positive tower constant savings')
