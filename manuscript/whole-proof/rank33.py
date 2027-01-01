"""Exact integer checks for the rank identity and rational checks for the window transfer."""
from fractions import Fraction as F
from itertools import product

END = F(332481,832)


def powers(eps):
    a, b, c = 2 + 8*eps, F(9,2) + 10*eps, F(1,2) - eps/16
    d = 2*a + 3*b + 2*eps - c
    E = 377 + b + d
    assert E == F(797,2) + F(929,16)*eps
    return a,b,c,d,E


def scale(logx, power):
    n = logx*power
    assert n.denominator == 1
    return 1 << int(n)


def integer_checks():
    cases = nonintegral = upper = 0
    for num, den in ((1,53),(1,64),(1,101),(2,105),(3,157)):
        eps = F(num,den)
        assert 0 < eps < F(1,52)
        a,b,c,d,E = powers(eps)
        # x = 2^logx, ensuring that each real power needed below is an integer.
        logx = 16*den
        N,K,M,L,D = (scale(logx,p) for p in (a,b,c,eps,d))
        T = scale(logx,377)
        size = scale(logx,E)
        cap = scale(logx,F(1599,4))
        assert size == T*K*D
        assert 8064*size < cap
        for n in (N,2*N):
            # Quotient of the units modulo 4n by the subgroup of the two signs.
            assert pow(5,n,4*n) == 1
            assert pow(5,n//2,4*n) not in (1,4*n-1)
        for n,m,k in product((N,2*N),(M,M+2,3*M//2,2*M-2,2*M),(K,K+2,3*K//2,2*K-2,2*K)):
            f,r = 2*n,k+m-1
            assert n == 2**(n.bit_length()-1)
            assert N <= n <= 2*N and M <= m <= 2*M and K <= k <= 2*K
            assert k%2 == m%2 == 0 and 2 <= m and m+3 <= k and m <= f <= k
            Bnum = f**2*(k-1)**3*L**2
            assert m*D <= 4*Bnum <= 512*m*D
            assert r*(k-1)**3 > k**4
            numerator, denominator = 10*r*(m*f+Bnum), 8*m
            nonintegral += int(numerator % denominator != 0)
            W = 8*((numerator+denominator-1)//denominator)
            assert (W-8)*m < numerator <= W*m
            assert 5*K*D <= 2*W <= 2*5288*K*D
            t = 8*f*r+4+T*W-r
            assert t%2 == 1 and r+5 <= t and 3*m < t and m**2 <= k+m*(t+1)
            assert 20*size < t <= 8064*size
            if n == 2*N and k == 2*K and m == M:
                assert 2560*size < t
                upper += 1
            cases += 1
    assert (cases,nonintegral,upper) == (250,140,5)
    print(cases,'rank cases,',nonintegral,'nonintegral inner ceilings,',upper,'above the limiting upper coefficient')


def transfer_checks():
    assert powers(F(1,52))[-1] == END
    assert F(1599,4)-END == F(111,832)
    assert 100*F(111,832) > 13 and 8064 < 2**13
    cases = 0
    # Work in base-two logarithms and pay 13 bits for the prefactor.
    for j in range(1,25):
        eps = F(1,52)-F(1,52*(j+1))
        E = powers(eps)[-1]
        for logk in (0,F(1,7),1,9,200):
            logM = max(3*logk,(13+logk*E)/(END-E))
            for logW in (logM,logM+5):
                logZ = logk + logW
                assert F(3,2)*logZ <= 2*logW
                for logx in (logZ,F(5,4)*logZ,F(3,2)*logZ):
                    logy = logx-logk
                    assert logW <= logy <= 2*logW
                    assert 13 + E*logx <= END*logy
                    cases += 1
    assert cases == 720
    print(cases,'window transfers checked in exact logarithmic coordinates')


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    integer_checks()
    transfer_checks()
