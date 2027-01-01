"""Exact finite tests for the trace interpolation example in row-inputs.md."""
from fractions import Fraction
from math import prod


def check(p, n):
    nodes = [p * (1 + p * i) for i in range(n)]
    weights = [prod(Fraction(-y, x-y) for y in nodes if y != x)
               for x in nodes]
    assert sum(weights) == 1
    assert all(x % p == 0 and x % (p*p) != 0 for x in nodes)
    for k in range(4*n + 1):
        # Monomials in traces at nonnegative integer coordinates collapse to
        # (1+x)^k with k their total exponent counting those coordinates.
        error = 1 - sum(c * (1+x)**k for c, x in zip(weights, nodes))
        assert error.denominator == 1 and error % p**n == 0
        if k < n:
            assert error == 0
        if k == n:
            assert error == prod(-x for x in nodes)
            assert error % p**(n+1) != 0
    return 4*n + 1


if __name__ == "__main__":
    tests = sum(check(p, n) for p in (2, 3, 5, 7) for n in range(1, 13))
    print(f"48 supports, {tests} exact polynomial checks, all sharp at degree N")
