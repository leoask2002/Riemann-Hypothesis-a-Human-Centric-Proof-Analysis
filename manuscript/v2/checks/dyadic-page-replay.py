"""Finite checks for the two imaginary branches and the real special values.

Run with Python 3. The examples meet the congruences shown in the report.
They do not implement class field theory or evaluate a Selmer group.
"""

from fractions import Fraction
from math import comb, factorial, isqrt


def is_prime(value):
    return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))


def real_dyadic_order(value, layer):
    modulus = 2 ** (layer + 2)
    power = value % modulus
    order = 1
    while power not in (1, modulus - 1):
        power = power * power % modulus
        order *= 2
        assert order <= 2**layer
    return order


def bernoulli_numbers(maximum):
    numbers = [Fraction(1)]
    for k in range(1, maximum + 1):
        numbers.append(-sum(comb(k+1, i)*b for i, b in enumerate(numbers)) / (k+1))
    return numbers


def legendre(a, prime):
    v = pow(a, (prime-1)//2, prime)
    return -1 if v == prime-1 else v


def quadratic_zeta(q, d, m, bernoulli):
    conductor = q*d
    # L(1-m, chi) from power sums, with D^(m-1) multiplied into B_m(a/D).
    powers = [0] * (m+1)
    for a in range(1, conductor+1):
        chi = legendre(a, q) * legendre(a, d)
        for k in range(m+1):
            powers[k] += chi * a**k
    value = sum(comb(m,i)*bernoulli[i] * conductor**i * powers[m-i]
                for i in range(m+1)) / (-m * conductor)
    return (-bernoulli[m]/m) * value


def v2(integer):
    a = abs(integer)
    assert a
    return (a & -a).bit_length()-1


def siegel_value_at_minus_one(discriminant):
    total = 0
    limit = isqrt(discriminant - 1)
    for b in range(-limit, limit + 1):
        delta = discriminant - b*b
        if delta % 4 == 0:
            n = delta // 4
            total += sum(a for a in range(1, n + 1) if n % a == 0)
    return Fraction(total, 60)


def main():
    cases = [(q,d) for q in range(3, 65, 8) if is_prime(q)
             for d in range(7, 500, 16) if is_prime(d) and (d+1) % q == 0]
    assert (3,23) in cases and (11,263) in cases
    for q,d in cases:
        assert (q*d) % 8 == 5 and (-d) % 8 == 1
        assert legendre(-1,q) == -1
        for j in range(11):
            assert real_dyadic_order(q,j) == 2**j
            assert real_dyadic_order(d,j) == 2**max(0,j-1)
            for m in (2,4,6,8,10):
                modulus = 2 ** (j+3+v2(m))
                difference = (pow(1+2**(j+2), m, modulus)-1) % modulus
                assert v2(difference) == j+2+v2(m)
    numbers = bernoulli_numbers(6)
    assert numbers[2] == Fraction(1,6) and numbers[4] == Fraction(-1,30)
    print("Prime pairs and layer pairs tested:", len(cases), 11*len(cases))
    for q,d in ((3,23),(11,263)):
        for m in (2,4,6):
            value = quadratic_zeta(q,d,m,numbers)
            if m == 2:
                assert value == siegel_value_at_minus_one(q*d)
            denominator = m*(4*q*d)*factorial(m+1)
            assert value and (value * denominator**2).denominator == 1
            valuation = v2(value.numerator)-v2(value.denominator)
            print(f"D={q*d}, m={m}, zeta_F(1-m)={value}, v2={valuation}")


if __name__ == "__main__":
    main()
