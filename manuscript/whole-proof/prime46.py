"""Finite checks for prime46.md. No prime number theorem or arithmetic input is tested."""
from math import isqrt, gcd
from fractions import Fraction


def isprime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p) + 1))


def order(p, m):
    assert gcd(p, m) == 1
    x = p % m
    d = 1
    while x != 1 % m:
        x = x * p % m
        d += 1
    return d


def v2(x):
    return (x & -x).bit_length() - 1


def direct(p, a):
    return 1 + sum(2**(j-1) // order(p, 2**j) for j in range(1, a+1))


def grouped(p, a):
    v = max(v2(p-1), v2(p+1))
    return 1 + sum(2**(j-1) if j <= v and p % (2**j) == 1 else
                   2**(j-2) if j <= v else 2**(v-1)
                   for j in range(1, a+1))


def check():
    for a in range(2, 12):
        values = [direct(p, a) for p in range(1, 2**a, 2)]
        assert Fraction(sum(values),len(values)) == Fraction(a*a+3,2)
    count = 0
    for n in (1, 2, 3, 7, 10, 31, 64, 127, 256, 511, 1024):
        for a in range(2, 12):
            for exclude in ({3}, {3, 5, 13}):
                primes = [p for p in range(3,2*n+2,2) if isprime(p) and p not in exclude]
                raw = 0
                levels = [0] * (a+1)
                for p in primes:
                    r = direct(p, a)
                    assert r == grouped(p, a)
                    raw += r * sum(1 for h in range(1,n+1) if (2*h)%(p-1) == 0)
                    b = min(a, max(v2(p-1),v2(p+1)))
                    assert p % (2**b) in (1,2**b-1)
                    assert r <= (a-b+2) * 2**(b-1)
                    levels[b] += r * ((2*n)//(p-1))
                assert raw == sum(levels)
                count += 1

    # F_9 = F_3[z] with z^2 = 1-z.
    z = (0,1)
    powers = [(1,0)]
    for _ in range(8):
        x,y = powers[-1]
        powers.append((y % 3, (x-y) % 3))
    assert len(set(powers[:8])) == 8 and powers[8] == (1,0)
    assert all(powers[i][1] for i in (1,2,6,7))
    assert tuple((powers[2][i]+z[i]-powers[0][i])%3 for i in (0,1)) == (0,0)
    assert tuple((z[i]+powers[3][i])%3 for i in (0,1)) == (2,0)
    print(f'{count} outside lists, 10 exact unit averages and the order-eight trace example passed')


if __name__ == '__main__':
    check()
