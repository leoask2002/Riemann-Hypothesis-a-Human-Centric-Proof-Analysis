"""Exact finite controls for column-eighteen.md. Python standard library."""
from fractions import Fraction as Q
from itertools import combinations,permutations,product
from math import ceil
from random import Random

def subsets(t):
    for k in range(len(t)+1):
        yield from combinations(t,k)

def costs(seq,offset):
    q=a=f=s=z=0
    for gain,share in seq:
        q+=share
        a+=gain
        now=max(0,a-offset)
        s+=q*(now-f)
        z+=q*gain
        f=now
    return s,z

def schedule(pairs):
    return sorted(pairs,key=lambda x:(x[1]==0,x[0]/x[1] if x[1] else 0),reverse=True)

def envelope(pairs,offset):
    # Subset minima as a step function, integrated from h=0 to f.
    levels={}
    for subset in subsets(pairs):
        q=sum(x[1] for x in subset)
        h=max(0,sum(x[0] for x in subset)-offset)
        levels[h]=min(q,levels.get(h,q))
    total=0
    Qmin=sum(x[1] for x in pairs)
    last=max(levels)
    for h in sorted(levels,reverse=True):
        total+=(last-h)*Qmin
        Qmin=min(Qmin,levels[h])
        last=h
    return total

def checks():
    rng=Random(180)
    n=improved=0
    for _ in range(1000):
        m=rng.randint(2,4)
        count=rng.randint(1,8//m)
        offset=rng.randint(0,8)
        pairs=[]
        xi=D17=xi17=0
        for v in range(count):
            c=rng.randint(0,3)
            delta=[Q(rng.randint(0,22),2) for _ in range(m)]
            k=Q(rng.randint(0,6),128)
            xi+=m*k
            D17+=max(0,sum(delta)-m*(c+1))
            if sum(delta)>m*(c+1):
                xi17+=m*k
            pairs.extend((x-c,k) for x in delta if x>c)
        f17=max(0,D17-offset)
        D=sum(a for a,q in pairs)
        f=max(0,D-offset)
        assert D>=D17
        prefix,unshifted=costs(schedule(pairs),offset)
        exact=envelope(pairs,offset)
        assert 0<=exact<=prefix<=unshifted<=Q(m+1,2*m)*xi*D
        assert exact<=xi*f and exact<=xi17*f17+xi*(f-f17)
        assert -f+Q(3,2)*exact<=-f17+Q(3,2)*xi17*f17
        assert unshifted==sum(a*q for a,q in pairs)+sum(min(a*r,b*q)
                                      for (a,q),(b,r) in combinations(pairs,2))
        if len(pairs)<=5:
            assert unshifted==min(costs(order,0)[1] for order in permutations(pairs))
        improved+=f>f17
        n+=1
    assert improved
    # The ratio order need not minimize the shifted prefix bound.
    seq=[(Q(3),Q(1,20)),(Q(4),Q(2,20))]
    assert costs(schedule(seq),3)[0]>costs(seq[::-1],3)[0]
    print(n,'exact subset comparisons,',improved,'strict target increases')

def linear_checks():
    # Shift on the first m coordinates, identity elsewhere. M generators
    # have units p^src[i] relative to the naive coordinate basis.
    def run(m,src,diag,a,offset):
        d=len(src)
        assert min(src)>=0 and max(src)<=offset
        assert all(src[i]>=src[i-1] for i in range(1,m))
        for k in range(m+1):
            orders=[src[i]+diag[i-k] for i in range(k,m)]
            orders+=[src[i]+diag[i] for i in range(m,d)]
            assert min(orders)>=k*a
        target=m*a-offset
        deficit=sum(max(0,target-s-z) for s,z in zip(src,diag))
        return deficit
    for m in range(2,13):
        d=4*m
        for a in range(1,6):
            diag=[(m-1-i)*a for i in range(m)]+[m*a]*(d-m)
            deficit=run(m,[0]*d,diag,a,0)
            xi=Q(m,d)
            assert deficit==d*Q(m+1,2*m)*xi*m*a
    deficit=run(2,[0,5]+[0]*6,[0,-5]+[10]*6,5,5)
    assert deficit==10>Q(3,4)*2*5
    # Full powers alone do not imply the partial estimate. y^2=0,
    # column map identity on the shift block, y has a unit entry.
    shift=lambda x:(x[1],0)
    assert shift((0,1))==(1,0)
    assert all(shift(shift(x))==(0,0) for x in ((1,0),(0,1)))
    print('sharpness and shifted exclusion passed')

def induction_checks():
    # Exact exponent model. At step j, applying the selected operator on
    # the output contributes a gain g plus price r. Moving it to the input
    # subtracts r. Each valuation is rounded up in the O-normalization.
    n=0
    for E in (2,4,6):
        for flags in product((0,1),repeat=6):
            current=0
            target=0
            for j in range(3):
                high=flags[2*j:2*j+2]
                gain=sum(Q(3+j+v,7) for v in range(2) if high[v])
                pr=sum(j+v for v in range(2) if high[v])
                low=Q(j-1,5)-1
                current+=ceil(E*(low+gain+pr))-E*pr
                target+=low+gain
                assert current>=ceil(E*target)
                n+=1
    print(n,'signed valuation and price checks')

if __name__=='__main__':
    checks()
    linear_checks()
    induction_checks()
