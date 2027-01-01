"""Replay the joint error, both integer cases, and the historical scalar checks.
Python 3.10 or newer. Uses only exact rational and integer arithmetic.
"""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, isqrt


def input_value(z, t, n, nt, n2, m, k, C=0, b=1, cutoff=26, scale=1):
    # z=y^(1/8), x=t² and eps=log(y)/log(x)>0. Evaluate the source first.
    z,t,k,b=map(F,(z,t,k,b))
    y,x=z**8,t*t
    a=2*x*b*scale
    assert x>=3 and y>1 and z**3>=cutoff and C>=0
    assert all(isinstance(i,int) and i>0 for i in (n,nt,n2,m))
    assert b>0 and 0<=a<=2*x*b and n/(2*z)<=nt
    d=F(n2,n)
    assert 1/y<=d<=1 and t/y<=m<=t*z**4 and x*m<=k<=n*n*t/y
    err=y**C*(nt*a*(1+m*m/k)+m*(2*n*m*b*y+n2*k*b*y/(n*(n/y))))
    Q=nt*m*b
    G=4*t*y+(err+2*Q/x)/(Q*d/2)
    assert Q*d/2*(G-4*t*y)==err+2*Q/x
    lam=F(n,nt)
    one=4*t*y+4/(x*d)+y**C*(4*x/(m*d)+4*x*m/(k*d)+4*lam*m*y/d+2*lam*k*y*y/n**2)
    two=4*t*y+4*y/x+y**C*(8*t*z**21+4*t*z**9+4*t*z**4+4*y)
    assert G<=one<=two and (G==one)==(scale==1)
    if cutoff>=9:
        assert two<t*y**(C+3)
    return G/(t*y**C*z**21), G==two


