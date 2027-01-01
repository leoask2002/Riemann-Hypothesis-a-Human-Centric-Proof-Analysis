"""Exact scalar checks for the cutoff estimates in chain41.md. No Lean build."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial


def run():
    # exp(8/5) < 5 by a geometric majorant for its Taylor tail, starting at k=6.
    x = Q(8, 5)
    partial = sum(x**k / factorial(k) for k in range(6))
    assert partial + x**6 / factorial(6) / (1 - x/7) < 5
    count = tests = special = 0
    for n in range(2, 8):
        for j in range(1, n):
            for entries in combinations(range(-4, 5), n):
                u = entries[::-1]
                # Equal lists at f labels. Strict dominance and integral gaps allow g = 1.
                g = 1
                small = range(j) if j <= n-j else range(j, n)
                assert u[j-1] - u[j] >= g
                assert all(abs(u[i]-u[k]) >= g for i in small for k in range(n) if k != i)
                U, V = sum(u[:j]), sum(u[j:])
                assert (n-j)*U >= j*V
                for f in (1, 2):
                    B = max(128, 4*f*n*n*(1+max(map(abs, u))//g))
                    assert B >= 6*f*n*n and B >= 25*(n+1)
                    count += 1
                    # All coefficients scaled by Lambda. The test gives the half-unit allowance.
                    m = min(j, n-j)
                    rho = Q(m, n-m)
                    spread = f*m*(max(u)-min(u))
                    a = f*sum(map(abs, u))
                    for C, cp in ((0, 0), (0, 4), (3, 1), (12, 4)):
                        F = C + Q(1, 2)
                        z = max(F, rho*F+(1+rho)*cp)
                        assert z <= F+2*cp
                        assert max(z, 2) < 2*C+3*cp+5
                        if 3*(n-j)+1 <= n and cp == 4:
                            assert max(z, 2) <= max(F, F/2+6) <= Q(2*C+17, 2)
                            special += 1
                        for w in {-cp, 0, cp}:
                            for slack in (0, 1, 9):
                                if j >= n-j:
                                    b = F-slack
                                    A = Q(n, j)*(w-b)
                                    assert b <= F
                                else:
                                    A = Q(n, n-j)*(slack-F-w)
                                    b = w-Q(j, n)*A
                                    assert A+b >= -F
                                assert j*A+n*b == n*w
                                lhs = f*(A*U+b*(U+V))
                                assert lhs >= -z*a
                                # 0 <= 2/Lambda <= 1/2 for Lambda >= log 128.
                                # Also allow the larger coefficient 2 to check the original bracket.
                                assert lhs-2*spread >= -max(z, 2)*(a+spread)
                                tests += 1
    print(count, "weight and cut instances,", tests, "scalar tests,", special, "host constant checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
