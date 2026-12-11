"""Exact examples for (T1) and (T2). Requires Python 3.8+ and no packages.

The form cycles compute actual ordinary quadratic class numbers. The matrix
tests check the finite-module operation in (T1), not class groups at high
cyclotomic layers. Run with: python trace-integer-reflection-check.py
"""

from itertools import combinations
from math import gcd, isqrt


def reduced_forms(discriminant):
    root = isqrt(discriminant)
    assert root * root < discriminant
    forms = set()
    for a in range(-root, root + 1):
        if a == 0:
            continue
        twice_a = 2 * abs(a)
        for b in range(1, root + 1):
            # These are the two inequalities |sqrt(D)-2|a|| < b, in integers.
            if (b + twice_a) ** 2 <= discriminant:
                continue
            if twice_a > b and (twice_a - b) ** 2 >= discriminant:
                continue
            numerator = b * b - discriminant
            if numerator % (4 * a):
                continue
            c = numerator // (4 * a)
            if gcd(gcd(a, b), c) == 1:
                forms.add((a, b, c))
    return forms


def successor(form, discriminant):
    _, b, c = form
    root = isqrt(discriminant)
    next_b = root - (root + b) % (2 * abs(c))
    numerator = next_b * next_b - discriminant
    assert numerator % (4 * c) == 0
    return c, next_b, numerator // (4 * c)


def class_number_replay():
    expected = {
        69: (8, [4, 4], 1),
        1509: (32, [4, 4, 6, 6, 6, 6], 3),
        552: (16, [4, 4, 4, 4], 2),
        12072: (88, [20, 20, 24, 24], 2),
    }
    for discriminant, target in expected.items():
        forms = reduced_forms(discriminant)
        seen = set()
        lengths = []
        for start in sorted(forms):
            if start in seen:
                continue
            form = start
            length = 0
            while form not in seen:
                assert form in forms
                seen.add(form)
                length += 1
                form = successor(form, discriminant)
            assert form == start
            lengths.append(length)
        assert seen == forms
        # All four quadratic discriminants are fundamental with 3 ramified.
        # A norm -1 unit would give X^2 == -4 mod 3, which has no solution.
        assert discriminant % 3 == 0 and discriminant % 9 != 0
        assert all((x * x + 4) % 3 for x in range(3))
        narrow = len(lengths)
        assert narrow % 2 == 0
        ordinary = narrow // 2
        assert (len(forms), sorted(lengths), ordinary) == target
        print(f"D={discriminant}: {len(forms)} reduced forms, "
              f"{narrow} proper cycles, ordinary class number {ordinary}")


def prime_divisors(number):
    divisors = set()
    divisor = 2
    while divisor * divisor <= number:
        while number % divisor == 0:
            divisors.add(divisor)
            number //= divisor
        divisor += 1
    if number > 1:
        divisors.add(number)
    return divisors


def square_generator(prime, depth):
    modulus = prime ** depth
    order = (prime - 1) * prime ** (depth - 1) // 2
    factors = prime_divisors(order)
    for residue in range(2, modulus):
        unit = residue * residue % modulus
        if pow(unit, order, modulus) == 1 and all(
            pow(unit, order // divisor, modulus) != 1 for divisor in factors
        ):
            return unit
    raise AssertionError("no generator of the finite squares found")


def multiply(left, right, modulus):
    a, b, c, d = left
    e, f, g, h = right
    return ((a * e + b * g) % modulus, (a * f + b * h) % modulus,
            (c * e + d * g) % modulus, (c * f + d * h) % modulus)


def quotient_factors(matrix, size_x, size_y):
    """Smith factors of (Z/size_x + Z/size_y) modulo the matrix image."""
    a, b, c, d = matrix
    # The map must respect the two source relations even when sizes differ.
    assert c * size_x % size_y == 0 and b * size_y % size_x == 0
    columns = ((size_x, 0), (0, size_y), (a, c), (b, d))
    first = 0
    for x, y in columns:
        first = gcd(first, gcd(x, y))
    index = 0
    for (x, y), (z, w) in combinations(columns, 2):
        index = gcd(index, x * w - y * z)
    assert index % (first * first) == 0
    return sorted(s for s in (first, index // first) if s > 1)


def product_quotients(action, roots, size_x, size_y):
    a, b, c, d = action
    product_matrix = (1, 0, 0, 1)
    separate = []
    for root in roots:
        factor = (a - root, b, c, d - root)
        separate.extend(quotient_factors(factor, size_x, size_y))
        product_matrix = multiply(product_matrix, factor, size_x)
    return sorted(separate), quotient_factors(product_matrix, size_x, size_y)


def simultaneous_quotient_replay():
    count = 0
    for prime in (7, 11, 19, 23):
        period = (prime - 1) // 2
        for depth in (1, 2, 3):
            modulus = prime ** depth
            unit = square_generator(prime, depth)
            roots = [pow(unit, -h, modulus) for h in range(1, period)]
            assert len({x % prime for x in roots}) == len(roots)
            x, y = roots[:2]
            # Scalar, mixed tame characters, and a nontrivial wild shear.
            actions = ((x, 0, 0, x), (x, prime, 0, y),
                       (x, prime * x, 0, x), (1, 0, prime, y))
            for size_y in {modulus, prime ** max(1, depth - 1)}:
                for action in actions:
                    for stop in range(1, len(roots) + 1):
                        single, combined = product_quotients(
                            action, roots[:stop], modulus, size_y
                        )
                        assert single == combined
                        count += 1
    # Colliding tame residues need not satisfy (T1), even at depth one.
    unit = square_generator(7, 1)
    repeated = [pow(unit, -h, 7) for h in (3, 6)]
    single, combined = product_quotients((1, 0, 0, 1), repeated, 7, 7)
    assert single == [7, 7, 7, 7] and combined == [7, 7]
    print(f"(T1): {count} matching Smith decompositions at distinct residues; "
          "the deliberate collision gives different groups")


if __name__ == "__main__":
    class_number_replay()
    simultaneous_quotient_replay()
