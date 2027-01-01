"""Finite level bounds for G31. Run with Python 3, no external packages."""
from fractions import Fraction as Q
from itertools import product
from math import isclose, log, log1p


def trials(levels, ranks, spread, A, beta, B):
    """Yield width intercept, cost intercept, rank share for each (band, j, level).
    All levels are offsets above ell in log coordinates. Use exact comparisons at cutoffs.
    """
    assert len(levels) == len(ranks) and min(ranks) > 0
    choose = min if A > beta else max
    w = [Q(r, sum(ranks)) for r in ranks]
    for r in sorted(set().union(*levels)):
        band = [[x for x in row if r <= x <= r + spread] for row in levels]
        if not all(band):
            continue
        endpoints = [choose(row) for row in band]
        base = sum(t*x for t, x in zip(w, endpoints))
        for j, row in enumerate(band):
            for y in row:
                cost = (A-beta)*(base + w[j]*(y-endpoints[j]))
                yield B + A*y - cost, cost, w[j]


def envelope(levels, ranks, spread, A, beta, B, K, H, multiplier=4):
    """Approximate optimum after removing C_* and the constant in f. None if infeasible."""
    assert K >= 0 and H > 0 and multiplier > 0
    def derivative(v):
        return multiplier*(log1p(H/v)-H/(H+v)) if v else float("inf")

    best = None
    for intercept, cost, share in trials(levels, ranks, spread, A, beta, B):
        v, c, w = map(float, (intercept, cost, share))
        if v + (1-w)*K < 0:
            continue
        if share == 1:
            z = 0.
        else:
            lo, hi = max(0., -v/(1-w)), float(K)
            for _ in range(75):
                mid = (lo+hi)/2
                if (1-w)*derivative(max(0., v+(1-w)*mid)) > w:
                    lo = mid
                else:
                    hi = mid
            z = (lo+hi)/2
        width = max(0., v+(1-w)*z)
        value = (multiplier*width*log1p(H/width) if width else 0) - c - w*z
        best = value if best is None else max(best, value)
    return best


def exact_grids():
    """Compare to full product enumeration. Independent e and DIV slacks, two scores."""
    cases = feasible = checked = 0
    states = [
        ([[0, 2]], [1]),
        ([[0, 2], [1, 2]], [1, 3]),
        ([[0, 1], [2]], [4, 1]),
        ([[0, 1], [1, 2], [0, 2]], [2, 1, 3]),
        ([[0, 2], [0, 1], [1, 2]], [1, 1, 1]),
    ]
    def update(best, width, cost):
        if width >= 0:
            for i, value in enumerate((2*width-cost, 9*width/(1+width)-cost)):
                best[i] = value if best[i] is None else max(best[i], value)
    for (levels, ranks), D, A, beta, B in product(states, [0, 1, 2], [0, 1, 3], [0, 1, 2], [0, 2]):
        cases += 1
        direct = [None, None]
        for x in product(*levels):
            if max(x)-min(x) > D:
                continue
            for slacks in product(list(product(range(3), range(2))), repeat=len(x)):
                # Compare original upper extreme with lower mean, without picking j.
                checked += 1
                q = [A*t + e + h for t, (e, h) in zip(x, slacks)]
                c = Q(sum(d*(u-beta*t) for d, u, t in zip(ranks, q, x)), sum(ranks))
                update(direct, B+max(q)-c, c)
        reduced = [None, None]
        for b, c, w in trials(levels, ranks, D, A, beta, B):
            for z in range(4):
                update(reduced, b+(1-w)*z, c+w*z)
        assert direct == reduced, (levels, ranks, D, A, beta, B, direct, reduced)
        feasible += direct[0] is not None
    return cases, feasible, checked


def log_interval(x, n=12):
    """Positive atanh series and geometric bound for the tail."""
    t = (x-1)/(x+1)
    assert Q(0) <= t < 1
    s = 2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
    return s, s + 2*t**(2*n+1)/((2*n+1)*(1-t*t))


def strict_and_continuous():
    H = Q(13, 10)
    assert log_interval(Q(3, 2))[0] > Q(2, 5)
    assert 4*(log_interval(1+H)[0]-H/(1+H)) > 1
    v = Q(6, 5)
    assert 4*(log_interval(1+H/v)[1]-H/(H+v)) < 1
    # Verify the two-word specialization of the eleven clauses at every prime tuple.
    L, D, H = log(3), log(2), float(H)
    scores = []
    for T in product([2, 3], repeat=2):
        p, q = map(log, T)
        assert min(p, q) >= D and max(p, q) <= L and abs(p-q) <= D
        mean = (p+q)/2
        u = 1+max(p, q)-mean
        ga = D + 4*u*log1p(H/u) - mean
        h = [-1-p, -1-q]
        n, nmax = ga-1, ga
        assert n <= nmax and isclose(h[0]+p, h[1]+q)
        s = n-(h[0]+h[1])/2
        assert isclose(s, D+4*u*log1p(H/u)) and isclose(nmax-min(h)-s, u)
        assert isclose(s-(s-H), H)
        scores.append(ga-(-1-D))
    ans = envelope([[0, L-D]]*2, [1, 1], D, 1, 0, 1, 0, H)
    assert isclose(1+D+ans, max(scores))
    # With a single common prime and slack, independently sample both coordinates.
    ans = envelope([[0]]*2, [3, 1], 0, 1, 0, 0, 2, 1)
    def value(a, b):
        c = (3*a+b)/4
        v = max(a, b)-c
        return (4*v*log1p(1/v) if v else 0)-c
    grid = max(value(a/200, b/200) for a, b in product(range(401), repeat=2))
    assert -1e-12 <= ans-grid < 1e-5
    assert envelope([[0], [1]], [1, 1], 0, 1, 1, 0, 0, 1) is None


def sources():
    # Multiply a homogeneous jet by Vandermonde powers after z -> 3z.
    for d, M in product(range(2, 5), range(4)):
        poly = {tuple(2*int(i == j) for i in range(d)): (j+1)*3**2 for j in range(d)}
        for _ in range(M):
            for i in range(d):
                for j in range(i+1, d):
                    terms = {}
                    for exps, coeff in poly.items():
                        for k, sign in [(i, 1), (j, -1)]:
                            m = list(exps)
                            m[k] += 1
                            key = tuple(m)
                            terms[key] = terms.get(key, 0)+sign*coeff
                    poly = {k: a for k, a in terms.items() if a}
        assert max(poly) == tuple(2*int(i == 0)+(d-1-i)*M for i in range(d))
        assert poly[max(poly)] == 3**2
        assert {sum(t) for t in poly} == {2+M*d*(d-1)//2}
    # Exact loss from flooring the exponent, and the printed two-index collapse.
    for d, D, B, c in product(range(1, 8), range(1, 10), [0, 1, 2], [Q(1, 3), Q(3, 2)]):
        M = B*D//(c*d)
        assert 0 <= d*D*B-M*c*d*d < c*d*d
    for q in range(1, 24):
        row = [q]+[-1]*q
        assert all(0 < abs(a) <= 3**q for a in row)
        assert sum(row) == 0 and sum(j*a for j, a in enumerate(row)) != 0


if __name__ == "__main__":
    counts = exact_grids()
    strict_and_continuous()
    sources()
    print("G31 finite levels: %d cases, %d feasible, %d assignments. Log and source checks passed." % counts)
