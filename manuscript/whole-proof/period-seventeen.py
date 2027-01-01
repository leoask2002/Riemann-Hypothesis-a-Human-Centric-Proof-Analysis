"""Exact, finite controls for period-seventeen.md. Standard Python 3."""
from fractions import Fraction as Q
from math import inf, ceil
from itertools import product
from random import Random

# O = Z_5[sqrt(2)] is unramified. Work in the integral polynomial subring.
def plus(a,b):
    return a[0]+b[0],a[1]+b[1]

def times(a,b):
    x,y=a
    z,w=b
    return x*z+2*y*w,x*w+y*z

def v(x):
    if x==(0,0):
        return inf
    a,b=x
    n=0
    while a%5==b%5==0:
        a,b=a//5,b//5
        n+=1
    return n

def mul(a,b):
    return tuple(plus(times(a[2*i],b[j]),times(a[2*i+1],b[j+2]))
                 for i in range(2) for j in range(2))

def smith(a):
    x,y,z,w=a
    low=min(map(v,a))
    det=plus(times(x,w),times((-y[0],-y[1]),z))
    return low,v(det)-low if low!=inf else inf

def direction_tests():
    rng=Random(713)
    values=[0,0,1,-1,5,25]
    r=lambda:rng.choice(values)
    rand=lambda:tuple((r(),r()) for _ in range(4))
    count=sing=nontrivial=0
    for _ in range(10000):
        # D maps M to the final chart. The product D psi is rational.
        d=tuple((r(),0) for _ in range(4))
        psi=tuple((r(),0) for _ in range(4))
        y=rand()
        sy=smith(y)
        target=smith(mul(d,psi))
        order=min(map(v,mul(d,y)))
        sing+=target[1]==inf
        for h in range(4):
            tail=sum(n>h for n in sy)
            count+=1
            if tail==1 and order>h:
                nontrivial+=1
            assert all(t>=order-h for t in target[tail:])
    # A projection onto the irrational line (-sqrt(2),1).
    z=(0,0)
    a=(0,1)
    one=(1,0)
    proj=z,(0,-1),z,one
    chart=one,a,z,z
    assert smith(proj)==(0,inf) and smith(mul(chart,proj))==(inf,inf)
    assert smith((one,z,z,one))==(0,0)
    assert all(v((x,y))==0 for x,y in product(range(5),repeat=2) if x or y)
    assert sing and nontrivial
    print('Smith thresholds',count,'singular matrices',sing,'nontrivial one-direction tests',nontrivial)

def gains():
    n=improved=0
    alpha_sigma=Q(6,5)
    for delta in product(map(Q,[0,1,Q(3,2),3,5]),repeat=3):
        for c in product([1,2],repeat=3):
            for base,a in product([0,Q(1,3),2],[0,1,2]):
                xi=[Q(1,20),Q(1,10),Q(1,5)]
                old=max(0,base+sum(delta)-a-sum(c))
                sell=[i for i in range(3) if delta[i]>c[i]]
                f=max(0,sum(delta[i]-c[i] for i in sell)-a)
                new=base+f
                assert old<=new<=base+sum(delta)
                assert new==base+max([0]+[sum(t*(u-v) for t,u,v in zip(mask,delta,c))-a
                                             for mask in product([0,1],repeat=3)])
                j=sum(xi)*old
                jp=sum(xi[i] for i in sell)*f
                assert -new+alpha_sigma*jp<=-old+alpha_sigma*j
                improved+=new>old
                n+=1
    assert improved
    print('subset controls',n,'strict increases',improved)

def exclusions():
    for m in range(1,24):
        # Two m-th powers of a backward shift of dimension 2m.
        image=lambda k:{i-k*m for i in range(2*m) if i>=k*m}
        orders=[4*m]*m+[0]*m
        for k in range(3):
            assert all(orders[i]>=4*m*k for i in image(k))
        failed=2*m-len(image(1))
        deficit=2*m*(6*m)-sum(orders)
        assert deficit==8*m*m>2*failed*(4*m-m)
    # A ceiling in an extended valuation gives a real lower bound even
    # after a shift not divisible by E/e. Include negative targets.
    for e,scale,H,n in product(range(1,5),range(1,5),range(6),range(-20,21)):
        E=e*scale
        t=Q(n,7)
        assert ceil(Q(ceil(E*t)-H,scale))==ceil(e*(t-Q(H,E)))
    print('exclusions and ceiling controls passed')

if __name__=='__main__':
    direction_tests()
    gains()
    exclusions()
