"""Exact controls for period-next.md. Standard Python, no source data needed."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import floor, prod
from random import Random

rng = Random(26517)


def subsets(v):
    for j in range(len(v) + 1):
        yield from combinations(v, j)


def cuts(order, costs, m, d, kappa):
    # All time variables are doubled, so odd t_v needs no approximation.
    for B in subsets(order):
        if B:
            end = sum(costs[v] for v in B)
            yield end - costs[B[-1]], end, m**len(B)*floor(d*prod(kappa[v] for v in B))


def evaluate(events, cutoff):
    return sum(n for start, end, n in events if start <= cutoff < end)


def profiles(S, t, D, m, d, kappa, dim, a0=0, all_orders=False):
    V = tuple(sorted(range(len(S)), key=lambda v: t[v]-2*S[v]))
    n = len(V)
    assert m*sum(kappa) <= Q(1,2)
    k = [Q(floor(a*x), x) for a,x in zip(kappa, dim)]
    tau = a0 + sum(m*(u+D+1) for u in t)
    r = [max(0,2*y-u-2*D) for y,u in zip(S,t)]
    s = [max(0,u-2) for u in r]
    old = list(cuts(V, s, m, d, kappa))
    options = {}
    for U in subsets(V):
        budget = tau-a0-sum(S[v] for v in V if v not in U)-sum(m*(t[v]+D) for v in U)
        options[U] = (2*budget, list(cuts(U, r, m, d, k)))
    prev = d
    for h in range(2*sum(S)+1):
        costs = {U: evaluate(ev, h+b) for U,(b,ev) in options.items() if h+b >= 0}
        direct = 0 if h+2*tau >= 2*sum(S) else d
        best = min(direct, min(costs.values()))
        shifted = evaluate(old, h+2*(m-1)*n)
        initial = evaluate(old, h)
        assert best <= costs[V] <= shifted <= initial <= prev
        prev = initial
        if all_orders:
            for order in permutations(V):
                assert costs[V] <= evaluate(cuts(order,r,m,d,k), h+2*m*n)
        yield initial, costs[V], best


def check_cuts():
    strict = 0
    ncuts = 0
    for _ in range(160):
        n = rng.randrange(1,5)
        m = rng.randrange(2,5)
        S = [rng.randrange(20) for _ in range(n)]
        t = [rng.randrange(4) for _ in range(n)]
        D = rng.randrange(3)
        dims = [rng.randrange(10,90) for _ in range(n)]
        kappa = [Q(rng.randrange(1,6), 10*m*n) for _ in range(n)]
        data = list(profiles(S,t,D,m,prod(dims),kappa,dims,rng.randrange(4), n<=3))
        ncuts += len(data)
        assert all(b[2]<=a[2] for a,b in zip(data,data[1:]))
        strict += any(c < b for a,b,c in data)
    assert strict > 0
    print(ncuts, "cutoffs checked,", strict, "profiles improved beyond the full-set expansion")


def check_products():
    # Each y_v acts only on slot v: a nilpotent Jordan block of size m,
    # and identity elsewhere. All slots use the same lattice in every state.
    # Thus y_v^m kills exactly m axes. Products give a diagonal ideal.
    cases = 0
    for n,m in [(1,2),(2,2),(3,2),(2,3)]:
        dims = [2*m*n+v for v in range(n)]
        if n==1:
            dims = [8]
        kappa = [Q(1,x) for x in dims]
        for S in product([0,3,10,20], repeat=n):
            tau = m*n
            multiplicities = []
            for bad in subsets(range(n)):
                count = prod(m if v in bad else dims[v]-m for v in range(n))
                excess = max(0,sum(S[v] for v in bad)-tau)
                multiplicities.append((count,excess))
            assert sum(f for f,x in multiplicities) == prod(dims)
            bounds = list(profiles(S,[0]*n,0,m,prod(dims),kappa,dims))
            survivor = [sum(f for f,x in multiplicities if 2*x>h) for h in range(len(bounds))]
            assert all(v<=u[2] for v,u in zip(survivor,bounds))
            assert sum(survivor)==2*sum(f*x for f,x in multiplicities)
            if S==(20,):
                assert [Q(sum(v),2) for v in zip(*bounds)] == [38,36,36]
                assert sum(survivor)==72
            cases += 1
    print(cases, "commuting Jordan products checked")


def check_prices():
    for _ in range(400):
        n = rng.randrange(1,10)
        q = [Q(rng.randrange(11), 20*n) for _ in range(n)]
        s = sorted((Q(rng.randrange(60),2) for _ in range(n)), reverse=True)
        w, P = [], [Q(1)]
        for y in q:
            w.append(y*P[-1])
            P.append(P[-1]*(1+y))
        cost = sum(x*y for x,y in zip(s,w))
        assert cost == sum((P[i+1]-1)*(x-y) for i,(x,y) in enumerate(zip(s,s[1:]+[0])))
        coeff, j = max(((P[i]-1)/i,i) for i in range(1,n+1))
        assert cost <= coeff*sum(s) <= sum(q)*sum(s)
        assert sum(w[:j]) == coeff*j
    assert Q(5,4)**2 - 1 > Q(1,2)  # naive max-cost replacement fails
    for _ in range(240):
        # Finite analogue of the mean over two boxes with positive prime weights.
        samples = [list(product(range(3),range(5))),list(range(4))]
        weights = [Q(rng.randrange(1,10),10) for _ in samples[1]]
        theta = Q(1,4)
        samples_cost = [[Q(rng.randrange(1,13),20) for _ in weights] for _ in samples[0]]
        def value(row):
            return sum(w*x for w,x in zip(weights,row))
        chosen = min(samples_cost,key=value)
        mean = max(Q(sum(column),len(samples_cost)) for column in zip(*samples_cost))
        W = value([2*(x>theta)+4*x for x in chosen])
        assert W <= (2/theta+4)*value(chosen) <= (2/theta+4)*mean*sum(weights)
    # A preassigned feasible pair need not meet a sharper bound on Q.
    assert 4*Q(1,4) == 1 and Q(1,4) > 1/(4*(1+Q(1,1)))
    print("400 sorted costs and 240 common choices checked")


if __name__ == "__main__":
    check_cuts()
    check_products()
    check_prices()
