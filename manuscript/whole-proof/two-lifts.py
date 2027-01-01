"""Finite checks for the two-lift CountI reduction. Run with Python 3.10+."""
from math import gcd, isqrt, lcm

if not __debug__:
    raise SystemExit("Enable assertions")


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def first(lo, cond=lambda n: True):
    n = lo
    while not (cond(n) and prime(n)):
        n += 1
    return n


def factors(n):
    out = set()
    d = 2
    while d * d <= n:
        if n % d == 0:
            out.add(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


def odd(n):
    while n % 2 == 0:
        n //= 2
    return n


def field(m, o):
    k = first(7, lambda p: p % 4 == 3 and m % p != 0)
    p1 = first(3, lambda p: (p - 1) % odd(o) == 0 and (2*m*k) % p != 0)
    # Minkowski gives norm < 3 for -7 and -11. At -7 it gives < 2,
    # and at -11 the prime 2 is inert, so there is no ideal of norm 2.
    assert k in (7, 11)
    return k, p1, {3} | (factors(o*m*k*p1) - {2})


def lift(m, o, s):
    k = field(m, o)[0]
    a = 2*m*s*k
    assert prime(s) and s > 2 and gcd(s, o) == 1
    b = first(s + 1, lambda p: (p - 1) % s == 0 and a % p != 0)
    a = next(a*j for j in range(1, b) if a*j % b != 1 and pow(a*j, s, b) == 1)
    assert ((a**s-1)//(a-1)) % b == 0 and a % b
    j, p1, exceptional = field(m*b, o*s)
    assert j == k and p1 > s and p1 % s == 1
    assert not (exceptional - field(m, o)[2] - {b, s, p1})
    # Characters of orders o and s on independent cyclic generators,
    # with values encoded as exponents modulo os. No rounding of roots.
    size = o*s
    assert gcd(o, s) == 1
    if m > 1:
        assert prime(m) and (m-1) % o == 0 and o > 1
    else:
        assert o == 1
    for u in range(o):
        for v in range(s):
            assert ((s*u + o*v) % size == 0) == (u == v == 0)
    # Pullback along C_o x C_s -> C_o preserves values on -1.
    parity = ((m-1)//2) % o
    assert ((b-1)//2) % s == 0 and (s*parity + o*((b-1)//2)) % size == s*parity
    return b, p1, exceptional


# Two arbitrary cubic lifts can lose the same eligible prime.
assert field(1, 1) == (7, 3, {3, 7})
for b in (19, 31):
    assert prime(b) and (b-1) % 3 == 0 and field(b, 3)[1] == 13
assert 13 not in field(1, 1)[2] and 2 % 12
for b in range(13, 500, 3):
    if prime(b):
        assert 13 in field(b, 3)[2]
# The prime divisor can change pK if it is allowed to equal pK.
assert ((6*5)**2 + 6*5 + 1) % 7 == 0
assert field(5, 4)[0] == 7 and field(35, 12)[0] == 11

checked = [0, 0]
samples = [(1, 1), (5, 4), (7, 2), (13, 4), (17, 16), (41, 8), (97, 32)]
for m, o in samples:
    assert odd(o) == 1
    pk, p1, P = field(m, o)
    s1 = 3
    b1, p11, P1 = lift(m, o, s1)
    s2 = first(max(P1) + 1)
    b2, p12, P2 = lift(m, o, s2)
    assert P1 & P2 <= P
    # Sample lifted CountI thresholds and exponents. Choose the original
    # thresholds and exponent before choosing hosts or finite sets.
    T = max(11, 17, 19, 23, pk, m*b1, m*b2, o*s1, o*s2, p11, p12)
    R = first(T + 1)
    R2 = first(R + 1)
    for C1, C2 in ((0, 0), (1, 2), (5, 3)):
        k = 0
        while 16**k < b1**C1 + b2**C2:
            k += 1
        C = max(C1, C2) + k
        for a, t in ((2, 2), (4, 11), (9, 26)):
            lo = 1 + max(R2, m, o, pk, p1, 2*t + 1)
            q = first(lo, lambda p: p % 8 == 3)
            d = first(lo, lambda p: p % 16 == 7)
            N = lcm(2**(a+2), m)*q*d
            assert N % 16 == 0 and q != d
            for b in (b1, b2):
                assert gcd(q*d, m*b) == 1 and N % b
                assert lcm(2**(a+2), m*b)*q*d == b*N
            assert (b1*N*t)**C1 + (b2*N*t)**C2 <= (N*t)**C
            # Include coefficient primes dividing the original host level.
            candidates = {q, d} | P1 | P2 | {p for p in range(3, 103) if prime(p)}
            for e in range(1, t):
                S = {p for p in candidates - P if 2*e % (p-1)}
                S1, S2 = S - P1, S & P1
                assert not S2 & P2 and S1 | S2 == S and {q, d} <= S
                for i, (sub, s, b, p) in enumerate(((S1, s1, b1, p11), (S2, s2, b2, p12))):
                    checked[i] += len(sub)
                    assert p >= 7 and p not in sub and (30*b*N*pk) % p
                    assert all((2**(a+2)*o*s) % ell for ell in sub)
assert min(checked) > 0
print(len(samples), "original characters;", checked, "eligible prime occurrences in the two buckets")
print("Both failure controls reproduced. No Selmer lengths or CountI estimates computed.")
