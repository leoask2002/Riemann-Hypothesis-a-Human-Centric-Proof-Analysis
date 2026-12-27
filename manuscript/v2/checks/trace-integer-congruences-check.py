"""Replay the generalized Bernoulli residues and quadratic class numbers in the paper.

Python 3.8+ and standard library only. Both computations work in finite rings.
The first evaluates a scalar character, the second retains both cyclotomic
coordinates until the chosen embedding zeta -> 7 in F_19 is applied.
"""

from fractions import Fraction
from math import comb, gcd, isqrt


P = 19
EXPECTED = {
    11: (1, ((3, 12, 11), (14, 7, 6))),
    179: (5, ((17, 3, 0), (15, 12, 4))),
    183: (8, ((2, 14, 5), (10, 4, 0))),
}


def reduced_forms(d):
    """Primitive positive reduced forms with fundamental discriminant -d."""
    forms = []
    for a in range(1, isqrt(d // 3) + 1):
        for b in range(-a, a + 1):
            c, remainder = divmod(b * b + d, 4 * a)
            if remainder or c < a or gcd(gcd(a, abs(b)), c) != 1:
                continue
            if (abs(b) == a or c == a) and b < 0:
                continue
            forms.append((a, b, c))
    return forms


def jacobi(a, n):
    sign = 1
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if n % 4 == a % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


def bernoulli_numbers(k):
    values = [Fraction(1)]
    for n in range(1, k + 1):
        values.append(-sum(comb(n + 1, i) * values[i] for i in range(n)) / (n + 1))
    return values


def bernoulli_residue(d, k):
    conductor = 301 * d
    s = (k - 1) // 6
    coefs = [comb(k, i) * number * Fraction(conductor) ** (i - 1)
             for i, number in enumerate(bernoulli_numbers(k))]
    residues = [a.numerator * pow(a.denominator, -1, P) % P for a in coefs]
    poly = [sum(c * pow(a, k - i, P) for i, c in enumerate(residues)) % P
            for a in range(P)]
    logs = [{pow(3, j, q): j for j in range(q - 1)} for q in (7, 43)]
    signs = [jacobi(a, d) for a in range(d)]
    scalar = 0
    moments = [0] * 3
    for a in range(1, conductor):
        if gcd(a, conductor) != 1:
            continue
        exponent = s * (logs[0][a % 7] + logs[1][a % 43])
        coefficient = signs[a % d] * poly[a % P]
        scalar += coefficient * pow(7, exponent, P)
        moments[exponent % 3] += coefficient
    # zeta^2 = -1-zeta. A separate integer evaluation uses 7^exponent.
    u, v = ((moments[i] - moments[2]) % P for i in (0, 1))
    assert (u + 7 * v) % P == scalar % P
    return u, v, scalar % P


def main():
    assert pow(7, 3, P) == 1 and 7 != 1
    for d, (class_number, expected) in EXPECTED.items():
        forms = reduced_forms(d)
        values = tuple(bernoulli_residue(d, k) for k in (7, 13))
        if len(forms) != class_number or values != expected:
            raise ValueError((d, forms, values))
        print(f"D=-{d}: h={len(forms)}; B7={values[0]}, B13={values[1]}")
    print("All six residues, both integral-basis coordinates, and three class numbers verified.")


if __name__ == "__main__":
    main()
