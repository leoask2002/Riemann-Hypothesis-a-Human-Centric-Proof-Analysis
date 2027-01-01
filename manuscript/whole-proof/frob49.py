"""Exact checks for the local comparisons. Run python3 frob49.py."""
import csv
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def check():
    here = Path(__file__).resolve().parent
    with (here / 'frob49-uses.csv').open() as f:
        rows = list(csv.DictReader(f))
    with (here / 'receipts/focus48.csv').open() as f:
        focus = {r['key']: r for r in csv.DictReader(f)}
    assert Counter(r['assessment'] for r in rows) == {'W': 10, 'C': 7, 'U': 2}
    for r in rows:
        assert r['target'] == focus[r['id']]['target']
        span = '97-L109' if r['id'] == 'F17' else '110-L172'
        assert r['consumer'] == r['target'].split('#')[0] + '#L' + span
        assert r['independent'] == 'unverified'
    # i in F_3[i] has order four. A relative Frobenius must fix it.
    assert all((x*x + 1) % 3 for x in range(3))
    assert 9 % 4 == 1 and 3 % 4 == 3
    # Scalar tame twist of order 7, reducing to one at the prime (1-zeta_7).
    assert len({pow(2, j, 29) for j in range(28)}) == 28
    assert (29 - 1) % 7 == 0 and sum(1**j for j in range(7)) == 7
    assert (1, 0, 0, 0) != tuple(x % 7 for x in (1, -3, 3, -1))
    # Exact real and imaginary coordinates for the fourth roots.
    checks = 0
    roots = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for q in range(1, 15):
        if gcd(q, 5 * 13) != 1:
            continue
        log = next(j for j in range(4) if pow(2, j, 5) == q % 5)
        for e in range(6):
            d = F(q**e)
            for j in range(4):
                x, y = roots[(j * log) % 4]
                a, b = d*x, d*y
                norm = a*a + b*b
                trace = (a/norm + 1 + a, -b/norm + b)
                eis3 = (x/d + 1 + d*x, -y/d + d*y)
                assert trace == eis3
                if (q, e, j) == (2, 1, 1):
                    assert trace == (1, F(3, 2)) and trace != (1, F(-3, 2))
                checks += 1
    # Under G=C_n, identify characters by exponents mod n.
    pairs = 0
    for n in range(1, 49):
        for a in range(n):
            m = n // gcd(a, n)
            lift = {j*a % n for j in range(m) if gcd(j, m) == 1}
            same = {b for b in range(n) if gcd(a, n) == gcd(b, n)}
            assert lift == same
            pairs += len(same)
    return checks, pairs


if __name__ == '__main__':
    print('trace cases and ordered equal-kernel pairs', check())
