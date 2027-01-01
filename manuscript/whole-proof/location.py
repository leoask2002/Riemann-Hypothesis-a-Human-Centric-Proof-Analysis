"""Finite flip and countable-test controls for the general growth criterion."""
from itertools import product
from math import comb

def test():
    comparisons=0
    for a in product(range(-2,3),repeat=5):
        table={e:sum(x*y for x,y in zip(a,e)) for e in product((-1,1),repeat=5)}
        for e,v in table.items():
            for j in range(5):
                ee=e[:j]+(-e[j],)+e[j+1:]
                assert v-table[ee]==2*a[j]*e[j]
                comparisons+=1
        for m in range(3):
            ok={e for e,v in table.items() if abs(v)<=m}
            if len(ok)>16:
                assert max(map(abs,a))<=m
    # Counting measure on the first n+1 coordinates. Test j takes its j-th moment.
    # Rescale the exact finite difference vector to have norm n.
    for n in range(1,41):
        v=[(-1)**i*comb(n,i) for i in range(n+1)]
        assert all(sum(a*i**j for i,a in enumerate(v))==0 for j in range(n))
        assert max(abs(a*n) for a in v)==n*comb(n,n//2)
    print(comparisons,"flip identities and 40 finite difference vectors passed")

if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    test()
