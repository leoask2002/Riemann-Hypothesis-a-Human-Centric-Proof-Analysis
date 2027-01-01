"""Finite arithmetic controls for odd-sixteen.md. Uses only the standard library."""
from math import factorial, gcd, isqrt, lcm


def prime(n):
    return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))


def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1


def order(x, m):
    assert gcd(x, m) == 1
    return next(i for i in range(1, m + 1) if pow(x, i, m) == 1)


def bounds(ell, m, o, r, cond, M):
    assert prime(ell) and ell > 2 and (2 * o) % r == 0 and r % ell
    assert m % cond == 0 and ell <= M <= ell * m
    f = order(ell, lcm(4, r))
    n = v2(ell**f - 1)
    assert n == (v2(ell - 1) if f % 2 else v2(ell - 1) + v2(ell + 1) + v2(f) - 1)
    assert 2**n <= f * (ell + 1)
    F = max(16, 8 * (r // gcd(2, r)) * M**2 + 1, 2 * ell * cond * 4**n)
    R = 16 * o * (ell * m)**2 * 4**n
    assert F <= R
    return F, R


def mark(c, m, ell):
    q, d = 11, 23
    assert q % 8 == 3 and d % 16 == 7 and gcd(q*d, m) == 1
    L = lcm(1 << c, m)
    b = next(i * L - 1 for i in range(1, 1000) if prime(i * L - 1))
    assert b % 16 == 15 and b > ell and gcd(b, L*q*d) == 1
    Q = b*b
    assert Q % L == 1 and all(pow(Q, (p-1)//2, p) == 1 for p in (q,d))
    return b


def character_tests():
    # Even dyadic character of conductor 2^c sends the generator 5 to a
    # primitive 2^(c-2)-th root, and -1 to 1. Multiply by the q-quadratic
    # character, trivial at d. Parity is odd and all host conditions hold.
    F, R = bounds(3, 1, 1, 2, 1, 3)
    assert F == 384 <= 2**9 < R == 9216 <= 2**14
    assert 2**8 < F
    b = mark(9, 1, 3)
    c = 14
    h = 1 << (c-2)
    assert pow(5, h, 1 << c) == 1 and pow(5, h//2, 1 << c) != 1
    # Encode residual roots by exponents mod h. At 3 the mod-3
    # cyclotomic character has order 2, so psi and its inverse give
    # the same unordered residual triples globally.
    for j in range(h):
        for z in (0, h//2):
            x, y = (z+j) % h, (z-j) % h
            assert sorted([x, 0, -x % h]) == sorted([y, 0, -y % h])
    assert 1 != (-1) % h
    # For m=7, use a primitive cubic character chi and chi^-1, both
    # multiplied by the same dyadic and q factors. On inertia at 7,
    # their triples are unordered equals. Reduction loses the order-3
    # coordinate since X^3-1=(X-1)^3 in characteristic 3.
    assert order(3, 7) == 6
    for j in range(6):
        assert sorted([j%3, 0, (-j)%3]) == sorted([(-j)%3, 0, j%3])
        assert ((j % 3 == 0) == ((-j) % 3 == 0))
    assert 1 != (-1) % 3 and (-3) % 3 == 3 % 3 == 0
    Fc, Rc = bounds(3, 7, 3, 2, 1, 7)
    assert Fc == 393 <= Rc <= 2**22
    bc = mark(22, 7, 3)
    print('F, R1, b at c=9:', F, R, b)
    print('F, R1, b for cubic twists at c=22:', Fc, Rc, bc)


def grid():
    count = 0
    for ell in range(3, 100, 2):
        if not prime(ell):
            continue
        for o in range(1, 32):
            for r in range(1, 2*o+1):
                if 2*o % r or not r % ell:
                    continue
                for m in (1, 7, 160):
                    # Arithmetic stress tests only. No assertion that
                    # these abstract parameters come from characters.
                    F, _ = bounds(ell, m, o, r, m, ell)
                    assert F <= max(16, 8*o*ell**2+1, 2*ell*m*(4*o*(ell+1))**2)
                    c = (F-1).bit_length()-1
                    a = c + 7
                    ap = min(a, max(2, c-2, v2(m)-2))
                    assert 2**c < F and 2**ap <= max(4, F, m)
                    assert ap+2 >= max(c, v2(m))
                    count += 1
    for n in range(4, 101):
        assert n**(2*n) * 3**n > 8**n * factorial(n)**2
    print('threshold and truncation checks:', count)
    print('Minkowski rational comparison for 4 <= n <= 100 passed')


if __name__ == '__main__':
    character_tests()
    grid()
