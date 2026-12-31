"""Rational scalar and hull checks, plus high precision cell and allocation tests."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from random import Random
from itertools import combinations


def scalar():
    # Avoid floating exponentiation, x=t^1024 and x^eps=t^16.
    rng=Random(124)
    for j in range(1,6):
        t=2**j
        x,s,u=t**1024,t**512,t**16
        n=x*x
        assert 26<=t**6
        for i in range(60):
            nt=rng.randint(n//(2*t*t),n)
            n2=rng.randint(n//u,n)
            m=rng.randint(s//u,s*t**8)
            k=rng.randint(x*m,n*n*s//u)
            b=rng.randrange(1,120)
            a=rng.randrange(0,2*x*b+1)
            if i==0:
                nt,n2,m=n//(2*t*t),n//u,s*t**8
                k,b,a=x*m,1,0
            if i==1:
                nt,n2,m=n//(2*t*t),n//u,s//u
                k,b,a=n*n*s//u,1,2*x
            q,d=nt*m*b,F(n2,n)
            raw=nt*a*(1+F(m*m,k))+m*(2*n*m*b*u+F(n2*k*b*u*u,n*n))
            terms=[F(2*a,m*b)/d,F(2*a*m,b*k)/d,F(4*n*m*u,nt)/d,F(2*n*k*u*u,nt*n*n)]
            caps=[4*s*t**32,4*u,8*s*t**42,4*s*t**18]
            assert sum(terms)==2*raw/(q*d)
            assert all(z<=w for z,w in zip(terms,caps))
            if not i:
                assert terms[2]==caps[2]
            if i==1:
                assert terms[0]==caps[0] and terms[3]==caps[3]
            # The scalar conclusion still has room with the original cutoff.
            assert 4*s*u+sum(terms)+F(4,x)/d<=s*u**3


def hull(rows):
    result=[]
    for c in rows:
        while len(result)>=2:
            (x,y),(u,v)=result[-2:]
            if (v-y)*(c[0]-u)<(c[1]-v)*(u-x):
                break
            result.pop()
        result.append(c)
    return result


def signed():
    # Ordinates here are already lifted. Check against every admissible chord.
    rng=Random(17)
    for j in range(250):
        data=[(i,rng.randint(-80,80)) for i in range(1,11)]
        knots=hull(data)
        for t in range(2,21):
            x=F(t,2)
            def mix(a,b):
                return a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0])
            cost=min(mix(a,b) for a,b in combinations(data,2) if a[0]<=x<=b[0])
            assert cost==next(mix(a,b) for a,b in zip(knots,knots[1:]) if a[0]<=x<=b[0])
    # On [1,3] lift the caps -4,100,-4. The lifted endpoint chord stays
    # negative, while clipping first to 0,100,0 leaves positive interior cost.
    assert 3*D(3).ln()<4
    assert D('1.5')*D(3).ln()>2*D(2).ln()


def cell(a,b,t):
    # Integrate the affine chord minus y log y with weight y^(-1-theta).
    p=1-t
    slope=(b*b.ln()-a*a.ln())/(b-a)
    intercept=a*(a.ln()-slope)
    def prim(y):
        return (slope-y.ln()+1/p)*y**p/p-intercept*y**(-t)/t
    value=prim(b)-prim(a)
    h=b-a
    assert h**3/(12*b**(2+t))<value<h**3/(12*a**(2+t))
    return value


def allocation():
    getcontext().prec=70
    # Log trapezoid and y log y trapezoid costs have opposite signs.
    for aa in range(1,34):
        for h in range(1,10):
            a,b=D(aa),D(aa+h)
            delta=(a+b)*(b/a).ln()/2-h
            price=h*(a*a.ln()+b*b.ln())/2-((b*b*b.ln()-a*a*a.ln())/2-(b*b-a*a)/4)
            assert D(h**3)/(3*(a+b)**2)<delta<D(h**3)/(12*a*b)
            assert abs(price-D(h**3)/(4*(a+b))+a*b*delta/(a+b))<D('1e-60')
            assert price<D(h**3)/(6*(a+b))*(1+(D(h)/(a+b))**2/2)
            cell(a,b,D(2)/3)
    # rho=1/8 and N=B^(3/16). Use Y=t^32 so N=t^9.
    for t in [2,3]:
        # Thin by an exact constant for faster tests.
        n=t**9//8
        lo,hi=D(t)**4,D(t)**6
        knots=[(lo+(hi-lo)*i/n)**8 for i in range(n+1)]
        val=sum(cell(a,b,D(5)/8) for a,b in zip(knots,knots[1:]))
        asym=(8*(hi-lo))**3/(12*n*n)
        ratio=val/asym
        print(n,"cells, integral / prediction",float(ratio))
        assert abs(ratio-1)<D('.02')


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    scalar()
    signed()
    allocation()
    print("300 scalar profiles, 250 hulls, 297 curvature checks and two allocations passed")
