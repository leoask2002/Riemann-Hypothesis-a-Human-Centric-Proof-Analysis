"""Finite tests and optional direct-user replay for four Review 38 comparisons."""
import csv
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
EDGES = {1235750: [1236264, 1236271, 1245060],
         1370721: [1371213, 1371268, 1371452],
         1464463: [1464692], 1480549: [1480550]}


def inventory(work=None):
    def read(path):
        with (HERE / path).open(newline='') as f:
            return list(csv.DictReader(f))
    records = {int(r['kernel']): r for r in read('receipts/inventory38.csv')
               if r['prior'] == 'unresolved'}
    assert sorted(records) == [1235749, 1370720, 1464462, 1480548]
    assert set(EDGES) == {int(r['selected']) for r in records.values()}
    extra = {int(r['body']) for r in read('receipts/extra38.csv')}
    assert len(extra) == 64 and records.keys()-extra == {1480548}
    rows = read('omissions39-uses.csv')
    assert len(rows) == 5 and {r['assessment'] for r in rows} == {'C'}
    for row in rows:
        original = records[int(row['id'])]
        assert all(row[key] == original[key] for key in ('target', 'consumer'))
    if work is not None:
        from paths import connection
        db = connection(work)
        actual = db.execute("""select dst_id, src_id, thm_mask from e join k on k.id=e.src_id
                where via='value' and dst_id in (1235750,1370721,1464463,1480549)
                order by dst_id,src_id""").fetchall()
        assert actual == [(i, j, 31) for i, group in EDGES.items() for j in group]
        print(len(actual), 'next value users on all five paths')


def splittings():
    total = 0
    for p in (2, 3, 5, 7):
        points = list(product(range(p), repeat=2))
        def dot(x, y):
            return sum(a*b for a, b in zip(x, y)) % p
        factors = {}
        for i, r in product(points, repeat=2):
            if dot(i, r) == 1:
                matrix = tuple(x*y % p for x, y in product(i, r))
                factors.setdefault(matrix, []).append((i, r))
        for pairs in factors.values():
            for (i, r), (j, s) in product(pairs, repeat=2):
                assert dot(r, j)*dot(s, i) % p == 1
                total += 1
        # epsilon has square zero but survives in the target. Any map via
        # evaluation at the origin kills x or epsilon instead.
        eps = (0, 1)
        def mult(x, y):
            return x[0]*y[0] % p, (x[0]*y[1]+x[1]*y[0]) % p
        assert mult(eps, eps) == (0, 0) != eps
        assert all(mult(x, eps) == (0, x[0]) for x in points)
    print(total, 'pairs of splittings and four dual-number rings')


def rotated():
    # Exact rational points on the unit circle, using z = cos(theta)-i sin(theta).
    def mul(x, y):
        a, b = x
        c, d = y
        return a*c-b*d, a*d+b*c
    points = [(F(1-t*t, 1+t*t), F(-2*t, 1+t*t)) for t in range(-9, 10)]
    points.append((F(-1), F(0)))
    count = 0
    for z, u in product(points, (F(i, 4) for i in range(-8, 9))):
        c, s = z
        assert c*c+s*s == 1
        bp = mul(z, (0, u))
        assert (1+bp[0])**2 + bp[1]**2 == (u-s)**2+c*c
        assert c*c == (1+mul(z, z)[0])/2
        # Start b_0 = 1, b_1 = iu with determinant -1 in the -1 class.
        a, b = (1, 0), (0, u)
        x, y, power = a, bp, z
        for _ in range(8):
            a, b = b, tuple(v+w for v, w in zip(mul((0, u), b), a))
            x, y = y, tuple(v+w for v, w in zip(mul(bp, y), mul(mul(z, z), x)))
            power = mul(power, z)
            assert y == mul(power, b)
            count += 1
    assert mul((0, 1), (0, 1)) == (-1, 0)  # Rotation can erase a prime contribution.
    from sympy import diff, log, simplify, symbols
    t, u = symbols('t u', real=True, positive=True)
    main = log(1/u)+log((1+4*t*t)/(u*u+4*t*t))/2
    assert simplify(-diff(main, u)-1/u-u/(u*u+4*t*t)) == 0
    assert simplify(main.subs(u, 1)) == 0
    assert simplify(main.subs(t, 0)-2*log(1/u)) == 0
    print(count, 'rotated recurrence steps and pole integral identity')


def elliptic():
    count = 0
    for m, n, a in product(range(2, 21), range(2, 21), (0, 1)):
        if m == n:
            continue
        q = F(n, m)
        lhs = sum((-1)**b * m**(2-a-b)*n**(a+b) for b in (0, 1))
        assert lhs == (m-n)**2*q**a/(1-q)
        assert lhs != (m-n)**2*(1/q)**a/(1-1/q)
        count += 1
    print(count, 'elliptic correspondence identities and reversed-ratio failures')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    inventory(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    splittings()
    rotated()
    elliptic()
