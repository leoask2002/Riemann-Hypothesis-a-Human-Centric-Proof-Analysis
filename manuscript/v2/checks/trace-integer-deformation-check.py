"""Replay the marked-trace checks in Python 3, using only its standard library."""

from collections import Counter
from fractions import Fraction
from math import comb, gcd


PRIME = 19


def check_level_seven():
    assert pow(-11 % 31, 15, 31) == 1
    assert pow(-4 % PRIME, 9, PRIME) == PRIME - 1
    # In F_19[x]/(x^2+4), x^19=(-4)^9*x=-x.  A scalar of order
    # dividing 42 has odd-order image under every even exponent.
    assert 42 // gcd(42, 2) == 21
    for degree in range(1, 60, 2):
        assert (42 // gcd(42, PRIME**degree - 1)) % 2 == 1
    print("31 splits in Q(sqrt(-11)); the level-seven trace forces even residue degree.")


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return tuple(x % PRIME for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def matrix_power(matrix, exponent):
    result = (1, 0, 0, 1)
    while exponent:
        if exponent & 1:
            result = multiply(result, matrix)
        matrix = multiply(matrix, matrix)
        exponent //= 2
    return result


def trace(matrix):
    return (matrix[0] + matrix[3]) % PRIME


def check_class_masses():
    group = []
    for a in range(PRIME):
        for b in range(PRIME):
            for c in range(PRIME):
                if a:
                    group.append((a, b, c, (1+b*c)*pow(a, -1, PRIME) % PRIME))
                elif -b*c % PRIME == 1:
                    group.extend((a, b, c, d) for d in range(PRIME))
    size = PRIME * (PRIME**2 - 1)
    assert len(group) == size
    prime_free = size // PRIME
    exponent = PRIME * pow(PRIME, -1, prime_free)
    traces = Counter()
    representatives = {}
    for matrix in group:
        semisimple = matrix_power(matrix, exponent)
        value = trace(matrix)
        assert value == trace(semisimple)
        traces[value] += 1
        representatives.setdefault(value, semisimple)
    # For regular semisimple SL_2(F_q) elements the trace determines
    # the class. At traces +/-2 the semisimple part is central.
    for value, representative in representatives.items():
        centralizer = [g for g in group if multiply(g, representative) == multiply(representative, g)]
        unipotents = sum(trace(g) == 2 for g in centralizer)
        assert Fraction(traces[value], size) == Fraction(unipotents, len(centralizer))
    assert traces[2] == traces[PRIME - 2] == PRIME**2
    print("D3 verified on all 6,840 elements and 19 semisimple classes of SL_2(F_19).")


def bernoulli_numbers(maximum):
    numbers = [Fraction(1)]
    for degree in range(1, maximum + 1):
        numbers.append(-sum(comb(degree+1, k)*b for k, b in enumerate(numbers)) / (degree+1))
    return numbers


def cubic_logs(prime):
    logs = {pow(3, j, prime): j % 3 for j in range(prime - 1)}
    assert len(logs) == prime - 1
    return logs


def critical_residue(weight, numbers):
    conductor = 7 * 43 * 179
    p_part = 1
    multiple = weight
    while multiple % PRIME == 0:
        p_part *= PRIME
        multiple //= PRIME
    # One extra p accommodates the von Staudt denominator of B_j.
    clearing = p_part * PRIME
    modulus = PRIME * clearing
    zeta = pow(7, modulus//PRIME, modulus)
    assert zeta % PRIME == 7 and pow(zeta, 3, modulus) == 1
    logs7, logs43 = cubic_logs(7), cubic_logs(43)
    squares = {k*k % 179 for k in range(1, 179)}
    weights = Counter()
    for a in range(1, conductor + 1):
        if gcd(a, conductor) == 1:
            exponent = (logs7[a % 7] + logs43[a % 43]) % 3
            sign = 1 if a % 179 in squares else -1
            weights[a % modulus] += sign * pow(zeta, exponent, modulus)
    moments = [0] * (weight + 1)
    for a, character_sum in weights.items():
        power = 1
        for k in range(weight + 1):
            moments[k] += power * character_sum
            power = power*a % modulus
    scaled = 0
    for j in range(weight + 1):
        coefficient = Fraction(clearing*comb(weight, j), weight) * numbers[j]
        scaled += (coefficient.numerator * pow(coefficient.denominator, -1, modulus)
                   * pow(conductor, j-1, modulus) * moments[weight-j])
    scaled %= modulus
    assert scaled % clearing == 0
    return scaled // clearing


if __name__ == "__main__":
    check_level_seven()
    check_class_masses()
    weights = (7, 25, 43, 133)
    numbers = bernoulli_numbers(max(weights))
    assert numbers[:3] == [1, Fraction(-1, 2), Fraction(1, 6)]
    for weight in weights:
        residue = critical_residue(weight, numbers)
        assert residue == 0
        print(f"D=179, B_{{{weight},eta}}/{weight} modulo 19 = {residue}")
