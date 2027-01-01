"""Exact finite tests for the conditional comparisons in frame31.md."""
from fractions import Fraction as F
from itertools import product
from math import ceil, comb, factorial
from g31advance27 import singer


def edges(t, m):
    """Twice the number of edges in the balanced cliques."""
    count = t // m
    q, rem = divmod(t, count)
    assert m <= q and q*count+rem == t
    twice = q*(q-1)*count + 2*rem*q
    assert twice <= t*(ceil(F(t, count))-1)
    return twice


def upper():
    # Bounds for e by factorial series and for log 2 by 2 atanh(1/3).
    elo = sum(F(1, factorial(j)) for j in range(15))
    ehi = elo + F(16, 15*factorial(15))
    lo = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(9))
    hi = lo + F(9, 4*19*3**19)
    assert F(69,100) < lo < hi < F(7,10)
    count = 0
    for n in (64, 96, 128, 256, 512, 1024):
        B = F(1, 2**n)
        # Enclose H and log H. Ceiling intervals avoid rounding huge
        # integers using a machine approximation to an irrational number.
        h, H = n*lo, n*hi
        l, L = (int(h).bit_length()-1)*lo, int(H).bit_length()*hi
        assert 0 < h-3*L <= H-3*l
        for s in (B**2, B**3):
            E = tau = theta = s**6
            for G in (F(1), F(3,2), F(257), 1/s**2):
                M = ceil(3*G/s)
                m = ceil(F(3,8)*(1+1/H)*M*s/B)
                m_hi = ceil(F(3,8)*(1+1/h)*M*s/B)
                j = ceil(M*s/(B*H**2))
                j_hi = ceil(M*s/(B*h**2))
                assert 1 <= j <= j_hi < m <= m_hi

                def eta(size):
                    return ((1+E)/(1-E)**2 *
                            (1+theta+(1+E)**2*G/(size*(1-tau)))-1)

                bias = (E+E**2)/(1-E)
                assert F(9,8)*eta(m)+F(3,2)*bias < B
                assert ((F(9,8)*eta(j)+F(3,2)*bias)/(B*h**2)
                        + F(3,2)/(1-E) < 4)
                for a, b, loss in ((elo,ehi,ehi/(1-tau)),(F(1),F(1),F(1))):
                    k = ceil(3*a*M/(8*(H-3*l)))
                    k_hi = ceil(3*b*M/(8*(h-3*L)))
                    assert m_hi < k <= k_hi < M-j_hi
                    assert F(3,2)*loss*M/(k*(1-E)) <= 4*(h-2*L)
                    # A group with t words and floor(t/m) cliques
                    # has maximum degree strictly below m/(1-m/t).
                    first = m_hi/(1-F(m_hi,k))
                    other = j_hi/(1-F(j_hi,M-k_hi))
                    worst = k_hi*first+(M-k)*other
                    for t in (k, k_hi):
                        assert edges(t,m_hi)+edges(M-t,j_hi) <= worst
                    # A loose finite rate tending to the displayed bound.
                    assert worst*B*H/(M*(M-1)*s) <= F(9,64)*b*(1+10*L/h)
                    count += 1
    assert edges(12,4) == 6*comb(4,2)
    assert edges(14,4) == 4*comb(5,2)+2*comb(4,2)
    print(count, 'interval checks of the trace, width and edge bounds')


def log_bound(x, upper):
    # Bound log x by taking out a power of 2 and bracketing
    # 2*atanh(t) by 2*t and 2*t/(1-t**2) on the residual.
    assert x >= 1
    k = int(x).bit_length()-1
    y = x/(2**k)
    t = (y-1)/(y+1)
    assert 0 <= t <= F(1,3)
    if upper:
        return F(7*k,10) + 2*t/(1-t*t)
    return F(69*k,100) + 2*t


