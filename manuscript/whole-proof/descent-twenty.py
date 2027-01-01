"""Finite checks for descent-twenty.md. Run with assertions. No number-field library required."""
from collections import Counter
from itertools import product
from math import gcd, isqrt


def val(p,n):
    assert n>0
    a=0
    while n%p==0:
        a+=1
        n//=p
    return a


def geom(a,k,n):
    # a^k and its geometric sum, including the case a-1 is a zero divisor.
    if not k:
        return 1,0
    b,s=geom(a,k//2,n)
    c,t=b*b%n,s*(1+b)%n
    return (a*c%n,(t+c)%n) if k%2 else (c,t)


def cyclic():
    counts=Counter()
    for p in (2,3,5,7):
        for j,r in product(range(2 if p==2 else 1,4), range(1,4)):
            if p**(j+r)>20000:
                continue
            q=p**(r+j)
            for g in range(1,q):
                if g%p==0:
                    continue
                m=q//p*(p-1)
                for f in set([2,3,p]):
                    while m%f==0 and pow(g,m//f,q)==1:
                        m//=f
                assert pow(g,m,q)==1
                minus=(m%2==0 and pow(g,m//2,q)==q-1)
                for h in (1,2,p,2*p,p*p,2*p*p):
                    n=q*p**val(p,h)
                    a=pow(g,-h,n)
                    assert a==pow(g+q,-h,n)
                    b,norm=geom(a,m,n)
                    assert b==1 and (a-1)*norm%n==0
                    # Both cyclic H1 and H2 have this order.
                    k=gcd(a-1,n)*gcd(norm,n)//n
                    if p==2 and minus:
                        assert g==q-1 and m==2 and k==2
                        counts['sign obstruction']+=1
                    else:
                        assert k==1
                        counts['odd' if p!=2 else 'principal or nonsplit']+=1
                    if p==2 and h%2==0:
                        u=(g if g%4==1 else -g)%q
                        assert pow(u,-h,n)==a
                        _,s=geom(a,1 if minus else m,n)
                        assert gcd(a-1,n)*gcd(s,n)==n
                        counts['real quotient']+=1
    return dict(counts)


def tame():
    # R^2, with scalar tame action and a commuting principal generator.
    # For gamma use arbitrary triangular lifts of a unipotent reduction.
    cases=0
    for p,r in [(3,1),(3,2),(5,1)]:
        q=p**r
        e=p-1
        w=next(x for x in range(1,q) if pow(x,e,q)==1 and
               len({pow(x,i,p) for i in range(e)})==e)
        points=list(product(range(q),repeat=2))
        for i,j,b,a in product(range(q//p),range(q//p),range(q),range(e)):
            u,v=1+p*i,1+p*j
            gamma=lambda x,y: ((u*x+b*y)%q,v*y%q)
            logsum=0
            for h in range(1,2*e+2):
                z=pow(1+p,-h,q)
                # Compute Hom_D directly by values on the two basis elements.
                hom=[(x,y) for x,y in points if
                    (pow(w,a,q)-pow(w,-h,q))*x%q==0 and
                    (pow(w,a,q)-pow(w,-h,q))*y%q==0 and
                    (u-z)*x%q==0 and (b*x+(v-z)*y)%q==0]
                image={((gamma(x,y)[0]-z*x)%q,(gamma(x,y)[1]-z*y)%q)
                       for x,y in points}
                matched=(a+h)%e==0
                assert len(hom)==(q*q//len(image) if matched else 1)
                assert (len(hom)>1)==matched
                logsum+=val(p,len(hom))
                k,d=divmod(h,e)
                assert logsum<=2*r*(k+int((-a-1)%e<d))
                cases+=1
    return cases


def quadratics():
    for D,p,l,x,u in [(257,3,2,17,16),(-139,3,5,19,0),(4097,5,2,65,64),(-127,5,2,1,0)]:
        assert all(abs(D)%(n*n) for n in range(2,isqrt(abs(D))+1))
        assert D%4==1 and pow(D,(p-1)//2,p)==p-1
        # omega=(1+sqrt(D))/2. Check splitting at l and inertia at p.
        f=lambda z:z*z-z+(1-D)//4
        assert sum(f(z)%l==0 for z in range(l))==2
        assert not any(f(z)%p==0 for z in range(p))
        assert (x*x-D)==4*l**p and (x-1)%2==0
        if p==5:
            assert gcd(2*3*5*7,abs(D))==1
        # (x+sqrt(D))/2 has omega coefficient 1, so l cannot divide it.
        if D>0:
            assert l==2 and u**2-D==-1 and D-8*u>0 and (D-8*u)**2>64*D
        else:
            assert abs(D)>4*l
        assert isqrt(l)**2!=l
    assert 4097<66**2
    primes=[p for p in range(2,33) if all(p%d for d in range(2,isqrt(p)+1))]
    roots={p:sum((x*x-x-1024)%p==0 for x in range(p)) for p in primes}
    assert {p:n for p,n in roots.items() if n}=={2:2,7:2,11:2,17:1,23:2,31:2}
    for x,y,v in [(17,1,-8*7*17),(51,1,-2*11*17),(85,1,2*17*23),(136,2,17*31)]:
        assert (x-y)%2==0 and x*x-4097*y*y==4*v
    return '257, -139, 4097, -127'


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print('Cyclic tests',cyclic())
    print('Hom and sum tests',tame())
    print('Discriminants',quadratics())
