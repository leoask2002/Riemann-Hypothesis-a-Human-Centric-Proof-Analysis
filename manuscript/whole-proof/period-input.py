"""Exact finite checks of the intermediate lattice estimate. Python 3.9+, no dependencies."""
from fractions import Fraction as Q
from itertools import combinations, product, permutations
from math import prod, ceil, floor
from random import Random

rng = Random(171)
states = cutoffs = minor_checks = 0


def data(S, t, m, c, kappa):
    """Weights s and q sorted by nonincreasing s, with doubles for half steps."""
    keys = sorted(range(len(S)), key=lambda v: 2*S[v]-t[v], reverse=True)
    return tuple((S[v], t[v], max(0, 2*(S[v]-c)-t[v]), m*kappa[v]) for v in keys)


def formula(a):
    return sum(Q(s, 2)*q*prod(1+b[3] for b in a[:i])
               for i, (_, _, s, q) in enumerate(a))


def crossing(a, m, dstar, h2):
    out = {}
    for size in range(1, len(a)+1):
        for B in combinations(range(len(a)), size):
            s = sum(a[v][2] for v in B)
            if s-a[B[-1]][2] <= h2 < s:
                out[B] = m**size*floor(dstar*prod(a[v][3]/m for v in B))
    return out


def walk(a, m, c, dstar, h2):
    """Explore every possible success transition, charging in half steps."""
    global states, cutoffs
    cutoffs += 1
    budget = h2+sum(2*m*(b[1]+c) for b in a)
    bounds = crossing(a, m, dstar, h2)
    errors = {}
    seen = set()
    todo = [((), 0)]
    while todo:
        prefix, cost = todo.pop()
        assert cost == sum(2*n*(a[v][1]+c)+(n<m)*a[v][1]
                           for v, n in enumerate(prefix))
        assert cost <= budget
        if prefix in seen:
            continue
        seen.add(prefix)
        states += 1
        B = tuple(v for v,n in enumerate(prefix) if n < m)
        if sum(a[v][2] for v in B) <= h2:
            if len(prefix) == len(a):
                assert cost + sum(2*a[v][0] for v in B) <= budget
            else:
                todo.append((prefix+(0,), cost+a[len(prefix)][1]))
        else:
            assert B in bounds and B[-1]+1 == len(prefix)
            assert cost+2*c <= budget
            errors.setdefault(B, set()).add(prefix)
            for v in B:
                n = prefix[v]+1
                new = prefix[:v]+(n,)+prefix[v+1:]
                todo.append((new, cost+2*c+(1+(n<m))*a[v][1]))
    for B in errors:
        assert len(errors[B]) <= m**len(B)
    return sum(bounds.values())


for n in range(1, 6):
    for m in (2, 3):
        for rep in range(5):
            c = rng.randrange(1, 4)
            t = [rng.randrange(6) for _ in range(n)]
            S = [rng.randrange(11) for _ in range(n)]
            kappa = [Q(1, rng.randrange(2*m*n, 3*m*n+1)) for _ in range(n)]
            a = data(S, t, m, c, kappa)
            assert sum(b[3] for b in a) <= Q(1, 2)
            assert formula(a) == min(map(formula, permutations(a)))
            for dstar in (367, prod(k.denominator for k in kappa)):
                fs = [walk(a, m, c, dstar, h2) for h2 in range(1+sum(b[2] for b in a))]
                assert fs[-1] == 0 and Q(sum(fs), 2) <= dstar*formula(a)
                if dstar != 367:
                    assert Q(sum(fs), 2) == dstar*formula(a)


def jordan_model(S, t, m, c, n, d, a0=0):
    """Tensor products with one size-m nilpotent block per n-dimensional factor.

    All slots are the entire module. In each active factor y misses a single
    image axis. Thus the common cokernel has exactly n^(k-|B|) generators.
    y^m kills the block. Each coordinate's cheapest surviving ideal summand
    costs precisely the sum of S at the factors in the block.
    """
    global minor_checks
    k = len(S)
    assert n >= 2*m*k
    dstar = n**k
    assert 0 < d <= dstar
    a = data(S, t, m, c, [Q(1, n)]*k)
    tau = a0+sum(m*(tv+c) for tv in t)
    excess = sorted((max(0, sum(S[v] for v in range(k) if axis[v]<m)-tau)
                     for axis in product(range(n), repeat=k)), reverse=True)[:d]
    fs = [sum(crossing(a, m, dstar, h2).values()) for h2 in range(1+2*sum(S))]
    for h2,f in enumerate(fs):
        assert sum(2*b>h2 for b in excess) <= f
    assert sum(excess) <= dstar*formula(a)
    for e in (1, 3, 4):
        beta = [e*b for b in excess]
        for g,low in ((Q(-2,3),-40), (Q(1,3),Q(-13,2)), (tau+Q(2,3),1), (tau+23,3)):
            alpha = ceil(e*g)-e*tau
            cap = max(0, alpha-ceil(e*low))
            # Diagonal map attaining both column lower bounds simultaneously.
            diag = [max(alpha-b, ceil(e*low)) for b in beta]
            assert all(diag[i]+e*tau+beta[i] >= e*g for i in range(d))
            for j in {0, 1, min(2,d), d//2, d}:
                minor_checks += 1
                J = sum(min(j,f)*max(0,min(Q(1,2),Q(cap,e)-Q(i,2)))
                        for i,f in enumerate(fs))
                assert sum(diag[:j]) >= j*alpha-sum(min(b,cap) for b in beta[:j])
                assert sum(diag[:j]) >= j*alpha-e*J >= j*e*(g-tau)-e*dstar*formula(a)
    return sum(excess), formula(a)


loss, est = jordan_model((20,), (0,), 2, 1, 8, 6)
assert loss == 36 and 6*est < loss <= 8*est
jordan_model((17, 6), (1, 0), 2, 1, 9, 69)
jordan_model((9, 20), (0, 2), 3, 1, 12, 120, 1)
jordan_model((0, 12, 20), (0, 1, 2), 2, 1, 12, 1610)
# An arbitrary level-prime sublattice can cost even when the away sum vanishes.
# At e=1 take P=p^7 R, B=p^-7 and g=tau=0.
assert -7+7 >= 0 and -7 < 0
# The rounded bound on P alone does not imply (1).
assert floor(Q(1,2)) <= 0 < ceil(Q(1,2))
print(f"{states} prefix states, {cutoffs} cutoffs, {minor_checks} rank tests")
print(f"Rank control: {6*est} < {loss} <= {8*est}. All checks passed.")
