"""Integer margins and scalar examples for global40.md. No algebra system required."""
from math import log, log1p, exp


def coefficients(a):
    j, expected = {24: (6, 57716393526), 9: (5, 2595093396)}[a]
    assert 4*a <= 6**3 and 4*a*20*a <= 6**j
    J = 10*a+20*a*j
    K = (1+200*a)*J + 200*a*4*20*a*(21+2*J) + 1600*a+6
    assert K == expected
    assert K > 2*10**9 and 6*96**9*168 <= (2*10**9)**3
    if a == 24:
        assert K+2 <= 4**18 and K+2 <= 4**16*2**7
    else:
        assert K+2 <= 4**16
    return J, K


def degree(ell, E):
    d = 1
    while d < 4*E+4:
        d *= ell
    return d


def check(n, E, D, ell, d, use_choice):
    # Scalar relaxations. D' and w take their largest permitted sizes.
    p = E*n//2
    assert p >= 1 and 2*p == E*n and D >= 3 and ell <= n+1
    assert d <= (n+1)*(4*E+4)
    if use_choice:
        assert d == degree(ell, E)
        if p == 1:
            assert (E,n) == (1,2) and d in (8,9)
    a = 9 if use_choice and p == 1 else 24
    J, K = coefficients(a)
    assert d <= a*p
    n1 = d*n
    N = 4*E+6
    M = n1*N
    w = 2*n1
    Y = log(2*D)
    logD1 = d*log(D)+n1*log(w)
    Y1 = log(2)+logD1
    assert Y1 <= 7*a*p**3*Y
    logI = N*logD1+M*log(M)
    assert logI <= J*p**3*Y
    logR = N*log(N)+2*logI
    assert logR <= (20+2*J)*p**3*Y
    X = K*p**9*Y
    # log((2R+1)^M+1) without forming the huge integers.
    term = M*(logR+log(2+exp(-logR)))
    for m in (2*E,2*E+1):
        logA = (1+M*N)*logI + M*N*(m+1)*(term+log1p(exp(-term)))
        assert logA+2*(m+1)*M*N+2*m <= X
    assert (2*E*n1)**9*Y1 <= X**3/6
    assert n*(2+n+E)*log(ell) <= 20*p**3 <= X
    assert (K+2)*p**9 <= (2*E*n)**(16 if use_choice else 18)


def main():
    assert degree(2,1) == 8 and degree(3,1) == 9
    assert 180**2 > 6**5
    assert 1800*4*180*360*5//2 == 1166400000 > 4**15
    count = 0
    for n in range(2,34,2):
        for E in (1,2,3,4,7,10,20,100):
            for D in (3,4,7,100,10**8):
                for ell in (2,3,5,7,11,13,17,19,23,29,31):
                    if ell > n+1:
                        continue
                    check(n,E,D,ell,(n+1)*(4*E+4),False)
                    check(n,E,D,ell,degree(ell,E),True)
                    count += 2
    print(count, "size tests and all integer margins passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
