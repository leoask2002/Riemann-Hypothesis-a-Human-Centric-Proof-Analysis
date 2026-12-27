"""Check the finite algebra in the odd-prime class-group quotient.

The modules below are explicit finite modules with a cyclotomic-group action.
They test the polynomial identity and the depth test, not number-field sizes.
"""

from itertools import product
from math import gcd, prod


def unit_generator(modulus, order):
    for u in range(2, modulus):
        if gcd(u, modulus) == 1 and len({pow(u, j, modulus) for j in range(order)}) == order:
            return u
    raise ValueError("No unit generator")


def triangular_product(left, right, modulus):
    a, b, d = left
    x, y, z = right
    return a*x % modulus, (a*y + b*z) % modulus, d*z % modulus


def quotient_order(matrix, modulus):
    # For an endomorphism of a finite group, the kernel and cokernel have equal size.
    a, b, d = matrix
    return sum((a*x+b*y) % modulus == 0 and d*y % modulus == 0
               for x, y in product(range(modulus), repeat=2))


def test_crt():
    cases = 0
    for p in (5, 7, 11):
        for depth in (1, 2):
            modulus = p**depth
            group_order = (p-1)*p**(depth-1)
            u = unit_generator(modulus, group_order)
            for i, j in ((1, 1), (1, 2), (2, 4)):
                action = (pow(u, -i, modulus), p % modulus, pow(u, -j, modulus))
                power = (1, 0, 1)
                for _ in range(group_order):
                    power = triangular_product(power, action, modulus)
                assert power == (1, 0, 1)
                for H in (2, p-1):
                    joint = (1, 0, 1)
                    separate = []
                    for h in range(1, H):
                        v = pow(u, -h, modulus)
                        factor = ((action[0]-v) % modulus, action[1], (action[2]-v) % modulus)
                        joint = triangular_product(joint, factor, modulus)
                        separate.append(quotient_order(factor, modulus))
                    assert quotient_order(joint, modulus) == prod(separate)
                    cases += 1
    return cases


def test_limits():
    # Two identical ordinary weights mod p-1 must not receive separate CRT projectors.
    p, u = 5, 2
    assert pow(u, -1, p) == pow(u, -5, p)
    action = (pow(u, -1, p), 0, 1)
    factors = [(action[0]-pow(u, -h, p), 0, action[2]-pow(u, -h, p)) for h in (1, 5)]
    joint = triangular_product(factors[0], factors[1], p)
    assert quotient_order(joint, p) == p
    assert prod(quotient_order(factor, p) for factor in factors) == p*p
    # If a truncated order plateaus in two consecutive depths, the full order is attained.
    count = 0
    for exponents in product(range(1, 7), repeat=3):
        for depth in range(1, 8):
            now = sum(min(e, depth) for e in exponents)
            nxt = sum(min(e, depth+1) for e in exponents)
            assert (now == nxt) == (now == sum(exponents))
            count += 1
    return count


if __name__ == "__main__":
    print("CRT module/weight-range checks:", test_crt())
    print("Consecutive-depth checks:", test_limits())
