"""Exact finite checks for g31.md. Python 3.10+ and standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

P = 5


def inverse(rows):
    # Return the integral inverse only for determinant +/-1.
    (a, b, c), (d, e, f), (g, h, i) = rows
    adj = ((e*i-f*h, c*h-b*i, b*f-c*e),
           (f*g-d*i, a*i-c*g, c*d-a*f),
           (d*h-e*g, b*g-a*h, a*e-b*d))
    det = sum(rows[0][j] * adj[j][0] for j in range(3))
    if abs(det) == 1:
        return tuple(tuple(x*det for x in row) for row in adj)


def terms(q):
    for a in range(q + 1):
        for b in range(q + 1 - a):
            yield (a, b, q-a-b), comb(q, a) * comb(q-a, b)


def order(coeff, w_exp):
    # v_w(coeff * w^w_exp) with w^2 = 5.
    assert coeff
    while coeff % P == 0:
        w_exp += 2
        coeff //= P
    return w_exp


def expand(M, N, q):
    # Coefficients in Z[sqrt(5)]. For each monomial the exponent of w
    # is common to its summands. Sum the integer parts before valuation.
    s, w1, w2 = [], [], []
    for alpha, factor in terms(q):
        power = [factor * prod(M[r][j] ** alpha[r] for r in range(3))
                 for j in range(3)]
        for b in range(3):
            sc = sum(power[j] * N[j][b] for j in range(3))
            if sc:
                s.append(order(sc, q-alpha[0]+int(b == 0)))
            for c, result in [(1, w1), (2, w2)]:
                wc = power[0]*M[b][c] - power[c]*M[b][0]
                if wc:
                    result.append(order(wc, q-alpha[0]+int(b != 0)))
    return min(s), min(w1), min(w2)


def check_frames():
    counts = Counter()
    for entries in product((-1, 0, 1), repeat=9):
        M = (entries[:3], entries[3:6], entries[6:])
        N = inverse(M)
        if N is None:
            continue
        for q in (5,):
            actual = expand(M, N, q)
            expected = (1,) + tuple(q+1 if M[0][0] == M[0][c] == 0 else 1
                                    for c in (1, 2))
            assert actual == expected, (M, actual, expected)
            counts[actual] += 1
    for M in [((1, 0, 0), (0, 1, 0), (0, 0, 1)),
              ((0, 1, 0), (1, 0, 0), (0, 0, 1)),
              ((5, 5, 1), (1, 0, 0), (0, 1, 0)),
              ((0, 1, 1), (0, 1, 0), (1, 0, 0))]:
        for q in (5, 125, 25):
            expected = (1,) + tuple(q+1 if M[0][0] % P == M[0][c] % P == 0 else 1
                                    for c in (1, 2))
            assert expand(M, inverse(M), q) == expected
    print('Ternary unimodular frames at q=5', sum(counts.values()))
    print('Counts by (S,W1,W2) order', sorted(counts.items()))
    print('Additional specified frame and admissible exponent pairs', 8)
    print('Separate off-domain exponent q=25', 4)


def check_signed():
    # Test the linear elimination independently of how logs and norms arise.
    rng = Random(2026)
    number = lambda: F(rng.randint(-12, 12), rng.randint(1, 9))
    for _ in range(500):
        n = rng.randint(1, 8)
        ranks = [rng.randint(1, 25) for _ in range(n)]
        def avg(values):
            return sum(r*v for r, v in zip(ranks, values, strict=True)) / sum(ranks)
        A = abs(number())
        D, cost, fo, ga, ask, offset, center, mucc = (number() for _ in range(8))
        main = D - A*offset + center
        height, ht_gap, quotient_gap, mu, en, loss, t = ([] for _ in range(7))
        for j in range(n):
            t.append(number())
            en.append(number())
            loss.append(number())
            mu.append(number())
            ht_gap.append(abs(number()))
            quotient_gap.append(abs(number()))
            height.append(D+cost+fo-mucc-A*t[j]-ht_gap[j])
        nu = [mu[j]+ga+fo-en[j]-loss[j]+quotient_gap[j] for j in range(n)]
        s = avg(nu)-avg(height)
        R = max(0, s-mucc) + abs(number())
        frame_gap = mucc-s+R
        given = (cost+R+ask-ga+avg(loss)-avg(mu)+avg(en)-center
                 + A*(offset-avg(t)))
        margin = avg(ht_gap)+avg(quotient_gap)+frame_gap
        assert margin >= 0 and ask-main == given-margin
        # Replacing the weighted DIV gap by the range below its maximum
        # yields a computable lower bound even without knowing its minimum.
        calibrated = [height[j]+A*t[j] for j in range(n)]
        assert avg(ht_gap) == min(ht_gap)+max(calibrated)-avg(calibrated)
    print('Rational signed identities', 500)


if __name__ == '__main__':
    check_frames()
    check_signed()