def lower():
    count = 0
    for p in (5,11,19,59,101,127,257):
        G, d = p+2, p+1
        hist = singer(p)
        N = len(hist)
        assert N == d*d-d+1 and F(G*(hist[0]-1),d*d) == 1-F(1,d*d)
        # The two relevant coordinates in the full tuple each take G
        # values uniformly. Every ordered pair occurs G**(M-2) times.
        coincident = sum(i == j for i,j in product(range(G),repeat=2))
        hits = sum(i < d for i,j in product(range(G),repeat=2))
        assert F(G*coincident,G**2) == F(G*hits,d*G**2) == 1
        # Reusing one coordinate for all marked words breaks this.
        assert F(G*G,G) > 1
        for z in (F(1,4),F(3,8),F(1,2)):
            B = z/G
            s = B*B
            M = ceil(3*G/s)
            Z = G*M*M
            # Bound lambda at c=1/192, using H >= floor(log_2(1/B)) log 2.
            h = (int(1/B).bit_length()-1)*F(69,100)
            marked = s*(M-1)/(192*B*h*N)
            # v * G / Z <= w. t + 4t log(G/t) increases up to w.
            w = marked + F(G*d,Z)
            assert 0 < w < 1
            log_upper = F(7,10)*int(G/w).bit_length()
            # log M <= M. Dropping the negative B*v only helps the test.
            coarse = F(G*M,Z)+w*(1+4*log_upper)+z
            if p == 5:
                assert coarse >= 1  # coarse dyadic enclosure inconclusive
            else:
                assert coarse < 1
            h = log_bound(1/B, upper=False)
            w = s*(M-1)/(192*B*h*N) + F(G*d,Z)
            assert 0 < w < 1
            assert F(G*M,Z)+w*(1+4*log_bound(G/w, upper=True))+z < 1
            count += 1
    print(count, 'finite lower tests with exact pair marginals')


def affine():
    # The affine maps run once through all ordered distinct pairs.
    for ell in (7,11,19,53):
        pairs = {(b,(3*a+b)%ell) for a in range(1,ell) for b in range(ell)}
        assert len(pairs) == ell*(ell-1) and all(i != j for i,j in pairs)
        for G in range(2,ell):
            m,t = divmod(ell,G)
            hits = sum((i-j)%G == 0 for i,j in pairs)
            assert hits == G*m*(m-1)+2*t*m
            assert ell*(ell-1)-G*hits == G*m*(G-1)+t*(t-1)
            assert G*hits <= len(pairs)
            assert {(3+c)%G for c in range(G)} == set(range(G))
    print('balanced affine ranks and collision counts')


def dyadic():
    # Synthetic equality boundary, then the prime just above.
    for p, top in ((65536,4),(65537,8)):
        choices = [d for d in (1,2,4,8,16,32)
                   if 2**d < p and 2**(2*d) < p]
        assert min(choices) == 1 and max(choices) == top
        assert 2*min(choices) in choices and 2*max(choices) not in choices
        assert 4 in choices  # starting at degree 2 does not fix the failure
    for p in (101,257,65537,104729):
        for U,V,t in product((2,3,5),(2,7,11),(2,3,4)):
            def eligible(d):
                return V**d < p and U**(d*t) < p
            if not eligible(2):
                continue
            d = 2
            while eligible(2*d):
                d *= 2
            assert eligible(d)
            assert max(V,U)**(2*d*t) >= p
    print('dyadic upper cutoffs, strict boundary and failed least choice')


def frame_potential():
    # Rotation columns in units of the common denominator's square root.
    for a,b,t,largest in [(1,1,2,F(1,2)),(3,4,25,F(16,25))]:
        assert a*a+b*b==t
        cross=[F(x*x,t) for x in (a,b,-b,a)]
        assert max(cross)==largest
        potential=2*sum(cross)
        assert potential==4 and F(2*(4+potential),16)-1==0
    print('Zero aggregate defect, two different pair maxima')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    upper()
    lower()
    affine()
    dyadic()
    frame_potential()
