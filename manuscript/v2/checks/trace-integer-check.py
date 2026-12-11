"""Run the trace chapter's three arithmetic replays and enumerate its inertia orbits.

Requires Python 3.8+ with the standard library. The explicit orbits below
use multiplication by every unit modulo m on unordered pairs of residues.
Run with: python trace-integer-check.py
"""

from collections import Counter
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
COMPANIONS = ("congruences", "reflection", "deformation")


def is_prime(n):
    return n >= 2 and all(n % divisor for divisor in range(2, isqrt(n) + 1))


def check_fixed_prime():
    q = 2_642_179
    if not (is_prime(q) and q % 8 == 3 and q % (3311 * 19) == 1):
        raise AssertionError("Auxiliary prime or its required residue classes failed")
    assert q - 1 == 42 * 19 * 3311 and (q - 1) % 19**2 != 0
    print(f"q={q:,} is prime, q=3 mod 8, q=1 mod 3311 and v_19(q-1)=1.")


def check_even_conductors():
    for modulus, order, expected in ((16, 4, 2), (32, 8, 4)):
        signs_quotient = {}
        for exponent in range(order):
            representative = pow(5, exponent, modulus)
            signs_quotient[representative] = exponent
            signs_quotient[-representative % modulus] = exponent
        assert len(signs_quotient) == modulus // 2
        for a in range(3, modulus, 8):
            exponent = signs_quotient[a]
            assert order // gcd(2 * exponent, order) == expected
        print(f"At modulus {modulus} all permitted units give square-character order {expected}.")


def enumerate_patterns(ell, b):
    """Construct full orbits; also verify every one can be produced by a seed."""
    modulus = ell**b
    units = [u for u in range(1, modulus) if gcd(u, modulus) == 1]
    remaining = set(combinations(range(modulus), 2))
    primitive_seeds = set()
    by_reduced_level = Counter()
    total = 0
    while remaining:
        x, y = next(iter(remaining))
        orbit = {tuple(sorted((u * x % modulus, u * y % modulus))) for u in units}
        remaining.difference_update(orbit)
        total += 1
        difference_step = gcd(y - x, modulus)
        # A seed with local character of order modulus/difference_step
        # has exponents equivalent to {z, z+difference_step}.
        if not any((v - u) % modulus in (difference_step, modulus - difference_step)
                   for u, v in orbit):
            raise AssertionError("No scalar shift of a seed realizes this orbit")
        reduced_modulus = modulus // gcd(gcd(x, y), modulus)
        by_reduced_level[reduced_modulus] += 1
        adjacent_parameters = set()
        for u, v in orbit:
            if (v - u) % modulus == 1:
                adjacent_parameters.add(v)
            if (u - v) % modulus == 1:
                adjacent_parameters.add(u)
        if adjacent_parameters:
            primitive_seeds.add(tuple(sorted(adjacent_parameters)))
    pairs_from_reflection = {
        tuple(sorted({k, (1 - k) % modulus})) for k in range(modulus)
    }
    assert primitive_seeds == pairs_from_reflection
    assert len(primitive_seeds) == (modulus + 1) // 2
    assert by_reduced_level == {
        ell**j: ell**(j - 1) * (ell + 1) // 2 for j in range(1, b + 1)
    }
    assert 2 * total == (ell + 1) * (modulus - 1) // (ell - 1)
    return len(primitive_seeds), total


def main():
    for companion in COMPANIONS:
        print(f"\n=== {companion.capitalize()} replay ===", flush=True)
        subprocess.run([sys.executable, str(HERE / f"trace-integer-{companion}-check.py")],
                       check=True)
    print("\n=== Auxiliary prime ===")
    check_fixed_prime()
    check_even_conductors()
    print("\n=== Inertia patterns ===")
    cases = {3: 4, 5: 3, 7: 2, 11: 2, 13: 2, 17: 2, 19: 2}
    for ell, largest_b in cases.items():
        results = [enumerate_patterns(ell, b) for b in range(1, largest_b + 1)]
        print(f"ell={ell}, b=1..{largest_b}; (fixed order, all orders): {results}")
    print("All replays passed. At m=361 the orbit census covers 64,980 unordered pairs.")


if __name__ == "__main__":
    main()
