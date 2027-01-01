"""Test pivot profiles by the exact exterior product of the tangent equations.
The polynomial coefficients are integers. No numerical rank threshold is used.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction


def generic(q, profiles):
    indices = set(range(1,q+1))
    cols = {a:i for i,a in enumerate(combinations(sorted(indices),2))}
    equations = []
    for i,pivots in enumerate(profiles):
        assert set(pivots)<=indices and len(set(pivots))==len(pivots)
        other = indices-set(pivots)
        for s in pivots:
            for t in sorted(other):
                if t>s:
                    continue
                row = []
                for a in [t]+[k for k in pivots if k<t]:
                    for b in [s]+[l for l in sorted(other) if l>s]:
                        mon = ([] if a==t else [(i,t,a)])+([] if b==s else [(i,b,s)])
                        row.append((cols[a,b],tuple(mon),1 if a==t else -1))
                equations.append(row)
    if len(equations)>len({j for row in equations for j,_,_ in row}):
        return False
    # Keys consist of a set of columns and a sorted monomial.
    wedge = {(0,()):1}
    for row in sorted(equations,key=len):
        z = defaultdict(int)
        for (mask,m),c in wedge.items():
            for j,n,e in row:
                if mask>>j&1:
                    continue
                sign = -1 if (mask>>(j+1)).bit_count()%2 else 1
                z[mask|1<<j,tuple(sorted(m+n))] += c*sign*e
        wedge = {k:v for k,v in z.items() if v}
        if not wedge:
            return False
    return True


def two(q,a,b):
    # A pair of subspaces is general exactly when the union of columns has
    # rank min(q,|a|+|b|). Before elimination all rows >= pivot are free.
    # Greedily match the largest lower row limits to largest available rows.
    available = q
    for s in sorted(a+b,reverse=True):
        if s<=available:
            available -= 1
    return q-available==min(q,len(a)+len(b))


def line_cost(q,positions,deficits):
    # Maps of rank one with two-dimensional source, one active interval.
    # Fraction of duration in dimensions j>=k is a nonincreasing tail.
    assert len(positions)==len(deficits)
    tail=Fraction(1)
    score=0
    for j in range(1,q+1):
        tail=min([tail]+[d for d,k in zip(deficits,positions) if k==j])
        if j==1 and tail<1:
            return None
        score+=tail
    return q-score


def test():
    checked=passed=0
    for q in range(1,5):
        subsets = [s for k in range(q+1) for s in combinations(range(1,q+1),k)]
        for a,b in product(subsets,repeat=2):
            ok=generic(q,[a,b])
            assert ok==two(q,a,b),(q,a,b)
            checked+=1
            passed+=ok
    print(checked,'ordered profile pairs,',passed,'attainable in general position')
    assert generic(4,[(3,)]*2) and not generic(4,[(3,)]*3)
    assert not generic(6,[(1,4,5)]*2)
    assert generic(6,[(1,3,4)]*2)
    # General position and partial deficits. For independent lines the
    # image-span integral is the sum of their individual durations.
    deficits=[Fraction(i,4) for i in range(1,4)]
    for ds in combinations_with_replacement([Fraction(i,4) for i in range(5)],3):
        candidates=[]
        for pos in product(range(1,5),repeat=3):
            cost=line_cost(4,pos,ds)
            if cost is not None and generic(4,[(s,) for s in pos]):
                candidates.append(cost)
        assert min(candidates)==sum(1-d for d in ds)
    expected=[Fraction(3,2),Fraction(5,4),Fraction(3,4)]
    # Three independent coordinate vectors, the first two with their sum,
    # and one line repeated. Compute image dimensions by direct span ranks.
    from sympy import Matrix
    a,b,c=(1,0,0,0),(0,1,0,0),(0,0,1,0)
    for config,goal in zip(([a,b,c],[a,b,(1,1,0,0)],[a,a,a]),expected):
        value=sum(Fraction(Matrix([v for v,d in zip(config,deficits) if k<=4*(1-d)]).rank(),4)
                  for k in range(1,5))
        assert value==goal
    print('35 exact deficit comparisons, three fixed configurations and two obstruction tests passed')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test()
