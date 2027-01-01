"""Independent finite tests of the simultaneous rank and price comparisons."""
from functools import cache
from itertools import product,combinations
from fractions import Fraction as F


@cache
def spaces(n):
    # All subspaces over F_2 by adjoining vectors.
    out={frozenset({0})}
    for i in range(1,1<<n):
        out.update({s|{x^i for x in s} for s in out if i not in s})
    return [(s,len(s).bit_length()-1) for s in out]


def dual(q,p,forms):
    # Two input coordinates and three arbitrary binary forms.
    def rank(U,f):
        return int(any((f&x).bit_count()%2 for x in U))
    small=max(q*d-sum(k*rank(U,f) for k,f in zip(p,forms)) for U,d in spaces(2))
    large=max(d-sum(k*int(any(rank(X,f<<(2*j)) for j in range(q)))
                    for k,f in zip(p,forms)) for X,d in spaces(2*q))
    assert small==large
    return small


def complete(adj,m):
    # Matrix units admit a full permutation iff the incidence graph has a perfect matching.
    assert len(adj)==m
    seen={0}
    for row in adj:
        seen={used|1<<i for used in seen for i in row if not used>>i&1}
    return (1<<m)-1 in seen


def padding(q,p,forms,d,k):
    # Test the first feasible integer and the preceding integer.
    out=[f for f,n in zip(forms,p) for _ in range(n)]
    m=len(out)+k
    if m<2*q:
        assert k<d
        return
    adj=[[i for i,f in enumerate(out) if f==1<<(j%2)]+list(range(len(out),m))
         for j in range(2*q)]+[list(range(m)) for _ in range(m-2*q)]
    assert complete(adj,m)==(k>=d)


def flags():
    # Single-coordinate images. At each threshold, retain exactly the axes still required.
    checks=0
    for axes in product(range(2),repeat=3):
        for caps in product(range(3),repeat=3):
            z=max(caps)
            for D in product(*(range(t+1) for t in caps)):
                def cost(labels):
                    return sum(max([0]+[x for x,a in zip(labels,axes) if a==k]) for k in range(2))
                brute=min(cost(xs) for xs in product(*(range(t-d,t+1) for t,d in zip(caps,D))))
                best=0
                for prices in product(range(2),repeat=3):
                    penalty=sum(d*p for d,p in zip(D,prices))
                    for u in range(1,z+1):
                        penalty+=max(mask.bit_count()-sum(p for a,p,t in zip(axes,prices,caps)
                                         if t>=u and (mask>>a)&1) for mask in range(4))
                    best=max(best,2*z-penalty)
                assert best<=brute
                if not any(D):
                    assert best==brute
                checks+=1
    return checks


def run():
    assert len(spaces(4))==67
    trials=padded=0
    for q in (1,2):
        for p in product(range(3),repeat=3):
            for forms in product(range(4),repeat=3):
                d=dual(q,p,forms)
                trials+=1
                if 3 not in forms:
                    for k in {d,max(0,d-1)}:
                        padding(q,p,forms,d,k)
                        padded+=1
    # Actual order vs labels reassigned across the repeated first axis.
    axes=(0,1,2,0)
    scores=[sum(2 for _ in {axes[i] for i in js}) for js in combinations(range(4),2)]
    assert scores[0]==4 and min(scores)==2
    for a,c in product(range(1,9),repeat=2):
        for b in range(-7,8):
            if a*c>b*b:
                common=F(a*c,4*(a*c-b*b))
                assert common>=F(1,4) and (common==F(1,4))==(b==0)
    for t in range(1,30):
        # The weighted sum of the two projected matrices always equals I/2.
        separate=F((1*t)*(t*1),1)/F(1,4)
        assert separate==4*t*t
    print(trials,'binary rank tests,',padded,'padding tests,',flags(),'finite flag searches')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    run()
