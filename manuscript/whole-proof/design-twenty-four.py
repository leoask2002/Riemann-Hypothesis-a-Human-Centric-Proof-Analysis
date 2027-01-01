"""Arithmetic controls for the J16 estimate. These are not examples of full hosts."""
from fractions import Fraction as F
from itertools import product
from math import ceil, log, sqrt


def rank_checks():
    tested = 0
    for f, k, prime, rel in product((1, 2, 4, 8, 16), (16, 17, 25, 64), (2, 3, 5), (0, F(1, 2), 1)):
        w = f * k
        ratio = (1 + F(rel, w))**w * (1 - F(1, prime**k))**f
        assert F(1, 3) < 1 - F(f, 2**k) <= ratio <= (1 + F(1, w))**w < F(11, 4)
        tested += 1
    return tested


def cost_checks():
    # Exact algebra on a reduced grid, factoring b from every term.
    # X=u^48 and epsilon=1/h make all the fractional powers integral.
    tested = 0
    for h, u in product((53, 64, 100), (2, 3)):
        X = u**48
        x = X**h
        sx = u**(24*h)
        S = sx*u**51
        delta = F(1, 2) - F(439, 48*h)
        assert delta > 0
        for i, j, l, alpha, density in product(
            (1, 2), (1, 2), (1, 2), (F(1, 2), 1, 2), (F(1, X), F(1, 100), F(1, 2))
        ):
            n = i*x**2*X**8
            m = j*sx//u**3
            k = l*x**4*sx*X**10
            T = F(alpha*n, u**6)
            B = 2*n*m*X
            Nc = F(density*n*k*X**2, n*n)
            Q = m*T
            J = m*(B + Nc)
            Y = X*T*x
            assert m**5*(2*n)*X <= 128*x**4*sx*X**9
            assert (2*X+4)*2*u**16*m*T <= 96*x**2*sx*u**439
            assert Y / Q <= S
            assert J / Q <= 8*S + 4*density*sx/u**186 <= 12*S
            for K, CH, eK, o in product((0, 3), (1, 9), (5, 8), (1, 6)):
                P = (1+K)**2
                ell = (1+CH)*X
                E = P*(23*Y+2*J*X**2+2*Q+8*ell*((15+2*eK)*Y+4*J+Q))
                assert E <= 561*P*(1+CH)*(1+eK)*X**2*Q*S
                G = (4+4*o)*sx*X + 2*E/(Q*density) + F(4, x*density)
                Bstar = 8+4*o+1122*P*(1+CH)*(1+eK)
                assert G*density <= Bstar*S*X**2
                tested += 1
    return tested


def threshold_checks():
    # Log scale makes it possible to test both sides of the sufficient cutoff.
    tested = 0
    for h, o, CT, K, CH, eK in product((53, 64, 100), (1, 5), (1, 3), (1, 50), (1, 6), (5, 8)):
        eps = 1/h
        Bstar = 8 + 4*o + 1122*(1+K)**2*(1+CH)*(1+eK)
        outcomes = []
        for logx in (1e3, 1e5, 1e7, 1e9):
            Lw = 10*ceil(405*logx) + 2*ceil(30/eps) + 22
            logn = log(2)+(2+8*eps)*logx
            rhs = 15/16*eps*logx
            lhs = log(Bstar*o*Lw) + abs(CT)*sqrt(logn*log(Lw))
            outcomes.append(lhs <= rhs)
            tested += 1
        assert not outcomes[0] and outcomes[-1]
    return tested


if __name__ == "__main__":
    print("rank ratios", rank_checks())
    print("rank, mean and scalar controls", cost_checks())
    print("threshold tests", threshold_checks())
