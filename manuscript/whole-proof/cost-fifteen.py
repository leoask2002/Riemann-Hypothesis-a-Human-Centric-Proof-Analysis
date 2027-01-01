"""Finite tests of the period and frame reductions in cost-fifteen.md.
Run with Python 3. Exact arithmetic, no imported data or proof checker.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, floor
from random import Random

rng = Random(15931)


def minors():
    # Diagonal valuation-minimizing columns give actual nonzero minors.
    count = 0
    for e, ell, net, bad in product((1, 2, 5), range(-5, 6), range(-7, 8), range(4)):
        l, gain = Q(ell, 3), Q(net, 5)
        n = 6
        beta = [2, 1, 4][:bad] + [0]*(n-bad)
        cols = [max(ceil(e*(l+gain))-v, ceil(e*l)) for v in beta]
        target = e*(l+max(gain, 0))
        for j in range(n+1):
            minimum = min(map(sum, combinations(cols, j)))
            assert j*target-minimum <= e*max(gain, 0)*min(bad, j)
            count += 1
    # Without the second period inequality the strengthened shift can fail.
    assert ceil(Q(-6, 5)) < 0
    # Differences of ceilings can exceed the true gain.
    assert ceil(Q(1, 5))-ceil(0) > Q(1, 5)
    return count


def singleton():
    # Multi-slot toy modules with one length-m nilpotent Jordan block in
    # each factor, identity elsewhere. Count the union of exceptional axes.
    count = 0
    for n, m in product(range(1, 5), (1, 2, 3)):
        dims = [2*m*n+i for i in range(n)]
        xi = sum(Q(m, z) for z in dims)
        assert xi <= Q(1, 2)
        # Group axes by subset lying inside the nilpotent block.
        for S in product((0, 2, 10), repeat=n):
            bad = 0
            total = 0
            for inside in product((True, False), repeat=n):
                multiplicity = 1
                for b, d in zip(inside, dims):
                    multiplicity *= m if b else d-m
                total += multiplicity
                # All subsets allowed, including the empty product.
                exponent = sum(c for b, c in zip(inside, S) if b)
                if exponent > n*m:
                    bad += multiplicity
            assert bad <= floor(xi*total)
            count += 1
    return count


def frame():
    checked = 0
    for root, ch in product((3, 5, 16, 37, 100), (1, 3, 74)):
        x = root**2
        a = Q(1, root)
        rho = Q(6, x**ch)
        H = 4*x**(ch-1)
        k = Q(19, 20)
        alpha = (1+a+rho/(4*a))/(k*(1-a))
        penalty = Q(6)/(k*(root-1))
        assert rho*H/(4*a*k*(1-a)) == penalty
        for _ in range(150):
            # Test every square-root inequality by squaring its two sides.
            u = rho*Q(rng.randrange(5), 4)
            eta = rho-u
            source = Q(rng.randrange(20), 20)
            v = H*source/(1-source)
            q = min(Q(1), ((1+a)*source+(u+eta)/(4*a))/(1-a))
            assert (a*source+u/(4*a))**2 >= u*source
            assert (a*q+eta/(4*a))**2 >= eta*q
            assert (v+H)*q/k <= alpha*v+penalty
            checked += 1
    return checked


def signed():
    # Exact random multi-place, unequal-rank profiles with common net gains.
    count = 0
    for _ in range(400):
        words = range(rng.randrange(2, 8))
        A = [rng.randrange(1, 30) for _ in words]
        ranks = [Q(r, sum(A)) for r in A]
        places = [(Q(rng.randrange(1, 20), 7), Q(rng.randrange(-39, 40), 9),
                   Q(rng.randrange(5), 128)) for _ in range(6)]
        G = sum(w*max(y, 0) for w, y, _ in places)
        J = sum(w*z*max(y, 0) for w, y, z in places)
        assert J <= G/32 and G >= sum(w*y for w, y, _ in places)
        data = [(rng.randrange(-6, 7), rng.randrange(-12, 1), rng.randrange(-12, 10),
                 Q(rng.randrange(1, 6), 2), Q(rng.randrange(30, 34), 30)) for i in words]
        alpha = Q(rng.randrange(11, 21), 10)
        sig = sum(w*y[-1] for w, y in zip(ranks, data))
        knots = [(M-B, w) for (M, _, B, _, _), w in zip(data, ranks)]

        def cost(lam):
            total = 0
            obj = 0
            for weight, (M, gap, B, level, ratio) in zip(ranks, data):
                mu = M+gap
                total += weight*(level-mu+max(M, lam+B))
                obj += weight*(level+ratio*J-gap+max(0, lam+B-M))
            retained = sum(w*(1-alpha*sig*z)*max(y, 0) for w, y, z in places)
            assert alpha*obj-G == alpha*total-retained
            return alpha*total-lam

        cdf = 0
        for z, w in sorted(knots):
            cdf += w
            if cdf*alpha >= 1:
                break
        best = cost(z)
        for z0, _ in knots:
            for shift in (0, Q(-1, 2), Q(1, 2)):
                assert best <= cost(z0+shift)
        count += 1
    # An unweighted median can choose an inferior cutoff.
    assert Q(3, 2)*Q(99, 100)*10 - 10 > 0
    # Strict selection at the empirical quantile misses required tied mass.
    data = [0, 0, 1]
    assert min(u+Q(1, 2)*sum(max(0, x-u) for x in data) for u in data) == Q(1, 2)
    assert [x for x in data if x > 0] == [1]
    return count


if __name__ == "__main__":
    print(minors(), "minor bounds,", singleton(), "products,",
          frame(), "frame checks,", signed(), "signed profiles")
