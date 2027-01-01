"""Exact finite arithmetic for G13. No automorphic realization is asserted.

For N=8*(optional 7)*p^a, a=0,1,2, use every prime-to-p character
with square-one p-component. When 7 is used, p=1 mod 6 so that all
the values here are in Z_p. The trace rows are synthetic. Their defects
can lie in Q_p(sqrt(p)). Finite precisions strictly exceed tested depths.
"""
from collections import Counter
from itertools import product
from math import gcd, isqrt

counts = Counter()


def valuation(x, p, precision):
    """The p-valuation capped at precision, including for x=0."""
    for i in range(precision):
        if x % p:
            return i
        x //= p
    return precision


def generator(p):
    return next(x for x in range(2, p)
                if len({pow(x, j, p) for j in range(p-1)}) == p-1)


def target(c, b, e, mod):
    u = c * pow(b, e, mod) % mod
    return (1 + u + pow(u, -1, mod)) % mod


def run(p, e, a):
    if 2*e % (p-1) == 0:
        counts["excluded by GD.gen"] += 1
        return
    r = 1 + valuation(e, p, 20)
    precision = r + 4
    mod = p**precision
    use7 = p in (13, 19)
    base = 8 * (7 if use7 else 1)
    n = base * p**a
    # No character tested here sees the higher principal units at p.
    classes = [b for b in range(1, base*p) if gcd(b, base*p) == 1]
    assert all(gcd(b, n) == 1 for b in classes)
    chars = list(product(range(2), range(2), range(6 if use7 else 1),
                         range(2 if a else 1)))
    teich = pow(generator(p), p**(precision-1), mod)
    assert pow(teich, p-1, mod) == 1
    six = pow(teich, (p-1)//6, mod) if use7 else 1
    logs = {pow(3, j, 7): j for j in range(6)}

    def value(chi, b):
        i, j, k, d = chi
        c = (-1)**(i*((b-1)//2) + j*((b*b-1)//8))
        if use7:
            c *= pow(six, k*logs[b % 7], mod)
        if d and pow(b, (p-1)//2, p) != 1:
            c = -c
        return c % mod

    # Rational inertia at p is 1 on base, and Teich(generator)*(1+p) at p.
    g = teich*(1+p) % mod
    g += mod * ((1-g) * pow(mod, -1, base) % base)
    assert g % base == 1 and g % mod == teich*(1+p) % mod
    cells = classes + [g]
    has_mate = a > 0 and 2*e % (p-1) == (p-1)//2
    traces = {c: [target(value(c, b), b, e, mod) for b in cells] for c in chars}
    reduced = {c: tuple(v % p for v in t[:-1]) for c, t in traces.items()}
    # Finite identification modulo p. Principal units at p act trivially on
    # all these residual targets, so use the quotient of U modulo base*p.
    def lift(b, x):
        return (b + base * ((x-b)*pow(base, -1, p) % p)) % (base*p)
    fixed = lift(1, generator(p))
    gen = [fixed]
    for b in (3, 5):
        gen.append(lift(next(c for c in classes if c % 8 == b and (not use7 or c % 7 == 1)), 1))
    if use7:
        gen.append(lift(next(c for c in classes if c % 8 == 1 and c % 7 == 3), 1))
    group = {1}
    for b in gen:
        more = {1}
        for j in range(1, len(classes)+1):
            k = pow(b, j, base*p)
            if k == 1:
                break
            more.add(k)
        group = {x*y % (base*p) for x in group for y in more}
    assert group == set(classes)
    probe = {fixed, *gen, *(fixed*b % (base*p) for b in gen)}
    assert len(probe) <= 1+2*len(gen)
    signatures = {c:tuple(t[classes.index(b)] for b in sorted(probe)) for c,t in reduced.items()}
    for c in chars:
        assert pow(value(c, fixed)*pow(fixed, e, p), 2, p) != 1
        hits = {u for u in chars if signatures[u] == signatures[c]}
        assert hits == {u for u in chars if reduced[u] == reduced[c]}
        counts["finite signature comparisons"] += 1
        if not a or p % 4 == 3:
            assert hits == {c}
            counts["singletons in allowed residue cases"] += 1
    # A single off-inertia defect is enough to test every depth regime.
    loc = next(i for i, b in enumerate(classes) if b % base != 1)
    for psi in chars:
        if value(psi, -1) != (-1)**e % mod:
            continue
        i, j, k, d = psi
        mate = (i, j, (-k) % 6, 1-d)
        positive = {c for c in chars if reduced[c] == reduced[psi]}
        assert positive == ({psi, mate} if has_mate else {psi})
        if has_mate:
            assert p % 4 == 1 and value(mate, -1) == value(psi, -1)
            diffs = [valuation(x-y, p, precision)
                     for x, y in zip(traces[psi], traces[mate])]
            assert min(diffs) == diffs[-1] == r
            counts["inverse characters"] += 1
        else:
            counts["no mate"] += 1
        # Store twice the valuation to include half-integers.
        for delta in sorted({1, 2, 2*r-1, 2*r, 2*r+1, 2*r+2}):
            x = traces[psi].copy()
            y = [0]*len(x)
            (y if delta % 2 else x)[loc] += p**(delta//2)
            scores = {}
            for chi in positive:
                scores[chi] = min(min(2*valuation(u-v, p, precision),
                                      1+2*valuation(w, p, precision))
                                  for u, w, v in zip(x, y, traces[chi]))
            assert max(scores.values()) == scores[psi] == delta
            if has_mate:
                assert scores[mate] == min(delta, 2*r)
            winners = {c for c, z in scores.items() if z == delta}
            assert (len(winners) == 2) == (has_mate and delta <= 2*r)
            screened = {c for c in winners
                        if valuation(x[-1] - traces[c][-1], p, precision) > r}
            assert screened == {psi}
            counts["depth and inertia tests"] += 1
            if len(winners) == 2:
                counts["ties"] += 1
                if delta == 2*r:
                    counts["ties at exact threshold"] += 1


def prime(b):
    return b >= 2 and all(b % k for k in range(2, isqrt(b)+1))


def variation():
    # Same class, distinct split rational primes in K=Q(sqrt(-3)).
    # The modulus reflects the gain v_5(e), including p|e.
    p, n, h = 5, 40, 4
    for e in (1, 5, 25):
        j = max(1, h-valuation(e, p, h))
        modulus = 8*p**j
        assert modulus % n == 0
        b = 43
        bp = next(t for t in range(b+3*modulus, b+3000*modulus, 3*modulus)
                  if prime(t))
        assert b % 3 == bp % 3 == 1 and b % modulus == bp % modulus
        m = p**(h+2)
        T = [target(-1, t, e, m) for t in (b, bp)]
        assert valuation(T[0]-T[1], p, h) == h
        for i, j in product(range(h+1), repeat=2):
            row = [T[0]+p**i, T[1]+p**j]
            v = lambda x: valuation(x, p, h)
            direct = min(v(row[k]-T[k]) for k in range(2))
            via_class = min(v(row[0]-T[0]), v(row[1]-row[0]))
            assert via_class == direct == min(i, j)
            if i > j:
                assert direct < v(row[0]-T[0])
                counts["one representative overestimates depth"] += 1
            counts["same-class comparisons"] += 1


if __name__ == "__main__":
    for p in (5, 7, 13, 17, 19):
        for e in sorted({1, 2, 3, 4, (p-1)//2, p, p*p,
                         max(1, (p-1)//4)*p, max(1, (p-1)//4)*p*p}):
            for a in range(3):
                run(p, e, a)
    variation()
    for k, v in sorted(counts.items()):
        print(k, v)
