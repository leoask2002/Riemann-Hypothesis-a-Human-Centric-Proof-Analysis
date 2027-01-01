"""Finite checks for flags-twenty-five.md. Use python3 without -O."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product, combinations
from math import log

zero = frozenset({0})

def extend(U, v):
    return U | frozenset(u ^ v for u in U)

@lru_cache(None)
def spaces(n):
    # All binary vector spaces in F_2^n, as sets of bit vectors.
    seen = {zero}
    todo = [zero]
    while todo:
        U = todo.pop()
        for v in range(1, 1 << n):
            if v not in U:
                V = extend(U, v)
                if V not in seen:
                    seen.add(V)
                    todo.append(V)
    return tuple(seen)

def dim(U):
    return len(U).bit_length() - 1

def dot(x, y):
    return (x & y).bit_count() % 2

def kernel(rows, n):
    return frozenset(v for v in range(1 << n) if all(not dot(v, r) for r in rows))

def add(U, V):
    return frozenset(u ^ v for u in U for v in V)

def apply(block, v):
    y = 0
    for i, c in enumerate(block):
        if v >> i & 1:
            y ^= c
    return y

def pullback(block, v):
    return sum(dot(c, v) << i for i, c in enumerate(block))

def image(blocks, H):
    T = zero
    for block, h in zip(blocks, H):
        T = add(T, frozenset(apply(block, v) for v in h))
    return T

def hull(A):
    def slope(i, j):
        return F(A[j] - A[i], j - i)
    vertices = []
    for i in sorted(A):
        while len(vertices) > 1 and slope(*vertices[-2:]) <= slope(vertices[-1], i):
            vertices.pop()
        vertices.append(i)
    edges = list(zip(vertices, vertices[1:]))
    def f(d):
        if len(vertices) == 1:
            assert d == vertices[0]
            return F(A[d])
        i, j = next((i, j) for i, j in edges if i <= d <= j)
        return A[i] + (d-i)*slope(i, j)
    return vertices, f

def nested(H, J):
    return all(h >= j for h, j in zip(H, J))

def check_family(q, blocks):
    sizes = tuple(map(len, blocks))
    n = sum(sizes)
    dual = spaces(q)
    costs, retain = {}, {}
    for U in dual:
        pulls = [frozenset(pullback(b, v) for v in U) for b in blocks]
        costs[U] = sum(map(dim, pulls))
        retain[U] = tuple(kernel(p, len(b)) for p, b in zip(pulls, blocks))
    for U, V in combinations(dual, 2):
        assert costs[U] + costs[V] >= costs[U & V] + costs[add(U, V)]
    primal = []
    for H in product(*(spaces(k) for k in sizes)):
        Y = image(blocks, H)
        primal.append((n - sum(map(dim, H)), q - dim(Y), H, kernel(Y, q)))
    checks = 0
    for L in dual:
        if dim(L) > 1:
            continue
        feasible = [U for U in dual if L <= U]
        actual = [(j, r, H) for j, r, H, U in primal if L <= U]
        A = {j: max(dim(U) for U in feasible if costs[U] <= j)
             for j in range(costs[L], n+1)}
        assert A == {j: max(r for k, r, H in actual if k == j)
                     for j in set(k for k, r, H in actual)}
        assert all(A[j] - A[j-1] in (0, 1) for j in range(costs[L]+1, n+1))
        vertices, C = hull(A)
        assert all(C(j) >= v for j, v in A.items())
        assert vertices[-1] == n
        # At every break slope and between breaks, test the inclusion-largest maximizer.
        slopes = [F(A[j]-A[i], j-i) for i, j in zip(vertices, vertices[1:])]
        endpoints = [F(2)] + [s for s in slopes if s > 0] + [F(0)]
        prices = sorted(set(endpoints + [(a+b)/2 for a, b in zip(endpoints, endpoints[1:])]), reverse=True)
        previous = zero
        seen = set()
        for price in prices:
            scores = {U: dim(U) - price*costs[U] for U in feasible}
            opt = max(scores.values())
            assert opt == max(y-price*j for j, y in A.items())
            maximizers = [U for U in feasible if scores[U] == opt]
            best = max(maximizers, key=dim)
            assert all(U <= best for U in maximizers)
            assert previous <= best
            previous = best
            if price > 0:
                H = retain[best]
                assert n - sum(map(dim, H)) == costs[best]
                assert kernel(image(blocks, H), q) == best
                seen.add(costs[best])
        assert set(vertices[:-1]) <= seen
        # Brute force all compatible pairs of retained spaces. At interval ratio
        # 1:1, 1:2 and 2:1, optimize the integrated target loss at every budget.
        for a, b in [(1, 1), (1, 2), (2, 1)]:
            best = {}
            for (i, p, H), (j, r, J) in product(actual, repeat=2):
                if nested(H, J):
                    x = a*i + b*j
                    best[x] = max(best.get(x, -1), a*p + b*r)
            assert all(loss <= (a+b)*C(F(x, a+b)) for x, loss in best.items())
            for i, j in list(zip(vertices, vertices[1:])) + [(k, k) for k in vertices]:
                x = a*i + b*j
                assert best[x] == (a+b)*C(F(x, a+b))
                checks += 1
    return checks

def enumerate_maps():
    cases = checks = 0
    for q, sizes in [(1,(2,)), (2,(2,2)), (3,(1,2)), (3,(1,1,1))]:
        for cols in product(range(1 << q), repeat=sum(sizes)):
            blocks = []
            i = 0
            for n in sizes:
                blocks.append(cols[i:i+n])
                i += n
            checks += check_family(q, tuple(blocks))
            cases += 1
    # Several exposed slopes, a flat end, and a missing target direction.
    checks += check_family(4, ((1,), (2,), (2,), (4,), (4,), (4,), (0,)))
    print('binary map families', cases+1, 'pooled equality checks', checks)

def scalar_rank(rows):
    A = [list(map(F, row)) for row in rows]
    r = 0
    for j in range(len(A[0]) if A else 0):
        for i in range(r, len(A)):
            if A[i][j]:
                A[i], A[r] = A[r], A[i]
                A[r] = [v / A[r][j] for v in A[r]]
                for k in range(r+1, len(A)):
                    A[k] = [v - A[k][j]*u for v, u in zip(A[k], A[r])]
                r += 1
                break
    return r

def maxima(lines, q):
    opt, sets = {}, {}
    for j in range(len(lines)+1):
        ranks = {I: scalar_rank([lines[k] for k in I])
                 for I in combinations(range(len(lines)), len(lines)-j)}
        r = min(ranks.values())
        opt[j] = q-r
        sets[j] = [set(I) for I in ranks if ranks[I] == r]
    return opt, sets

def tight(lines, q):
    for i, j in product(range(q), repeat=2):
        value = sum(F(v[i]*v[j], sum(x*x for x in v)) for v in lines)
        assert value == (i == j)*F(len(lines), q)

def examples():
    six = [(0,0,1)]*2 + [(1,0,0),(0,1,0),(1,1,0),(1,-1,0)]
    tight(six, 3)
    A, H = maxima(six, 3)
    assert list(A.values()) == [j//2 for j in range(7)]
    assert hull(A)[0] == [0,6] and not any(a >= b for a in H[2] for b in H[4])
    # Add a cheap and an expensive independent coordinate.
    peak = [v+(0,0) for v in six] + [(0,0,0,1,0)] + [(0,0,0,0,1)]*4
    A, H = maxima(peak, 5)
    assert hull(A)[0] == [0,1,7,11]
    assert not any(a >= b for a in H[3] for b in H[5])
    tetra = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    tight(tetra, 3)
    columns = [(1,0),(0,1),(1,1),(1,-1)]
    c = (1,3,-2,1)
    R = [tuple(k*a for a in v) for k, v in zip(c, columns)]
    M = [[sum(F(r[i]*t[j],4) for t,r in zip(tetra,R)) for j in range(3)] for i in range(2)]
    assert scalar_rank(M) == 2
    for t, r in zip(tetra, R):
        assert [sum(a*b for a,b in zip(row,t)) for row in M] == list(r)
    A, _ = maxima(columns, 2)
    assert list(A.values()) == [0,0,0,1,2]
    old = {j: min(2, 3*j//4) for j in range(5)}
    assert hull(old)[1](3) == 2 and hull(A)[1](3) == F(3,2)
    assert hull({3:1,4:2})[1](3) == 1
    assert [F(x*x,4)+y*y for x,y in columns] == [F(1,4),1,F(5,4),F(5,4)]
    z = log(4)
    s = (z - 2*log(5/4))/4
    assert 0 < s < z/4 and 3 < 4*(z-s)/z < 4
    paired = [(1,0,0)]*2+[(0,1,0)]*2+[(0,0,1)]*2
    tight(paired,3)
    assert maxima(paired,3)[0][4] == 2
    assert scalar_rank([paired[0],paired[2]]) == 2
    print('incompatible contacts, three slopes and Gaussian tight example verified')


def word_budgets():
    # Three unit intervals, two words of dimensions 2,2, caps 2,3.
    # Check all integral-mass assignments against sorted flags, with pins.
    lines = [U for U in spaces(3) if dim(U) == 1]
    columns = [(0,0),(0,1),(0,4),(1,2),(1,4),(2,6),(3,7)]
    tests = changed = feasible = 0
    for blocks in product(columns, repeat=2):
        dual = spaces(3)
        ranks = {U: tuple(dim(frozenset(pullback(b, v) for v in U)) for b in blocks) for U in dual}
        for pin0, pin1 in product((1,2,3), repeat=2):
            y0 = apply(blocks[0], pin0)
            y1 = apply(blocks[1], pin1)
            for J in lines:
                S = [U for U in dual if J <= U and all(not dot(y1,v) for v in U)]
                R = [U for U in S if all(not dot(y0,v) for v in U)]
                if not R:
                    continue
                feasible += 1
                def cost(seq):
                    return (sum(ranks[U][0] for U in seq[:2]), sum(ranks[U][1] for U in seq))
                for seq in product(R,R,S):
                    tests += 1
                    a = list(seq)
                    i = 0
                    while not a[0] <= a[1] <= a[2]:
                        i += 1
                        assert i < 50
                        k = 0 if not a[0] <= a[1] else 1
                        U,V = a[k:k+2]
                        a[k:k+2] = [U & V, add(U,V)]
                    changed += int(i > 0)
                    assert all(u in R for u in a[:2]) and a[2] in S
                    assert sum(map(dim, seq)) == sum(map(dim,a))
                    assert all(u<=v for u,v in zip(cost(a),cost(seq)))
                    # Realize the sorted flag by retaining the pinned line
                    # and its complement up to cap minus the used budget.
                    for k, (block,pin,cap,budget) in enumerate(zip(blocks,(pin0,pin1),(2,3),cost(a))):
                        other = 2 if pin == 1 else 1
                        for t,U in enumerate(a,1):
                            if t <= cap:
                                assert all(not dot(apply(block,pin), v) for v in U)
                            if t <= cap-budget:
                                assert all(not dot(apply(block,other), v) for v in U)
    assert changed > 0
    print('pinned binary instances', feasible, 'assignments', tests, 'uncrossed', changed)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    enumerate_maps()
    examples()
    word_budgets()
