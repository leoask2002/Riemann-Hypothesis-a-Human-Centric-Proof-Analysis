"""Finite controls for bodies44.md, using integer polynomial arithmetic."""
from fractions import Fraction
from math import comb, isqrt


def multiply_linear(poly, const, slope, i, r):
    """Multiply by const + z + slope*s modulo z^(i+1), s^(r+1)."""
    out = {}
    for (a, b), c in poly.items():
        for u, v, w in ((a, b, const), (a+1, b, 1), (a, b+1, slope)):
            if w and u <= i and v <= r:
                out[u, v] = out.get((u, v), 0) + c*w
    return out


def check_orders():
    cases = 0
    for level in range(2, 15):
        for i in range(level-1):
            k = level-i-1
            assert k >= 1
            for d in range(1, 6):
                r = i*(d-1)
                # f(z+s)=(z+s)^d(2+z+s), g(z)=-1+z, h(z-i*s)=3+z-i*s.
                p = {(0, 0): 1}
                for _ in range(i):
                    for _ in range(d):
                        p = multiply_linear(p, 0, 1, i, r)
                    p = multiply_linear(p, 2, 1, i, r)
                for _ in range(k):
                    p = multiply_linear(p, -1, 0, i, r)
                p = multiply_linear(p, 3, -i, i, r)
                assert all(p.get((j, r), 0) == 0 for j in range(i))
                assert p[i, r] == 2**i * (-1)**k * 3 * comb(d*i, i)
                assert p[i, r] != 0
                cases += 1
    return cases


def check_shifts():
    cases = 0
    for m in range(-4, 5):
        for n in range(-4, 5):
            for p in range(-4, 5):
                for q in range(-4, 5):
                    def sign(a, b):
                        return (-1)**((a+b+a*b) % 2)
                    # Im H(m+n*tau,p+q*tau) = np-mq.
                    assert sign(m+p, n+q) == sign(m, n)*sign(p, q)*(-1)**((n*p-m*q) % 2)
                    cases += 1
    return cases


def check_bound():
    for K in range(1, 1001):
        t = 3*K*K
        S = t*(t+1)//2
        m = 1 + isqrt(t+1)
        N = m*m
        assert (m-1)**2 < t+2 <= N
        assert m >= 2 and t <= N-2
        # Work with a = length^2 * R^2. Test stationarity and the exponential cost.
        a = Fraction(t, 2*N)
        assert (t+1)*N*a == S
        assert (t+1)*N*a/(2*S) == Fraction(1, 2)
        assert Fraction(t+1, S) == Fraction(2, t)
        # Ratio of the old and new logarithm arguments, with e cancelled.
        ratio = 6*a
        assert ratio == Fraction(3*K, m)**2
        assert (ratio > 1) == (K >= 2)
        assert (ratio == 1) == (K == 1)
    return 1000


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print('coefficient tests', check_orders(), 'semicharacter tests', check_shifts(),
          'level comparisons', check_bound())
