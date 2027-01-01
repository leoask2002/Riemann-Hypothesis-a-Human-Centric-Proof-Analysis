"""Check representative counts by two independent constructions and test the budget factors."""
from collections import Counter
from math import gcd,lcm
from itertools import product
from fractions import Fraction as F
from functools import cache
from sympy import primerange
from g37 import phi
from orbits37 import split


def v(n):
    return (n&-n).bit_length()-1


@cache
def order(p,m):
    assert gcd(p,m)==1
    if m==1:
        return 1
    k=1
    x=p%m
    while x!=1:
        x=(x*p)%m
        k+=1
    return k


def count(a,T,p):
    z=0
    for b in range(1,T+1):
        if T%b:
            continue
        power,rest=split(b,p)
        for j in range(a+1):
            d=phi(power)*order(p,lcm(2**j,rest))
            val,rem=divmod(2*phi(b)*phi(2**j),d)
            assert rem==0
            z+=val
    return z


def enumerate_classes(a,T,p):
    # Cartesian cyclic factors. Auxiliary signs are fixed by odd powers.
    n=2**a
    m=lcm(n,T)
    _,s=split(m,p)
    allowed={pow(p,i,s) for i in range(order(p,s))}
    group=[k for k in range(m) if gcd(m,k)==1 and k%s in allowed]
    h=list(product(range(n),range(T),(0,1),(0,1)))
    for sign in (0,1):
        wanted={(x,y,b,c) for x,y,b,c in h if (b+c+(1-T%2)*y)%2==sign}
        raw=len(wanted)
        orbits=weighted=0
        while wanted:
            x,y,b,c=next(iter(wanted))
            orbit={(k*x%n,k*y%T,b,c) for k in group}
            assert orbit<=wanted
            wanted-=orbit
            size,rest=split(lcm(n//gcd(n,x),T//gcd(T,y),2 if b or c else 1),p)
            assert len(orbit)==phi(size)*order(p,rest)
            weighted+=len(orbit)
            orbits+=1
        assert raw==weighted==2*n*T and orbits==count(a,T,p)
        R=sum(phi(2**j)//order(p,2**j) for j in range(a+1))
        assert orbits<=2*T*R


def check_earlier_pages():
    cases=early=elements=0
    for a,k,T in product(range(6),range(7),range(1,17)):
        # Generate the subgroup in C_T x C_N, with initial even dyadic
        # component of order 2^k. Count each image element only once.
        N=2**max(a,k)
        page=2**a
        o=lcm(T,2**k)
        H={(i%T,(i*(N//2**k)+j*(N//page))%N)
           for i in range(o) for j in range(page)}
        I=gcd(page,o//T)
        L=lcm(o,page)
        h=v(gcd(o,page)//I)
        assert len(H)==o*page//I==2**h*L
        orders=Counter(lcm(T//gcd(x,T),N//gcd(y,N)) for x,y in H)
        assert max(orders)==L
        elements+=len(H)
        for p in (3,5,7,11,13,17):
            representatives=0
            for m,multiplicity in orders.items():
                # Either sign admits two auxiliary choices. Their possible
                # extra factor of two in the order leaves orbit size unchanged.
                power,rest=split(m,p)
                d=phi(power)*order(p,rest)
                assert order(p,lcm(2,rest))==order(p,rest)
                q,rem=divmod(multiplicity,d)
                assert rem==0
                representatives+=2*q
            assert representatives==count(h,L,p)
            if k<=a:
                assert representatives==count(a,T,p)
            cases+=1
            early+=k>a
    print(cases,'subgroup counts including',early,'earlier pages across',elements,'group elements')


def run():
    check_earlier_pages()
    assert count(23,5,3)==426
    cases=0
    for a,T,p in product(range(2,6),range(1,17),(3,5,7,11,13,17)):
        enumerate_classes(a,T,p)
        cases+=2
    print(cases,'signed partitions. T=5, p=3, a=23:',count(23,5,3))
    primes=list(primerange(3,515))
    trials=0
    for p in primes:
        V=max(v(p-1),v(p+1))
        for j in range(13):
            d=order(p,2**j)
            assert d in (1,2) if j<=V else d==2**(j-V)
            assert phi(2**j)<=2**(V-1)*d
    H=[F(0)]
    for j in range(1,258):
        H.append(H[-1]+F(1,j))
    for n in range(1,257):
        J=(n+1).bit_length()-1
        per=[p for p in primes if (p-1)//2<=n]
        exact=sum(n//((p-1)//2) for p in per)
        assert exact==sum(2*e%(p-1)==0 for p in per for e in range(1,n+1))
        assert exact<=n*H[n]
        for a in (2,5,9,12):
            cost=sum((n//((p-1)//2))*sum(phi(2**j)//order(p,2**j) for j in range(a+1)) for p in per)
            assert cost<=n*(H[n]+3*a*J*H[n+1])
            trials+=1
    budgets=0
    for p,m in product(primes[:13],range(2,49)):
        if m%p==0:
            continue
        d=order(p,m)
        assert p**d>=m+1
        for z in range(11):
            least=(d*z+1)//2
            assert all((d*z<=2*b)==(z<=2*b//d)==(b>=least) for b in (0,max(0,least-1),least,least+1))
            budgets+=1
    print(trials,'outside bounds and',budgets,'valuation tests')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
