"""Exact finite checks for the character-window chapter. Python standard library only.

Run with python character-window-check.py. All lengths use normalized p-adic
valuation. The Iwasawa modules below are algebraic examples, not field data.
"""

from fractions import Fraction
from math import factorial, gcd, inf, isqrt, lcm


def valuation(value, prime):
    if not value:
        return inf
    value = Fraction(value)

    def multiplicity(integer):
        integer = abs(integer)
        count = 0
        while integer % prime == 0:
            count += 1
            integer //= prime
        return count

    return multiplicity(value.numerator) - multiplicity(value.denominator)


def specialization(weight, prime):
    return Fraction(1, (1 + prime) ** weight) - 1


def integer_log(bound, prime):
    exponent = 0
    while bound >= prime:
        exponent += 1
        bound //= prime
    return exponent


def check_presentations():
    """One free and one finite summand, compared with a finite kernel count."""
    presentations = 0
    used_both_minors = set()
    strict_truncations = 0
    for prime in (5, 7):
        bound = 4 * prime**2
        weights = list(range(1, bound + 1, prime - 1))
        s = {h: specialization(h, prime) for h in weights}
        for ka in weights[:5]:
            for kb in weights[:5]:
                for torsion_order in (1, 2, 3):
                    a = s[ka] + prime**7
                    b = s[kb] + prime**9
                    modulus = prime**torsion_order
                    # Relations are (T-a,1), (0,T-b), (0,p^torsion_order).
                    # The mixed entry 1 maps the free generator into torsion.
                    # The two nonzero full minors have the following anchor costs.
                    first = valuation(a*b, prime)
                    second = torsion_order + valuation(a, prime)
                    anchor = min(first, second)
                    use_finite_minor = second < first
                    used_both_minors.add(use_finite_minor)
                    roots = (a,) if use_finite_minor else (a, b)
                    exceptional = {
                        max(weights, key=lambda h: valuation(s[h] - root, prime))
                        for root in roots if valuation(root, prime) >= 1
                    }
                    assert len(exceptional) <= anchor
                    lengths = {}
                    for h, point in s.items():
                        ma = valuation(point - a, prime)
                        mb = valuation(point - b, prime)
                        fitting_length = min(ma + mb, ma + torsion_order)
                        # Independent index computation by projection onto the
                        # free summand. The remaining cokernel has the size of
                        # the kernel of multiplication by point-b on Z/modulus.
                        product = (point - b) % modulus
                        action = product.numerator * pow(product.denominator, -1, modulus)
                        finite_kernel = sum(action * x % modulus == 0 for x in range(modulus))
                        lengths[h] = ma + valuation(finite_kernel, prime)
                        assert lengths[h] == fitting_length
                        if ma + mb > fitting_length:
                            strict_truncations += 1
                    for k in exceptional:
                        # This is the exact factorial valuation in the sum proof.
                        j = weights.index(k)
                        observed = sum(valuation(h - k, prime) for h in weights if h != k)
                        assert observed == valuation(factorial(j)*factorial(len(weights)-1-j), prime)
                    remaining = [value for h, value in lengths.items() if h not in exceptional]
                    assert max(remaining) <= anchor * (1 + integer_log(bound, prime))
                    assert sum(remaining) <= len(weights) * Fraction(prime, prime-1) * anchor
                    presentations += 1
    assert used_both_minors == {False, True} and strict_truncations > 0
    return presentations, strict_truncations


def depth_profile(depth, prime=5, central_weight=41, last_weight=97):
    """Exact valuations for the scalar module drawn in the illustration."""
    root = specialization(central_weight, prime) + prime**depth
    return {
        h: valuation(specialization(h, prime) - root, prime)
        for h in range(1, last_weight + 1, prime-1)
    }


def check_profile():
    low, high = depth_profile(4), depth_profile(9)
    assert low[41] == 4 and high[41] == 9
    nearby = {h: depth for h, depth in high.items() if h != 41}
    assert all(low[h] == value == 1 + valuation(h-41, 5) for h, value in nearby.items())
    assert sorted(set(nearby.values())) == [1, 2]
    assert sum(nearby.values()) == 24 + valuation(factorial(10)*factorial(14), 5) == 28
    # The two roots of T^2-5 have valuation 1/2. Their combined cost
    # is exactly one at every integral specialization in 5 Z_5.
    for h in high:
        assert valuation(specialization(h, 5)**2 - 5, 5) == 1
    return sum(nearby.values())


