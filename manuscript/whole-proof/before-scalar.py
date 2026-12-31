"""Exact finite controls for before-scalar.md. Python 3, standard library only.

The data test the numerical hypotheses, not the construction of the character
host or a matrix realization. Logs are enclosed by elementary rational bounds.
All displayed estimates are checked in rational arithmetic.
"""
from fractions import Fraction as F
from itertools import product


def check(j, band, eD, eL, mode):
    # eps=1/64, t=2^j, y=x^eps=t^16. nT, n2, m are integers.
    t = 2**j
    y, s, x = t**16, t**512, t**1024
    K, cHH, eK = [(1, 1, 5), (3, 4, 5), (0, 0, 5)][mode]
    n, b = x*x, x**5
    a = (1 + (mode == 1))*x*b
    if band == 'rank':
        n *= y**8
        m = (1 + (mode == 1))*s//t
        k = (1 + (mode == 1))*x**4*s*y**10
    else:
        m = s//y if band == 'low' else s*t**8
        k = x*m if mode != 1 else n*n*s//y
    nt, n2 = n//(2*t*t), n//y
    if mode == 2:
        nt = n2 = n
    d, Q = F(n2, n), nt*m*b
    bd0, bdn = 2*n*m*b*y, F(n2*k*b*y*y, n*n)
    B0, Nc = bd0, (0 if mode == 0 else bdn)
    Xpp = a if mode == 1 else 0
    bp = F(a, k) if mode == 1 else 1
    L = La = (mode+1)*y if mode < 2 else 0
    top_entry = (2 if mode == 1 else 1)*a
    A, Y, J, M = nt*a, y*nt*a, m*(B0+Nc), Q*y**eL
    # C.c_i=K for each of the seven coefficients. Word count 1 or 2^(k-3).
    word_bits = k-3 if mode == 1 else 0
    delbar = F(1, 2) if mode else F(0)
    H = x**cHH*b
    sqrt_e = min(F(1, 2), F(K*Y, 8*H)) if mode == 1 else 0
    eta = F(K*Y, H)-4*sqrt_e if mode == 1 else 0
    trace = (eta+4*sqrt_e)*H

    # The arithmetic clauses of SizeWindows including the original error cap.
    assert x >= 3 and eD+eL+3 >= 0 and n > 0 and b > 0 and 0 <= a <= 2*x*b
    assert 2*nt*t*t >= n and F(1, y) <= d <= 1
    assert s//y <= m <= s*t**8 and x*m <= k <= n*n*s//y
    assert 26 <= t**6 and 0 <= B0 <= bd0 and 0 <= Nc <= bdn
    bracket = A*(1+F(m*m, k)) + m*(bd0+bdn)
    cap = y**(eD+eL+3)*bracket
    # ErrWindows, ConstsBound and LargeX. log x <= log_2 x = 1024j.
    assert 1 <= b and x*b <= a and nt >= 1 and 0 <= eK and 1 <= k <= min(x**eK, a)
    assert 0 <= L <= 2*y and 0 <= La <= 2*y and bp >= 0 and k*bp <= a
    assert 0 <= Xpp <= a and 0 <= top_entry <= 2*a and 0 <= word_bits <= k-3
    assert 0 <= delbar <= F(1, 2) and eta >= 0 and 0 <= sqrt_e <= F(1, 2)
    assert min(K, eD, eL, cHH) >= 0 and trace <= K*Y
    assert max(1024*j, 200*(1+K)**2*(1+cHH)*(1+eK)) <= y

    # ErrX5at uses log k, log word count and ell=log(1+x^cHH).
    # Majorize the first two and test both endpoints for the affine ell.
    sum_a = nt*top_entry
    log_k_upper, log_w_upper = eK*1024*j, word_bits
    R = m*K*B0 + sum_a*K*La*(1+F(m*m, k))
    CD = K*A*La + K*J*y**eD
    W = K*A*La
    lop = K*M
    mlo = K*lop + K*nt*m*(F(a, k)+bp)*K*m*L + K*Xpp + 1
    P = W*(1+F(m, k)) + mlo
    var = 2*m*K*B0 + K*(A*La+m*B0) + sum_a*K*log_k_upper
    ubar = W*(2+F(m, k)) + var + K*m*B0 + mlo
    U = (1+K)**2
    assert mlo <= U*(M+6*Y) and P <= U*(M+10*Y)
    assert ubar+b <= U*((15+2*eK)*Y+4*J+M)
    for ell in (0, 1+cHH*1024*j):
        err = CD+R+P+log_w_upper+lop+(4*ell*(ubar+b)+trace)/(1-delbar)
        upper = U*(23*Y+2*J*y**eD+2*M+8*ell*((15+2*eK)*Y+4*J+M))
        assert err <= upper and err <= cap
    # Linear majorant of the sharper frame loss, tested separately below.
    frame_cost = CD+R+P+lop+4*(W+P)+2*trace
    free = U*(70*Y+2*J*y**eD+6*M)
    assert frame_cost <= free

    scale = F(2, Q)/d
    y_bound = 4*s*y**3
    j_bound = 8*s*t**42 + 4*s*t**18
    if band == 'rank':
        assert x*x*y**8 <= n <= 2*x*x*y**8
        assert s <= m*t <= 2*s and x**4*s*y**10 <= k <= 2*x**4*s*y**10
        y_bound = 4*s*t**33
        j_bound = 16*s*t**33 + F(8*s, t**62)
    assert scale*Y <= y_bound and scale*J <= j_bound and scale*M <= 2*y**(eL+1)
    assert scale*free <= U*(70*y_bound+2*y**eD*j_bound+12*y**(eL+1))
    if mode == 0:
        # Lower controls for the three separate charges. The log has a
        # positive coefficient even when eD=eL=0.
        assert scale*lop == 2*y**(eL+1)
        assert ubar >= Y+M
        if band == 'low':
            assert scale*Y == 2*s*y**3
        elif band == 'high':
            assert scale*J == 8*s*t**42
        else:
            assert scale*Y == 2*s*t**33 and scale*J == 8*s*t**33
        if band == 'high' and eD == 2 and eL == 0:
            assert scale*CD > 10**6*s*y**3  # dropping the division power
        if band == 'low' and eD == 0 and eL == 40:
            assert scale*lop > 10**6*s*y**3  # absorbing arbitrary losses in Y


def frame():
    # The intermediate upper bound from lattice-later.md. For e in [0,1/4],
    # sqrt(e/(1-e)) <= 4 sqrt(e), checked after squaring.
    count = 0
    for v, h, se, eta, delta in product(
            range(7), range(7), (F(0), F(1, 4), F(1, 2)),
            (F(0), F(1, 8), F(2)), (F(0), F(1, 2))):
        e = se**2
        assert e/(1-e) <= (4*se)**2
        harmonic = F(2*h*v, h+v) if h+v else 0
        assert (harmonic+(eta+4*se)*h)/(1-delta) <= 4*v+2*(eta+4*se)*h
        count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    cases = list(product((2, 3), ('low', 'high', 'rank'), (0, 2), (0, 1, 40), range(3)))
    for case in cases:
        check(*case)
    print(len(cases), "numerical profiles and", frame(), "frame inequalities passed")
