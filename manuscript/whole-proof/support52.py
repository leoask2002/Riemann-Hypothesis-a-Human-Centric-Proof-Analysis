"""Test joint row and column restrictions in the G31 calculation using exact counts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product,combinations
from math import prod


def fraction(p,f,n,m,targets,C):
    Q=p**f
    assert m>0 and targets and C<=set(range(1,m+1))
    assert all(d>0 and b>0 for d,b in targets)
    if any(b>p**d-1 for d,b in targets):
        return F(0)
    L=max((b+1)//2 for d,b in targets)
    R=max((b+2)//2 for d,b in targets)
    T=max([0]+[(b-2*d)//2 for d,b in targets])
    assert n>=max(L,R,T)
    r=m-len(C) if C else m+1
    one=r*(Q-1)
    multi=Q**r-1-one
    return (F(one,Q**(m*T))+multi*all(b<=2*d for d,b in targets))/(
        (Q**(m+1)-1)*Q**(L-1+m*(R-1)))


def rows(p,f,m):
    # Enumerate nonempty residue supports with weights, without treating different minors independently.
    Q=p**f
    s=range(m+1)
    tests=0
    for targets in [[(1,b)] for b in range(1,9)]+[[(1,2),(3,7)],[(3,9),(1,4)],[(2,3),(3,13)]]:
        for j in range(m+1):
            for indices in combinations(range(1,m+1),j):
                ok=F(0)
                for k in range(1,m+2):
                    for A in combinations(s,k):
                        if any(0 in A or c in A for c in indices):
                            continue
                        if any(b>p**d-1 or (k>1 and b>2*d) for d,b in targets):
                            continue
                        # Count constrained digits separately for each requested precision.
                        restricted=set()
                        for d,b in targets:
                            restricted.update(('pivot',i) for i in range(1,(b+1)//2))
                            restricted.update(('row',j,i) for j in range(m) for i in range(1,(b+2)//2))
                            if k==1:
                                restricted.update(('column',j,i) for j in range(m) for i in range(0,(b-2*d)//2))
                        ok+=F((Q-1)**k,(Q**(m+1)-1)*Q**len(restricted))
                assert ok==fraction(p,f,10,m,targets,set(indices))
                tests+=1
    return tests


def matrices(p):
    # Direct determinant test on every 3-by-3 matrix over F_p. Evaluate both reduced minor vectors.
    vectors=list(product(range(p),repeat=3))
    counts=Counter()
    for a,b,c in product(vectors,repeat=3):
        if (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))%p==0:
            continue
        van=tuple(j for j in (1,2) if all((a[0]*v[j]-v[0]*a[j])%p==0 for v in (b,c)))
        assert van==tuple(j for j in (1,2) if a[0]==a[j]==0)
        u=[j for j in range(3) if a[j]]
        counts[van,len(u),len(u)==1 and not (b[u[0]] or c[u[0]])]+=1
    total=sum(counts.values())
    assert total==prod(p**3-p**i for i in range(3))
    for C in [set(),{1},{2},{1,2}]:
        for t in [1,2,3,4]:
            # Integrate over the residual matrix first. The lift cost of the row
            # beyond reduction follows from the fixed-residue theorem.
            good=sum(n for (V,k,h),n in counts.items() if C<=set(V) and (t<=2 or (k==1 and (t==3 or h))))
            assert F(good,total*p**((t-1)//2+2*(t//2)))==fraction(p,1,4,2,[(1,t)],C)
    return total


def digits(p):
    # Directly enumerate actual first rows mod p^2 for thresholds up to three.
    # Use the Teichmuller fixed point test, without an assumed number of constrained digits.
    P=p*p
    passed=Counter()
    total=0
    for x in product(range(P),repeat=3):
        if not any(t%p for t in x):
            continue
        pivot=next(i for i,t in enumerate(x) if t%p)
        u=x[pivot]
        ratios=[t*pow(u,-1,P)%P for t in x]
        a=2 if pow(u,p,P)!=u else 3
        if any(pow(t,p,P)!=t for t in ratios):
            a=1
        k=sum(t%p!=0 for t in x)
        for C in [(),(1,),(2,),(1,2)]:
            if any(x[0]%p or x[j]%p for j in C):
                continue
            for b in range(1,4):
                if a>=b and (k==1 or b<=2):
                    passed[C,b]+=1
        total+=1
    for C in [(),(1,),(2,),(1,2)]:
        for b in range(1,4):
            assert F(passed[C,b],total)==fraction(p,1,2,2,[(1,b)],set(C))
    return total


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('Weighted tests',sum(rows(p,f,m) for p,f,m in product([5,7],[1,2,4],range(1,7))))
    print('Invertible residue matrices among 5^9',matrices(5))
    print('Admissible rows mod p^2',digits(5),digits(7))
    Q=25
    a=fraction(5,2,3,2,[(1,4)],{1})
    assert a==F(1,(Q**2+Q+1)*Q**7)
    assert a==fraction(5,2,3,2,[(1,4),(3,4)],{1})
    assert a==fraction(5,2,3,2,[(1,4)],{2})>0
    assert fraction(5,2,3,2,[(1,4)],{1,2})==0
    print('Single versus simultaneous exceptional minors',a,0)

    assert fraction(5,4,3,4,[(1,4)],{1,2,3})==F(625-1,625**13*(625**5-1))
    assert fraction(5,4,3,4,[(1,4)],{1,2,3,4})==0
