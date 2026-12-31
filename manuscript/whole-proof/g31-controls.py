"""Exact scalar checks. Use Python with assertions enabled, no external packages."""
from fractions import Fraction as F
from itertools import product
from random import Random


def minimum_ratio():
    count=ties=zero=0
    for p,g,d,m in product(product((-2,0,1,4),repeat=3),product((0,1),repeat=3),
                           [(1,1,1),(1,9,12),(60,10,1)],[-3,0,2]):
        points=sorted(set(p))
        mean=lambda a: F(sum(x*y for x,y in zip(a,d)),sum(d))
        loss=mean(g)
        if mean(p)-loss<=m:
            continue
        cutoff=next(z for z in points if z>m and mean([x-m if x<=z else 0 for x in p])>=loss)
        def ratio(z):
            s=mean([min(z,x) for x in p])-loss
            return (z-s)/(s-m) if s>m else None
        r=ratio(cutoff)
        assert r is not None and r>=0
        count+=1
        ties+=int(sum(ratio(x)==r for x in points)>1)
        zero+=int(r==0)
        for z in points+[F(a+b,2) for a,b in zip(points,points[1:])]+[min(points)-1,max(points)+1]:
            other=ratio(z)
            assert other is None or r<=other
    assert ties and zero
    # Score controls in g31-cutoff. log(200)<8*log(2)<8 and log(200/99)>log(2)>1/2.
    assert F(199,100)-F(4,100)*8>1 and F(101,100)-F(396,100)*F(1,2)<1
    print("Ratio tests, tied minima, zero minima",count,ties,zero)


def margins():
    rng=Random(201731)
    n=1000
    for _ in range(n):
        f=rng.randint(1,6)
        b=rng.randint(1,5)
        t=rng.randint(12*f*b*b,30*f*b*b)
        sigma=F(t-1,t-2)**f
        delta=1-1/sigma
        assert 0<=delta<=F(1,2) and sigma-1<=F(4*f,t)
        frac=lambda: F(rng.randrange(101),100)
        h=(1-F(4*f,t)*b*b)*frac()
        c=rng.randint(4,9)
        a,j,x=frac(),frac(),frac()
        level=c*a*frac()
        rho=c*x*frac()
        ta=b*b*frac()
        off=(ta+2*j)*sigma*frac()
        q=c*(j+a+x)+1-rho-level-off+ta-h
        terms=((c-4)*j,c*a-level,c*x-rho,1-F(4*f,t)*b*b-h,
               (4-2*sigma)*j,F(4*f,t)*b*b-(sigma-1)*ta,(ta+2*j)*sigma-off)
        assert min(terms)>=0 and sum(terms)==q
    # A ceiling at a single translate does not supply the universal gap bound.
    theta,gap=[1,0],[1,100]
    assert max(theta)==theta[0] and gap[0]==1<max(gap) and all(a<=b for a,b in zip(theta,gap))
    print("Seven-term expansions",n)


def historical():
    # Polynomial coefficient arrays indexed from the constant term up.
    a,b,c=[-1,0,-2,0,-1],[1,0,-2,0,1],[0,0,4,0,0]
    assert all(x+y+z==0 for x,y,z in zip(a,b,c))
    def wronskian(p,q):
        return [sum((i-j)*x*y for i,x in enumerate(p) for j,y in enumerate(q) if i+j==k+1)
                for k in range(8)]
    assert wronskian(c,b)==wronskian(b,a)==[0,8,0,0,0,-8,0,0]
    assert 1+1+1+2==4+2-1
    cubes=[[0,0,0,1],[1,-3,3,-1],[-1,0,0,0]]
    assert all(sum(v)%3==0 for v in zip(*cubes))
    assert all(j*c%3==0 for p in cubes for j,c in enumerate(p))
    # 3 >= log(6)/0.6 because exp(1.8)>6, directly by the partial sum.
    from math import factorial
    assert sum(F(9,5)**j/factorial(j) for j in range(8))>6
    assert 3*(F(6,5)**3-3*F(1,5)**3)/6==F(213,250)>F(1,2)
    print("Wronskian identity, weighted degree, characteristic and volume controls passed")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    minimum_ratio()
    margins()
    historical()
