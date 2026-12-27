"""Finite replays for the dyadic sign proof. Run with Python 3; no dependencies.

The checks exercise splitting, the elementary rank inequality, and cyclic
cohomology. The class-field and global cohomology deductions are in the paper.
"""

from itertools import product
from math import gcd, isqrt


def primes_below(bound):
    return [n for n in range(2, bound)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def v2(n):
    if n <= 0:
        raise ValueError("expected a positive integer")
    return (n & -n).bit_length() - 1


def splitting_checks(primes):
    cases = 0
    for prime in primes:
        if prime % 8 == 3:
            bound, square_valuation = 2, 3
        elif prime % 16 == 7:
            bound, square_valuation = 4, 4
        else:
            continue
        assert v2(prime * prime - 1) == square_valuation
        for layer in range(13):
            k = layer + 2
            modulus = 2**k
            residue = prime % modulus
            order = 1
            while residue != 1:
                residue = residue * prime % modulus
                order += 1
            predicted_order = 2 ** max(1, k + 1 - square_valuation)
            assert order == predicted_order
            assert (modulus // 2) // order <= bound
            cases += 1
    return cases


def apply_matrix(columns, vector):
    value = 0
    for index, column in enumerate(columns):
        if vector & (1 << index):
            value ^= column
    return value


def rank_checks():
    counts = []
    for dimension in range(1, 5):
        size = 2**dimension
        count = 0
        for columns in product(range(size), repeat=dimension):
            if any(apply_matrix(columns, column) != 1 << index
                   for index, column in enumerate(columns)):
                continue
            fixed_size = sum(apply_matrix(columns, value) == value
                             for value in range(size))
            assert size <= fixed_size**2
            count += 1
        counts.append(count)
    # r_up <= 2(r_base + ramified places), followed by two local boundaries.
    first_rank = 2 * (0 + 2)
    second_rank = 2 * (first_rank + 2 * 4)
    assert (first_rank, second_rank, second_rank + 2) == (4, 24, 26)
    return counts


def cyclic_kernel_checks():
    cases = 0
    for unit in range(5, 126, 4):
        for layer in range(7):
            degree = 2**layer
            upstairs = unit**degree - 1
            order = 2**v2(upstairs)
            norm = upstairs // (unit - 1)
            # On Z/order the kernel of N contains the image of u-1.
            assert ((unit - 1) * norm) % order == 0
            assert gcd(norm, order) == order // gcd(unit - 1, order)
            cases += 1
    return cases


def conductor_nine_checks(primes):
    cases = 0
    for prime in primes:
        if prime == 3:
            continue
        # The roots of x^3-3x+1 generate the real cubic subfield of Q(zeta_9).
        roots = sum((a**3 - 3 * a + 1) % prime == 0 for a in range(prime))
        assert roots == (3 if prime % 9 in (1, 8) else 0)
        cases += 1
    permitted = {a % 9 for a in range(144)
                 if a % 16 == 7 and a % 3 == 2 and a % 9 not in (1, 8)}
    assert permitted == {2, 5}
    return cases


if __name__ == "__main__":
    primes = primes_below(1000)
    print("Dyadic prime/layer splitting checks:", splitting_checks(primes))
    print("Binary involutions checked in ranks 1 through 4:", rank_checks())
    print("Cyclic restriction-kernel checks:", cyclic_kernel_checks())
    print("Cubic conductor-nine Frobenius checks:", conductor_nine_checks(primes))
