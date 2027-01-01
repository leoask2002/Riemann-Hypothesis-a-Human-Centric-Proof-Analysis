"""Exact rational controls for scale-nineteen.md. Run with Python 3.10+."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, localcontext

def decimal(x, places=34):
    with localcontext() as ctx:
        ctx.prec = places
        return str(Decimal(x.numerator) / Decimal(x.denominator))

def base(t):
    return 8 + 4/t**17 + 4/t**12 + 4/t**13

def envelope(t, s):
    return base(t) + 4/t**13 * (1/s + 1/s**3)

def limiting(t):
    return base(t) + 4/(28**3*t)

def root_interval(f, digits=60):
    # Integer bisection for the crossing f(t)=t^3, with outward rounding.
    scale = 10**digits
    lo, hi = 2*scale, 3*scale
    while hi-lo > 1:
        i = (lo+hi)//2
        t = F(i,scale)
        if f(t) > t**3:
            lo = i
        else:
            hi = i
    l, h = F(lo,scale), F(hi,scale)
    assert f(l) > l**3 and f(h) < h**3
    return l, h

def coarse():
    t = F(2)
    assert F('1.732')**2 < 3
    assert envelope(t,F('1.732')) < F('8.001872') < F('8.002')
    assert F('2.9624')**3 < 26
    assert envelope(F('2.9624'),F('1.732')) < F('8.0000141')
    # Enclose sqrt(3) by rationals for the sharp continuous relaxation.
    d = 10**65
    v = isqrt(3*d*d)
    a,b = F(v,d), F(v+1,d)
    assert a*a < 3 < b*b
    l,_ = root_interval(lambda x: envelope(x,b))
    _,h = root_interval(lambda x: envelope(x,a))
    assert F('8.00186') < l**3 < h**3 < F('8.00188')
    print("Relaxed cutoff, rounded", decimal(l**3,22))
    print("Coarse ceiling at t = 2", decimal(envelope(t,F('1.732')),18))

def finite_reductions(l, h):
    low, high = F('2.00013'), F('2.001')
    assert low < l < h < high and F('8.002') < high**3
    assert 8-F(4,2**5) == F(63,8)
    assert F('8.001872')-F(63,800) < 8
    assert F('0.99')**2*3*16**2 > 27**2
    assert F('8.001872') - 8*F('.99')/256 < 8
    assert 399*(2*high-4) < 1
    assert F('8.001872') - 8*F('.99')*(1-2/low) < l**3
    assert 4*high**5/400**3 + F(4,400*2**7) < 4/(28**3*high)
    assert F(112,2**5) == F('3.5')
    assert F('3.5')/(8*F('.99')) < F('.45')
    assert F('3.5')/12 < F('.3')
    assert 2**8*(1-F('.45')/400**2) > 255
    assert max(8*high**7*F('.3'), high**8*F('.45')) < 310
    assert F(310,255**2) < F(1,200)
    assert 10**12 < 255*8283373406

def approximants(l,h):
    # Consecutive columns from the displayed integer recurrence.
    coeffs = [256,7,2,1,1,3,1,19,2,2,1,3,1,1,4,1,1,1,1,1,1,1,15,24]
    p0,q0,p1,q1 = 0,1,1,0
    minimum = F(1)
    previous = 0
    for j,a in enumerate(coeffs):
        p,q = a*p1+p0, a*q1+q0
        assert q>q1 and abs(p*q1-q*p1)==1
        left,right = q*l**8-p,q*h**8-p
        assert left*right>0
        sign = 1 if left>0 else -1
        assert not previous or sign == -previous
        previous = sign
        if j<23:
            minimum=min(minimum,q*min(abs(left),abs(right)))
        p0,q0,p1,q1 = p1,q1,p,q
    assert minimum > F('0.04')
    assert q1 == 8283373406
    print("Denominator limit", q1, "minimum certified q |q alpha - p|", decimal(minimum,18))

def check_witness(t, m, sign):
    # C=0 and b=1.  All fractional powers of x reduce to s or t.
    s = m/t**4
    x = s**2
    p,q = t.numerator, t.denominator
    n,nT,n2 = 2*p**8, p**7*q, 2*q**8
    k = n*n*s/t**8
    aE = 2*x
    assert x>=3 and t>1 and 0<=aE<=2*x
    assert n>0 and n>nT>0 and n>=n2>0 and m>=1
    assert n/(2*t)==nT and F(n2,n)==1/t**8
    assert s/t**8<=m<=s*t**4 and x*m<=k<=n*n*s/t**8
    Q = nT*m
    d = F(n2,n)
    error = nT*aE*(1 + m*m/k) + m*(2*n*m*t**8 + n2*k*t**8/(n*(n/t**8)))
    G = 4*s*t**8 + 2*(error+2*Q/x)/(Q*d)
    assert Q*(d/2)*(G - 4*s*t**8)==error+2*Q/x
    R = G/(s*t**21)
    assert R==base(t)+4/(m**3*t)+4*m/(t**5*n**2)
    assert (R-t**3)*sign>0
    print("Witness t =",decimal(t,21),"m =",m,"R - t^3 =",decimal(R-t**3,12))
    return R

def main():
    coarse()
    l,h = root_interval(limiting)
    finite_reductions(l,h)
    approximants(l,h)
    eps = F('3.5')/10**24
    assert F('8.0015852362293527533300979344') < l**3
    assert h**3+eps < F('8.0015852362293527533301014345')
    print("Lower and upper bounds", decimal(l**3,32), decimal(h**3+eps,32))
    t=F('2.0001320942944693387')
    assert t<l and F('8.001585236229352752') < t**3
    check_witness(t,28,1)
    check_witness(F('2.000133'),28,-1)
    assert F('2.9625')**3>26
    r = check_witness(F('2.9625'),134,-1)
    assert r>F('8.000012')
    print("All exact rational checks passed.")

if __name__ == "__main__":
    main()
