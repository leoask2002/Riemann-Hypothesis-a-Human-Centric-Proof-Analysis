"""Exact finite controls for host-transfer.md. Standard Python 3 only."""
from itertools import product
from math import gcd
from fractions import Fraction


def cyclic_controls():
    tests = 0
    for p, k, s in product((2, 3, 5), range(5), range(1, 4)):
        D, n = 2**k, p**s
        for g in range(n):
            if pow(g, D, n) != 1:
                continue
            norm = sum(pow(g, j, n) for j in range(D)) % n
            cycles = {a for a in range(n) if norm*a % n == 0}
            boundaries = {(g-1)*a % n for a in range(n)}
            assert boundaries <= cycles
            # Z^1/B^1 from generator values and the norm equation.
            assert len(cycles) % len(boundaries) == 0
            size = len(cycles)//len(boundaries)
            assert size <= gcd(n, D) and D % size == 0
            if p != 2:
                assert size == 1
            if p == 2 and g == 1:
                assert size == gcd(n, D)
            tests += 1
    # Killing by D need not bound the order without the cyclicity conditions.
    # Hom(C2 x C2,C2) and Hom(C2,C2 x C2) both have order four.
    assert len(list(product(range(2), repeat=2))) == 4
    return tests


def prime_controls():
    count = 0
    primes = [2, 3, 5, 7]
    for a, b in product(range(2, 9), repeat=2):
        if b < a:
            continue
        for k in range(b-a+1):
            for T in range(1, 7):
                for t in range(1, T+1):
                    for keep in product((False, True), repeat=len(primes)):
                        S = [p for p, yes in zip(primes, keep) if yes]
                        # Upper envelope of possible lower-field lengths.
                        up = lambda p, h: (p+3*h+T) % 4
                        top = lower = 1
                        for p in S:
                            top *= p**sum(up(p,h) for h in range(1,T))
                            lower *= p**sum(up(p,h) + (k if p == 2 else 0)
                                            for h in range(1,t))
                        assert top * (2**(k*(t-1)) if 2 in S else 1) % lower == 0
                        assert top * 2**(b*(T-1)) % lower == 0
                        count += 1
    # A top bound exactly exhausting the budget leaves no room for a kernel.
    assert 3 * 2 > 3
    return count


def page_controls():
    # x=2^z, W=2^w. Use rational exponents, including both endpoints.
    count = 0
    for eps, w, c in product((Fraction(1,64), Fraction(1,80), Fraction(1,100)),
                             range(3,24), (0,1,3,5)):
        alpha = 2+8*eps
        b = -(-2*alpha*w//1)+1
        assert 2 <= b <= 7*w
        for j in range(17):
            z = w + Fraction(w*j,16)
            a = -(-(alpha*z-c)//1)
            # c is log base 2 of the frame multiplier.
            assert alpha*z <= c+a <= alpha*z+1 and a <= b
            assert 400*z <= 800*w
            count += 1
    # Pages at W alone miss the upper endpoint, as does the 401 cutoff.
    assert 2*alpha*8 > alpha*8+1 and 400*16 > 401*8
    # Two cofinal sequences of closed intervals can be mutually disjoint.
    # [2^w,2^(2w)] with w=3^j, even and odd j respectively.
    assert all(2*3**j < 3**(j+1) for j in range(25))
    return count


def cutoff(n,k,m,scale,outer):
    r, f = k+m-1, 2*n
    G = 10*r*(f*m+f*f*(k-1)**3*scale)
    return (8*f-1)*r + 4 + outer*8*((G+8*m-1)//(8*m))


def rank_controls():
    tests = 0
    for n, k, m, scale, outer in product(range(2,25),range(6,58,2),
                                        range(2,50,2),(1,3,11),(1,12)):
        if not (m+2 <= 2*n <= k and m+2+3 <= k):
            continue
        v = cutoff(n,k,m,scale,outer)
        assert v > cutoff(n,k,m+2,scale,outer)
        assert v < cutoff(n,k+2,m,scale,outer)
        assert v % 2 == 1
        tests += 1
    for eps in (Fraction(1,53),Fraction(1,100),Fraction(1,52)):
        a, b, g = 2+8*eps, Fraction(9,2)+10*eps, Fraction(1,2)-eps/16
        assert 377+2*a+4*b+2*eps-g == Fraction(797,2)+929*eps/16 < 400
    return tests


def grid_controls():
    # Abstract points: place w determines v. Additional data can change.
    grids = list(product(range(6), range(3), range(2)))
    key = lambda G: (G[0]//2, G[0], G[1])
    lam = lambda G: (G[0], G[1])
    tests = 0
    for G,H in product(grids, repeat=2):
        assert (key(G) == key(H)) == (lam(G) == lam(H))
        tests += 1
    assert key((0,0,0)) == key((0,0,1))
    assert lam((0,0,0)) != lam((1,0,0))  # same base place
    assert lam((0,0,0)) != lam((0,1,0))
    # A favorable numerical constant does not certify an unfavorable slope.
    assert 0 <= 1 + 0*(-1) and not 0 <= 1 + 2*(-1)
    # Separate arbitrary existential properties need not intersect.
    assert not ({0} & {1})
    return tests


if __name__ == '__main__':
    print(dict(cyclic=cyclic_controls(), prime_sets=prime_controls(),
               pages=page_controls(), ranks=rank_controls(), grids=grid_controls()))
