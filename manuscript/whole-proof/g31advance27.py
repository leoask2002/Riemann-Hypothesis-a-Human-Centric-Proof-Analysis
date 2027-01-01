"""Exact tests of the reduced G31 frame calculation. No packet realization is assumed."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def singer(p):
    """Find a cubic with a projectively generating root and check trace-zero differences."""
    assert p > 3 and all(p % a for a in range(2, isqrt(p) + 1))
    n = p * p + p + 1
    # For x^3 + b x + c, Trace(1,x,x^2) is (3,0,-2b).
    for b in range(1, p):
        excluded = {(-a**3-b*a) % p for a in range(p)}
        for c in range(1,p):
            if c in excluded:
                continue
            t, u, v = 1, 0, 0
            plane = []
            for j in range(n):
                if not (3*t-2*b*v) % p:
                    plane.append(j)
                t, u, v = (-c*v) % p, (t-b*v) % p, u
                if u == v == 0:
                    break
            if j + 1 != n:
                continue
            assert t and u == v == 0
            assert len(plane) == p + 1
            hist = [0]*n
            for i in plane:
                for j in plane:
                    hist[(i-j) % n] += 1
            assert hist == [p+1] + [1]*(n-1)
            return hist


def examples():
    cases = 0
    for p in (5, 11, 19, 59, 61, 101, 127, 257):
        hist = singer(p)
        d = p + 1
        P, n = d+1, len(hist)
        # Evaluating the cyclic autocorrelation polynomial at any
        # nonidentity character gives hist[0]-1 exactly.
        good = F(P*(hist[0]-1),d*d)
        assert good == 1-F(1,d*d)
        for r in sorted({0, min(n,(60*n+d-1)//d), n}):
            copies = [18]*(n-r) + [19]*r
            M = sum(copies)
            s = F(3*P,M)
            twice_bad = sum(a*(a-1) for a in copies)
            degree = F(twice_bad,M)
            assert degree == 17 + F(19*r,M)
            # Full matrix frame energy, using unit columns repeated in groups.
            within = M + twice_bad
            rho = F(within*P+(M*M-within)*good,M*M)
            assert rho >= F(P,d)
            if r == 0 or r == n:
                assert rho == F(P,d)
            if r == 0:
                # Endpoint, D=17. The new criterion works under the zero-error data.
                assert degree == 17 and (1-6*s)*rho <= 1
                assert F(1,P) < 6*s
            if p >= 59 and r:
                assert degree > 17 and M > 18*P*P
                # log M <= M and log d <= d give an exact rational certificate.
                Z = (M+d+1)/(F(1,P)-6*s)
                assert Z>d and Z/P > M+(1-6*s)*d+6*s*Z
            cases += 1
    return cases


def endpoint():
    # Rational envelopes in (3), including unequal ranks, for 18 mean degrees.
    # Take all individual small relative errors <= s^4, and xi = 1.
    count = 0
    for j,deg in product(range(9,25),range(18)):
        s = F(1,2**j)
        e = s**4
        lam = 1+e
        tau = e
        v = (17-deg)*s/3+35*s*s
        rho = (1+e)/(1-e)**2 * ((1+e)+lam*v+(1+e)**2/(1-tau)*(1+deg)*s/3)
        assert (1-6*s)*rho <= 1-2*(e+e*e)/(1-e)
        # exp(1) < 11/4 by summing the factorial series and a geometric tail.
        assert 2*F(11,4)/((1-tau)*(1-e)) <= 6
        count += 1
    return count


def centered():
    count = 0
    for i,j,k in product(range(17),range(19),range(17)):
        q,eta,beta = F(i,16),F(j,8),F(k,16)
        if q > beta and (q-beta)**2 > eta*q*(1-q):
            continue
        assert q <= (eta+2*beta)/(1+eta)
        count += 1
    return count


def labels():
    # Three words with full dimensions 2,3,4 and retained dimensions 1,2,3.
    # Sample all 729 assignments, calculating the integral by exact intervals.
    words = [(2,(0,)),(3,(1,2)),(4,(3,4,5))]
    count = 0
    for a in product((-3,0,2),repeat=6):
        S = F(sum(a),6)
        u = max(a)-S
        for L in (F(1,7),F(1),F(7)):
            ts = sorted({F(0),L} | {S-x for x in a if 0 < S-x < L})
            area = F(0)
            for l,r in zip(ts,ts[1:]):
                level = S-(l+r)/2
                area += (r-l)*sum(F(sum(a[j]<level for j in indices),d)
                                    for d,indices in words)
            direct = sum(sum(min(L,max(0,S-a[j])) for j in idx)*F(1,d)
                         for d,idx in words)
            assert area == direct
            assert area / (3*L) <= F(6,3*2)*u/(L+u)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print("singer_groups", examples())
    print("endpoint", endpoint())
    print("centered", centered())
    print("label_integrals", labels())