def generator(prime):
    if prime == 1:
        return 0
    return next(g for g in range(2, prime)
                if len({pow(g, j, prime) for j in range(prime-1)}) == prime-1)


def character_values(two_exponent, two_order, odd_prime, odd_order, sign_character=False):
    """Table of character values as exact residue exponents modulo order."""
    two_modulus = 2**two_exponent
    order = lcm(two_order, odd_order, 2 if sign_character else 1)
    # The value on 5 generates the subgroup of order two_order.
    dyadic = {}
    for j in range(max(1, two_modulus//4)):
        for sign in (1, -1):
            minus = order//2 if sign_character and sign == -1 else 0
            dyadic[sign*pow(5, j, two_modulus) % two_modulus] = ((order//two_order)*j + minus) % order
    primitive = generator(odd_prime)
    odd = {pow(primitive, j, odd_prime): (order//odd_order)*j % order
           for j in range(max(1, odd_prime-1))}
    modulus = lcm(8, two_modulus*odd_prime)
    values = {a: (dyadic[a % two_modulus] + odd[a % odd_prime]) % order
              for a in range(3, modulus, 8) if gcd(a, odd_prime) == 1}
    return modulus, order, values


def masks(exponent, order):
    split = frozenset(j for j in range(order) if 2*exponent*j % order == 0)
    inert = (frozenset(j for j in range(order) if 2*exponent*j % order == order//2)
             if order % 2 == 0 else frozenset())
    return split, inert


def check_classification():
    tested = 0
    for s in range(1, 7):
        for t in range(max(0, s-2) + 1):
            for m in (1, 5, 7, 13, 17):
                for odd_order in range(1, max(2, m)):
                    if m > 1 and (m-1) % odd_order:
                        continue
                    for sign_character in ((False, True) if s >= 2 else (False,)):
                        _, order, values = character_values(s, 2**t, m, odd_order, sign_character)
                        v = valuation(odd_order, 2)
                        stride = 1 if t <= v else 2**max(0, t-1)
                        tables = [masks(a, order) for a in set(values.values())]
                        assert max(len(mask) for pair in tables for mask in pair) == order//stride
                        split = frozenset(range(0, order, stride))
                        assert any(pair[0] == split for pair in tables)
                        if stride > 1:
                            inert = frozenset(range(stride//2, order, stride))
                            assert any(pair[1] == inert for pair in tables)
                            total = split | inert
                        else:
                            total = split
                        assert frozenset().union(*(mask for pair in tables for mask in pair)) == total
                        tested += 1
    return tested


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def first_witness(modulus, order, values, sign, expected):
    """Check actual primes as well as CRT residues; p_K=7 and ell=11."""
    for q in range(3, 100_000, 8):
        if q % 11 != 1 or not is_prime(q) or gcd(q, 7*modulus) != 1:
            continue
        delta = 1 if pow(q, 3, 7) == 1 else -1
        actual = masks(values[q % modulus], order)[delta == -1]
        if delta == sign and actual == expected:
            return q
    raise AssertionError("missing example prime")


def dyadic_examples():
    examples = []
    for odd_prime, odd_order, delta, expected in (
        (1, 1, 1, {0, 4}), (1, 1, -1, {2, 6}), (17, 8, 1, set(range(8))),
    ):
        modulus, order, values = character_values(5, 8, odd_prime, odd_order)
        q = first_witness(modulus, order, values, delta, frozenset(expected))
        examples.append((modulus, q, delta, tuple(sorted(expected))))
    return examples


if __name__ == "__main__":
    total, truncations = check_presentations()
    print(f"{total} mixed free/finite presentations passed; {truncations} strict finite caps.")
    print(f"Excluding h=41, the plotted 5-adic lengths sum to {check_profile()}.")
    print(f"{check_classification()} dyadic and odd-character specifications agree with (3) and (4).")
    for modulus, q, delta, exponents in dyadic_examples():
        print(f"M={modulus}, q={q}, delta={delta:+d}: covered exponents {exponents}")
