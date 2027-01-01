"""Finite and exact scalar checks for the last 125 covered pairs. Run with python -B."""
import csv
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, log, prod
from pathlib import Path

HERE = Path(__file__).parent


def read(file):
    with (HERE / file).open(newline='') as f:
        return list(csv.DictReader(f))


def inventory():
    joint = read('joint52c.csv')
    expect = [r for r in read('receipts/outside42.csv')
              if r['reason'] == 'covered' and int(r['meeting']) > 1190302]
    key = lambda r: tuple(r[k] for k in ('meeting', 'input1', 'input2', 'cover'))
    assert list(map(key, joint)) == list(map(key, expect))
    roles = {(r['meeting'], r['dependency']): r['role'] for r in read('receipts/roles51.csv')}
    uses = Counter(roles[r['meeting'], '1143646'] for r in joint
                   if '1143646' in (r['input1'], r['input2']))
    assert len(joint) == 125 and len({r['meeting'] for r in joint}) == 22
    assert sum(r['cover'] == '1143840' for r in joint) == 86
    assert sum(uses.values()) == 90 and uses['apply'] == 3
    print('End pairs', len(joint), 'of which slope', dict(uses))


def finite_divisors():
    def prime(p):
        return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))

    primes = [p for p in range(2, 521) if prime(p)]
    for d in range(-512, 513):
        for cap in (0, 1, 2, 5, 13, 31, 100):
            witness = next(p for p in primes if p > cap)
            if all(p <= cap for p in primes if d % p == 0):
                assert d and d % witness
        if d:
            n = abs(d)
            parts = {}
            for p in primes:
                while n % p == 0:
                    parts[p] = parts.get(p, 0) + 1
                    n //= p
            assert n == 1
            padded = set(parts) | {2, 3, 5, 11, 13, 509}
            assert prod(p ** parts.get(p, 0) for p in padded) == abs(d)
    # Checking a fixed finite list alone fails for zero.
    assert all(0 % p == 0 for p in primes)
    print('Signed integers', 1025, 'padded products', 1024)
    return primes


def costs(primes):
    # First two terms of log 2 and a geometric bound for the tail.
    a = Q(1, 3)
    lo = 2 * (a + a**3 / 3)
    hi = lo + 2 * a**5 / (5 * (1 - a*a))
    assert Q(69, 100) < lo < hi < Q(7, 10)
    assert Q(16, 5) + hi < 7 * lo
    # Direct finite check on nonintegral B, and on auxiliary finite prime sets.
    for n in range(128, 257):
        base = {p for p in primes if p <= n}
        for other in (set(), {2, 3}, {257, 509}, set(primes)):
            assert len(other) <= n
            assert sum(log(p) / (p - 1) for p in base | other) + log(2) <= 3 * log(n)
    # Exact grid in X=log B, F=log floor B, Y=log rd, L=|hostLval|,
    # U=weight norm, W=q*spread, C=tower constant. Compare at maximal cost.
    count = 0
    for X, Y, L, U, W, C in product([7*lo, 5, 9, 100], [0, 1, 50, 1000],
                                    [0, 1, 2], [0, 1, 4], [0, 1, 5], [0, 1, 9]):
        for F in (X, X-Q(1, 128)):
            M = (X + Y + L)*U + W
            cost = 2*F + Q(16, 5) + hi + 40*Y
            assert cost <= 3*X + 40*Y <= 40*(X + Y)
            loss = C*((F + Y + L)*U + W) + 2*cost*U
            assert loss <= C*M + (6*X + 80*Y)*U <= (C + 80)*M
            count += 1
    # The public 60-bound alone cannot justify a replacement by 40.
    assert 2 * (60 * 5) > 80 * 5
    print('Prime unions', 129*4, 'exact scalar comparisons', count)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    inventory()
    costs(finite_divisors())