def corners():
    for j,C in product(range(1,5),[0,1,3]):
        z=2**(2*j)
        t=2**(512*j)
        n=t*z**6
        m=t*z**4
        H,tight=input_value(z,t,n,n//(2*z),n//(z**8),m,t*t*m,C)
        assert tight and H>8
    t=2**256
    n=t*64
    m=t*16
    H,tight=input_value(2,t,n,n//4,n//256,m,t*t*m,cutoff=8)
    assert tight and H>8
    checked=0
    for z,t,C in product((F(21,10),F(3),F(13,3)),(F(7,4),F(50000),F(300000)),(0,2)):
        lo,hi=ceil(t/z**8),floor(t*z**4)
        for m in (lo,(lo+hi)//2,hi):
            n=isqrt(ceil(t*m*z**8))+1
            for f,g,h,a in product((0,1),(0,1),(0,F(1,2),1),(0,F(3,4),1)):
                k=t*t*m+h*(n*n*t/z**8-t*t*m)
                nt=ceil(n/(2*z))+f
                n2=ceil(n/z**8)+g
                input_value(z,t,n,nt,n2,m,k,C,F(3,5),cutoff=9 if z<3 else 26,scale=a)
                checked+=1
    print('12 simultaneous equalities, one failed relaxed cutoff,',checked,'additional scalar tests')


def log_bounds(x):
    # log(x) via x=2^j u, 1<=u<2. Bound the positive atanh series tail.
    def reduced(u):
        h=(u-1)/(u+1)
        assert F(0)<=h<=F(1,3)
        a=sum(2*h**i/i for i in range(1,41,2))
        return a,a+2*h**41/(41*(1-h*h))
    j=0
    while x>=2:
        x/=2
        j+=1
    return tuple(a+j*b for a,b in zip(reduced(x),reduced(F(2))))


def exponent():
    # Enclose a=26^(1/3), y0 and S with directed rational endpoints.
    def root_above(j):
        den=10**j
        lo,hi=2*den,3*den
        while hi-lo>1:
            mid=(lo+hi)//2
            if mid**3<26*den**3:
                lo=mid
            else:
                hi=mid
        assert lo**3<26*den**3<hi**3
        return F(hi,den)
    a1=root_above(22)
    a0=a1-F(1,10**22)
    def S(a):
        return 8+4/a**12+4/a**17+4/a**13+4/(a*134**3)
    assert 5932<a0**8<a1**8<5933 and a0**5>220 and a0**2>8
    assert 4/a0**5+4/a0**12+12/a0**13<F(1,50)
    assert (F(399,400)*a0**4)**2*3>133**2
    assert (134/a1**4)**2>3 and 134/a0**4<F(7,4)
    assert (a1*F(401,400))**4<81 and F(37,216)<F(4,7)**3
    assert F(4*486,220)<10 and F(32,6)>5
    assert F(8*399**2,400**2)>7 and F(3*101**2,100**2)<4
    lb=F(21,8)+log_bounds(S(a1))[0]/log_bounds(a1**8)[1]
    ub=F(21,8)+log_bounds(S(a0))[1]/log_bounds(a0**8)[0]
    assert F('2.86433948731663')<lb<ub<F('2.86433948731664')
    print('2.86433948731663 < beta < 2.86433948731664')
    for j,zero in product(range(4,16),(False,True)):
        z=root_above(j)
        p,q=z.numerator,z.denominator
        t=134/z**4
        if zero:
            n,nt,n2=676*p*p,338*p*q,q*q
        else:
            n,nt,n2=2*p**8,p**7*q,2*q**8
        H,_=input_value(z,t,n,nt,n2,134,n*n*t/z**8)
        assert (nt*nt==169*n*n2)==zero
        u,v=2*z*nt/n-1,z**8*n2/n-1
        assert 0<=u and 0<=v and (1+u)*(1+v)<F(400,399)
        assert u+v+(z/a1-1)>F(5,n*n)
        if zero:
            den=F(nt,n).denominator
            assert n%(den*den)==0 and abs(208*F(nt,n)**3-1)>=F(1,den**3)
        else:
            assert abs(4*a0*a0*(F(nt,n)**2-169*F(n2,n)))>=4*a0*a0/n**2
        assert S(a0)-F(25,10**j)<H<S(a1)
    print('24 near-extremal inputs covering both integer cases')


def historical():
    # Positive and negative controls. No numerical transcendental assumptions.
    count=0
    for D,J0,r,E in product(range(1,21),range(1,21),range(1,5),range(1,9)):
        if J0>D:
            continue
        J=ceil(F(2*D,J0))
        assert J0*(2**r*J*E)<=3*D*2**r*E
        count+=1
    for x,k,z in product(map(F,range(1,9)),map(F,range(1,9)),(F(1,3),F(1))):
        m=min(1,k/x)
        assert (x*z/2)*m**2/k<=F(m,2)
        count+=1
    for x,z,r in product(range(1,11),(F(1,8),F(1,2),F(1)),range(2,8)):
        h=z/x
        assert h**r*x**(r-1)<=h*h*x
        count+=1
    for M,L,c in product(range(1,9),range(1,8),range(1,6)):
        a=F(1,6*c*M*L)
        g=[(-1)**i*i for i in range(1,M+1)]
        assert c*c*a*a*L*sum(g)**2<=a*c*sum(i**2 for i in g)/4
        count+=1
    assert -F(1,2)+2*F(1,2)**2/2==-F(1,4)
    # Counts on z=2^s grow faster than any constant multiple of 2^r.
    for s in range(2,10):
        for r in (1,10,100):
            assert F((2**s)**r,2**r)==2**((s-1)*r)
    for n,z in product(range(1,23),range(-50,51)):
        a,b=z*z+F(2*z,n),z*z-F(2*z,n)
        assert min(a,b)>=-F(1,n*n) and abs(a-b)==F(4*abs(z),n)
    # Threshold checks for Behrend via rational log bounds.
    ll,lh=log_bounds(F(2))
    assert 12*ll>(F(50,19))**2 and 12*ll>(F(69,50)*3*lh)**2
    assert sum(F(1,i) for i in (1,1,2,6,24))>F(8,3)
    print(count,'local arithmetic examples, two rejected readings and the 4096 cutoff')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    corners()
    exponent()
    historical()
