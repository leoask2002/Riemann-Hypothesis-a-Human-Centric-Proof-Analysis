"""Independent finite checks for history47.md. Run with python3 -B history47.py."""
from itertools import permutations
from math import isqrt, prod


def determinant(a):
    n = len(a)
    return sum(
        (-1) ** sum(p[i] < p[j] for i in range(n) for j in range(i))
        * prod(a[i][j] for i, j in enumerate(p))
        for p in permutations(range(n))
    )


def valuation(x, q):
    assert x
    v = 0
    while x % q == 0:
        x //= q
        v += 1
    return v


def check():
    p, b = 7, 26
    # The level-one graph has b-1 edges to the next vertex and one to the next but one.
    lap = [[b * (i == j) - (b - 1) * ((i - j) % p == 1)
            - ((i - j) % p == 2) for j in range(p)] for i in range(p)]
    assert all(sum(r) == 0 for r in lap) and determinant(lap) == 0
    torsion = determinant([r[:-1] for r in lap[:-1]])
    assert torsion == sum((-b)**i for i in range(p)) == 71**2 * 59011
    # Multiplication by T in Z[T]/Phi_p(T) in the power basis.
    t = [[int(i == j + 1) - int(j == p - 2)
          for j in range(p - 1)] for i in range(p - 1)]
    f = [[b * (i == j) - (b - 1) * t[i][j]
          - sum(t[i][k] * t[k][j] for k in range(p - 1))
          for j in range(p - 1)] for i in range(p - 1)]
    norm = determinant(f)
    assert norm == p * torsion and norm <= (2 * b)**(p - 1)
    for q, multiplicity in ((71, 2), (59011, 1)):
        assert all(q % x for x in range(2, isqrt(q) + 1))
        roots = [x for x in range(2, q) if pow(x, p, q) == 1]
        assert len(roots) == p - 1
        # Lift each primitive root to enough digits to determine its length.
        modulus = q**(1 + multiplicity)
        lengths = []
        for x in roots:
            for k in range(multiplicity):
                x = (x - (x**p - 1) * pow(p*x**(p-1), -1, modulus)) % modulus
            assert pow(x, p, modulus) == 1
            lengths.append(valuation(((1 - x) * (b + x)) % modulus, q))
        assert sorted(lengths) == [0] * (p - 2) + [multiplicity]
        assert sum(lengths) == valuation(norm, q) == valuation(torsion, q)
    assert valuation(norm, p) == 1 and valuation(torsion, p) == 0
    print(f"p={p}, torsion={torsion}, norm={norm}, local lengths at 71 and 59011 are 2 and 1")


if __name__ == "__main__":
    check()
