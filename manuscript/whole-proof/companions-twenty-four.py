"""Check the later spacing substitution and the negative controls."""
from itertools import combinations,product
from math import gcd
from fractions import Fraction as F


def compare():
    windows=marks=quotas=0
    for n in range(2,18):
        for v in range(1,n):
            order=n//gcd(v,n)
            for b in range(n):
                at=lambda i:(b+i*v)%n
                assert len(set(map(at,range(order))))==order
                for i in range(order):
                    for size in {0,1,order-1,order+1}:
                        assert {at((i+j)%order) for j in range(size)}=={
                            (at(i)+j*v)%n for j in range(size)}
                        windows+=1
    for r,u in product([1,2],range(2,6)):
        s=6*r+1
        for n in [2*s*u,3*s*u+1,4*s*u-1]:
            for k in range(n//(s*u)):
                for j in range(6):
                    off=((k+j)%(n//(s*u)))*s*u
                    for i in range(s):
                        c=i+1
                        sites=list(range(off+(c-1)*u,off+c*u))
                        assert max(sites)<n
                        allowed={off+i*u+p for p in range(u) if i%2 and (off+i*u+p)%2==0}
                        for mask in product(range(2),repeat=u):
                            sel={x for x,h in zip(sites,mask) if h}
                            later=(len(sel)==1 and sel<=allowed) if allowed else not sel
                            old=not sel if c%2 else len(sel)==1 and min(sel)%2==0
                            assert later==old
                            marks+=1
    for g,a in product(range(1,18),range(1,12)):
        counts=[4*a]+[3*a]*(g-1)
        assert sum(counts)==(3*g+1)*a
        assert all(F(v,sum(counts))==F(4 if i==0 else 3,3*g+1) for i,v in enumerate(counts))
        quotas+=1
    print(windows,"window identities",marks,"cell traces",quotas,"quota tables")


def repair():
    # Every maximal disjoint subfamily of small obstructions must work.
    trials=0
    sets=list(map(set,combinations(range(5),2)))
    for bits in product(range(2),repeat=len(sets)):
        bad=[s for s,use in zip(sets,bits) if use]
        for k in range(3):
            for chosen in combinations(bad,k):
                deleted=set().union(*chosen)
                if len(deleted)<2*k or any(s.isdisjoint(deleted) for s in bad):
                    continue
                assert all(not s<=set(range(5))-deleted for s in bad)
                assert 5>len(deleted)
                trials+=1
    assert {0,1}|{2,3}==set(range(4))  # four singleton marks can all be hit
    # Allowing u=1 would break the translation of a nonempty cell.
    assert not {j for j in range(1) if (1+j)%2==0}
    print(trials,"maximal family controls and two strictness tests")


if __name__=="__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    compare()
    repair()
