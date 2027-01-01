"""Finite tests for common flags. Only standard Python is required."""
from collections import defaultdict, deque
from itertools import combinations, combinations_with_replacement, product
from random import Random


def assign(q, words):
    # Input pairs are (last dimension, source dimension). Ignore automatic tests.
    cap = defaultdict(int)
    adj = defaultdict(list)
    s, t = 'start', 'end'

    def edge(u,v,n):
        cap[u,v] = n
        adj[u].append(v)
        adj[v].append(u)

    for h in range(2,q+1):
        for k in range(1,h):
            edge((h,k), (h,k+1) if k+1<h else t, k)
    for i,(r,n) in enumerate(words):
        assert 0<r<q and 1<=n<=q
        edge(s,i,max(0,q-r-n+1))
        for h in range(r+1,q+1):
            edge(i,(h,r),1)
    while True:
        parent = {s:None}
        todo = deque([s])
        while todo and t not in parent:
            u = todo.popleft()
            for v in adj[u]:
                if cap[u,v] and v not in parent:
                    parent[v] = u
                    todo.append(v)
        if t not in parent:
            break
        v = t
        while v!=s:
            u = parent[v]
            cap[u,v] -= 1
            cap[v,u] += 1
            v = u
    if any(cap[s,i] for i in range(len(words))):
        return None
    return [[h for h in range(r+1,q+1) if cap[(h,r),i]] for i,(r,n) in enumerate(words)]


def brute(q,w):
    # Independent: enumerate distinct row sets per word. Check all prefixes.
    choices = [list(combinations(range(r+1,q+1),max(0,q-r-n+1))) for r,n in w]
    for sel in product(*choices):
        if all(sum(h in a and r<=k for a,(r,n) in zip(sel,w))<=k
               for h in range(2,q+1) for k in range(1,h)):
            return True
    return False


def tangent(q,w,sel,rng):
    # Exact rational examples, tested by integer elimination.
    rows = []
    for i,(r,n) in enumerate(w):
        v = [rng.randrange(-10000,10001) for _ in range(r)]
        for j in range(q-r-n+1):
            a = [int(h==sel[i][j]) if sel is not None else rng.randrange(-10000,10001)
                 for h in range(r+1,q+1)]
            rows.append([a[h-r-1]*v[k-1] if k<=r<h else 0
                         for h in range(2,q+1) for k in range(1,h)])
    pivots = {}
    for row in rows:
        for k in sorted(pivots):
            if row[k]:
                p = pivots[k]
                row = [p[k]*x-row[k]*y for x,y in zip(row,p)]
        if not any(row):
            return False
        pivots[next(i for i,x in enumerate(row) if x)] = row
    return True


def dimensions(q,w):
    # Check even the naive dimension conditions on every subflag.
    ranks = sorted(set(r for r,n in w))
    for k in range(1,len(ranks)+1):
        for sub in combinations(ranks,k):
            if sum(max(q-r-n+1,0) for r,n in w if r in sub) > sum(
                    r*(h-r) for r,h in zip(sub,sub[1:]+(q,))):
                return False
    return True


def projected(q,w,sub):
    # Delete stages, carrying each condition to the smallest retained superspace.
    ss = sub+(q,)
    need = sum(max(0,q-next(k for k in ss if k>=r)-n+1) for r,n in w)
    room = sum(r*(h-r) for r,h in zip(sub,ss[1:]))
    return need,room


def deficiency(q,w):
    # Each edge a -> b charges all words promoted to b and credits a(b-a).
    best = [(0,())]
    for b in range(1,q+1):
        best.append(max((value-a*(b-a)+sum(max(0,q-b-n+1) for r,n in w if a<r<=b),
                         sub+(b,)) for a,(value,sub) in enumerate(best)))
    return best[-1][0],best[-1][1][:-1]


def test():
    rng = Random(410193)
    cases = hits = 0
    for q in range(2,6):
        types = [(r,n) for r in range(1,q) for n in range(1,q-r+2)]
        for size in range(5):
            for w in combinations_with_replacement(types,size):
                sel = assign(q,w)
                ok = sel is not None
                assert ok==brute(q,w)
                loss, sub = deficiency(q,w)
                assert (loss==0)==ok
                assert loss==max(x-y for j in range(q) for z in combinations(range(1,q),j)
                                  for x,y in [projected(q,w,z)])
                x,y = projected(q,w,sub)
                assert x-y==loss
                if ok:
                    assert dimensions(q,w)
                    assert tangent(q,w,sel,rng) or tangent(q,w,sel,rng)
                assert ok==(tangent(q,w,None,rng) or tangent(q,w,None,rng)), (q,w)
                if len({r for r,n in w})==1:
                    assert dimensions(q,w)==ok
                cases += 1
                hits += int(ok)
    print(cases, 'flag instances,',hits,'feasible,',cases-hits,'infeasible')
    bad = [(1,2),(1,4),(3,1),(4,1),(4,1),(4,1)]
    assert dimensions(5,bad)
    for k in range(1,5):
        a,b = projected(5,bad,(k,))
        assert a<=b
    assert projected(5,bad,(1,4))==(8,7)
    assert assign(5,bad) is None
    assert all(assign(5,bad[:i]+bad[i+1:]) is not None for i in range(6))
    assert assign(4,[(2,1),(2,1),(1,2),(1,2)]) is None
    assert assign(4,[(2,1),(2,1),(2,2),(2,2)]) is None
    assert assign(4,[(3,1),(3,1),(1,2),(1,2)]) is None
    assert assign(4,[(3,1),(3,1),(2,2),(2,2)]) is not None
    for _ in range(1500):
        q = rng.randrange(2,14)
        w = [(rng.randrange(1,q),rng.randrange(1,q+1)) for _ in range(rng.randrange(1,24))]
        assert (deficiency(q,w)[0]==0)==(assign(q,w) is not None)
    print('1500 additional comparisons of dynamic programming with flow')
    print('strict projected failure and all six deletions confirmed')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    test()
