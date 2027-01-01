"""Exact controls for the signed test on rational simple-pole data. No complex floats."""
from fractions import Fraction as Q
from itertools import product


def distance(s, t, p):
    x,y=p
    return (s-x)**2+(t-y)**2


def coefficient(s,t,p,k):
    # (-1)^k times derivative divided by k! for a unit simple pole
    a,b=s-p[0],t-p[1]
    d=distance(s,t,p)
    u,v=a/d,-b/d
    x,y=Q(1),Q(0)
    for _ in range(k+1):
        x,y=x*u-y*v,x*v+y*u
    assert (x*x+y*y)*d**(k+1)==1
    return x,y


def detection():
    s=Q(3)
    real=(Q(1),Q(0))
    p=(Q(7,5),Q(6,5))
    q=(Q(9,5),Q(8,5))
    pts=[real,p,q,(p[0],-p[1]),(q[0],-q[1])]
    assert {distance(s,0,x) for x in pts}=={4}
    trials=0
    for mask in range(1,8):
        sites=[x for i,x in enumerate(pts) if mask & (1<<[0,1,2,1,2][i])]
        for direction,n in product((-1,1),range(1,41)):
            t=direction*Q(1,2**n)
            nearest=max(sites,key=lambda x:direction*x[1])
            d=distance(s,t,nearest)
            assert all(distance(s,t,x)>d for x in sites if x!=nearest)
            if nearest==real:
                assert coefficient(s,0,real,n)[0]>0
            else:
                assert d<4
            trials+=1
    return trials


def missed_by_lattice():
    # Equal residues 1/2. Use a rational bound for every |t| >= 1.
    p=(Q(1),Q(1,4))
    q=(p[0],-p[1])
    counts=[]
    for s in map(Q,[3,4,5,8,16]):
        d=distance(s,0,p)
        D=distance(s,1,p)
        assert D>d
        hits=0
        u0,v0=coefficient(s,0,p,0)
        x,y=u0,v0
        for k in range(1,481):
            x,y=x*u0-y*v0,x*v0+y*u0
            if x<0 and x*x*D**(k+1)>1:
                hits+=1
                if hits==1:
                    # At this order the real companion dominates all lattice frequencies.
                    for t in range(-4,5):
                        a,b=coefficient(s,t,p,k)
                        u,v=coefficient(s,t,q,k)
                        assert ((a+u)**2+(b+v)**2)/4 <= x*x
        assert hits>0
        counts.append(hits)
    return counts


def bounded_gap():
    # The pair has real part above theta. Its poles evade all centers in this product.
    theta=Q(1,2)
    points=[(Q(501,1000),Q(j,2)) for j in (-1,1)]
    assert (100-theta)**2-(100-points[0][0])**2<Q(1,4)
    n=0
    for s,t,p in product(range(3,101),range(-12,13),points):
        assert distance(s,t,p)>(s-theta)**2
        n+=1
    return n


def signs():
    # Four-point Fourier triangle bound with a signed companion.
    count=0
    for f in product(range(-3,4),repeat=4):
        a,b,c,d=f
        pos=sum(max(x,0) for x in f)
        assert 2*pos-sum(f)==sum(map(abs,f))
        assert (a-c)**2+(d-b)**2<=(2*pos-sum(f))**2
        count+=1
    return count


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    print(detection(),'ties,',bounded_gap(),'gap distances,',signs(),'signed Fourier controls')
    print('Simultaneous negative orders through 480 at five centers',missed_by_lattice())
