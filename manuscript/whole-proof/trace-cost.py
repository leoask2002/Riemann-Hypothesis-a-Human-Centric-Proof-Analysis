"""Exact controls for trace-cost.md. These are scalar data, with no Galois realization assumed."""
from itertools import combinations, permutations
from math import gcd, isqrt, prod


def prime(a):
    return a == 2 or (a > 2 and a % 2 == 1 and
                      all(a % k for k in range(3, isqrt(a) + 1, 2)))


def valuation(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def det(rows):
    # 4 by 4. The lists of columns can equally well be read as rows.
    total = 0
    for perm in permutations(range(4)):
        inv = sum(perm[i] > perm[j] for i, j in combinations(range(4), 2))
        total += (-1)**inv * prod(rows[i][perm[i]] for i in range(4))
    return total


def multiply(A, B):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)] for row in A]


def scalar(a, A):
    return [[a * x for x in row] for row in A]


def index(A, B):
    return gcd(*(det(x) for x in combinations(A + B, 4)))


def corrected(A, B, p, q):
    return index(scalar(p**valuation(det(B), p), A), scalar(q**valuation(det(A), q), B))


def op(b, num):
    # h = 2. num = b^h * t, and Z generates C4.
    B = b*b
    coeff = [num-B, -1, 0, -B*B]
    return [[coeff[(i-j) % 4] for j in range(4)] for i in range(4)]


def targets(b, p, roots):
    B = b*b
    return [(pow(B, -1, p)*z + 1 + B*pow(z, -1, p)) % p for z in roots]


def example():
    p = 73
    b1 = (30*7)**2+1
    b2 = (30*7*b1)**2+1
    assert (b1, b2) == (44101, 85770010664101)
    q, d = 11, 23
    assert all(prime(b) for b in [b1, b2, q, d, p])
    assert q % 8 == 3 and d % 16 == 7 and min(q, d) > 2*3+1
    assert (2*2) % (p-1) and p not in (2, 3, 7)
    for b, sign in [(b1, -1), (b2, 1)]:
        assert gcd(b, 30*7*16*q*d) == 1 and b % 16 == 5
        assert pow(-7, (b-1)//2, b) == 1
        assert all(pow(b, (x-1)//2, x) == sign % x for x in (q, d))
    roots = (1, -1, 27, -27)
    assert len(set(z % p for z in roots)) == 4 and all(pow(z, 4, p) == 1 for z in roots)
    assert targets(b1, p, roots) == [0, 2, 53, 22]
    assert targets(b2, p, roots) == [0, 2, 22, 53]
    for n1, n2, expected in [(22*b1*b1, 22*b2*b2, 32193), (30, -52, 219)]:
        A, B = op(b1, n1), op(b2, n2)
        for b, num, matrix in [(b1, n1, A), (b2, n2, B)]:
            u = b*b
            c = num-u
            assert abs(num) <= 22*u and 22 < isqrt(b)+2
            assert num * pow(u, -1, p) % p == 22
            faithful = c*c + (u*u-1)**2
            assert det(matrix) == (c*c - (u*u+1)**2)*faithful
            assert valuation(faithful, p) == 1
        assert gcd(det(A), det(B)) == expected
        assert det(A) % b2 and det(B) % b1
        assert gcd(expected, 3*7*73) % 73 == 0
        outside = expected
        for prime_inside in [3, 7]:
            outside //= prime_inside**valuation(outside, prime_inside)
        assert outside == p
        P, Q = A, B
        for k in range(1, 6):
            assert valuation(gcd(det(P), det(Q)), p) == k
            assert corrected(P, Q, b1, b2) % p != 0
            P, Q = multiply(P, A), multiply(Q, B)
    # At ell=b1 the first operator must be omitted. Force a root at Z=1 for the second.
    A = op(b1, 0)
    B = op(b2, (b2*b2+1+b2**4) % b1)
    assert det(A) % b1 and det(B) % b1 == 0
    assert index(A, B) % b1
    assert valuation(corrected(A, B, b1, b2), b1) == valuation(det(B), b1)
    print("Both scalar controls and the omitted-mark test passed.")


if __name__ == "__main__":
    example()
