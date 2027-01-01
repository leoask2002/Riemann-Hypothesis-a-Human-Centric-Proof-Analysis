"""Exact checks for the divided-power bound, sharpness model and CM torsion test."""
from math import comb, factorial
from itertools import product
from fractions import Fraction


def val(x,p):
    assert x>0
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k


def digits(x,p):
    s=0
    while x:
        x,r=divmod(x,p)
        s+=r
    return s


def run():
    counts=[0]*5
    for p in (2,3,5,7,11,13,17,19):
        for n in range(161):
            v=val(factorial(n),p)
            assert n-(p-1)*v==digits(n,p)
            # Exponents on p after multiplying by p-1 and ignoring the common lambda^n.
            for i in range(n+1):
                a=digits(i,p)+digits(n-i,p)
                assert a>=digits(n,p)
                assert a-(p-1)*val(comb(n,i),p)==digits(n,p)
                counts[0]+=1
        for k in range(2,10):
            # lambda = p^(-1/((p-1)k)). Check the tail by blocks.
            # On [p^d,p^(d+1)) the exponent times (p-1) is at most
            # (p-1)(d+1)-p^d/k, eventually decreasing to negative infinity.
            d=1
            while p**d<=k*(p-1)*(d+1):
                d+=1
            assert p**d>k
            for n in range(1,min(p**d,512)):
                w=Fraction(digits(n,p))-Fraction(n,k)
                assert w<=(p-1)*(d+1)
                # At the critical real radius the weighted norm is lambda^n.
                assert w+(p-1)*val(factorial(n),p)-n==-Fraction(n,k)
                counts[1]+=1
            assert Fraction(1)-Fraction(1,k)>0
    for m in range(1,8):
        for t in product(range(4),repeat=m):
            top=max(t)
            if top<=1:
                continue
            k=max(i for i,x in enumerate(t) if x==top)
            pairs=[(i,2*k-i) for i in range(m) if 0<=2*k-i<m]
            assert [(i,j) for i,j in pairs if t[i]*t[j]==top*top]==[(k,k)]
            counts[2]+=1
    # Unit multiplication on the lattice basis 1, tau with tau^2=t*tau-1.
    for tr in (-1,0,1):
        a,b=1,0
        units=[]
        while (a,b) not in units:
            units.append((a,b))
            a,b=-b,a+tr*b
        for u,v in product(units, repeat=2):
            a,b=u[0]-v[0],u[1]-v[1]
            assert a*a+tr*a*b+b*b<=4
            for N in range(3,25):
                assert (a%N==0 and b%N==0)==(u==v)
                counts[3]+=1
            if u!=v and not a%2 and not b%2:
                counts[4]+=1
    assert counts[4]>0
    print('binomial checks, weighted powers, last maxima, torsion tests, level-two collisions', counts)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
