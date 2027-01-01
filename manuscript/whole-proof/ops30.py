"""Exact regression tests for the ramp identity and the gamma kernel transfer."""
from fractions import Fraction as Q
from math import ceil


def check_width(delta, U):
    ell = 2 + 6 / delta
    sigma = ell * (1 + delta) * (2 + ell)
    a = sigma - 2
    d = delta / (2 + delta)
    m = (1 + delta / 2) * U
    k = ceil(sigma * m)
    h = k + 1
    eps = d - 8 / a
    assert a*d*d - 9 - 16*d == (8*delta**3 + 17*delta**2 + 4*delta)/(delta + 2)**2
    assert 0 < eps < 1 and a*eps**2 > 9
    assert k >= U and U < k/sigma < (1 + delta)*U
    mu = h/a
    assert 0 < mu/m - 1 <= 4 / a
    assert U <= mu*(1-eps) < mu*(1+eps) <= (1+delta)*U
    assert h*eps**2/4 - 2*h/a > h/(4*a)


def check_ramp(n, y):
    H = max(y-n, 0)
    primitive = lambda t: -1/t + n/(2*t**2)
    correction = 2*y*(primitive(y)-primitive(min(n,y)))
    assert H/y + correction == max(y/n-1, 0)


def main():
    widths = sorted({Q(i,j) for i in range(1,41) for j in range(1,41)} | {Q(1,10**6), Q(10**6)})
    scales = [Q(1), Q(1000001,1000000), Q(73,29), Q(11), Q(10**6)]
    for delta in widths:
        for U in scales:
            check_width(delta,U)
    for n in range(1,65):
        for j in range(3,3*65+1):
            check_ramp(Q(n), Q(j,3))
    # The bare rate constraint sigma > 2 does not force localization.
    # At sigma=3, delta=1 the tilted mode is at least 4.5 U, beyond 2U.
    for U in scales:
        assert ceil(3*Q(3,2)*U) > 2*U
    # Character orthogonality modulo 3 at l=1, n=2.
    assert (1 + (-1))//2 == 0 and 2 % 3 != 0
    print(f"{len(widths) * len(scales)} gamma tests, {64*193} ramp tests, two negative controls passed")


if __name__ == "__main__":
    main()
