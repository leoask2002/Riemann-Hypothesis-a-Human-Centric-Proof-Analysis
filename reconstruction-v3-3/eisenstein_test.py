"""Compute generalized Bernoulli residues for potential Eisenstein lifts at 19."""
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod

ELL = 19
K = 13
FACTORS = (7, 11, 43)


def powers(p):
    g = next(a for a in range(2, p) if len({pow(a, k, p) for k in range(p - 1)}) == p - 1)
    return {pow(g, k, p): k for k in range(p - 1)}


def bernoulli():
    values = [Fraction(1)]
    for n in range(1, K + 1):
        values.append(-sum(comb(n + 1, j) * b for j, b in enumerate(values)) / (n + 1))
    return values


def search():
    logs = {p: powers(p) for p in (*FACTORS, ELL)}
    root = next(a for a, k in logs[ELL].items() if k == 1)
    chars = list(product(*(range(gcd(p - 1, ELL - 1)) for p in FACTORS)))
    bs = bernoulli()
    candidates = []
    for exps in chars:
        cond = prod(p for p, e in zip(FACTORS, exps) if e)
        def value(a):
            if gcd(cond, a) > 1:
                return 0
            exponent = sum(x * (18 // gcd(18, p - 1)) * logs[p][a % p]
                           for x, p in zip(exps, FACTORS) if x)
            return pow(root, exponent, ELL)

        if value(-1) != 18:
            continue
        residues = [(comb(K, j) * b.numerator * pow(b.denominator, -1, ELL)
                     * pow(cond, j - 1, ELL)) % ELL for j, b in enumerate(bs)]
        def bval(a):
            return sum(r * pow(a, K - j, ELL) for j, r in enumerate(residues)) % ELL
        bern = sum(value(a) * bval(a) for a in range(1, cond + 1)) % ELL
        if bern == 0:
            candidates.append((exps, cond, value(13), value(169)))
    return candidates


if __name__ == "__main__":
    print(search())
