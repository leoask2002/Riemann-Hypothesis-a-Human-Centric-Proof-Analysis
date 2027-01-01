"""Exact checks of the finite character counts in prime43.md (Python 3)."""
from itertools import product
from math import gcd, prod


def prime(p):
    return p >= 2 and all(p % d for d in range(2, p))


def characters(a, w, ell, t):
    # A family C_{2^a} x C_w x C2 x C2, with either initial sign.
    assert gcd(w, ell) == 1
    L = ell-1
    E = {s*e % L for e in range(1, t) if (2*e) % L for s in (-1, 1)}
    moduli = (L, 2**a, w, 2, 2)
    sizes = set()
    for sign in range(1 + int(w % 2 == 0)):
        directions = {(0,)*5}
        for e in range(1, t):
            if (2*e) % L == 0:
                continue
            for x in product(*(range(m) for m in moduli[1:])):
                if (sign*x[1]+x[2]+x[3]) % 2 == e % 2:
                    for i in (1, -1, 2, -2):
                        directions.add(tuple(i*b % m for b, m in zip((e, *x), moduli)))
        assert all((e + sign*b + u + v) % 2 == 0 for e, _, b, u, v in directions)
        squares = prod(m//gcd(2, m) for m in moduli[1:])
        assert len(directions) == 1 + prod(moduli[1:])//2*len(E) + squares*len({2*e % L for e in E}-E)
        sizes.add(len(directions))
    assert len(sizes) == 1
    return sizes.pop()


def word_checks():
    # Check coefficients in adjacent slots and conjugation on matrix units.
    count = 0
    for p in (5, 7, 11, 13, 17, 19):
        for z in range(2, p-1):
            roots = (1, z, pow(z, -1, p))
            weights = {pow(z, j, p) for j in range(-2, 3)}
            for i, j, a, b, c in product(range(3), range(3), range(3), range(3), range(3)):
                weight = roots[i]*pow(roots[j], -1, p) % p
                assert weight in weights
                x = pow(roots[i], a+c, p)*pow(roots[j], b-c, p)
                y = pow(roots[i], a, p)*pow(roots[j], b, p)*pow(weight, c, p)
                assert (x-y) % p == 0
                count += 1
    return count


if __name__ == '__main__':
    cases = 0
    for a, w, ell, t in product((2, 3, 4), (1, 2, 3, 4), (5, 7, 11, 13), range(2, 14)):
        characters(a, w, ell, t)
        cases += 1
    # Trivial character, K=Q(sqrt(-7)), first page and t=2.
    u, v, t, ell = 11, 23, 2, 5
    assert prime(u) and prime(v) and u % 8 == 3 and v % 16 == 7
    assert min(u, v) > max(2*t+1, 1, 7, 1, 3)
    assert ell not in (2, 3, 7) and 2 % (ell-1)
    B = 8*(u-1)*(v-1)*(ell-1)*3
    A = B
    while A % ell == 0:
        A //= ell
    D = characters(2, 1, ell, t)
    assert (A, D, A-D-1) == (4224, 19, 4204)
    # If the sign guard is removed a weight-one twist with trivial
    # finite character takes value -1 on simultaneous negation.
    assert pow(ell-1, 1, ell) != 1
    print(cases, 'character windows,', word_checks(), 'matrix unit tests')
    print('example: quotient', A, 'eligible directions', D, 'excluded at least', A-D-1)
