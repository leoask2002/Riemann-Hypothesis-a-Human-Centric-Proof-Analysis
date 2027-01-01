"""Exact checks for the mean-sorted prefix and the graph lower test."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, comb
from g31advance27 import singer


def slopes():
    count = 0
    pool = [(-2,), (0,), (2,), (-2,2), (1,2), (-2,0,1)]
    for words in product(pool,repeat=4):
        order = sorted(words, key=lambda v:F(sum(v),len(v)), reverse=True)
        values = sum(order, ())
        S = F(sum(values),len(values))
        u = max(values)-S
        for k in range(1,5):
            selected = sum(order[:k],())
            assert F(sum(selected),len(selected)) >= S
            for L in [F(1,3),F(1),F(7)]:
                discard = sum(min(L,max(S-z,0)) for z in selected)
                assert discard*(L+u) <= L*u*len(selected)
                count += 1
    # Highest raw mean can be the worst adjusted mean.
    raw = [(4,10),(2,0)]
    assert max(raw)[0]-max(raw)[1] < sum(a-h for a,h in raw)/2
    print(count, "weighted-prefix slope checks")


def scale():
    count = 0
    for e in range(2,9):
        s = F(1,10**e)
        E = tau = theta = s**6
        for G in [F(1),1+s**2,1+s,1+6*s,1+7*s,F(2),F(100),1/s**4]:
            M = ceil(3*G/s)
            K = ceil(F(M,18))
            assert K==ceil(G/(6*s))
            lower = max(1,ceil((G-1)*(1-6*s)*(1+s*s)/(6*s)))
            assert 1<=lower<=K
            for k in [lower,K]:
                eta = (1+E)/(1-E)**2*((1+theta)*(1-F(1,k))+
                        (1+E)**2*G/(k*(1-tau)))-1
                assert eta>=0
                for a in [F(0),s**3,F(1,6),F(1,2),1-s,F(1)]:
                    beta = (a+E+E**2)/(1-E)
                    assert (eta+2*beta)/(1+eta) <= 6*s+2*a
                    count += 1
    print(count, "rounded endpoint and coefficient checks")


def colors(n, edges, N):
    remaining=set(range(n))
    adj=[set() for _ in range(n)]
    for u,v in edges:
        adj[u].add(v)
        adj[v].add(u)
    order=[]
    while remaining:
        v=min(remaining,key=lambda x:len(adj[x]&remaining))
        if len(adj[v]&remaining)>=N:
            return None
        remaining.remove(v)
        order.append(v)
    color={}
    for v in reversed(order):
        color[v]=min(set(range(N))-{color[w] for w in adj[v] if w in color})
    return color


def lower():
    count=0
    for n in range(1,7):
        pairs=list(combinations(range(n),2))
        for mask in range(1<<len(pairs)):
            edges=[pair for i,pair in enumerate(pairs) if mask>>i&1]
            N=1
            while comb(N+1,2)<=len(edges):
                N+=1
            c=colors(n,edges,N)
            assert c and max(c.values())<N and all(c[i]!=c[j] for i,j in edges)
            count+=1
        if n>1:
            assert colors(n,pairs,n-1) is None
    print(count,"colorings and five boundary cliques")
    for p in (5,11,31,59,101,257):
        d,N,P=p+1,p*p+p+1,p+2
        hist=singer(p)
        assert len(hist)==N and F(P*(hist[0]-1),d*d)==1-F(1,d*d)
        M=18*P*P+1
        s=F(3*P,M)
        # log M <= M-1 and log d <= d-1 make this an exact sufficient choice.
        Z=P*M*(M+d)
        assert (F(1,P)-6*s)*Z > M-1+(1-6*s)*(d-1)
        assert Z>d
        a,b=F(comb(N+1,2),comb(M,2)),F(comb(ceil(F(M,18)),2),comb(M,2))
        assert a<F(1,324)<b
        print(p,"lower and upper fractions",float(a),float(b))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    slopes()
    scale()
    lower()
