"""Unordered contraction and exact modularity change on all four-vertex simple graphs."""
from collections import Counter
from itertools import combinations,product


def groups(g):
    for a in set(g):
        yield {i for i,x in enumerate(g) if a==x}


def split(g,E):
    p=list(g)
    tag=0
    for block in groups(g):
        while block:
            q=[block.pop()]
            while q:
                x=q.pop()
                p[x]=tag
                for y in list(block):
                    if tuple(sorted((x,y))) in E:
                        q.append(y)
                        block.remove(y)
            tag+=1
    return p


def check():
    runs=0
    universe=list(combinations(range(4),2))
    for bits in range(1,64):
        E=[a for j,a in enumerate(universe) if bits>>j&1]
        deg=Counter(i for a in E for i in a)
        def vol(c):
            return sum(deg[i] for i in c)
        def quality(g,r):
            # Multiply modularity by (2m)^2.
            return 4*len(E)*sum(g[i]==g[j] for i,j in E)-r*sum(vol(c)**2 for c in groups(g))
        for g in product(range(4),repeat=4):
            p=split(g,E)
            pairs=Counter(tuple(sorted((p[i],p[j]))) for i,j in E)
            assert sum(pairs.values())==len(E)
            for a in set(p):
                assert sum(c.count(a)*w for c,w in pairs.items())==vol({i for i,x in enumerate(p) if a==x})
            common=sum(vol(c)*vol(d) for b in groups(g) for c in groups(p) for d in groups(p) if c!=d and c|d<=b)
            for r in (1,2):
                assert quality(p,r)-quality(g,r)==r*common>=0
                runs+=1
    h=(0,1,1,0)
    edges=[(0,1),(0,3),(1,2),(2,3)]
    ordered=Counter((h[i],h[j]) for i,j in edges)
    replaced={tuple(sorted(k)):w for k,w in ordered.items()}
    assert sum(ordered.values())==4 and sum(replaced.values())==3
    print(runs,'modularity comparisons and one failed transfer')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    check()
