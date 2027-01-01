"""Exact finite checks on the numerical projection in tie49.md. Standard library."""
from itertools import product
from math import gcd, isqrt


def primes(n):
    return [p for p in range(3, n+1, 2)
            if all(p % r for r in range(3, isqrt(p)+1, 2))]


def leg(a, p):
    assert a % p
    return 1 if pow(a, (p-1)//2, p) == 1 else -1


def bit(s):
    assert s in (-1, 1)
    return int(s != 1)


def lift(x, m, y, d):
    """The unit with residues x mod m and y mod d."""
    x %= m
    w = x + m * ((y-x) * pow(m, -1, d) % d)
    assert 0 <= w < m*d and gcd(w, m*d) == 1
    assert w % m == x % m and w % d == y
    return w


def test():
    for s, t in product((-1, 1), repeat=2):
        assert bit(s) == (1-s)//2 == int(s < 0)
        assert bit(s*t) == (bit(s)+bit(t)) % 2
    ps = primes(160)
    cases = 0
    for d, q in product(ps, repeat=2):
        if d % 16 != 7 or q % 8 != 3 or leg(-d, q) != 1:
            continue
        r = next(p for p in ps if p not in (d, q) and leg(-d, p) == 1)
        for e, odd in product(range(2, 13), (1, r*r)):
            tower = 2**(e+2)
            m = tower * odd * q
            assert any(x*x % tower == -d % tower for x in range(1, tower, 2))
            assert any(x*x % odd == -d % odd for x in range(odd))
            for p in (2, q, r):
                assert bit(leg(p, d)) == 0
            # Use the model q-sign (u/q) only in this test, never as a HostRaw axiom.
            local = {lift(1, m, a, d) for a in range(1, d)}
            assert {(bit(leg(u, d)), bit(leg(u, q))) for u in local} == {(0, 0), (1, 0)}
            w = lift(d, m, 1, d)
            alt = lift(d, m, d-1, d)
            assert (bit(leg(w, d)), bit(leg(w, q))) == (0, 1)
            assert (bit(leg(alt, d)), bit(leg(alt, q))) == (1, 1)
            assert alt * pow(w, -1, m*d) % (m*d) in local
            power = 1
            for j in range(1, 2**(e-1)+1):
                power = power*w % tower
                if power in (1, tower-1):
                    break
            assert power == 1 and j == 2**(e-1)
            cases += 1
    assert cases > 0
    print(f"4 sign pairs and {cases} admissible numerical tuples passed")


if __name__ == "__main__":
    test()
