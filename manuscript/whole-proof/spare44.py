"""Exact checks for spare44.md. No numerical roots or logarithm approximations."""
from math import comb
from fractions import Fraction


def coefficient(n, d, r, c, k):
    # Truncated coefficient of (Z^(n-1) + Z^(n-2) + c)^d (Z-1)^r.
    p = [1] + [0]*k
    for _ in range(d):
        p = [c*p[i] + sum(p[i-j] for j in (n-2,n-1) if i >= j) for i in range(k+1)]
    for _ in range(r):
        p = [-p[0]] + [p[i-1]-p[i] for i in range(1,k+1)]
    return p[k]


def check_coefficient():
    # Recover [c^(d-1)] and [c^d] from d+1 integer evaluations by finite differences.
    cases = 0
    for n in range(3,25):
        for d in range(1,8):
            for r in range(10):
                k = n if r == 1 else n-1
                assert (n-1)*d + r >= k
                p = [coefficient(n,d,r,c,k) for c in range(d+1)]
                assert any(p)
                # Δ^(d-1)P(0)/(d-1)! = [c^(d-1)]P + binom(d,2) [c^d]P.
                for j in range(1,d):
                    p = [Fraction(y-x,j) for x,y in zip(p,p[1:])]
                top = Fraction(p[1]-p[0],d)
                actual = p[0] - comb(d,2)*top
                expected = d if r == 1 else d*(-1)**r*(1-r)
                assert expected == actual != 0
                cases += 1
    return cases


def check_bounds():
    for m in range(2,1002):
        n = m*m
        s = n*(n-1)//2
        assert s+1 > m*(m+1)
        assert Fraction(m,s+1) < Fraction(1,m+1)
        for skip in (0,1):
            orders = list(range(n-1)) + [n-1+skip] if m <= 50 else None
            if orders is not None:
                assert sum(orders) == s+skip and len(orders) == n
            weight = s+skip
            a = Fraction(weight,n*n)  # lambda^2 R^2
            assert n*n*a == weight
            assert Fraction(n,weight) <= Fraction(n,s)
            # Ratio of the new and old log arguments without e.
            assert Fraction(n*n,weight)/Fraction(n*(m+1)**2,s) == Fraction(m,m+1)**2*Fraction(s,weight)
    m,k = 2,1
    for _ in range(40):
        assert m*m == 3*k*k+1
        assert m*m+1 <= (m+1)**2
        m,k = 2*m+3*k,m+2*k
    return 1000,40


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    print("Coefficient checks",check_coefficient())
    print("Level comparisons and Pell pairs",check_bounds())
