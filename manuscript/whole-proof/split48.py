"""Direct counts for a genus-three split-prime test. No algebra system required."""
from itertools import product
from math import prod

P,L = 71,29


def fixed_counts():
    # For each s, t=x^7 and t^10=20^(-s). Count x=0 separately.
    assert pow(20,7,P)==1 and 20!=1
    def roots(t):
        return sum(1 for y in range(P) if (y*y-t+1)%P==0)
    return [1+roots(0)+7*sum(roots(t) for t in range(1,P)
                            if pow(t,10,P)==pow(20,-s,P))
            for s in range(7)]


def phases(n):
    m=L**n
    z=7
    for j in range(1,n):
        z,=[k for k in range(z,L**(j+1),L**j) if pow(k,7,L**(j+1))==1]
    assert pow(z,7,m)==1 and (z-1)%L
    tr=[1+P-x for x in fixed_counts()]
    units=[sum(t*pow(z,-i*s,m) for s,t in enumerate(tr))*pow(7,-1,m)%m
           for i in range(1,7)]
    for s,t in enumerate(tr):
        assert sum(u*pow(z,i*s,m) for i,u in enumerate(units,1))%m==t%m
    assert all(units[i]*units[5-i]%m==P%m for i in range(3))
    return units


def direct_counts():
    # Independent count over fields of degrees one, two and three.
    # The moduli X^2+1 and X^3+X+1 have no linear factor.
    assert all((x*x+1)%P and (x**3+x+1)%P for x in range(P))
    totals=[]
    for d in (1,2,3):
        def mul(u,v):
            a,b,c=u
            x,y,z=v
            i,j,k,r,t=a*x,a*y+b*x,a*z+b*y+c*x,b*z+c*y,c*z
            if d==2:
                i-=k
                k=0
            if d==3:
                i-=r
                j-=r+t
                k-=t
            return (i%P,j%P,k%P)
        def elements():
            for u in product(range(P),repeat=d):
                yield u+(0,)*(3-d)
        squares={mul(y,y) for y in elements()}
        assert len(squares)==(P**d+1)//2
        count=1
        for x in elements():
            sq=mul(x,x)
            a,b,c=mul(mul(sq,sq),mul(sq,x))
            point=((a-1)%P,b,c)
            count+=2*(point in squares)-(point==(0,0,0))
        totals.append(count)
    return totals


def check():
    counts=fixed_counts()
    assert counts==[64,85,99,43,57,57,99]
    m=L**2
    u=phases(2)
    assert u==[445,4,478,206,228,329]
    powers=[pow(x,14,m) for x in u]
    assert powers==[463,30,376,376,59,289]
    # A separate verification with no twisted fixed points or roots of unity.
    totals=direct_counts()
    a,b,c=[1+P**d-v for d,v in enumerate(totals,1)]
    e2=(a*a-b)//2
    e3=(a**3-3*a*b+2*c)//6
    assert 2*e2==a*a-b and 6*e3==a**3-3*a*b+2*c
    coeff=[1,-a,e2,-e3,P*e2,-P*P*a,P**3]
    poly=[1]
    for v in u:
        poly=[x-v*y for x,y in zip(poly+[0],[0]+poly)]
    assert all((x-y)%m==0 for x,y in zip(poly,coeff,strict=True))
    def roots(k):
        return [x for x in range(k) if sum(c*x**(6-i) for i,c in enumerate(coeff))%k==0]
    assert roots(L)==[3,4,10,14,25]
    positive=[x for x in roots(m) if pow(x,14,L)==1]
    assert positive==[4,228] and [pow(x,14,m) for x in positive]==[30,59]
    print("Point counts",totals,"characteristic polynomial",coeff)
    for n in range(1,13):
        q=L**n
        u=phases(n+1)
        f=14*L**(n-1)
        s=[pow(x,f,q*L) for x in u]
        assert [v%q for v in s]==[q-1,1,q-1,q-1,1,q-1]
        assert s[1]==1+q and s[4]==1+2*q
        assert prod(v-1 for v in s)%(q*q*L)!=0
        assert prod(v-1 for v in s)%(q*q)==0
        assert pow(P,f,L)==1
        # Check the proper divisors obtained by dropping each prime.
        for a in (2,7,L):
            if f%a==0:
                assert pow(P,f//a,q)!=1
        # All automorphisms of the seventh roots give rotations.
        g={tuple(pow(x,f,q) for x in (u[(a*i)%7-1] for i in range(1,7))) for a in range(1,7)}
        assert len(g)==3
        g.add((1,)*6)
        assert all(tuple(x*y%q for x,y in zip(v,w)) in g for v,w in product(g,repeat=2))
        assert all(v.count(1)>=2 and v==v[::-1] for v in g)
        assert all(sum(col)%q==0 for col in zip(*g))
    print("Fixed counts",counts,"four-element subgroups and exact exponent checked through n=12")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    check()
