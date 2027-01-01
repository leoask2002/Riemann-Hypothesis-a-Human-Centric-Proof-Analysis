"""Finite controls for g31-sixteen.md. Python 3, standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, inf

def val(a, p):
    if not a:
        return inf
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    return n

def smith(a, p):
    # 2 by 2 over Z_(p). The ideals of entries and determinant give both orders.
    x, y, z, w = a
    v = min(val(t, p) for t in a)
    return (v, val(x*w - y*z, p) - v) if v != inf else (inf, inf)

def mul(a, b):
    x, y, z, w = a
    r, s, t, u = b
    return (x*r+y*t, x*s+y*u, z*r+w*t, z*s+w*u)

def tail(s, h):
    return sum(v > h for v in s)

def rank_tests():
    pairs = changed = singular = 0
    for p in (2, 3, 5):
        mats = list(product((0, 1, p), repeat=4))
        for a, b in product(mats, repeat=2):
            sa, sb = smith(a, p), smith(b, p)
            ab = smith(mul(a, b), p)
            singular += ab[1] == inf
            pairs += 1
            for H in range(5):
                r = min(tail(sa, h) + tail(sb, H-h) for h in range(H+1))
                assert tail(ab, H) <= r
                changed += r < tail(sa, H//2) + tail(sb, H-H//2)
        f = (1, 0, 0, p*p)
        assert tail(smith(mul(f, f), p), 2) == 1
        assert 2*tail(smith(f, p), 1) == 2
        assert tail(smith(f, p), 0) + tail(smith(f, p), 2) == 1
        # The sum of the two exceptional counts cannot in general be their maximum.
        a, b = (1, 0, 0, p), (p, 0, 0, 1)
        assert tail(smith(mul(a, b), p), 0) == 2 > tail(smith(a, p), 0) == tail(smith(b, p), 0)
        # M=diag(p,1) M0 is stable for b in p Z_(p).
        for x, y, z, w in mats:
            a0, aM = (x, y*p, z, w), (x, y, z*p, w)
            for H in range(5):
                assert tail(smith(aM, p), H+1) <= tail(smith(a0, p), H)
        # The sandwich payment cannot be omitted, even if Y preserves both lattices.
        assert tail(smith((0, p, p, 0), p), 1) == 0
        assert tail(smith((0, 1, p*p, 0), p), 1) == 1
    assert changed and singular
    return pairs, singular, changed

def residue_tests():
    # F4 = F2[a]/(a^2+a+1), encode 1 and a by bits 1 and 2.
    times_a = (0, 2, 3, 1)
    rational = set(product((0, 1), repeat=2))
    assert set(enumerate(times_a)) & rational == {(0, 0)}
    assert {(t,t) for t in range(4)} & rational == {(0,0), (1,1)}
    # A full-rank high submodule pR has no primitive direction at all.
    for p in (2,3,5):
        assert tail(smith((p,0,0,p),p),0) == 2
        assert tail(smith((p,0,0,p),p),1) == 0

def columns():
    count = 0
    for e, tau, l, z in product((1,2,5), range(3), range(-8,9), range(-6,10)):
        l, z = Q(l,3), Q(z,5)
        low = ceil(e*l)
        high = ceil(e*(l+z+tau))-e*tau
        goal = e*(l+max(z,0))
        for d in range(1,6):
            for r,j in product(range(d+1),repeat=2):
                bad = min(j,r)
                assert bad*low + (j-bad)*max(low,high) >= j*goal - e*max(z,0)*bad
                count += 1
    assert ceil(Q(1,5))-ceil(0) > Q(1,5)
    return count

def measured_gain():
    # log weights and b cancel in each coefficient inequality. Test the upper
    # envelope p > T = x^(ez/5) and the final Q cap, without approximating logs.
    ncases = 0
    for x, k, T, m, n in product((2,5,11,64),(1,2,9),(2,3,5),(2,4),(1,7)):
        L = (1+Q(1,k*x**13))/(1-Q(1,T*T))
        b = x*x + 1  # scale cancels, this is only a test of the algebra
        a = x*b
        A = n*a*(1+Q(1,k*x**13))
        Qcap = Q(1,4*x**9)
        for p in (7,11,13,19):
            for tau in (0,1,10**9):
                z = max(0,m*Q(p,p*p-1)*A-tau)
                assert z*p <= L*m*n*a
                for xi in (0,Q(1,x**9),Q(1,x**8),Q(1,x**7),Q(1,x)):
                    for H in (1,x**6,x**8):
                        assert min(1,H*xi)*z*p <= H*xi*L*m*n*a
                        assert 2*L*m*n*a*H*Qcap == L*m*n*b*Q(H,2*x**8)
                        ncases += 1
        assert x**8 * Q(1,x**9) < 1  # omission below the cutoff is not automatic
    return ncases

if __name__ == '__main__':
    print('matrix pairs, singular products, strict budget improvements', rank_tests())
    residue_tests()
    print('signed minor tests', columns())
    print('gain and omission tests', measured_gain())
