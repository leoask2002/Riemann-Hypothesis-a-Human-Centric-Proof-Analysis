"""Replay the arithmetic in AC5--AC6 and the two level-602 probes.

Run with Python 3.8+ and its standard library. The inputs about modular-form
admission and the two Selmer lengths are proved separately in the manuscript.
This script checks the induced matrix algebra, exact valuations, tame
character values and Frobenius orientations.
"""

from fractions import Fraction
from math import gcd, isqrt


def is_prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


def valuation(n, ell):
    """Return the ell-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("This finite valuation requires a nonzero integer.")
    n = abs(n)
    exponent = 0
    while n % ell == 0:
        n //= ell
        exponent += 1
    return exponent


def check_cm_trace(p, h, ell, depth):
    # In the two cosets of the inducing group the inert Frobenius exchanges
    # basis vectors. Its nonzero entries can be taken to be 1 and p^(2h).
    # Centering divides this matrix by p^h.
    scale = p**h
    columns = ((0, Fraction(1, scale)), (scale, 0))
    squared = tuple(
        tuple(sum(columns[k][i] * columns[j][k] for k in range(2))
              for i in range(2))
        for j in range(2)
    )
    assert squared == ((1, 0), (0, 1))
    rank_three_trace = 1 + squared[0][0] + squared[1][1]
    u = p ** (2 * h)
    difference = rank_three_trace - (1 + u + Fraction(1, u))
    assert difference == -Fraction((u - 1) ** 2, u)
    assert gcd(difference.denominator, ell) == 1

    actual = valuation(difference.numerator, ell)
    assert valuation(u - 1, ell) == valuation(p + 1, ell) + valuation(h, ell)
    assert 2 * actual == 4 * (valuation(p + 1, ell) + valuation(h, ell))
    assert 2 * actual >= 4 * (depth + valuation(h, ell))


def check_lifting_grid():
    checked = 0
    for ell in (3, 5, 7, 11, 13, 19):
        for depth in range(1, 4):
            for multiplier in range(1, 16):
                p = ell**depth * multiplier - 1
                if is_prime(p):
                    for h in range(1, 19):
                        check_cm_trace(p, h, ell, depth)
                        checked += 1
    assert checked == 972
    print(f"CM trace, exact valuation and marked payment: {checked} parameter tuples.")


def cubic_character(q, modulus):
    """The character sending the generator 3 at modulus 7 or 43 to 7 mod 19."""
    powers = {pow(3, i, modulus): i for i in range(modulus - 1)}
    assert len(powers) == modulus - 1
    return pow(7, powers[q % modulus], 19)


def trace_mod_19(unit):
    return (1 + unit + pow(unit, -1, 19)) % 19


def check_level_602():
    # Columns after Q give Q^6, psi_7(Q), psi_43(Q), and the two ratios.
    expected = {
        13: (169, 7, 1, 7, 7, 11),
        17: (289, 11, 11, 7, 7, 11),
    }
    for p, row in expected.items():
        assert is_prime(p) and gcd(p, 30 * 602 * 11 * 19) == 1
        # (-11/p) = (p/11) by quadratic reciprocity.
        assert pow(p, 5, 11) == 10
        q = p * p
        omega = pow(q, 6, 19)
        psi7 = cubic_character(q, 7)
        psi43 = cubic_character(q, 43)
        adjoint = omega * psi7 % 19
        target = adjoint * psi43 % 19
        assert (q, omega, psi7, psi43, adjoint, target) == row
        assert pow(q, 18, 19) == 1  # every h = 6 + 18j has the same omega
        for orientation in (1, -1):
            a = pow(adjoint, orientation, 19)
            t = pow(target, orientation, 19)
            assert trace_mod_19(a) == trace_mod_19(t) == 0
        print(f"Level 602, p={p}: Q={q}, ratios {adjoint} and {target}, traces 0 mod 19.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the arithmetic checks.")
    check_lifting_grid()
    check_level_602()
