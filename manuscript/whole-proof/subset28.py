"""Numerical stress tests of the dimension threshold and exact arithmetic checks."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product
from math import isqrt
from g31advance27 import singer

getcontext().prec=64


def W(a):
    return -4*a*a.ln()/(1-a) if a else D(0)


def threshold():
    lo,hi=D('0.096649622202'),D('0.096649622203')
    assert W(lo)<1<W(hi)
    for _ in range(130):
        mid=(lo+hi)/2
        if W(mid)<1:
            lo=mid
        else:
            hi=mid
    assert (1-4*lo)/(1-lo)<D('.7')
    return lo,hi


def upper():
    lo,hi=threshold()
    print("Threshold bracket",lo,hi)
    # Tight root of q-sqrt(eta q(1-q))<=beta when beta<=1.
    cases=0
    for exp in (5,7,9,12,15,18):
        s=D(10)**(-exp)
        E=s**4
        r=lo*(1-5*s)
        eta=6*s+s**3
        assert r>D(1)/12
        assert (1-6*s)*(1+eta) <= 1-2*(E+E**2)/(1-E)
        values=[hi*i/150 for i in range(151)]
        values.extend(hi*(1-i*s/4) for i in range(241))
        values.extend(s**i for i in range(1,6))
        for a in values:
            beta=(a/r+E+E**2)/(1-E)
            q=(2*beta+eta+(eta**2+4*eta*beta*(1-beta)).sqrt())/(2*(1+eta)) if beta<1 else D(1)
            assert q <= W(a)+6*s
            cases+=1
    assert F(7,10)**2/(4*F(3,10))*6+F(7,10)*5==F(119,20)<6
    print("Upper root cases",cases)


def lower():
    # Difference test for actual Singer planes at moderate sizes.
    cases=0
    for p in (5,11,31,59,101,257):
        hist=singer(p)
        d=p+1
        assert F((d+1)*(hist[0]-1),d*d)==1-F(1,d*d)
        cases+=1
    print("Singer spectra",cases)
    # For larger p use the proved difference identity. Include log M.
    for p,frac in [(257,'0.080'),(1009,'0.095'),(10007,'0.0965'),(100003,'0.09664')]:
        assert all(p % i for i in range(2,isqrt(p)+1))
        d,N,P=p+1,p*p+p+1,p+2
        M=int(D(N)/D(frac))
        ratio=D(N)/M
        s=D(3*P)/M
        assert D(P)/N<=6*s and ratio>=D(frac)
        Z=D(10)**11
        u=ratio*(Z+D(d).ln())
        L=Z-u
        gap=D(d)*Z/P-u-D(M).ln()-4*u*(Z/u).ln()-6*s*L
        print("Available fraction and normalized failure",frac, gap/Z)
        assert L>0 and gap>0


def subset():
    n=0
    # All 3-word ranks, all nonempty subsets, all internal exception sets.
    for d in product((1,4,9),repeat=3):
        for mask in range(1,8):
            I=[i for i in range(3) if mask>>i&1]
            pairs=[(i,j) for i in I for j in I if i<j]
            R=sum(d[i] for i in I)
            for bits in range(2**len(pairs)):
                U={v for b,v in enumerate(pairs) if bits>>b&1}
                B=F(101*(R+2*sum(isqrt(d[i]*d[j]) for i,j in U)),R*R)
                direct=sum(F(101*isqrt(d[i]*d[j]),R*R) for i in I for j in I
                           if i==j or (i,j) in U or (j,i) in U)
                assert direct==B
                n+=1
    print("Diagonal and missing-pair costs",n)


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    upper()
    lower()
    subset()
