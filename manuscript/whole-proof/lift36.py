"""Check the G31 reduction against independent enumeration and verify the 1910 scan."""
import argparse
from bisect import bisect_left, bisect_right
from collections import deque
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import gcd, prod
from pathlib import Path
from subprocess import check_output
from urllib.request import urlopen

SCAN = 'https://raw.githubusercontent.com/KokunoYumeto/modern-latex-manuscripts/06cc36ad0dc966047c655c3ec9b17c00810bcfa1/sources/steinitz/Steinitz_21/07_1910_fields/source/source_1910_fields.pdf'
DIGEST = '6a05855fd7acfad1c4711a21610d0e2b52b99fa4c5a1fc608a107b863dac607b'


def verify(cache):
    cache.mkdir(parents=True, exist_ok=True)
    path = cache / sha256(SCAN.encode()).hexdigest()
    if not path.exists():
        with urlopen(SCAN, timeout=60) as response:
            data = response.read()
        assert sha256(data).hexdigest() == DIGEST
        path.write_bytes(data)
    assert sha256(path.read_bytes()).hexdigest() == DIGEST
    page = check_output(['pdftotext', '-layout', '-f', '135', '-l', '135', str(path), '-'])
    body = ' '.join(page.decode().split())
    assert all(w in body for w in ('301', '§ 24.', 'Mächtigkeit des Kontinuums',
                                   'Körper der komplexen Zahlen', 'algebraischen Funktionen'))


def sweep(levels, ranks, D, A, beta):
    """For each word j and level y return the least level cost at x_j = y."""
    assert len(levels) == len(ranks) and min(ranks) > 0 and D >= 0
    cells = [sorted(set(s)) for s in levels]
    events = sorted((x, i) for i, s in enumerate(cells) for x in s)
    queues = [deque() for _ in cells]
    left = right = total = live = 0
    first = A > beta
    pos = 0 if first else -1
    bands, means = [], []
    mass = sum(ranks)
    for r in sorted(set(x for x, i in events)):
        while right < len(events) and events[right][0] <= r + D:
            x, i = events[right]
            q = queues[i]
            if q:
                total -= ranks[i] * q[pos]
            else:
                live += 1
            q.append(x)
            total += ranks[i] * q[pos]
            right += 1
        while left < right and events[left][0] < r:
            x, i = events[left]
            q = queues[i]
            total -= ranks[i] * q[pos]
            assert q.popleft() == x
            if q:
                total += ranks[i] * q[pos]
            else:
                live -= 1
            left += 1
        if live == len(cells):
            bands.append(r)
            means.append(total)
    ans = {}
    for y, j in events:
        t = bisect_left(bands, y-D) if first else bisect_right(bands, y)-1
        if t < 0 or t >= len(bands) or not bands[t] <= y <= bands[t]+D:
            continue
        r = bands[t]
        s = cells[j]
        z = s[bisect_left(s, r)] if first else s[bisect_right(s, r+D)-1]
        ans[j,y] = (A-beta) * (means[t]+ranks[j]*(y-z)) / Q(mass)
    return ans


def tests():
    cases = trials = empty = 0
    choices = [tuple(i for i in range(3) if m >> i & 1) for m in range(1, 8)]
    for cells in product(choices, repeat=3):
        for D in (0,1,2):
            for ranks in ((1,1,1),(3,2,5)):
                for A,beta in ((1,0),(2,2),(1,3)):
                    expected = {}
                    for x in product(*cells):
                        if max(x)-min(x) > D:
                            continue
                        c = Q((A-beta)*sum(k*v for k,v in zip(ranks,x)),sum(ranks))
                        for p in enumerate(x):
                            expected[p] = min(c,expected.get(p,c))
                    actual = sweep(cells,ranks,D,A,beta)
                    assert expected == actual and len(actual)<=sum(map(len,cells))
                    cases += 1
                    trials += len(actual)
                    empty += not actual
    assert sweep([[0,2],[0,4],[3,4]],[1,1,1],2,1,0)[0,2] == 3
    seq = [2]
    for _ in range(7):
        P = prod(seq)
        v = P+1
        assert v % P == 1 and all(gcd(v,q)==1 for q in seq)
        seq.append(v)
    assert seq[4] == 13*139 and seq[5] % 1807 == 1
    print(cases, 'instances,', empty, 'infeasible,', trials, 'attainable word-level pairs')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise ValueError('Enable assertions')
    tests()
    if args.cache:
        verify(args.cache)
        print('Steinitz p. 301 verified')
