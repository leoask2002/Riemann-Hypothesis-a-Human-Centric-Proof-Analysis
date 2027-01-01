"""Separate finite controls for the Review 22 deductions. Python 3.11+, no dependencies."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, lcm, isqrt, ceil


def valuation(a, p):
    assert a
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    return n


def prime(p):
    return p > 1 and all(p % d for d in range(2, isqrt(p) + 1))


def strip_q(n, q):
    while gcd(n, q) > 1:
        n //= gcd(n, q)
    return n


def exact_cost():
    # Z^2+Z+1=0. Compare the norm with an independent cyclic determinant.
    n = 0
    for q,e in product(range(6,32),range(1,4)):
        b = q**e
        assert b-3>0 and (b-3)**2>q
        for scaled in range(-3*b,3*b+1,max(1,b//8)):
            # t=scaled/b, A=b(t-1), unit root z. At z=1 and -1 respectively.
            a = scaled-b
            plus,minus = abs(a-1-b*b),abs(a+1+b*b)
            # For a primitive cube root: a+b^2+(b^2-1)z.
            u,v = a+b*b,b*b-1
            third = u*u-u*v+v*v
            assert plus*third == abs(a**3-1-b**6-3*a*b*b)
            for z in (plus,minus,third):
                assert z > 0
                bare = strip_q(z,q)
                assert gcd(bare,q)==1 and z % bare==0
                for p in (2,3,5,7,11,13):
                    assert valuation(bare,p)==(0 if q%p==0 else valuation(z,p))
                n+=1
        if q%2:
            assert strip_q(b*b+b+1,q)==b*b+b+1
    # The exact q=5 counterexample is on the scalar trace list.
    assert (F(21,5)-2)**2 < 5 and -21 == -1+5-25
    print("Trace products and local stripping",n)


def residue_checks():
    # Equality of x+x^{-1} values iff exponents coincide up to sign.
    # Test all tame powers on a cyclic ell-component and an independent
    # prime-to-ell component. The ell-component has order at most two.
    count = 0
    for p in (5,7,11,13,17,19,23,29,31,37,41,43):
        for m in range(1,51):
            if gcd(m,p)>1:
                continue
            for twist in (0,(p-1)//2):
                h = lcm(m,2 if twist else 1)
                den = lcm(p-1,m)
                expected=1
                while (pow(p,expected,h)-1) % h:
                    expected+=1
                for e in range(1,p):
                    if 2*e%(p-1)==0:
                        continue
                    # Check generators separately, then their product. The first
                    # is non-self-inverse, so the mixed value resolves the sign.
                    a=(e+twist)*den//(p-1)
                    b=den//m
                    for j in range(1,expected+1):
                        fixed=all((pow(p,j,den)*x-x)%den==0 or (pow(p,j,den)*x+x)%den==0
                                  for x in (a,b,a+b))
                        if fixed:
                            break
                    assert fixed and j==expected
                    count+=1
    print("Residual degrees",count)
    # N=40, e=1. Inverse after reduction, distinguishable on tame inertia.
    for a in range(40):
        if gcd(a,40)==1:
            x=a*(-1 if a%4==3 else 1)
            y=x*pow(a,2,5)
            assert x*y%5==1
    assert pow(2,2,5)==4
    assert pow(43,4,11)==1 and pow(19,4,11)==4
    assert pow(19,3,7)==6 and 19%7 not in (1,6)
    targets=[b**4+b*b+1 for b in (43,127)]
    assert targets==[3420651,260160771]
    rows=[[valuation(t-x,11) for x in pair] for t,pair in zip(targets,[(102,4),(3,970)])]
    assert rows==[[2,0],[0,2]] and sum(map(min,zip(*rows)))==0
    print("Paired valuations",rows)


def block_checks():
    # Half-integral exponents in units of 1/2. Ratio q means difference 2.
    count=0
    for n in range(1,7):
        for xs in combinations_with_replacement(range(-5,6),n):
            length = max(k for a in xs for k in range(1,n+1)
                         if all(a+2*j in xs for j in range(k)))
            coprime = set(xs).isdisjoint({a-2 for a in xs})
            assert (length==1)==coprime
            if all(-1<x<1 for x in xs):
                assert coprime
            count+=1
    print("Split parameter multisets",count)


def host_checks():
    # Work in units of log 2. Extremal cell inequalities are piecewise affine.
    cells=0
    for r in [F(1,i) for i in range(8,240)]:
        for diff in (4*r,1-r,1,8,9-4*r):
            assert min(8,diff)-max(0,diff+r-1)>=3*r
        for n in (1,2,3,4,10,50,100):
            if 8*n*r<9-8*r:
                assert ceil(9*n/(9-8*r))==n+1
                cells+=1
    assert F(125,16)+1+F(1,3)==F(439,48)
    assert F(1,2)-F(439,48*52)==F(809,2496)
    # Directly count roots modulo prime powers including powers of two.
    count=0
    for p in range(2,32):
        if prime(p):
            a=p
            while a<=2048:
                for j in range(1,33):
                    assert sum(pow(x,j,a)==1 for x in range(a))<=2*j
                    count+=1
                a*=p
    print("Integral phase tests",cells,"Prime power root counts",count)


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    exact_cost()
    residue_checks()
    block_checks()
    host_checks()
