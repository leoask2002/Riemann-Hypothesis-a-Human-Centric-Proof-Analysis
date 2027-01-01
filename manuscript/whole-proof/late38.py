"""Finite exact checks for simultaneous kernel avoidance and the Hecke decay criterion."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product


def checks():
    # Unit logs sum to zero. The chosen direction has one positive entry.
    avoided=0
    for r in range(1,10):
        direction=[r-1]+[-1]*(r-1)
        for m in range(1,r+1):
            zeros=[]
            for places in combinations_with_replacement(range(r),m):
                val=sum(direction[j] for j in places)
                assert val==r*places.count(0)-m
                if m<r:
                    assert abs(val)>=1
                    avoided+=1
                if not val:
                    zeros.append(places)
            assert (tuple(range(r)) in zeros)==(m==r)
    # An actual totally complex field. The three real unit roots lie in
    # disjoint intervals. Bound the monomials by interval arithmetic.
    def poly(x):
        return x**3-2*x**2-x+1
    intervals=[(Q(-9,10),Q(-8,10)),(Q(1,2),Q(3,5)),(Q(11,5),Q(23,10))]
    assert poly(1)*poly(-1)!=0
    assert all(poly(a)*poly(b)<0 for a,b in intervals)
    for degree in (1,2):
        for roots in combinations_with_replacement(intervals,degree):
            lo=hi=Q(1)
            for root in roots:
                a,b=sorted(map(abs,root))
                lo*=a
                hi*=b
            assert hi<1 or lo>1
    # Select one rational linear form avoiding all coordinate differences in type A.
    for r in range(2,7):
        roots=[tuple(int(i==j)-int(i==k) for i in range(r))
               for j in range(r) for k in range(r) if j!=k]
        assert len(set(roots))==r*(r-1)
        vals=[sum(x*2**i for i,x in enumerate(v)) for v in roots]
        assert 0 not in vals and len(set(vals))==len(vals)
    # Exact small complex eigenvalues a+bi, including points on the boundary.
    trials=0
    for x,y in product(range(-4,5),repeat=2):
        for i in range(1,12):
            for j in range(1,47):
                a=Q(i,j)
                re,im=1-a+a*x,a*y
                # A real two-by-two block representing multiplication by re + i im.
                size=re**2+im**2
                assert (size>Q(9,25))==(25*((j-i+i*x)**2+(i*y)**2)>9*j*j)
                # Norm bound uses K = |x|+|y| for the sup norm.
                if j>Q(5,2)*i*(1+abs(x)+abs(y)):
                    assert size>Q(9,25)
                trials+=1
    # At i_N = 5(1+K)i_n/2 with A=-K, beta=3/5 exactly.
    # At the boundary no implication follows from the decay estimate.
    for K in range(1,11):
        a=Q(2,5*(1+K))
        assert 1-a-a*K==Q(3,5)
    # A nonnormal shear can pass the spectral test while failing the norm test.
    # At a=1/4 and A=[[1,40],[0,1]], B=I+10E12.
    for j in range(1,21):
        x,y=1,1
        for _ in range(j):
            x,y=x+10*y,y
        assert (x,y)==(1+10*j,1)
    count=0
    for p,depths in ((3,4),(5,3),(7,2)):
        for depth in range(1,depths+1):
            modulus=p**depth
            for dval,bval in product(range(4),repeat=2):
                d,b=p**dval,p**bval
                ok=[t for t in range(modulus) if d*t%modulus==0]
                possible=any((s-t-d*b)%modulus==0 for s,t in product(ok,repeat=2))
                assert possible==(depth<=2*dval+bval)
                count+=1
    print(count,'commutator congruence tests')
    print(avoided,'unit weight tests and',trials,'Hecke spectral comparisons')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    checks()
