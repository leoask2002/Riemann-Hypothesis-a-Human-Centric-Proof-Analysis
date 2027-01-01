"""Integer checks on unramified quotients for the congruence in frob45.md."""
from itertools import product
from math import gcd


def layer(f):
    # t^f=2, f=2 or 4. A root mod 5 has order 4f, of residue degree f.
    assert next(i for i in range(1, f+1) if pow(5, i, 4*f) == 1) == f
    precision = 11
    modulus = 5**precision
    one = (1,) + (0,)*(f-1)
    z = (0,)*f
    t = (0, 1) + (0,)*(f-2)

    def mul(a, b):
        c = [0]*f
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[(i+j) % f] += x*y*(2 if i+j >= f else 1)
        return tuple(a % modulus for a in c)

    def power(a, n):
        c = one
        while n:
            if n % 2:
                c = mul(c, a)
            a = mul(a, a)
            n //= 2
        return c

    def combine(a, c, b):
        return tuple((x+c*y) % modulus for x, y in zip(a, b))

    def val(a):
        # precision means zero in this quotient.
        n = gcd(*a, modulus)
        return next(i for i in range(precision+1) if 5**i == n)

    root = pow(2, (4//f)*5**(precision-1), modulus)
    assert pow(root, f, modulus) == 1 and pow(root, f//2, modulus) != 1

    def phi(a, s):
        return tuple(x*pow(root, j*(s % f), modulus) % modulus for j, x in enumerate(a))

    assert val(combine(phi(t, 1), -1, power(t, 5))) >= 1
    assert val(combine(phi(t, 1), -1, power(t, 5**f))) == 0
    count = wraps = 0
    for index, raw in enumerate(product(range(5), repeat=f)):
        teich = power(raw, 5**(f*precision))
        assert val(combine(teich, -1, raw)) >= 1
        assert power(teich, 5**f) == teich
        assert phi(teich, 1) == power(teich, 5)
        u = combine(one, index+1, t)
        assert val(u) == 0
        for s, d in [(-f-1, 0), (-1, 1), (0, 1), (f-2, f-1), (1, 2*f)]:
            assert phi(phi(teich, s), d) == phi(teich, s+d)
            assert power(phi(teich, s), 5**d) == phi(teich, s+d)
            for r in [1, 2, 3]:
                a = combine(teich, 5**r, u)
                error = combine(power(phi(a, s), 5**d), -1, phi(a, s+d))
                assert val(error) == (r if d else precision)
                if d:
                    assert val(combine(error, 5**r, phi(u, s+d))) >= min(precision, r+d)
                count += 1
                wraps += s // f != (s+d) // f
    return count, wraps


def segments(f):
    tests = wrap = 0
    for mask in range(1, 2**f):
        points = [a for a in range(f) if (mask >> a) % 2]
        starts = [a for a in points if a % 2 == 0]
        for j, s in enumerate(starts):
            gap = (starts[(j+1) % len(starts)]-s) % f or f
            for a in points:
                d = (a + f - s) % f
                if a % 2 and 0 < d < gap:
                    assert (s+d) % f == a
                    assert d % 2 == 1 and s+d < 2*f
                    tests += 1
                    wrap += s+d >= f
    return tests, wrap


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print('Witt tests and crossings', [layer(f) for f in (2, 4)])
    print('segment tests and crossings', [segments(f) for f in (2, 4, 6, 8, 10)])
