"""Check the normalized odd theta coefficients at the finite specializations."""
from fractions import Fraction
from itertools import product


def valuation(number, prime):
    if number == 0:
        return float("inf")

    def order(integer):
        exponent = 0
        while integer % prime == 0:
            integer //= prime
            exponent += 1
        return exponent

    number = Fraction(number)
    return order(number.numerator) - order(number.denominator)


def theta_factor(t, length):
    """Coefficients of q^(-1/8) theta with t=exp(pi i z)."""
    result = [Fraction(0)] * length
    a = 1
    while (a*a - 1)//8 < length:
        sign = 1 if a % 4 == 1 else -1
        result[(a*a - 1)//8] = sign * (t**a - t**(-a))
        a += 2
    return result


def convolution(left, right):
    return [sum(left[j]*right[k-j] for j in range(k+1))
            for k in range(len(left))]


def check_history():
    length = 12
    cases = 0
    for prime, depth, steps in product((3, 5, 7, 19), (1, 2), range(1, 7)):
        coefficients = [Fraction(1)] + [Fraction(0)] * (length-1)
        expected = 0
        for i in range(steps):
            b = depth + i % 2
            t = Fraction(1 + prime**b)
            assert valuation(t - 1/t, prime) == b
            coefficients = convolution(coefficients, theta_factor(t, length))
            expected += b
        actual = [valuation(c, prime) for c in coefficients]
        assert actual[0] == min(actual) == expected
        cases += 1
    example = (Fraction(6)-Fraction(1, 6)) * (Fraction(26)-Fraction(1, 26))
    assert valuation(example, 5) == 3
    assert valuation(Fraction(3)-Fraction(1, 3), 2) == 3
    print(f"{cases} odd-prime specializations through q^{length-1} verified.")
    print("Two coordinates at 5 give valuation 3; the odd-prime assumption matters at 2.")


if __name__ == "__main__":
    check_history()
