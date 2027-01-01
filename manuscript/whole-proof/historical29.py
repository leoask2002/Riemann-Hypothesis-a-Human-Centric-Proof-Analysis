"""Checks for the two-design refinement and the Mellin argument in historical29.md."""
from fractions import Fraction as F
from itertools import product


def overlap():
    cases = 0
    for d in range(2, 1001):
        m1, m2 = F(1,d), F(2,d*(d+1))
        best = (m1-m2)/(1-m1)
        assert best == F(1,d+1)

        def upper(a):
            return m2 - 2*a*(m1-m2) + a*a*(1-m1)

        old = upper(F(1,d))
        sharp = upper(best)
        assert old == F(d*d+2*d-1,d**3*(d+1))
        assert sharp == F(d+3,d*(d+1)**2)
        assert old - sharp == F(d-1,d**3*(d+1)**2)
        assert sharp*d*(d+1)*(d+2)/6 == F((d+2)*(d+3),6*(d+1))
        assert m1 > sharp
        # Two-point scalar law on {1,1/(d+1)}. No design existence inferred.
        p = F(1,d*d)
        assert [p+(1-p)*best**k for k in (1,2,3)] == [m1,m2,sharp]
        cases += 1
    # Actual d=2 frame. For two vectors with phases root^i and root^j
    # their squared overlap is (5+2*(root^(i-j)+root^(j-i)))/9.
    vals = []
    for i,j in product(range(4), repeat=2):
        if 0 in (i,j):
            z = F(1) if i==j else F(1,3)
        else:
            z = F(5+2*(2 if i==j else -1),9)
        vals.append(z)
    assert [sum(z**k for z in vals)/16 for k in (1,2,3)] == [F(1,2),F(1,3),F(5,18)]
    print("overlap laws", cases, "projector pairs", len(vals))


def mobius(n):
    out = 1
    for p in range(2, n+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            out = -out
    return out


def integration():
    # Exact truncations of the two Abel summation identities.
    checks = 0
    for z in range(1,8):
        acc = B = rhs = D = S = integral = F(0)
        for n in range(1,81):
            if n>1:
                area = F(1,(n-1)**z) - F(1,n**z)
                rhs -= B*area
                integral += S*area
            B -= F(mobius(n),n)
            acc += F(mobius(n),n**(z+1))
            # The partial summation identity works for arbitrary coefficients.
            val = F((n % 7)-3,n+2)
            S += val
            D += val / n**z
            assert acc == -B / n**z + rhs
            assert D == S / n**z + integral
            checks += 1

    # On [1,2], phi=(y-1)^2(2-y)^2. Its endpoint values vanish.
    # A nonzero test can still have a zero Mellin multiplier at rho.
    phi = (4,-12,13,-6,1)
    def transform(coeff,s):
        return sum(F(c*(2**(i+s)-1),i+s) for i,c in enumerate(coeff))

    zeros = 0
    for rho in range(1,15):
        weight = [(i+rho)*c for i,c in enumerate(phi)]
        assert any(weight)
        for s in range(1,15):
            assert transform(phi,s)>0
            assert transform(weight,s) == (rho-s)*transform(phi,s)
            zeros += int(transform(weight,s)==0)
    print("Abel truncations",checks,"vanishing multipliers",zeros)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    overlap()
    integration()
