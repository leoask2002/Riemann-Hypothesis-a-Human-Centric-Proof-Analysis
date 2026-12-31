"""Small exact controls for the source notes. Requires sympy==1.14.0."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from sympy import I, Matrix, diag, eye, simplify, symbols, zeros, rem


def equal(x,y):
    return (x-y).applyfunc(simplify)==zeros(*x.shape)


def recover(b,j):
    n=b.rows
    one=eye(n)
    assert equal(b.H*j,-j*b)
    # s=1 is valid for the positive definite examples.
    c=((one+b)*(one-b).inv()).applyfunc(simplify)
    assert equal(c.H*j*c,j)
    d=one+c
    coeff=d.charpoly().all_coeffs()
    assert coeff[-1]!=0
    q=zeros(n)
    for h in coeff[:-1]:
        q=(q*d+h*one).applyfunc(simplify)
    assert equal(-q*d,coeff[-1]*one)
    result=(one+2*q/coeff[-1]).applyfunc(simplify)
    assert equal(result,b)
    return result


def span():
    for n in (1,2,3):
        j=diag(*range(1,n+1))
        x=Matrix(n,n,lambda a,b:2*a-b+(a*b+1)*I)
        adj=j.inv()*x.H*j
        y=(recover(x-adj,j)+recover(I*(x+adj),j)/I)/2
        assert equal(y,x)
    j=diag(1,2)
    b=Matrix([[0,1],[-1,0]])
    assert b.T*j+j*b==Matrix([[0,-1],[-1,0]])
    units=[]
    for entries in product((0,1),repeat=4):
        u=Matrix(2,2,entries)
        if (u.T*u-eye(2)).applyfunc(lambda a:a%2)==zeros(2):
            units.append(u)
    assert units==[Matrix([[0,1],[1,0]]),eye(2)]
    print("R04: both skew pieces recovered for N=1,2,3. Naive adjoint fails. F2 has two units.")


def samples():
    t=symbols("t")
    assert rem((1+2*t+2*t**4)**2-5,sum(t**k for k in range(5)),t)==0
    a,b=Q(1,2),Q(1,3)
    assert (6*a,6*b)==(3,2) and gcd(6,5)==1 and a*a+b*b==Q(13,36)
    assert gcd(Q(1,5).denominator,5)==5
    def integral(x,p):
        return x.denominator%p!=0
    checks=0
    # Q embeds in C. For rational y, IntAt is p-integrality of y.
    for p,m,n in product((2,3,5),(-24,-12,-1,0,1,12,24),(1,2)):
        family=[Q(1,7)*p**2,Q(1,11)*p**3]
        if m>=12*n:
            family.append(Q(1,p))
        u=[Q(-1,7),Q(2,11),Q(3,13)]
        test=lambda v:integral(Q(p)**m*v**(12*n),p)
        assert all(integral(c,p) for c in u) and all(map(test,family))
        assert test(sum(c*v for c,v in zip(u,family)))
        checks+=1
    # m=0 with the integral weight hypothesis removed.
    assert integral(Q(1),3) and not integral(Q(1,3)**12,3)
    assert [(6-2*e,2*e) for e in range(4) if 6-2*e>=2 and 2*e>=4]==[(2,4)]
    print("G18, R01 and G50 identities verified. R02:",checks,"rational cases and a nonintegral weight control.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    span()
    samples()
