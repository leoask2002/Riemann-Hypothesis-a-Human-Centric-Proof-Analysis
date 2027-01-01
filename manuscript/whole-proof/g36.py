"""Host conductor restrictions, exact weight-one split and conductor-sorting identity."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd,lcm,prod
from pathlib import Path
import runpy

base=runpy.run_path(str(Path(__file__).resolve().with_name('character33.py')))
profile,retained,ords,part,factors,phi=(base[k] for k in ('profile','retained','ords','part','factors','phi'))


def val(n,p):
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a


def conductor(ps,z):
    # Local character orders in coordinates -1,5 at 2, then one generator per odd factor.
    power=2+val(z[1],2) if z[1]>1 else (2 if z[0]>1 else 0)
    return 2**power*prod(p**(1+val(v,p)) for p,v in zip(ps[2:],z[2:],strict=True) if v>1)


@lru_cache(None)
def threshold(q,o,ell,m):
    m=lcm(4,m//part(m,ell))
    f=1
    while pow(ell,f,m)!=1:
        f+=1
    n=val(ell**f-1,2)
    return 16*o*(ell*q)**2*4**n


def by_bands(q,o,ell,w,a,T):
    y=w//part(w,ell)
    mod=lcm(4,y)
    f=1
    while pow(ell,f,mod)!=1:
        f+=1
    n=val(ell**f-1,2)
    count=[]
    for i in range(val(f,2)+1):
        z=pow(ell,f//(2**i),mod)
        D=y//gcd(y,z-1)
        assert T%D==0
        count.append(T//D if z%4==1 else 0)
    count.append(0)
    assert count[0]==T
    total=0
    for i in range(len(count)-1):
        k=(16*o*(ell*q)**2*4**(n-i)-1).bit_length()
        assert count[i]>=count[i+1]
        total+=(count[i]-count[i+1])*2**(1+min(a,k-3))
    return total


def test_hosts():
    counts=Counter()
    u,d=83,71  # both odd at -1. Only the two independent sign bits enter.
    for q in (1,3,4,5,7,8,9,13,15,16,20,21,24,28,32,40,48,64,65,96):
        for a in (2,3,4):
            for dim,ps,chi in profile(q,a):
                z=ords(dim,chi)
                o=lcm(*z)
                assert conductor(ps,z)==q
                T=lcm(z[0],z[1]//gcd(z[1],2**a),*z[2:])
                group=[(conductor(ps,v)*u**b*d**c,(x[0]+sum(x[2:])+b+c)%2,lcm(*v[2:],2**(b|c)))
                       for x,v in retained(dim,chi,a) for b in (0,1) for c in (0,1)]
                assert len(group)==2**(a+2)*T
                counts['pages']+=1
                for M in (1,2,4,8,12,15,17,q,3*q,u,d,8*u,3*d,12*u*d,q*u*d*2**(a+2)):
                    m=val(M,2)
                    z0=z[0] if m<2 else 1
                    z1=z[1]//gcd(z[1],2**max(a,m-2))
                    odd=[v//gcd(v,phi(part(M,p))) for p,v in zip(ps[2:],z[2:],strict=True)]
                    Tm=lcm(z0,z1,*odd)
                    sign=(M%u==0) or M%d==0 or (chi[0]+sum(chi[2:]))*Tm%2==1
                    n=(T//Tm)*2**(min(a,max(m-2,0))+(M%u==0)+(M%d==0))
                    subset=[b for f,b,_ in group if M%f==0]
                    assert T%Tm==0 and len(subset)==n and sum(subset)==(n//2 if sign else 0)
                    counts['auxiliary moduli']+=1
                for ell in (3,5,7,13):
                    expected=0
                    for j in range(T):
                        w=lcm(*(v//gcd(v,j) for v in z[2:]))
                        k=(threshold(q,o,ell,w)-1).bit_length()
                        expected+=2**(1+min(a,k-3))
                    found=sum(part(f,2)<threshold(q,o,ell,w) for f,b,w in group if b)
                    assert found==expected==by_bands(q,o,ell,lcm(*z[2:]),a,T)
                    counts['splits']+=1
    # Cross the threshold and distinguish the strict and weak tests, enumerating
    # all 5-coordinates of the even page. q=1, ell=3 has n0=3.
    for a in range(10,17):
        R=threshold(1,1,3,1)
        assert R==9216
        by=Counter(val((2**a)//gcd(2**a,j),2)+2 if j else 0 for j in range(2**a))
        small=2*sum(m for k,m in by.items() if 2**k<R)
        assert small==2**(1+min(a,11))==by_bands(1,1,3,1,a,1)
        counts['threshold pages']+=1
    # High conductor variation across base powers tested directly.
    for q in (5,13,17,29,41,73):
        for a in range(12,34):
            w=T=o=q-1
            for ell in (3,q):
                count=sum(2**(1+min(a,(threshold(q,o,ell,w//gcd(j,w))-1).bit_length()-3))
                          for j in range(T))
                assert by_bands(q,o,ell,w,a,T)==count
                counts['high splits']+=1
    return counts


@lru_cache(None)
def divs(n):
    return [d for d in range(1,n+1) if n%d==0]


@lru_cache(None)
def mu(n):
    return prod(-1 if p==q else 0 for p,q in factors(n))


def ram(r,n):
    return sum(d*mu(r//d) for d in divs(r) if n%d==0)


def sorted_sum(r,n,x):
    total=0
    for s in divs(r):
        v=r//s
        if gcd(n,s)>1 or gcd(s,v)>1:
            continue
        # Primitive-character correlation by Mobius inversion.
        prim=sum(mu(s//d)*phi(d) for d in divs(s) if (n-x)%d==0)
        total+=Fraction(s*prim*mu(v)*ram(v,n),phi(s)*phi(v))
    return total


def convolution():
    ntest=0
    for r in range(1,44):
        for n in range(1,r+1):
            for x in range(1,r+1):
                if gcd(x,r)==1:
                    assert ram(r,n-x)==sorted_sum(r,n,x)
                    ntest+=1
    assert ram(2,2-1)==-1 and sum(Fraction(mu(2//d)*d,phi(d)) for d in divs(2))==1
    return ntest


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print(test_hosts(),convolution(),'Ramanujan checks')
