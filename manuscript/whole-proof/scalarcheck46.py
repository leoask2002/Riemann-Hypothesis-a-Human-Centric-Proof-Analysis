"""Independent rational substitutions for J20. Run python -B scalarcheck46.py.

Use x=s^2 and epsilon=8 log(t)/log(x), so all the powers appearing in
SizeWindows and GrowthSizeBound (GrowthBoundGivesRiemannHypothesis.lean,
lines 109-122) can be evaluated exactly. These finite checks exercise the
normalization and the convex upper bound, without proving the supremum.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, floor


def check():
    count = 0
    for s, t, C, b in product(
        (F("1.733"), F(2), F(100000)),
        (F("2.9625"), F(3), F(10)),
        (0, 2),
        (F("0.1"), F(10)),
    ):
        x, P = s**2, t**(8*C)
        n = ceil(s*t**6) + 77
        assert x >= 3 and t > 1 and t**3 >= 26 and C >= 0 and n > 0 and b > 0
        for m in (ceil(s/t**8), floor(s*t**4)):
            for nt, n2, k, ae in product(
                (ceil(n/(2*t)), 2*n),
                (ceil(n/t**8), n),
                (x*m, n*n*s/t**8),
                (0, 2*x*b),
            ):
                d, Q = F(n2, n), nt*m*b
                assert 0 <= ae <= 2*x*b and n/(2*t) <= nt
                assert 1/t**8 <= d <= 1 and s/t**8 <= m <= s*t**4
                assert x*m <= k <= n*n*s/t**8

                # Saturate both scalar inequalities before normalizing.
                err = P*(
                    nt*ae*(1 + m*m/k)
                    + m*(2*n*m*b*t**8 + n2*k*b*t**8/(n*(n/t**8)))
                )
                G = 4*s*t**8 + 2*(err + 2*Q/x)/(Q*d)
                assert Q*(d/2)*(G - 4*s*t**8) == err + 2*Q/x
                R = G/(P*s*t**21)
                M, D, N = m/(s*t**4), 1/(d*t**8), n/(2*t*nt)
                U, V, a = x*m/k, k*t**8/(n*n*s), ae/(2*x*b)
                assert R == (
                    4*(1 + D/s**3)/(P*t**13) + 4*a*D/(M*t**17)
                    + 4*a*D*U/(s*t**13) + 8*M*N*D + 4*N*V/t**12
                )
                B = 8 + 4/t**17 + 4/t**12 + 4/t**13
                delta = F(63, 8)*(1-M) + 8*M*(1-N*D)
                assert R <= B + 4/(m**3*t) + 4*m/(n*n*t**5) - delta
                assert R < F("8.0000123073851377685")
                count += 1
    assert count == 1152
    print("Exact scalar edge cases passed", count)


if __name__ == "__main__":
    check()
