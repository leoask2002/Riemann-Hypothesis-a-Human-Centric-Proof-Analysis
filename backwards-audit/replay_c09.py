"""Finite controls for the compact twist-normalization and exponent arithmetic."""
from fractions import Fraction
from math import isqrt
import json


def jacobi(a, n):
    result = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def odd_part(n):
    return n // (n & -n)


square = lambda n: isqrt(n) ** 2 == n
split = 0
for n in range(1, 250):
    for m in range(1, 250):
        assert square(odd_part(n) * odd_part(m)) == (square(n * m) or square(2 * n * m))
        split += 1

reciprocity = 0
for d in (7, 23, 31, 47, 71, 79, 103, 127, 151):
    assert d % 8 == 7 and all(d % i for i in range(2, isqrt(d) + 1))
    for n in range(1, 1500):
        assert jacobi(n, d) == jacobi(-d, odd_part(n))
        reciprocity += 1

interpolation = 0
for j in range(1, 96):
    eta = Fraction(j, 2000)
    sigma = Fraction(1, 2) + 9 * eta
    fraction = (sigma - Fraction(1, 2)) / Fraction(3, 2)
    assert fraction == 6 * eta and (1 - fraction) * (4 * eta) - fraction <= -2 * eta
    assert (2 + eta) - 2 * eta == 2 * (1 - eta / 2)
    interpolation += 1

print(json.dumps({"odd_diagonal_tests": split, "reciprocity_tests": reciprocity,
                  "interpolation_and_density_exponent_tests": interpolation}))
