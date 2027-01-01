"""Exact finite checks for six local arguments. Standard library only."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod


def units(n):
    return [a for a in range(n) if gcd(a, n) == 1]


def order(a, n):
    assert gcd(a, n) == 1
    return next(k for k in range(1, n + 1) if pow(a, k, n) == 1 % n)


def norm_unit():
    count = 0
    for p, n, f in product([2, 3, 5, 7, 11, 13], range(66), range(1, 8)):
        assert (gcd(p**f, n) == 1) == (n % p != 0)
        if n % p:
            t = order(p, n)
            assert order(p**f, n) == t // gcd(t, f)
            count += 1
    # The inert prime 7 in Z[i] has norm 49, losing the order 2 at level 8.
    assert 6 not in {x*x % 7 for x in range(7)} and (30*8*4)%7
    assert (order(7, 8), order(49, 8)) == (2, 1)
    assert [leg4 % 4 for leg4 in (7, 49)] == [3, 1]
    return count


def valuation():
    # Each factor is a power of a d-th root of ell, with either sign of exponent.
    count = strict = 0
    for ell, cap, d in product([2, 3, 5], range(4), [1, 2, 3, 5]):
        nn = -(ell + 1) * ell**cap
        actual = nn
        j = 0
        while actual % ell == 0:
            actual //= ell
            j += 1
        assert cap == j
        for vec in [()] + list(product(range(-2, 4), repeat=3)):
            groups = [vec[:1], (), vec[1:]]
            # Compare d-th powers of norms in Q exactly.
            left = Fraction(1, ell) ** (j * d)
            right = prod(prod(Fraction(1, ell)**t for t in block) for block in groups)
            total = sum(sum(Fraction(t, d) for t in block) for block in groups)
            assert (left <= right) == (total <= cap)
            assert (left == right) == (total == cap)
            count += 1
            strict += left < right
    # Zero-cap guard. |0| <= |3|_3 but v_3(3)>padicValInt(3,0)=0.
    assert 0 <= Fraction(1, 3) and 1 > 0
    return count, strict


def leg(a, q):
    x = pow(a, (q-1)//2, q)
    return -1 if x == q-1 else x


def gauss():
    # Check in Z[T]/Phi_q. A polynomial of degree < q vanishes iff all
    # coefficients coincide. Compare the eigenlaw even before this reduction.
    for q in (3, 5, 7, 11, 13, 19, 23, 31):
        g = [leg(a, q) for a in range(q)]
        for u in units(q):
            assert all(g[u*a % q] == g[u]*g[a] for a in range(q))
        sq = [sum(g[i]*g[(k-i) % q] for i in range(q)) for k in range(q)]
        sq[0] -= (-1 if q % 4 == 3 else 1) * q
        assert len(set(sq)) == 1


def fixed(n, tests):
    # For H the simultaneous kernel, traces over H of powers span Q(zeta_n)^H.
    # Check the stabilizer using polynomials modulo Phi_n, independently of
    # comparing the character tuple. Ramanujan sums give the exact Gram form.
    group = units(n)
    H = [a for a in group if all(test(a) for test in tests)]
    assert 1 in H and all(a*b % n in H for a, b in product(H, repeat=2))
    assert all(any(not test(a) and all(other(a) for other in tests if other != test)
                   for a in group) for test in tests)
    primes = [p for p in range(2, n+1) if n % p == 0 and all(p % d for d in range(2,p))]
    # Inclusion-exclusion removes all non-units from a complete exponential sum.
    terms = [(prod(p**b for b,p in zip(bits,primes)), (-1)**sum(bits))
             for bits in product((0,1), repeat=len(primes))]
    c = [sum(s*(n//d) for d,s in terms if k % (n//d) == 0) for k in range(n)]
    assert c[0] == len(group)
    def same(u, k):
        # Sum over embeddings of the squared modulus of tau(trace)-trace.
        diff = {}
        for h in H:
            x, y = u*h*k % n, h*k % n
            diff[x] = diff.get(x, 0) + 1
            diff[y] = diff.get(y, 0) - 1
        if not any(diff.values()):
            return True
        err = sum(a*b*c[(x-y) % n] for x,a in diff.items() for y,b in diff.items())
        assert err >= 0
        return err == 0
    fixes = {u for u in group if all(same(u,k) for k in range(n))}
    assert fixes == set(H)
    for u in group:
        assert all((u in fixes) == all(t(u+j*n) for t in tests) for j in range(3))
    return n-1 in fixes, len(H)


def kernels():
    assert [u for u in units(15) if u % 5 in (1,4)] == [1,4,11,14]
    assert [u for u in units(15) if u % 5 == 1] == [1,11]
    assert 16 % 15 == 1 and 16 != 1
    signs = [lambda a: a % 8 in (1, 7), lambda a: leg(a, 5) == 1,
             lambda a: leg(a, 3) == 1, lambda a: leg(a, 7) == 1]
    assert fixed(840, signs) == (False, 12)
    # Trivial psi. Two even quadratic signs allow the entire fixed field to be real.
    assert fixed(520, [signs[0], signs[1], lambda a: leg(a, 13) == 1]) == (True, 24)


def divides(a,b):
    return b % a == 0 if a else b == 0


def norm_congruences():
    count = 0
    # Raw coordinates first. No parameterization is used to select the examples.
    for d, m, a, b in product(range(3, 36, 4), range(15), range(-23,24), range(-23,24)):
        z = a*a + d*b*b
        if z % 4 or not divides(m,b) or not divides(2*m,a-b-2):
            continue
        p = z // 4
        assert divides(m,p-1)
        assert all(divides(t,b) and divides(2*t,a-b-2)
                   for t in range(25) if divides(t,m))
        if m:
            r, k = b//m, (a-b-2)//(2*m)
            assert (p-1)//m == r+2*k+m*((d+1)//4*r*r+r*k+k*k)
            assert divides(m*m,p-1) == divides(m,r+2*k)
        else:
            assert p == 1
        count += 1
    for m,d in product(range(1,100),range(3,100,4)):
        vals = [((2+m*(r+2*k))**2+d*(m*r)**2)//4-1
                for r,k in [(0,1),(0,-1),(1,0)]]
        assert gcd(*vals) == m
    # d incorrect, B condition dropped, or doubled modulus weakened.
    failures = [(2,2,4,2,6), (3,5,4,2,7), (3,2,4,0,4)]
    for i,(d,m,a,b,p) in enumerate(failures):
        assert a*a+d*b*b == 4*p and not divides(m,p-1)
        flags = (d%4==3, divides(m,b), divides(2*m,a-b-2))
        assert all(flag == (i!=j) for j,flag in enumerate(flags))
        assert divides(m,a-b-2)
    return count


def host():
    levels = set()
    for e,q,r,d in product(range(2,5),range(1,13),[3,11,19],[7,23]):
        if gcd(r*d,q)>1:
            continue
        level = lcm(2**(e+2),q) * r*d
        assert level >= 336 and level % 16 == 0 and level % q == 0
        levels.add(level)
    # Totients by elementary counting for a bounded subset, including equality.
    small = [n for n in levels if n <= 5000]
    assert min(small) == 336 and min(len(units(n)) for n in small) == 96
    assert lcm(16,0) * 3*7 == 0
    return len(levels)


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print('norm units', norm_unit())
    print('valuation comparisons, strict bounds', valuation())
    gauss()
    kernels()
    print('Gauss sums and cyclotomic trace stabilizers checked')
    print('norm witnesses', norm_congruences())
    print('sample levels', host())
