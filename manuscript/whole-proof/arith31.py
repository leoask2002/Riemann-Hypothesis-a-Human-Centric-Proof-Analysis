"""Checks for consecutive strict levels. Run with Python 3 and assertions."""
from itertools import product
from math import isqrt


def cyclic():
    """Z-hat acting by u, two local generators mapping to p^i and p^j."""
    tests = drops = 0
    for p, first in [(2, 2), (3, 1), (5, 1)]:
        for a, i, j in product(range(first, first + 2), range(3), range(3)):
            u = 1 + p**a
            local = [(u**(p**k)-1)//(u-1) for k in (i, j)]
            c = a + max(i, j)
            f = []
            previous = 1
            for r in range(c + 2):
                n = p**r
                boundaries = {(u-1)*x % n for x in range(n)}
                local_boundaries = [{(u-1)*q*x % n for x in range(n)}
                                    for q in local]
                strict = [z for z in range(n)
                          if all(q*z % n in B for q, B in zip(local, local_boundaries))]
                order, rem = divmod(len(strict), len(boundaries))
                assert not rem
                drops += order < previous
                previous = order
                # D(A) has representatives with first primitive zero.
                # Enumerate all such pairs killed at the given level.
                rhs = {}
                for m in range(n):
                    value = (u-1)*local[1]*m % n
                    rhs[value] = rhs.get(value, 0) + 1
                size = sum(rhs.get(local[1]*z % n, 0) for z in range(n)
                           if local[0]*z % n == 0)
                correction = min(a+i, r) + min(a+j, r) - min(a, r)
                assert size == order * p**correction
                f.append(size)
                tests += 1
            assert all(x*z <= y*y for x, y, z in zip(f, f[1:], f[2:]))
            assert f[-1] == f[-2] == p**(a+i+j)
    assert drops > 0
    return tests, drops


def pullbacks():
    """Test actual sets for D = Z/p^a x Z/p^b and every cyclic kernel."""
    tests = early = 0
    for p in (2, 3, 5):
        for a, b in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2)]:
            n, m = p**a, p**b
            def power(k, x):
                return (p**k*x[0] % n, p**k*x[1] % m)
            D = list(product(range(n), range(m)))
            kernels = {frozenset((i*x % n, i*y % m) for i in range(n))
                       for x, y in D}
            for C in kernels:
                c = next(k for k in range(a+1) if p**k == len(C))
                # Work in D with inverse images of P_r under D -> D/C.
                P = []
                for r in range(a+1):
                    P.append({((x+u) % n, (y+v) % m)
                              for x, y in D if power(r, (x, y)) == (0, 0)
                              for u, v in C})
                P.extend([set(D)]*(a+1))
                for r in range(a+1):
                    if r < c:
                        early += P[r+1] == P[r] and len(P[r]) < len(D)
                        continue
                    assert (P[r+1] == P[r]) == (len(P[r]) == len(D))
                    for j in range(a+1):
                        assert P[r+j] == {x for x in D if power(j, x) in P[r]}
                        tests += 1
    assert early > 0
    return tests, early


def test341():
    p, D = 13, 341
    assert D == 11*31 and D % 8 == 5 and D < 20**2
    assert all(all((x*x-D) % q for x in range(q)) for q in (3, 7))
    assert 19**2-D == 4*5
    assert 17**2-D == -4*p
    solutions = []
    for y, delta in product(range(1, 16), [-4, 4]):
        x = isqrt(D*y*y+delta)
        if x*x == D*y*y+delta:
            solutions.append((x, y, delta))
    assert solutions == [(277, 15, 4)]
    n = p**3
    roots = [x for x in range(n) if (x*x-D) % n == 0]
    assert roots == [615, 1582]
    epsilon = [(277+15*x)*pow(2, -1, n) % n for x in roots]
    pi = [(17+x)*pow(2, -1, n) % n for x in roots]
    assert [pow(x, 12, n) for x in epsilon] == [2029, 170]
    assert [pow(x, 12, n) for x in pi if x % p] == [1860]
    assert all((x-1) % p**2 == 0 and (x-1) % p**3 for x in (2029, 170, 1860))
    # Compute local Kummer images directly at the actual weights.
    tests = 0
    for b, s in product(range(2, 9), (1, 2)):
        h = 12*p**(b-1)
        N, R = p**(b+s), p**s
        def boundary(x):
            z = (pow(x, -h, N)-1) % N
            assert z % (p**b) == 0
            return z // (p**b)
        assert boundary(1+p) % p
        # Each Hensel lift is used to evaluate the generators to full precision.
        vals = {}
        for r in roots:
            x = r
            for j in range(3, b+s):
                [x] = [y for i in range(p) if ((y := x+i*p**j)**2-D) % p**(j+1) == 0]
            vals[r] = ((277+15*x)*pow(2, -1, N) % N, (17+x)*pow(2, -1, N) % N)
        e1, e2 = [boundary(v[0]) for v in vals.values()]
        [unit] = [boundary(v[1]) for v in vals.values() if v[1] % p]
        assert (e1+e2) % R == 0
        # The other value for pi is opposite by its norm -13.
        allowed = {(x-y) % R for x, y in product(range(R), repeat=2)
                   if (e1*x+e2*y) % R == 0 and unit*(x-y) % R == 0}
        assert allowed == {x for x in range(R) if p*x % R == 0}
        assert len(allowed) == 13
        tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print("Cocycle levels, raw order drops", cyclic())
    print("Pullbacks, premature equalities", pullbacks())
    print("Conductor 341 weight and precision pairs", test341())
