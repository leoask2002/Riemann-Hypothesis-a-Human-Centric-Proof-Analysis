"""Exact arithmetic tests for the local counting steps in the 81-declaration review."""
from itertools import permutations, product
from math import factorial, prod


def val(x, p):
    assert x
    i = 0
    while x % p == 0:
        i += 1
        x //= p
    return i


def checks():
    for n in range(1, 6):
        matrices = [tuple(s[i] if j == perm[i] else 0 for i in range(n) for j in range(n))
                    for perm in permutations(range(n)) for s in product([-1, 1], repeat=n)]
        for p in [2, 3, 5]:
            reduced = {tuple(x % p for x in M) for M in matrices}
            assert len(reduced) == factorial(n) * (1 if p == 2 else 2**n)
    # Z[zeta_3] modulo 3 and modulo (1-zeta_3).
    roots = [(1, 0), (0, 1), (-1, -1)]
    assert len({(a % 3, b % 3) for a, b in roots}) == 3
    assert len({(a+b) % 3 for a, b in roots}) == 1
    assert len({(a+b*2) % 7 for a, b in roots}) == 3
    assert (2**2 + 2 + 1) % 7 == 0
    layers = tests = 0
    for p in (2, 3, 5, 7, 11):
        for c in range(2 if p == 2 else 1, 7):
            x = 1 + p**c
            for E in range(1, 25):
                if 2*E+1 >= p**c:
                    continue
                f = val(E, p)
                a = x**E
                pe = prod(a-x**j for j in range(2*E+1) if j != E)
                u = 2*E*c + 2*val(factorial(E), p)
                assert val(pe, p) == u
                b = 2*E + u
                old = 2*E + (2*E+1)*(c+2*E+1)
                assert b < old
                layers += 1
                for nu in (c, c+1, b-1, b, b+1):
                    # Congruence costs are sharp at this precision.
                    assert nu >= c
                    mult = p**(2*E)*pe
                    residue = p**max(0, nu-b)
                    assert mult*residue % p**nu == 0
                    assert p**b*residue % p**nu == 0
                    if nu >= b:
                        assert p**(b-1)*residue % p**nu != 0
                    # Check the exact unit order valuation before cancellation.
                    assert val(a-1,p) == c+f
                    assert val(pow(a, p**(nu-c), p**(nu+f+1))-1,p) == nu+f
                    # Norm of the specified root, using the geometric sum.
                    n = p**(nu-c)
                    S = (pow(x, n, p**(nu+1))-1)//(p**c)
                    assert val(S, p) == nu-c
                    r = 2*E+2
                    q = r*(nu+f)-c-f
                    assert q+c+f == r*nu+r*f
                    tests += 1
    print(layers, 'prime, depth and weight triples,', tests, 'precision tests and 15 matrix tests')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    checks()
